"""Transformadas mínimas con la MISMA semántica que torchaudio (sobre torch.stft / torch.istft), en CPU.

- `Resample`: filtro polifásico (scipy.signal.resample_poly). Lo usa s3gen para la voz de referencia.
- `Spectrogram` / `InverseSpectrogram`: los usa la marca de agua Perth (resemble-perth 1.0.1). Igual que torchaudio:
  relleno opcional, `center=True`, `pad_mode="reflect"`, `onesided=True`, ventana como buffer y `power=None` → espectro
  complejo; normalización «window» si `normalized=True`.
- `TimeStretch`: Perth la construye pero solo la usaba en ataques de entrenamiento (comentados): llamarla falla claro.
"""

import math
from math import gcd

import numpy as np
import torch
import torch.nn.functional as F
from scipy.signal import resample_poly


class Resample(torch.nn.Module):
    def __init__(self, orig_freq: int = 16000, new_freq: int = 16000, **_kwargs):
        super().__init__()
        self.orig_freq, self.new_freq = int(orig_freq), int(new_freq)

    def forward(self, waveform: torch.Tensor) -> torch.Tensor:
        if self.orig_freq == self.new_freq:
            return waveform
        g = gcd(self.orig_freq, self.new_freq)
        y = resample_poly(waveform.detach().cpu().numpy(), self.new_freq // g, self.orig_freq // g, axis=-1)
        return torch.from_numpy(np.ascontiguousarray(y, dtype=np.float32)).to(waveform.device)


def _ventana(window_fn, win_length: int, wkwargs: dict | None) -> torch.Tensor:
    return window_fn(win_length) if wkwargs is None else window_fn(win_length, **wkwargs)


class Spectrogram(torch.nn.Module):
    def __init__(self, n_fft: int = 400, win_length: int | None = None, hop_length: int | None = None, pad: int = 0,
                 window_fn=torch.hann_window, power: float | None = 2.0, normalized: bool = False,
                 wkwargs: dict | None = None, center: bool = True, pad_mode: str = "reflect", onesided: bool = True,
                 **_kwargs):
        super().__init__()
        self.n_fft = n_fft
        self.win_length = win_length if win_length is not None else n_fft
        self.hop_length = hop_length if hop_length is not None else self.win_length // 2
        self.register_buffer("window", _ventana(window_fn, self.win_length, wkwargs))
        self.pad, self.power, self.normalized = pad, power, normalized
        self.center, self.pad_mode, self.onesided = center, pad_mode, onesided

    def forward(self, waveform: torch.Tensor) -> torch.Tensor:
        if self.pad > 0:
            waveform = F.pad(waveform, (self.pad, self.pad), "constant")
        forma = waveform.size()
        spec = torch.stft(waveform.reshape(-1, forma[-1]), n_fft=self.n_fft, hop_length=self.hop_length,
                          win_length=self.win_length, window=self.window, center=self.center, pad_mode=self.pad_mode,
                          normalized=False, onesided=self.onesided, return_complex=True)
        spec = spec.reshape(forma[:-1] + spec.shape[-2:])
        if self.normalized:
            spec = spec / self.window.pow(2.0).sum().sqrt()
        if self.power is None:
            return spec
        return spec.abs() if self.power == 1.0 else spec.abs().pow(self.power)


class InverseSpectrogram(torch.nn.Module):
    def __init__(self, n_fft: int = 400, win_length: int | None = None, hop_length: int | None = None, pad: int = 0,
                 window_fn=torch.hann_window, normalized: bool = False, wkwargs: dict | None = None,
                 center: bool = True, pad_mode: str = "reflect", onesided: bool = True, **_kwargs):
        super().__init__()
        self.n_fft = n_fft
        self.win_length = win_length if win_length is not None else n_fft
        self.hop_length = hop_length if hop_length is not None else self.win_length // 2
        self.register_buffer("window", _ventana(window_fn, self.win_length, wkwargs))
        self.pad, self.normalized, self.center, self.onesided = pad, normalized, center, onesided

    def forward(self, spectrogram: torch.Tensor, length: int | None = None) -> torch.Tensor:
        if self.normalized:
            spectrogram = spectrogram * self.window.pow(2.0).sum().sqrt()
        forma = spectrogram.size()
        wav = torch.istft(spectrogram.reshape(-1, forma[-2], forma[-1]), n_fft=self.n_fft, hop_length=self.hop_length,
                          win_length=self.win_length, window=self.window, center=self.center, normalized=False,
                          onesided=self.onesided, length=length + 2 * self.pad if length is not None else None,
                          return_complex=False)
        if length is not None and self.pad > 0:
            wav = wav[:, self.pad:-self.pad]
        return wav.reshape(forma[:-2] + wav.shape[-1:])


class TimeStretch(torch.nn.Module):
    def __init__(self, hop_length: int | None = None, n_freq: int = 201, fixed_rate: float | None = None):
        super().__init__()
        n_fft = (n_freq - 1) * 2
        hop_length = hop_length if hop_length is not None else n_fft // 2
        # Mismo buffer que torchaudio: forma parte del state_dict guardado por Perth.
        self.register_buffer("phase_advance", torch.linspace(0, math.pi * hop_length, n_freq)[..., None])

    def forward(self, *_args, **_kwargs):
        raise RuntimeError("TimeStretch no está disponible en el sustituto de torchaudio de evp-voz.")

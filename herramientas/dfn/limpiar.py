"""Limpieza de voz con DeepFilterNet3 (local, CPU). Uso: python limpiar.py entrada_mono48k.wav salida.wav [atten_lim_db]"""
import sys
import wave
import numpy as np
import torch
from df.enhance import enhance, init_df
src, dst = sys.argv[1], sys.argv[2]; lim = float(sys.argv[3]) if len(sys.argv) > 3 else 28.0
with wave.open(src, "rb") as w:
    sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels(); x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
if ch > 1: x = x.reshape(-1, ch).mean(1)
assert sr == 48000, sr
model, st, _ = init_df()
y = enhance(model, st, torch.from_numpy(x)[None], atten_lim_db=lim).squeeze(0).numpy()
y = np.clip(y, -1, 1)
with wave.open(dst, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((y * 32767).astype(np.int16).tobytes())
print("ok", len(y) / 48000, "s")

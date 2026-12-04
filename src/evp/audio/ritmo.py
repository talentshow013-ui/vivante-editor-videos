"""Análisis de ritmo propio, sin librosa (research R204, FR-222/225). Determinista.

1. Envolvente de onsets: flujo espectral positivo sobre magnitud logarítmica (Hann 2048, salto 512 a 48 kHz).
2. Tempo: autocorrelación de la envolvente entre 60 y 200 BPM con peso log-normal centrado en 120 BPM.
3. Tiempos: programación dinámica de Ellis (2007) y ajuste fino al transiente real (±40 ms, ventanas de 2 ms).
4. Tiempos fuertes (4/4): la fase con más energía de graves (< 150 Hz) en los tiempos.
5. Final natural: último onset fuerte (golpe final) y fin de la cola (40 dB por debajo del pico).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from evp.audio import wav

VERSION = "ritmo2"
N_FFT, SALTO = 2048, 512
BPM_MIN, BPM_MAX, BPM_CENTRO = 60.0, 200.0, 120.0
FUERZA_MIN = 0.1   # subida logarítmica media por bin en el percentil 99: batería ~3, pads sostenidos ~0,02
CLARIDAD_MIN = 0.3  # pico de autocorrelación normalizada: pulso claro 0,6–0,95; ambiental < 0,1
GRAVES_HZ = 150.0
COLA_DB = 40.0


def _mono(x: np.ndarray) -> np.ndarray:
    return (x.mean(axis=1) if x.ndim == 2 else x).astype(np.float32)


def envolventes(x: np.ndarray, sr: int) -> tuple[np.ndarray, np.ndarray, float, float]:
    """(envolvente general, envolvente de graves, cuadros por segundo, fuerza de los ataques)."""
    x = _mono(x)
    if len(x) < N_FFT * 2:
        return np.zeros(1), np.zeros(1), sr / SALTO, 0.0
    ventana = np.hanning(N_FFT).astype(np.float32)
    total = 1 + (len(x) - N_FFT) // SALTO
    bins_graves = np.fft.rfftfreq(N_FFT, 1 / sr) < GRAVES_HZ
    flujo, graves = np.zeros(total), np.zeros(total)
    previo = None
    vista = np.lib.stride_tricks.sliding_window_view(x, N_FFT)[::SALTO]
    for a in range(0, total, 2048):
        cuadros = vista[a:a + 2048] * ventana
        log = np.log1p(100.0 * np.abs(np.fft.rfft(cuadros, axis=1)))
        anterior = np.vstack([previo if previo is not None else log[:1], log[:-1]])
        d = np.maximum(0.0, log - anterior)
        flujo[a:a + len(log)] = d.sum(axis=1)
        graves[a:a + len(log)] = d[:, bins_graves].sum(axis=1)
        previo = log[-1:]

    def normalizar(e: np.ndarray) -> np.ndarray:
        local = np.convolve(e, np.ones(16) / 16, mode="same")
        e = np.maximum(0.0, e - local)
        return e / (e.std() + 1e-9)

    # La normalización amplifica patrones periódicos minúsculos (p. ej. tonos puros): la fuerza cruda de los
    # ataques distingue una pista con pulso de un colchón sostenido.
    fuerza = float(np.percentile(flujo, 99) / (N_FFT // 2 + 1))
    return normalizar(flujo), normalizar(graves), sr / SALTO, fuerza


def tempo(env: np.ndarray, fr: float) -> tuple[float, float]:
    """(bpm, claridad del pulso)."""
    if len(env) < 64:
        return BPM_CENTRO, 0.0
    e = env - env.mean()
    ac = np.fft.irfft(np.abs(np.fft.rfft(e, 2 * len(e))) ** 2)[:len(e)]
    ac = ac / (ac[0] + 1e-12)
    retrasos = np.arange(max(1, int(fr * 60 / BPM_MAX)), min(len(ac) - 1, int(fr * 60 / BPM_MIN) + 1))
    if len(retrasos) < 3:
        return BPM_CENTRO, 0.0
    bpms = 60 * fr / retrasos
    peso = np.exp(-0.5 * (np.log2(bpms / BPM_CENTRO) / 0.9) ** 2)
    i = int(np.argmax(ac[retrasos] * peso))
    k = retrasos[i]
    y0, y1, y2 = ac[k - 1], ac[k], ac[k + 1]
    desfase = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2) if (y0 - 2 * y1 + y2) != 0 else 0.0
    retraso = k + float(np.clip(desfase, -0.5, 0.5))
    return float(60 * fr / retraso), float(max(0.0, ac[k]))


def seguir(env: np.ndarray, fr: float, bpm: float, rigidez: float = 100.0) -> np.ndarray:
    """Índices de cuadro de los tiempos (Ellis 2007)."""
    p = fr * 60 / bpm
    n = len(env)
    desplazamientos = np.arange(max(1, int(round(p / 2))), int(round(2 * p)) + 1)
    castigo = -rigidez * np.log(desplazamientos / p) ** 2
    puntaje = env.astype(np.float64).copy()
    previo = np.full(n, -1, dtype=np.int64)
    for t in range(n):
        idx = t - desplazamientos
        validos = idx >= 0
        if not validos.any():
            continue
        cand = puntaje[idx[validos]] + castigo[validos]
        j = int(np.argmax(cand))
        if cand[j] > 0:
            puntaje[t] += cand[j]
            previo[t] = idx[validos][j]
    cola = max(1, int(round(p)))
    t = n - cola + int(np.argmax(puntaje[n - cola:]))
    tiempos = []
    while t >= 0:
        tiempos.append(t)
        t = previo[t]
    return np.array(tiempos[::-1], dtype=np.int64)


def _refinar(x: np.ndarray, sr: int, t: float) -> float:
    """Lleva el tiempo estimado al inicio real del transiente más cercano (si lo hay)."""
    a, b = max(0, int((t - 0.04) * sr)), min(len(x), int((t + 0.04) * sr))
    tramo = x[a:b].astype(np.float64)
    n = int(0.002 * sr)
    if len(tramo) < 4 * n:
        return t
    energia = np.convolve(tramo ** 2, np.ones(n), mode="valid")
    log = 10 * np.log10(energia + 1e-12)
    subida = log[n:] - log[:-n]
    if len(subida) == 0 or subida.max() < 6.0:
        return t
    return (a + int(np.argmax(subida)) + n) / sr


def analizar_senal(x: np.ndarray, sr: int) -> dict:
    mono = _mono(x)
    duracion = len(mono) / sr
    env, graves, fr, fuerza = envolventes(mono, sr)
    bpm, claridad = tempo(env, fr)
    cuadros = seguir(env, fr, bpm) if len(env) > 64 else np.zeros(0, dtype=np.int64)
    centro = N_FFT / 2 / sr
    tiempos = np.array([_refinar(mono, sr, c / fr + centro) for c in cuadros])
    if len(tiempos) >= 8:  # tempo final por regresión sobre los tiempos (más preciso que la autocorrelación)
        k = np.arange(len(tiempos))
        pendiente = np.polyfit(k, tiempos, 1)[0]
        if pendiente > 0:
            bpm = 60.0 / pendiente
    fuerza_graves = np.array([graves[max(0, c - 2):c + 3].max() if len(graves) else 0.0 for c in cuadros])
    fase = int(np.argmax([fuerza_graves[f::4].mean() if len(fuerza_graves[f::4]) else -1 for f in range(4)])) \
        if len(cuadros) >= 4 else 0
    fuertes = tiempos[fase::4] if len(tiempos) else tiempos
    # Final natural: último onset fuerte y fin de la cola.
    rms_n = int(0.05 * sr)
    bloques = mono[: len(mono) // rms_n * rms_n].reshape(-1, rms_n) if len(mono) >= rms_n else mono[None, :]
    rms_db = 20 * np.log10(np.sqrt(np.mean(bloques.astype(np.float64) ** 2, axis=1)) + 1e-10)
    pico = float(rms_db.max())
    sonoros = np.nonzero(rms_db > pico - COLA_DB)[0]
    inicio = float(sonoros[0] * rms_n / sr) if len(sonoros) else 0.0
    fuertes_env = np.nonzero(env > max(2.0, np.percentile(env, 99) * 0.3))[0]
    golpe = _refinar(mono, sr, fuertes_env[-1] / fr + centro) if len(fuertes_env) else duracion
    despues = np.nonzero(rms_db[int(golpe * sr / rms_n):] <= pico - COLA_DB)[0]
    fin = min(duracion, golpe + despues[0] * rms_n / sr) if len(despues) else duracion
    claro = bool(claridad >= CLARIDAD_MIN and fuerza >= FUERZA_MIN and len(tiempos) >= 8)
    r = lambda v: round(float(v), 4)  # noqa: E731
    return {"version": VERSION, "bpm": round(float(bpm), 3), "claridad": round(claridad, 3),
            "fuerza_ataques": round(fuerza, 4), "pulso_claro": claro,
            "tiempos_s": [r(t) for t in tiempos], "fuertes_s": [r(t) for t in fuertes],
            "compas_s": r(4 * 60 / bpm), "inicio_s": r(inicio), "golpe_final_s": r(golpe), "fin_natural_s": r(fin),
            "duracion_s": r(duracion)}


def analizar(ruta: Path) -> dict:
    x, sr = wav.leer(ruta)
    if sr != 48000:
        raise ValueError("el audio de trabajo debe estar a 48 kHz")
    return analizar_senal(x, sr)

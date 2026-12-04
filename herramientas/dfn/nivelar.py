"""Nivelador de voz + limitador (numpy puro, sin red): que la voz NO «baje y suba».

Lección C1058 v3 (13-nov-2026, abogado el abogado): la voz de la cámara iba de −12 a −19 dB a lo largo del clip y
solo se normalizaba en bloque → Juan: «el audio se baja y se sube». Y el pico de un BOOM bajaba TODA la mezcla.

    import sys; sys.path.insert(0, str(Path.home() / "EditorVideosPro/herramientas/dfn"))
    from nivelar import nivelar, limitar
    vz = nivelar(vz, SR)            # voz (N, 2) float32 → pareja (rider por frase + compresor suave)
    out = limitar(vz + mix, SR)     # techo −1,4 dBFS sin bajar el resto de la mezcla

- nivelar: «vocal rider» (ventana ~1,6 s, solo cuenta marcos con habla; en silencios sostiene la ganancia para no
  subir el ruido) + compresor suave 2,5:1 a +6 dB sobre el promedio de la voz (ataque 5 ms, suelta 150 ms).
  Conserva la dinámica dentro de cada frase; quita la deriva entre frases.
- limitar: limitador por bloques de 2,5 ms con ataque inmediato y suelta de 80 ms.
"""
import numpy as np

H_S = 0.01  # marco de análisis: 10 ms


def _db(e):
    return 10 * np.log10(e + 1e-12)


def _marcos(m, h):
    n = len(m) // h
    return (m[:n * h].reshape(n, h) ** 2).mean(1), n


def _a_muestras(g_marcos, h, n_muestras):
    t = (np.arange(len(g_marcos)) + 0.5) * h
    return np.interp(np.arange(n_muestras), t, g_marcos).astype(np.float32)


def _iir(gr, ataque, suelta):
    """Suavizado de reducción de ganancia (dB ≥ 0): sube rápido (ataque), baja lento (suelta)."""
    out = np.empty_like(gr); y = 0.0
    for i, v in enumerate(gr):
        y = v + (y - v) * (ataque if v > y else suelta)
        out[i] = y
    return out


def nivelar(x, sr, ventana=1.6, fuerza=0.85, max_db=8.0, sobre_comp=6.0, ratio=2.5, info=False):
    x = np.asarray(x, np.float32)
    mono = x.mean(1) if x.ndim == 2 else x
    h = int(sr * H_S)
    e, n = _marcos(mono, h)
    lv = _db(e)
    act = (lv > max(np.percentile(lv, 90) - 25, -55)).astype(np.float64)   # marcos con habla
    lg = _db((e * act).sum() / max(act.sum(), 1))                           # nivel medio de la voz
    # 1) rider: nivel local (solo habla, ventana ponderada) → ganancia hacia el promedio
    k = np.hanning(int(ventana / H_S) | 1)
    num, den = np.convolve(e * act, k, "same"), np.convolve(act, k, "same")
    ok = den > 0.12 * k.sum()
    loc = np.full(n, np.nan); loc[ok] = _db(num[ok] / den[ok])
    idx = np.where(ok, np.arange(n), 0); np.maximum.accumulate(idx, out=idx)        # sostener en silencios
    loc = loc[idx]
    if np.isnan(loc).any():
        loc[np.isnan(loc)] = loc[~np.isnan(loc)][0] if (~np.isnan(loc)).any() else lg
    g = np.clip(fuerza * (lg - loc), -max_db, max_db)
    g = np.convolve(np.pad(g, 15, mode="edge"), np.ones(31) / 31, "valid")         # rampa ~0,3 s, sin «zipper»
    y = x * (10 ** (_a_muestras(g, h, len(mono)) / 20))[:, None] if x.ndim == 2 else x * 10 ** (_a_muestras(g, h, len(mono)) / 20)
    # 2) compresor suave sobre lo nivelado (marcos de 5 ms)
    h2 = int(sr * 0.005)
    e2, n2 = _marcos(y.mean(1) if y.ndim == 2 else y, h2)
    rms = np.sqrt(np.convolve(e2, np.ones(2) / 2, "same"))
    over = 20 * np.log10(rms + 1e-9) - (lg + sobre_comp)
    gr = _iir(np.maximum(over, 0) * (1 - 1 / ratio), np.exp(-1 / 1.0), np.exp(-1 / (0.150 / 0.005)))
    gc = _a_muestras(-gr, h2, len(mono))
    y = y * (10 ** (gc / 20))[:, None] if y.ndim == 2 else y * 10 ** (gc / 20)
    if info:
        print(f"nivelar: rider {g.min():+.1f}…{g.max():+.1f} dB · compresor máx −{gr.max():.1f} dB")
    return y.astype(np.float32)


def limitar(x, sr, techo=0.85, suelta_s=0.08):
    x = np.asarray(x, np.float32)
    a = np.abs(x).max(1) if x.ndim == 2 else np.abs(x)
    h = max(1, int(sr * 0.0025)); n = -(-len(a) // h)
    pk = np.pad(a, (0, n * h - len(a))).reshape(n, h).max(1)
    pk = np.maximum(pk, np.maximum(np.r_[pk[1:], 0], np.r_[0, pk[:-1]]))           # mirar un bloque adelante
    gr = np.maximum(0, 20 * np.log10(pk / techo + 1e-12))
    gr = _iir(gr, 0.0, np.exp(-1 / (suelta_s / (h / sr))))
    g = 10 ** (-_a_muestras(gr, h, len(a)) / 20)
    y = x * g[:, None] if x.ndim == 2 else x * g
    return np.clip(y, -techo, techo).astype(np.float32)

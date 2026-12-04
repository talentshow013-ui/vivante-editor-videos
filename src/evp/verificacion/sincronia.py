"""Voz intacta y sincronizada en el archivo FINAL (lección de la demo de 2026-09-30).

La duración que declara el contenedor NO prueba nada: un MP4 decía 15 s de audio y al decodificarlo había 9 s (ffmpeg
había perdido la mitad de la voz). Aquí se compara onda contra onda:

1. `voz_esperada`: con las piezas de audio del montaje se reconstruye, desde el audio de trabajo de cada medio, cómo
   DEBERÍA sonar la voz del programa (sin cadena de voz, room tone ni música).
2. `comparar`: por ventanas de 1 s con voz, correlación cruzada normalizada (FFT) entre lo esperado y lo decodificado
   del archivo final, buscando ±0,25 s. Si la correlación no aparece, la voz falta o es otra; si aparece corrida más de
   un cuadro, está desincronizada. La cadena de voz, el ducking y la música bajan la correlación pero no la anulan.

Todo en 16 kHz (promedio de 3 muestras de 48 kHz): precisión de 62,5 µs, de sobra para un cuadro.
"""

from __future__ import annotations

from collections.abc import Callable

import numpy as np

SR = 16_000
VENTANA_S = 1.0
BUSCA_S = 0.25
RMS_VOZ = 0.01          # ≈ −40 dBFS: por debajo, la ventana no tiene voz que comparar
CORRELACION_MIN = 0.35


def a_16k(x48: np.ndarray) -> np.ndarray:
    n = len(x48) // 3 * 3
    return x48[:n].reshape(-1, 3).mean(axis=1).astype(np.float32)


def voz_esperada(piezas: list, total_muestras_48k: int,
                 fuente: Callable[[str, int, int], np.ndarray | None]) -> np.ndarray:
    """`piezas`: PiezaAudio del montaje. `fuente(medio_id, desde, hasta)` devuelve el audio mono de trabajo (48 kHz)."""
    y = np.zeros(total_muestras_48k, dtype=np.float32)
    for p in piezas:
        a, b = p.desde_muestra + p.audible_desde, p.desde_muestra + p.audible_hasta
        x = fuente(p.medio_id, a, b)
        if x is None or not len(x):
            continue
        d = p.programa_muestra + p.audible_desde
        n = max(0, min(len(x), total_muestras_48k - d))
        y[d:d + n] += x[:n]
    return y


def _correlacion(seg: np.ndarray, ref: np.ndarray) -> tuple[int, float]:
    """Mejor desplazamiento (en muestras, relativo al inicio de `ref`) de `seg` dentro de `ref` y su correlación
    normalizada."""
    n = len(ref) + len(seg)
    tam = 1 << (n - 1).bit_length()
    c = np.fft.irfft(np.fft.rfft(ref, tam) * np.conj(np.fft.rfft(seg, tam)), tam)[:len(ref) - len(seg) + 1]
    energia = np.sqrt(np.convolve(ref.astype(np.float64) ** 2, np.ones(len(seg)), "valid"))
    n_seg = float(np.linalg.norm(seg))
    # Un tramo casi mudo del archivo final (un fundido, el final) no puede «coincidir»: dividir por su energía
    # casi nula daba correlaciones imposibles (227 en la prueba de la fase 8). Se exige ≥ 5 % de la energía esperada.
    r = np.where(energia >= 0.05 * n_seg, c / (n_seg * np.maximum(energia, 1e-9)), 0.0)
    k = int(np.argmax(r))
    return k, float(r[k])


def comparar(final: np.ndarray, esperada: np.ndarray, fps: float) -> dict:
    """Ambas señales mono a 16 kHz y en tiempo de programa. Devuelve el peor desfase y las ventanas sin voz."""
    v, busca = int(VENTANA_S * SR), int(BUSCA_S * SR)
    revisadas, desfases, ausentes = 0, [], []
    for i in range(0, len(esperada) - v + 1, v):
        seg = esperada[i:i + v]
        if np.sqrt(np.mean(seg.astype(np.float64) ** 2)) < RMS_VOZ:
            continue
        revisadas += 1
        a, b = max(0, i - busca), min(len(final), i + v + busca)
        if b - a < v:
            ausentes.append(round(i / SR, 2))
            continue
        k, r = _correlacion(seg, final[a:b])
        if r < CORRELACION_MIN:
            ausentes.append(round(i / SR, 2))
            continue
        desfases.append((a + k - i) / SR)
    peor = max(desfases, key=abs) if desfases else 0.0
    return {"ventanas": revisadas, "desfase_max_s": round(peor, 4), "limite_s": round(1 / fps, 4),
            "sin_voz_en_s": ausentes[:20], "ventanas_sin_voz": len(ausentes)}

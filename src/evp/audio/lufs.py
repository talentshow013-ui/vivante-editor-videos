"""Medidor de loudness BS.1770-4 (research R209) para NIVELES RELATIVOS (música frente a voz).

El K-weighting se aplica en frecuencia sobre bloques de 400 ms (Parseval): la potencia filtrada de cada bloque
es la suma de |X(f)|²·|H(f)|². Compuertas: absoluta −70 LUFS y relativa −10 LU. La verificación final de un
render sigue usando `ebur128` de FFmpeg sobre el archivo (fase 1).
"""

from __future__ import annotations

import numpy as np

# Coeficientes de la norma para 48 kHz: estante de alta frecuencia + paso alto RLB.
_B1 = (1.53512485958697, -2.69169618940638, 1.19839281085285)
_A1 = (1.0, -1.69065929318241, 0.73248077421585)
_B2 = (1.0, -2.0, 1.0)
_A2 = (1.0, -1.99004745483398, 0.99007225036621)
BLOQUE_S, PASO_S = 0.4, 0.1


def _respuesta(n: int, sr: int) -> np.ndarray:
    if sr != 48000:
        raise ValueError("el medidor está calibrado para 48 kHz (el audio de trabajo siempre lo está)")
    w = 2 * np.pi * np.fft.rfftfreq(n, 1 / sr) / sr
    z = np.exp(-1j * w)

    def h(b, a):
        return (b[0] + b[1] * z + b[2] * z ** 2) / (a[0] + a[1] * z + a[2] * z ** 2)

    return np.abs(h(_B1, _A1) * h(_B2, _A2)) ** 2


def potencias_bloque(x: np.ndarray, sr: int) -> np.ndarray:
    """Potencia K-ponderada por bloque de 400 ms (paso 100 ms), sumada entre canales."""
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = x[:, None]
    n, paso = int(BLOQUE_S * sr), int(PASO_S * sr)
    if len(x) < n:
        return np.zeros(0)
    h = _respuesta(n, sr)
    total = 1 + (len(x) - n) // paso
    salida = np.zeros(total)
    for k in range(total):
        bloque = x[k * paso:k * paso + n]
        espectro = np.abs(np.fft.rfft(bloque, axis=0)) ** 2
        # Parseval para rfft: los bins interiores cuentan doble.
        pesos = np.full(espectro.shape[0], 2.0)
        pesos[0] = 1.0
        if n % 2 == 0:
            pesos[-1] = 1.0
        salida[k] = float(np.sum((espectro * (h * pesos)[:, None]).sum(axis=0))) / (n * n)
    return salida


def integrado(x: np.ndarray, sr: int = 48000) -> float:
    z = potencias_bloque(x, sr)
    if len(z) == 0:
        return float("-inf")
    l_bloques = -0.691 + 10 * np.log10(z + 1e-20)
    absolutos = z[l_bloques > -70]
    if len(absolutos) == 0:
        return float("-inf")
    umbral = -0.691 + 10 * np.log10(absolutos.mean()) - 10
    relativos = z[(l_bloques > -70) & (l_bloques > umbral)]
    return float(-0.691 + 10 * np.log10(relativos.mean())) if len(relativos) else float("-inf")

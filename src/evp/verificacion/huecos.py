"""Huecos de room tone en los cortes del archivo FINAL (research R203, SC-205).

En cada transición de audio, el RMS mínimo en ventanas de 5 ms a ±30 ms no puede caer más de 10 dB por
debajo del piso del programa (percentil 10 de las mismas ventanas). Si el piso está por debajo de
−80 dBFS, el origen ya tiene silencio digital (p. ej. micrófono con puerta) y el chequeo no aplica.
"""

from __future__ import annotations

import numpy as np

VENTANA_MS = 5.0
RADIO_MS = 30.0
CAIDA_DB = 10.0
PISO_DIGITAL_DB = -80.0
BORDE_S = 0.05


def _niveles(x: np.ndarray, n: int) -> np.ndarray:
    total = len(x) // n
    if total == 0:
        return np.array([-200.0])
    b = x[: total * n].reshape(total, n).astype(np.float64)
    return 20 * np.log10(np.sqrt(np.mean(b ** 2, axis=1)) + 1e-10)


def detectar(pcm: np.ndarray, sr: int, puntos_s: list[float]) -> dict:
    x = pcm.mean(axis=1) if pcm.ndim == 2 else pcm
    n = int(sr * VENTANA_MS / 1000)
    borde = int(BORDE_S * sr)
    niveles = _niveles(x[borde:len(x) - borde] if len(x) > 4 * borde else x, n)
    # Percentil 1, no 10: en un corte apretado de redes casi todo es voz y el percentil 10 ya es voz (Iteria video 01:
    # p10 = -29,6 dBFS con el ruido de sala real en -42); el 1 % más bajo sí es el ruido de sala. Un hueco de verdad
    # (silencio digital o micro-fundido sin relleno) cae a -60 dBFS o menos y se sigue detectando.
    piso = float(np.percentile(niveles, 1))
    if piso < PISO_DIGITAL_DB:
        return {"aplica": False, "piso_dbfs": round(piso, 1), "revisados": len(puntos_s), "fallidos": [],
                "motivo": "el origen tiene silencio digital"}
    radio = int(sr * RADIO_MS / 1000)
    fallidos, minimos = [], []
    for t in puntos_s:
        c = int(round(t * sr))
        a, b = max(0, c - radio), min(len(x), c + radio)
        if b - a < 2 * n:
            continue
        # ventanas deslizantes con paso de 1 ms para no perder un hueco entre dos ventanas fijas
        paso = max(1, sr // 1000)
        niveles_t = [_niveles(x[i:i + n], n)[0] for i in range(a, b - n + 1, paso)]
        minimo = float(min(niveles_t))
        minimos.append(minimo)
        if minimo < piso - CAIDA_DB:
            fallidos.append(round(t, 3))
    return {"aplica": True, "piso_dbfs": round(piso, 1), "revisados": len(puntos_s), "fallidos": fallidos,
            "minimo_dbfs": round(min(minimos), 1) if minimos else None}

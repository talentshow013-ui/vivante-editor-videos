"""Detección de clics en los puntos de corte del archivo FINAL (SC-012, research R14)."""

from __future__ import annotations

import numpy as np

from evp import config

ZONA_MS = 1.5
VENTANA_MS = 20.0


def detectar(pcm: np.ndarray, sr: int, puntos_s: list[float], umbral: float | None = None) -> dict:
    """Compara el salto máximo de muestra a muestra junto al corte con el percentil 99 del entorno."""
    umbral = config.CONFIG.umbrales.clic_umbral_relacion if umbral is None else umbral
    x = pcm.mean(axis=1) if pcm.ndim == 2 else pcm
    x = x.astype(np.float64)
    zona, ventana = int(sr * ZONA_MS / 1000), int(sr * VENTANA_MS / 1000)
    fallidos = []
    for t in puntos_s:
        c = int(round(t * sr))
        a, b = max(1, c - ventana), min(len(x), c + ventana)
        if b - a < 4 * zona:
            continue
        dif = np.abs(np.diff(x[a - 1:b]))
        centro = c - a
        z0, z1 = max(0, centro - zona), min(len(dif), centro + zona)
        entorno = np.concatenate([dif[:z0], dif[z1:]])
        referencia = float(np.percentile(entorno, 99)) if len(entorno) else 0.0
        pico = float(dif[z0:z1].max()) if z1 > z0 else 0.0
        if pico > 1e-3 and pico > umbral * max(referencia, 1e-4):
            fallidos.append(round(t, 3))
    return {"revisados": len(puntos_s), "fallidos": fallidos}

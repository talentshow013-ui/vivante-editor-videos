"""Room tone de la propia grabación (research R203, FR-216).

Se elige la pausa limpia más estable de la transcripción (región «silencio» de al menos 0,4 s), se usa su
80 % central y se comprueba en el audio de 48 kHz que sea estable (sin golpes). Con eso se rellenan los
valles del diálogo en cada corte, así nunca queda silencio digital introducido por la edición.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from evp.audio import wav

VERSION = "rt1"
MIN_S = 0.4
VENTANA_S = 0.02
MAX_VARIACION_DB = 12.0
CRUCE_S = 0.05


def _db(x: np.ndarray) -> float:
    return float(20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-12))


def perfil(audio_48k: Path, regiones: list[dict]) -> dict | None:
    """Mejor tramo de room tone: {inicio_s, fin_s, nivel_dbfs, variacion_db} o None si no hay pausas limpias."""
    candidatas = sorted((r for r in regiones if r["tipo"] == "silencio" and r["fin_s"] - r["inicio_s"] >= MIN_S),
                        key=lambda r: (r["energia_db"], -(r["fin_s"] - r["inicio_s"]), r["inicio_s"]))
    if not candidatas:
        return None
    with wav.LectorWav(audio_48k) as lector:
        sr = lector.info.frecuencia
        for r in candidatas[:12]:
            margen = 0.1 * (r["fin_s"] - r["inicio_s"])
            a, b = r["inicio_s"] + margen, r["fin_s"] - margen
            x = lector.leer(round(a * sr), round(b * sr)).mean(axis=1)
            n = int(VENTANA_S * sr)
            if len(x) < 4 * n:
                continue
            bloques = x[: len(x) // n * n].reshape(-1, n)
            niveles = 20 * np.log10(np.sqrt(np.mean(bloques.astype(np.float64) ** 2, axis=1)) + 1e-12)
            variacion = float(niveles.max() - niveles.min())
            if variacion <= MAX_VARIACION_DB or niveles.max() < -80:
                return {"inicio_s": round(a, 4), "fin_s": round(b, 4), "nivel_dbfs": round(_db(x), 2),
                        "variacion_db": round(variacion, 2)}
    return None


def en_bucle(fuente: np.ndarray, n: int, sr: int) -> np.ndarray:
    """Devuelve n muestras de room tone; si la fuente es más corta, la repite con fundidos de potencia constante."""
    if n <= 0:
        return np.zeros((0, fuente.shape[1]), dtype=np.float32)
    if len(fuente) >= n:
        return fuente[:n].copy()
    c = min(int(CRUCE_S * sr), len(fuente) // 4)
    if c < 1:
        return np.resize(fuente, (n, fuente.shape[1])).astype(np.float32)
    x = np.linspace(0, 1, c, dtype=np.float32)[:, None]
    sube, baja = np.sin(x * np.pi / 2), np.cos(x * np.pi / 2)
    salida = fuente.copy()
    while len(salida) < n:
        salida = np.concatenate([salida[:-c], salida[-c:] * baja + fuente[:c] * sube, fuente[c:]])
    return salida[:n].astype(np.float32)


def parche(fuente: np.ndarray, largo: int, rampa: int, sr: int) -> np.ndarray:
    """Parche de room tone con rampas de potencia constante (complementarias a los micro-fundidos qsin)."""
    x = en_bucle(fuente, largo, sr)
    r = min(rampa, largo // 2)
    if r > 0:
        t = np.linspace(0, 1, r, endpoint=False, dtype=np.float32)[:, None]
        x[:r] *= np.sin(t * np.pi / 2)
        x[largo - r:] *= np.cos(t * np.pi / 2)
    return x

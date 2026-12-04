"""Silencios, respiraciones y sonidos no transcritos (FR-020, research R6). Umbral relativo al piso de ruido."""

from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

from evp import config

VENTANA_S = 0.01
SILENCIO_LARGO_S = 1.0


def energia_db(wav_16k: Path, ventana_s: float = VENTANA_S) -> np.ndarray:
    """RMS en dBFS por ventana, a partir del WAV PCM s16 mono de 16 kHz que generamos."""
    with wave.open(str(wav_16k), "rb") as w:
        if w.getsampwidth() != 2 or w.getnchannels() != 1:
            raise ValueError("se espera PCM s16 mono")
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
    n = int(sr * ventana_s)
    total = len(x) // n
    if total == 0:
        return np.array([-120.0])
    bloques = x[: total * n].reshape(total, n)
    rms = np.sqrt(np.mean(bloques ** 2, axis=1))
    return 20 * np.log10(rms + 1e-10)


EXTENSION_MAX_S = 0.25
SONIDO_MIN_S = 0.12


def _niveles(palabras: list[dict], energia: np.ndarray, ventana_s: float) -> tuple[float, float]:
    piso = float(np.percentile(energia, 10))
    dentro = [energia[int(p["inicio_s"] / ventana_s):max(int(p["inicio_s"] / ventana_s) + 1,
                                                          int(p["fin_s"] / ventana_s))] for p in palabras]
    voz = float(np.median(np.concatenate(dentro))) if dentro else piso + 30
    return piso, voz


def refinar_finales(palabras: list[dict], energia: np.ndarray, ventana_s: float = VENTANA_S) -> int:
    """Extiende el final de cada palabra mientras siga sonando su cola (la alineación CTC corta en la
    última letra). Nunca cruza el inicio de la palabra siguiente. Devuelve cuántas se ajustaron."""
    if len(energia) == 0 or not palabras:
        return 0
    piso, voz = _niveles(palabras, energia, ventana_s)
    umbral = max(piso + 10.0, voz - 30.0)
    ajustadas = 0
    for i, p in enumerate(palabras):
        limite = palabras[i + 1]["inicio_s"] - 0.01 if i + 1 < len(palabras) else len(energia) * ventana_s
        limite = min(limite, p["fin_s"] + EXTENSION_MAX_S)
        k = int(p["fin_s"] / ventana_s)
        nuevo = p["fin_s"]
        while k < len(energia) and (k + 1) * ventana_s <= limite and energia[k] > umbral:
            k += 1
            nuevo = k * ventana_s
        if nuevo > p["fin_s"] + 1e-6:
            p["fin_s"] = round(nuevo, 3)
            ajustadas += 1
    return ajustadas


def detectar(palabras: list[dict], energia: np.ndarray, ventana_s: float = VENTANA_S) -> list[dict]:
    u = config.CONFIG.umbrales
    if len(energia) == 0:
        return []
    piso, voz = _niveles(palabras, energia, ventana_s)
    total_s = len(energia) * ventana_s
    bordes = [0.0] + [x for p in palabras for x in (p["inicio_s"], p["fin_s"])] + [total_s]
    regiones = []
    for k in range(0, len(bordes), 2):
        a, b = bordes[k], bordes[k + 1]
        dur = b - a
        if dur < u.respiracion_min_s:
            continue
        seg = energia[int(a / ventana_s):int(b / ventana_s)]
        if len(seg) == 0:
            continue
        maximo = float(np.percentile(seg, 95))
        if maximo < piso + u.respiracion_sobre_piso_db:
            if dur >= u.silencio_s:
                regiones.append({"tipo": "silencio", "inicio_s": round(a, 3), "fin_s": round(b, 3),
                                 "energia_db": round(maximo, 1)})
        elif maximo >= voz - 10 and _tramo_continuo(seg >= voz - 10) * ventana_s >= SONIDO_MIN_S:
            regiones.append({"tipo": "sonido_no_transcrito", "inicio_s": round(a, 3), "fin_s": round(b, 3),
                             "energia_db": round(maximo, 1)})
        elif dur <= u.respiracion_max_s:
            regiones.append({"tipo": "respiracion", "inicio_s": round(a, 3), "fin_s": round(b, 3),
                             "energia_db": round(maximo, 1)})
        elif dur >= u.silencio_s:
            regiones.append({"tipo": "silencio", "inicio_s": round(a, 3), "fin_s": round(b, 3),
                             "energia_db": round(maximo, 1)})
    return regiones


def _tramo_continuo(mascara: np.ndarray) -> int:
    mejor = actual = 0
    for v in mascara:
        actual = actual + 1 if v else 0
        mejor = max(mejor, actual)
    return mejor


def candidatos(regiones: list[dict]) -> list[dict]:
    salida = []
    for r in regiones:
        dur = r["fin_s"] - r["inicio_s"]
        if r["tipo"] == "silencio" and dur >= SILENCIO_LARGO_S:
            salida.append({"tipo": "silencio_largo", "rango": {"inicio_s": r["inicio_s"], "fin_s": r["fin_s"]},
                           "conserva": None, "palabras": [], "confianza": 0.9,
                           "motivo": f"Silencio de {dur:.2f} s".replace(".", ","), "estado": "pendiente"})
        elif r["tipo"] == "sonido_no_transcrito":
            salida.append({"tipo": "sonido_no_transcrito",
                           "rango": {"inicio_s": r["inicio_s"], "fin_s": r["fin_s"]}, "conserva": None,
                           "palabras": [], "confianza": 0.5,
                           "motivo": "Sonido de voz sin palabra transcrita (posible «eh» o «mmm»)",
                           "estado": "pendiente"})
    return salida

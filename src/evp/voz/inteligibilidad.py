"""¿Se entiende la voz generada? WER (tasa de error de palabras) de la transcripción local frente al guion (SC-704)."""

from __future__ import annotations

import re
import unicodedata


def _palabras(texto: str) -> list[str]:
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    return re.findall(r"[a-z0-9ñ]+", t)


def wer(referencia: str, hipotesis: str) -> float:
    """Ambos textos pasan por el MISMO normalizador del habla: «$180,000» (como lo escribe Whisper) y «ciento
    ochenta mil pesos» cuentan como iguales. Así se mide si se entiende, no cómo se escriben las cifras."""
    from evp.graficos.subtitulos import cifras_es_co
    from evp.voz.texto import normalizar

    r, h = _palabras(normalizar(referencia)), _palabras(normalizar(cifras_es_co(hipotesis)))
    if not r:
        return 0.0 if not h else 1.0
    previa = list(range(len(h) + 1))
    for i, pr in enumerate(r, 1):
        actual = [i] + [0] * len(h)
        for j, ph in enumerate(h, 1):
            actual[j] = min(previa[j] + 1, actual[j - 1] + 1, previa[j - 1] + (pr != ph))
        previa = actual
    return round(previa[-1] / len(r), 4)

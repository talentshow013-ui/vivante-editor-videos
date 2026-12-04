"""Loudness en dos pasadas con loudnorm (research R13). La verificación final se hace sobre el archivo."""

from __future__ import annotations

import json
import re

from evp.config import ObjetivoLoudness
from evp.errores import ErrorInterno

CLAVES = ("input_i", "input_tp", "input_lra", "input_thresh", "target_offset")


def filtro_primera_pasada(obj: ObjetivoLoudness) -> str:
    return f"loudnorm=I={obj.integrado_lufs}:TP={obj.true_peak_loudnorm}:LRA={obj.lra}:print_format=json"


def parsear_medicion(texto: str) -> dict[str, float]:
    bloques = re.findall(r"\{[^{}]*\}", texto, flags=re.S)
    if not bloques:
        raise ErrorInterno("LOUDNESS_SIN_MEDICION", "No se obtuvo la medición de loudness.")
    try:
        d = json.loads(bloques[-1])
        return {k: float(d[k]) for k in CLAVES}
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        raise ErrorInterno("LOUDNESS_MEDICION_INCOMPLETA", "La medición de loudness está incompleta.") from e


def filtro_segunda_pasada(m: dict[str, float], obj: ObjetivoLoudness) -> str:
    return (f"loudnorm=I={obj.integrado_lufs}:TP={obj.true_peak_loudnorm}:LRA={obj.lra}:"
            f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
            f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=summary")

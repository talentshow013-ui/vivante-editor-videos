"""Alineación forzada CTC en evp-alineador (sin red) → tiempos exactos por palabra (research R5)."""

from __future__ import annotations

import json
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.transcripcion.texto import expandir_numeros

MARGEN_S = 0.25


def alinear(carpeta_audio: Path, palabras: list[dict], segmentos: list[dict]) -> int:
    """Actualiza `palabras` (con `id`) en su lugar. Devuelve cuántas quedaron alineadas."""
    pedido = {"audio": "/entrada/a16k.wav", "modelo": "/modelos/wav2vec2-es", "segmentos": [
        {"inicio_s": max(0.0, s["inicio_s"] - MARGEN_S), "fin_s": s["fin_s"] + MARGEN_S,
         "palabras": [{"id": palabras[i]["id"], "texto": expandir_numeros(palabras[i]["texto"])}
                      for i in range(s["desde"], s["hasta"])]}
        for s in segmentos]}
    r = por_defecto().ejecutar(config.IMAGEN_ALINEADOR, [],
                               montajes=[Montaje(carpeta_audio, "/entrada"),
                                         Montaje(config.carpeta_modelos(), "/modelos")],
                               entrada=json.dumps(pedido, ensure_ascii=False).encode("utf-8"),
                               timeout_s=6 * 3600)
    if r.codigo != 0:
        raise ErrorInterno("ALINEADOR_FALLIDO", "La alineación de palabras falló.",
                           {"final": r.errores[-600:]})
    resultado = {x["id"]: x for x in json.loads(r.texto.strip().splitlines()[-1])["palabras"]}
    alineadas = 0
    for p in palabras:
        x = resultado.get(p["id"])
        if x and x["alineada"] and x["inicio_s"] is not None:
            p["inicio_s"], p["fin_s"] = float(x["inicio_s"]), float(x["fin_s"])
            p["confianza"] = round((p["confianza"] + float(x["confianza"])) / 2, 4)
            p["alineada"] = True
            alineadas += 1
        else:
            p["alineada"] = False
            p["confianza"] = min(p["confianza"], 0.4)
    return alineadas

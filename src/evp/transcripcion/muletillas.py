"""Candidatos de muletillas en español (FR-021, research R7). Nunca crea cortes."""

from __future__ import annotations

import json
import re
from pathlib import Path

from evp import config
from evp.transcripcion.texto import para_comparar

CATALOGO = json.loads((Path(__file__).with_name("muletillas_es.json")).read_text(encoding="utf-8"))
_DISFLUENCIA = re.compile(CATALOGO["disfluencias_regex"])
_ESTE = re.compile(CATALOGO["este_regex"])
FUNCIONALES = set(CATALOGO["funcionales_tras_este"])
CON_PAUSA = set(CATALOGO["con_pausa_o_coma"])
INICIALES = set(CATALOGO["iniciales"])
COLETILLAS = set(CATALOGO["coletillas"])


def _seg(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _coma_tras(texto: str) -> bool:
    return texto.rstrip().endswith((",", "…", "...", ";"))


def _fin_frase(texto: str) -> bool:
    return texto.rstrip().endswith((".", "?", "!"))


def detectar(palabras: list[dict]) -> list[dict]:
    u = config.CONFIG.umbrales
    n = len(palabras)
    norm = [para_comparar(p["texto"]) for p in palabras]
    candidatos: list[dict] = []
    usadas: set[int] = set()

    def hueco_sig(i: int) -> float:
        return palabras[i + 1]["inicio_s"] - palabras[i]["fin_s"] if i + 1 < n else 9.0

    def es_inicio(i: int) -> bool:
        if i == 0:
            return True
        return _fin_frase(palabras[i - 1]["texto"]) or (
            palabras[i]["inicio_s"] - palabras[i - 1]["fin_s"] >= u.pausa_frase_s)

    def agregar(idx: list[int], confianza: float, motivo: str) -> None:
        if any(i in usadas for i in idx):
            return
        usadas.update(idx)
        candidatos.append({
            "tipo": "muletilla",
            "rango": {"inicio_s": palabras[idx[0]]["inicio_s"], "fin_s": palabras[idx[-1]]["fin_s"]},
            "conserva": None, "palabras": [palabras[i]["id"] for i in idx],
            "confianza": round(confianza, 2), "motivo": motivo, "estado": "pendiente",
        })

    for bigrama in sorted(CATALOGO["bigramas"], key=len, reverse=True):
        k = len(bigrama)
        for i in range(n - k + 1):
            if norm[i:i + k] == bigrama and bigrama[:2] != ["me", "entiendes"]:
                agregar(list(range(i, i + k)), 0.75, f"«{' '.join(bigrama)}» (muletilla)")
            elif norm[i:i + k] == bigrama and "?" in palabras[i + k - 1]["texto"]:
                agregar(list(range(i, i + k)), 0.7, "«¿me entiendes?» (coletilla)")

    for i, p in enumerate(palabras):
        w = norm[i]
        dur = p["fin_s"] - p["inicio_s"]
        pausa = hueco_sig(i)
        coma = _coma_tras(p["texto"])
        siguiente = norm[i + 1] if i + 1 < n else ""
        if _DISFLUENCIA.match(w):
            agregar([i], 0.9, f"«{p['texto'].strip(',.…')}» (disfluencia)")
        elif _ESTE.match(w):
            alargado = dur >= u.alargamiento_muletilla_s
            con_pausa = pausa >= u.pausa_muletilla_s
            funcional = siguiente in FUNCIONALES or bool(_DISFLUENCIA.match(siguiente))
            if coma or alargado or con_pausa or funcional:
                razon = ("alargado (" + _seg(dur) + " s)" if alargado else
                         "seguido de pausa (" + _seg(pausa) + " s)" if con_pausa else
                         "seguido de coma" if coma else f"antes de «{siguiente}»")
                agregar([i], 0.8 if (alargado or coma) else 0.65, f"«este» {razon}")
        elif w in INICIALES and es_inicio(i) and (coma or pausa >= u.pausa_muletilla_s):
            agregar([i], 0.6, f"«{w}» al inicio de frase")
        elif w in CON_PAUSA and (coma or pausa >= u.pausa_muletilla_s):
            agregar([i], 0.6, f"«{w}» con pausa")
        elif w in COLETILLAS and not es_inicio(i) and (
                "?" in p["texto"] and _coma_tras(palabras[i - 1]["texto"])
                or _coma_tras(palabras[i - 1]["texto"]) and (pausa >= 0.3 or coma or _fin_frase(p["texto"]))):
            agregar([i], 0.6, f"coletilla «{p['texto'].strip(',.…¿?')}» al final")
    return sorted(candidatos, key=lambda c: c["rango"]["inicio_s"])

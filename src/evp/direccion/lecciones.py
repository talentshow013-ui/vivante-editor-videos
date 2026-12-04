"""Lecciones aprendidas (FR-508, research R504): síntoma, causa y solución, por cliente o globales.

El agente las consulta antes de producir. NUNCA guardan datos personales: se rechazan correos, teléfonos, números
de documento y URLs con parámetros (constitución II).
"""

from __future__ import annotations

import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError

from evp import config
from evp.errores import ErrorValidacion
from evp.modelo_base import Modelo, TextoNFC
from evp.proyecto import almacen
from evp.proyecto.clientes import cargar_cliente, carpeta_cliente

Ambito = Literal["edicion", "motion", "audio", "legal", "entrega", "general"]
PATRONES_PII = {
    "correo": re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+"),
    "teléfono": re.compile(r"(\+\s?57[\s-]?)?\b3\d{2}[\s.-]?\d{3}[\s.-]?\d{4}\b|\+\d[\d\s-]{7,}"),
    "número de documento": re.compile(r"\b(c\.?\s?c|t\.?\s?i|c\.?\s?e|nit|pasaporte|c[ée]dula)\b\.?\s*(n[°ºo.]\s*)?"
                                      r"[\d.\s-]{5,}", re.IGNORECASE),
    "secuencia larga de dígitos": re.compile(r"(?<![\d.,$])\d(?:[\s.-]?\d){6,}(?![\d,])"),   # «$1.850.000» no
    "URL con parámetros": re.compile(r"https?://\S+\?\S+", re.IGNORECASE),
}


class Leccion(Modelo):
    id: str = Field(pattern=r"^l[0-9]{4}$")
    sintoma: TextoNFC = Field(min_length=5, max_length=400)
    causa: TextoNFC = Field(min_length=5, max_length=400)
    solucion: TextoNFC = Field(min_length=5, max_length=600)
    ambito: Ambito = "general"
    fecha: str


def datos_personales(texto: str) -> list[str]:
    return [nombre for nombre, patron in PATRONES_PII.items() if patron.search(texto)]


def _ruta(cliente_id: str | None) -> Path:
    if cliente_id:
        cargar_cliente(cliente_id)
        return carpeta_cliente(cliente_id) / "lecciones.json"
    return config.evp_home() / "lecciones.json"


def _cargar(ruta: Path) -> list[dict]:
    return almacen.leer_json(ruta)["lecciones"] if ruta.exists() else []


def registrar(cliente_id: str | None, sintoma: str, causa: str, solucion: str, ambito: str = "general") -> dict:
    for campo, texto in (("síntoma", sintoma), ("causa", causa), ("solución", solucion)):
        if not (texto or "").strip():
            raise ErrorValidacion("LECCION_INCOMPLETA", f"A la lección le falta la {campo}.")
        pii = datos_personales(texto)
        if pii:
            raise ErrorValidacion("LECCION_CON_DATOS_PERSONALES",
                                  f"La {campo} tiene datos personales ({', '.join(pii)}): escríbela sin ellos.")
    ruta = _ruta(cliente_id)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with almacen.bloqueo(ruta):
        lista = _cargar(ruta)
        try:
            leccion = Leccion(id=f"l{len(lista) + 1:04d}", sintoma=sintoma.strip(), causa=causa.strip(),
                              solucion=solucion.strip(), ambito=ambito,
                              fecha=datetime.now(UTC).isoformat(timespec="seconds"))
        except ValidationError as e:
            raise ErrorValidacion("LECCION_INCOMPLETA", "Síntoma, causa y solución necesitan al menos 5 caracteres "
                                                        "(y un ámbito válido).") from e
        lista.append(leccion.model_dump(mode="json"))
        almacen.escribir_json_atomico(ruta, {"lecciones": lista})
    return {**leccion.model_dump(mode="json"), "alcance": cliente_id or "global"}


def listar(cliente_id: str | None = None, ambito: str | None = None) -> list[dict]:
    salida = [{**x, "alcance": "global"} for x in _cargar(_ruta(None))]
    if cliente_id:
        salida = [{**x, "alcance": cliente_id} for x in _cargar(_ruta(cliente_id))] + salida
    return [x for x in salida if ambito is None or x["ambito"] in (ambito, "general")]


# --- CLI ---------------------------------------------------------------------------------------
def _cliente_de(args) -> str | None:
    if getattr(args, "proyecto", None):
        return args.proyecto.strip("/").split("/")[0]
    return getattr(args, "cliente", None)


def cli_registrar(args) -> dict:
    if not args.global_ and not args.cliente:
        raise ErrorValidacion("LECCION_SIN_ALCANCE", "Indica -c <cliente> o --global.")
    x = registrar(None if args.global_ else args.cliente, args.sintoma, args.causa, args.solucion, args.ambito)
    return {"leccion": x, "resumen_es": f"🧠 Lección {x['id']} guardada ({x['alcance']}, {x['ambito']})."}


def cli_listar(args) -> dict:
    lista = listar(_cliente_de(args), args.ambito)
    lineas = [f"🧠 {x['id']} [{x['alcance']} · {x['ambito']}] {x['sintoma']} → {x['solucion']}" for x in lista]
    return {"lecciones": lista, "resumen_es": "\n".join(lineas) if lineas else "Aún no hay lecciones."}

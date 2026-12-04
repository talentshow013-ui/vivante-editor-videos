"""Caché de análisis POR PROYECTO, direccionada por contenido (research R213, FR-232).

Nunca es global ni se comparte entre clientes (constitución II: "sin cachés globales compartidas").
La clave es el SHA-256 de (espacio, huella del medio, versión del algoritmo, parámetros): si cambia
cualquiera, es otra entrada. Una entrada ilegible o de otra clave se descarta y se recalcula.
"""

from __future__ import annotations

import re
import shutil
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from evp.proyecto import almacen
from evp.proyecto import proyecto as proy

_ESPACIO = re.compile(r"^[a-z][a-z0-9_]{1,31}$")


def carpeta(ref: str) -> Path:
    return proy.carpeta(ref) / "cache"


def clave(espacio: str, medio_id: str, version: str, parametros: dict | None = None) -> str:
    return almacen.sha256_de_json({"espacio": espacio, "medio_id": medio_id, "version": version,
                                   "parametros": parametros or {}})


def _ruta(ref: str, espacio: str, k: str) -> Path:
    if not _ESPACIO.match(espacio):
        raise ValueError("nombre de espacio de caché inválido")
    return carpeta(ref) / espacio / f"{k}.json"


def leer(ref: str, espacio: str, medio_id: str, version: str, parametros: dict | None = None) -> Any | None:
    k = clave(espacio, medio_id, version, parametros)
    ruta = _ruta(ref, espacio, k)
    if not ruta.exists():
        return None
    try:
        d = almacen.leer_json(ruta)
    except (OSError, ValueError):
        ruta.unlink(missing_ok=True)
        return None
    if not isinstance(d, dict) or d.get("clave") != k or "datos" not in d:
        ruta.unlink(missing_ok=True)
        return None
    return d["datos"]


def escribir(ref: str, espacio: str, medio_id: str, version: str, datos: Any,
             parametros: dict | None = None) -> None:
    k = clave(espacio, medio_id, version, parametros)
    ruta = _ruta(ref, espacio, k)
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, {
            "clave": k, "espacio": espacio, "medio_id": medio_id, "version": version,
            "parametros": parametros or {}, "creado": datetime.now(UTC).isoformat(timespec="seconds"),
            "datos": datos})


def obtener(ref: str, espacio: str, medio_id: str, version: str, calcular: Callable[[], Any],
            parametros: dict | None = None) -> Any:
    guardado = leer(ref, espacio, medio_id, version, parametros)
    if guardado is not None:
        return guardado
    datos = calcular()
    escribir(ref, espacio, medio_id, version, datos, parametros)
    return datos


def limpiar(ref: str) -> int:
    base = carpeta(ref)
    if not base.exists():
        return 0
    n = sum(1 for _ in base.rglob("*.json"))
    shutil.rmtree(base)
    return n


def cli_limpiar(args) -> dict:
    n = limpiar(args.proyecto)
    return {"borradas": n, "resumen_es": f"🧹 Caché del proyecto limpia ({n} entrada(s))."}

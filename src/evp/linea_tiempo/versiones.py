"""Historial de versiones y detección de ediciones manuales (FR-029, FR-031)."""

from __future__ import annotations

import gzip
import json
from datetime import UTC, datetime
from pathlib import Path

from pydantic import ValidationError

from evp.errores import ErrorValidacion
from evp.linea_tiempo.modelo import ESQUEMA_VIGENTE, LineaTiempo
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy


def ruta_lt(ref: str) -> Path:
    return proy.carpeta(ref) / "linea-de-tiempo.json"


def _dir(ref: str) -> Path:
    return proy.carpeta(ref) / "versiones"


def _indice(ref: str) -> Path:
    return _dir(ref) / "indice.json"


def listar(ref: str) -> list[dict]:
    ruta = _indice(ref)
    return almacen.leer_json(ruta) if ruta.exists() else []


def existe(ref: str) -> bool:
    return ruta_lt(ref).exists()


def actual(ref: str) -> LineaTiempo:
    if not existe(ref):
        raise ErrorValidacion("SIN_LINEA_TIEMPO", "Este proyecto aún no tiene línea de tiempo (`evp lt crear`).")
    try:
        return LineaTiempo.model_validate(almacen.leer_json(ruta_lt(ref)))
    except (ValidationError, ValueError) as e:
        raise ErrorValidacion("LT_EDITADA_INVALIDA",
                              "linea-de-tiempo.json fue modificado y ya no es válido; corrígelo o vuelve a "
                              "una versión anterior.") from e


def cargar_version(ref: str, numero: int) -> LineaTiempo:
    ruta = _dir(ref) / f"{numero:04d}.json.gz"
    if not ruta.exists():
        raise ErrorValidacion("VERSION_NO_EXISTE", f"No existe la versión {numero}.")
    return LineaTiempo.model_validate(json.loads(gzip.decompress(ruta.read_bytes())))


def guardar_version(ref: str, lt: LineaTiempo, autor: str, descripcion: str) -> dict:
    indice = listar(ref)
    lt.version = (indice[-1]["numero"] + 1) if indice else 1
    lt.esquema_version = ESQUEMA_VIGENTE  # migración: un documento 1.0.0 se guarda como 1.1.0
    datos = lt.model_dump(mode="json")
    entrada = {"numero": lt.version, "autor": autor, "fecha": datetime.now(UTC).isoformat(timespec="seconds"),
               "descripcion": descripcion, "sha256": almacen.sha256_de_json(datos),
               "archivo": f"versiones/{lt.version:04d}.json.gz"}
    snap = _dir(ref) / f"{lt.version:04d}.json.gz"
    with almacen.bloqueo(snap), almacen.bloqueo(ruta_lt(ref)), almacen.bloqueo(_indice(ref)):
        almacen.escribir_bytes_atomico(snap, gzip.compress(almacen.json_canonico(datos).encode("utf-8"), mtime=0))
        almacen.escribir_json_atomico(ruta_lt(ref), datos)
        almacen.escribir_json_atomico(_indice(ref), [*indice, entrada])
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        p.version_actual = lt.version
        proy.guardar(p)
    return entrada


def detectar_edicion_manual(ref: str) -> dict | None:
    """Si alguien editó linea-de-tiempo.json a mano, se registra como versión del usuario antes de seguir.
    Los cortes cambiados o nuevos quedan con origen «usuario» y bloqueados (el agente no los pisa)."""
    indice = listar(ref)
    if not indice or not existe(ref):
        return None
    try:
        crudo = almacen.leer_json(ruta_lt(ref))
    except ValueError as e:
        raise ErrorValidacion("LT_EDITADA_INVALIDA", "linea-de-tiempo.json no es un JSON válido.") from e
    if almacen.sha256_de_json(crudo) == indice[-1]["sha256"]:
        return None
    editada = actual(ref)
    anterior = {c.id: c for c in cargar_version(ref, indice[-1]["numero"]).cortes}
    for c in editada.cortes:
        previo = anterior.get(c.id)
        if previo is None or previo.model_dump() != c.model_dump():
            c.origen = "usuario"
            c.bloqueado = True
    return guardar_version(ref, editada, "usuario", "Edición manual detectada en linea-de-tiempo.json")


def verificar_permiso(elemento, origen: str) -> None:
    if origen == "agente" and (getattr(elemento, "bloqueado", False) or getattr(elemento, "origen", "") == "usuario"):
        raise ErrorValidacion("ELEMENTO_DEL_USUARIO",
                              f"«{elemento.id}» lo definió o editó el usuario; el agente no puede cambiarlo.")

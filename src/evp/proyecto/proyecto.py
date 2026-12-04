"""Proyectos reanudables por cliente (FR-004, FR-006, FR-044). El estado vive en disco, no en la charla."""

from __future__ import annotations

import hashlib
import shutil
from datetime import UTC, date, datetime
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError, model_validator

from evp.errores import ErrorValidacion
from evp.modelo_base import Contadores, Modelo, TextoNFC, slug
from evp.proyecto import almacen
from evp.proyecto.clientes import cargar_cliente, carpeta_cliente
from evp.proyecto.medios import MedioOriginal
from evp.proyecto.perfil import cargar_perfil

SUBCARPETAS = ("ingesta", "transcripciones", "versiones", "renders", "logs")


class Consentimiento(Modelo):
    id: TextoNFC = Field(min_length=1)
    titular: TextoNFC = Field(min_length=1, description="seudónimo o código, nunca el nombre")
    alcance: TextoNFC = Field(min_length=1)
    permite_nube: bool = False
    vence: date


class Proyecto(Modelo):
    id: str
    cliente_id: str
    nombre: TextoNFC
    estado: Literal["activo", "cerrado"] = "activo"
    contiene_datos_salud: bool
    consentimiento: Consentimiento | None = None
    medios: list[MedioOriginal] = Field(default_factory=list)
    version_actual: int = 0
    renders: list[str] = Field(default_factory=list)
    aprobaciones: list[dict] = Field(default_factory=list)
    contadores: Contadores = Field(default_factory=Contadores)
    actualizado: str

    @model_validator(mode="after")
    def _consentimiento_si_hay_salud(self) -> Proyecto:
        if self.contiene_datos_salud and self.consentimiento is None:
            raise ValueError("CONSENTIMIENTO_REQUERIDO")
        return self

    @property
    def ref(self) -> str:
        return f"{self.cliente_id}/{self.id}"


def _partir(ref: str) -> tuple[str, str]:
    partes = ref.strip("/").split("/")
    if len(partes) != 2 or not all(partes):
        raise ErrorValidacion("REFERENCIA_INVALIDA", "Usa -p <cliente>/<proyecto>.")
    return partes[0], partes[1]


def carpeta(ref: str) -> Path:
    cliente_id, proyecto_id = _partir(ref)
    return carpeta_cliente(cliente_id) / "proyectos" / proyecto_id


def _ruta(ref: str) -> Path:
    return carpeta(ref) / "proyecto.json"


def _ahora() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def cargar(ref: str) -> Proyecto:
    ruta = _ruta(ref)
    if not ruta.exists():
        raise ErrorValidacion("PROYECTO_NO_EXISTE", f"No existe el proyecto «{ref}».")
    return Proyecto.model_validate(almacen.leer_json(ruta))


def guardar(p: Proyecto) -> None:
    ruta = _ruta(p.ref)
    with almacen.bloqueo(ruta):
        p.actualizado = _ahora()
        almacen.escribir_json_atomico(ruta, p.model_dump(mode="json"))


def crear_proyecto(cliente_id: str, nombre: str, datos_salud: bool | None = None,
                   consentimiento: dict | None = None) -> Proyecto:
    cliente = cargar_cliente(cliente_id)
    salud = cliente.es_clinica if datos_salud is None else datos_salud
    try:
        p = Proyecto(id=slug(nombre), cliente_id=cliente.id, nombre=nombre, contiene_datos_salud=salud,
                     consentimiento=Consentimiento(**consentimiento) if consentimiento else None,
                     actualizado=_ahora())
    except (ValidationError, TypeError) as e:
        if "CONSENTIMIENTO_REQUERIDO" in str(e):
            raise ErrorValidacion(
                "CONSENTIMIENTO_REQUERIDO",
                "Este proyecto tiene datos de salud: registra el consentimiento del titular "
                "(--consentimiento-id, --titular con un código, --alcance, --vence).") from e
        raise ErrorValidacion("PROYECTO_INVALIDO", f"Datos de proyecto inválidos: {e}") from e
    if _ruta(p.ref).exists():
        raise ErrorValidacion("PROYECTO_EXISTE", f"Ya existe el proyecto «{p.ref}».")
    for sub in SUBCARPETAS:
        (carpeta(p.ref) / sub).mkdir(parents=True, exist_ok=True)
    guardar(p)
    return p


def consentimiento_vigente(p: Proyecto, hoy: date | None = None) -> bool:
    if not p.contiene_datos_salud:
        return True
    return p.consentimiento is not None and p.consentimiento.vence >= (hoy or date.today())


def registrar_medio(ref: str, medio: MedioOriginal) -> Proyecto:
    with almacen.bloqueo(_ruta(ref)):
        p = cargar(ref)
        p.medios = [m for m in p.medios if m.id != medio.id] + [medio]
        guardar(p)
    return p


def medio(p: Proyecto, medio_id: str) -> MedioOriginal:
    for m in p.medios:
        if m.id == medio_id or m.id.startswith(medio_id) and len(medio_id) >= 8:
            return m
    raise ErrorValidacion("MEDIO_NO_EXISTE", f"El medio {medio_id[:12]}… no está en el proyecto.")


def _sha256_archivo(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(bloque)
    return h.hexdigest()


def medios_con_huella_cambiada(p: Proyecto) -> list[str]:
    """Comprobación rápida por tamaño/fecha y, si cambió, huella completa."""
    cambiados = []
    for m in p.medios:
        ruta = Path(m.ruta_origen)
        if not ruta.exists():
            cambiados.append(m.nombre_original)
            continue
        st = ruta.stat()
        if st.st_size == m.tamano_bytes and abs(st.st_mtime - m.mtime) < 1e-3:
            continue
        if _sha256_archivo(ruta) != m.id:
            cambiados.append(m.nombre_original)
    return cambiados


def estado(ref: str) -> dict:
    """Todo lo que el agente necesita para retomar (determinista: sin marcas de tiempo nuevas)."""
    p = cargar(ref)
    cliente = cargar_cliente(p.cliente_id)
    perfil = cargar_perfil(p.cliente_id)
    base = carpeta(ref)
    candidatos_pendientes: dict[str, int] = {}
    for tr in sorted((base / "transcripciones").glob("*.json")):
        for c in almacen.leer_json(tr).get("candidatos", []):
            if c.get("estado") == "pendiente":
                candidatos_pendientes[c["tipo"]] = candidatos_pendientes.get(c["tipo"], 0) + 1
    return {
        "proyecto": p.model_dump(mode="json", exclude={"actualizado"}),
        "cliente": {"id": cliente.id, "nombre": cliente.nombre, "nicho": cliente.nicho},
        "perfil": perfil.model_dump(mode="json") if perfil else None,
        "version_actual": p.version_actual,
        "medios": [{"id": m.id, "nombre": m.nombre_original, "estado": m.estado, "sin_voz": m.sin_voz,
                    "transcrito": m.transcrito} for m in p.medios],
        "candidatos_pendientes": candidatos_pendientes,
        "renders": p.renders,
        "aprobaciones": p.aprobaciones,
        "consentimiento_vigente": consentimiento_vigente(p),
    }


def cerrar(ref: str, borrar_derivados: bool = False, conservar_entregas: bool = True) -> Proyecto:
    with almacen.bloqueo(_ruta(ref)):
        p = cargar(ref)
        if borrar_derivados:
            base = carpeta(ref)
            for sub in ("ingesta", "transcripciones"):
                d = base / sub
                if d.exists():
                    shutil.rmtree(d)
                d.mkdir()
            for sub in ("cache", "revision", "propuestas"):  # fase 2: análisis y páginas con texto
                shutil.rmtree(base / sub, ignore_errors=True)
            renders = base / "renders"
            for r in (renders.iterdir() if renders.exists() else []):
                if conservar_entregas and (r / "entregado.json").exists():
                    continue
                shutil.rmtree(r) if r.is_dir() else r.unlink()
            for m in p.medios:
                m.derivados = {}
                m.transcrito = False
        p.estado = "cerrado"
        guardar(p)
    return p


def reabrir(ref: str) -> dict:
    with almacen.bloqueo(_ruta(ref)):
        p = cargar(ref)
        p.estado = "activo"
        guardar(p)
    cambiados = medios_con_huella_cambiada(p)
    return {"proyecto": p.ref, "estado": p.estado, "medios_con_huella_cambiada": cambiados,
            "resumen_es": ("✅ Proyecto reabierto; medios intactos." if not cambiados else
                           f"⚠️ Reabierto, pero {len(cambiados)} medio(s) cambiaron en Drive: "
                           f"{', '.join(cambiados)}. El render queda bloqueado hasta revisarlos.")}


# --- CLI ---------------------------------------------------------------------------------------
def cli_crear(args) -> dict:
    consentimiento = None
    if args.consentimiento_id or args.titular or args.alcance or args.vence:
        consentimiento = {"id": args.consentimiento_id, "titular": args.titular,
                          "alcance": args.alcance, "vence": args.vence}
        if not all(consentimiento.values()):
            raise ErrorValidacion("CONSENTIMIENTO_INCOMPLETO",
                                  "El consentimiento necesita --consentimiento-id, --titular, --alcance y --vence.")
    p = crear_proyecto(args.cliente, args.nombre, args.datos_salud, consentimiento)
    return {"proyecto": p.ref, "contiene_datos_salud": p.contiene_datos_salud,
            "resumen_es": f"✅ Proyecto «{p.nombre}» creado ({p.ref})."}


def cli_estado(args) -> dict:
    return estado(args.proyecto)


def cli_cerrar(args) -> dict:
    p = cerrar(args.proyecto, args.borrar_derivados, args.conservar_entregas)
    return {"proyecto": p.ref, "estado": p.estado,
            "resumen_es": "✅ Proyecto cerrado" + (" y derivados borrados." if args.borrar_derivados else ".")}


def cli_reabrir(args) -> dict:
    return reabrir(args.proyecto)

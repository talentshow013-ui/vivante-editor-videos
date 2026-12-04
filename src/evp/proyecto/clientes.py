"""Clientes: carpeta en Drive (brutos, referencias, marca, entregas) y espacio de trabajo (FR-001)."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

from pydantic import field_validator

from evp import config
from evp.errores import ErrorValidacion
from evp.modelo_base import Modelo, TextoNFC, slug
from evp.proyecto import almacen

Nicho = Literal["inmobiliario", "clinica_estetica", "clinica_medica", "cine_marca", "otro"]
SUBCARPETAS_DRIVE = ("01-brutos", "02-referencias", "03-marca", "04-entregas")


class Cliente(Modelo):
    id: str
    nombre: TextoNFC
    nicho: Nicho
    carpeta_medios: Path
    creado: str

    @field_validator("nombre")
    @classmethod
    def _no_vacio(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("el nombre del cliente es obligatorio")
        return v

    @property
    def es_clinica(self) -> bool:
        return self.nicho in ("clinica_estetica", "clinica_medica")


def carpeta_cliente(cliente_id: str) -> Path:
    return config.carpeta_clientes() / cliente_id


def crear_cliente(nombre: str, nicho: str, carpeta_medios: Path | str) -> Cliente:
    carpeta_medios = Path(carpeta_medios).expanduser()
    if not carpeta_medios.is_dir():
        raise ErrorValidacion("CARPETA_NO_EXISTE",
                              f"La carpeta del cliente no existe: {carpeta_medios.name}")
    try:
        cliente = Cliente(id=slug(nombre), nombre=nombre, nicho=nicho, carpeta_medios=carpeta_medios,
                          creado=datetime.now(UTC).isoformat(timespec="seconds"))
    except ValueError as e:
        raise ErrorValidacion("CLIENTE_INVALIDO", f"Datos de cliente inválidos: {e}") from e
    destino = carpeta_cliente(cliente.id)
    ruta = destino / "cliente.json"
    if ruta.exists():
        raise ErrorValidacion("CLIENTE_EXISTE", f"Ya existe un cliente con el identificador «{cliente.id}».")
    for sub in SUBCARPETAS_DRIVE:
        (carpeta_medios / sub).mkdir(exist_ok=True)
    (destino / "proyectos").mkdir(parents=True, exist_ok=True)
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, cliente.model_dump(mode="json"))
    return cliente


def cargar_cliente(cliente_id: str) -> Cliente:
    ruta = carpeta_cliente(cliente_id) / "cliente.json"
    if not ruta.exists():
        raise ErrorValidacion("CLIENTE_NO_EXISTE", f"No existe el cliente «{cliente_id}».")
    return Cliente.model_validate(almacen.leer_json(ruta))


def listar_clientes() -> list[Cliente]:
    base = config.carpeta_clientes()
    if not base.exists():
        return []
    return [Cliente.model_validate(almacen.leer_json(p / "cliente.json"))
            for p in sorted(base.iterdir()) if (p / "cliente.json").exists()]


# --- CLI ---------------------------------------------------------------------------------------
def cli_crear(args) -> dict:
    c = crear_cliente(args.nombre, args.nicho, args.carpeta)
    return {"cliente": c.model_dump(mode="json"),
            "resumen_es": f"✅ Cliente «{c.nombre}» creado ({c.id}) con sus carpetas en Drive."}


def cli_listar(_args) -> dict:
    lista = listar_clientes()
    return {"clientes": [c.model_dump(mode="json") for c in lista],
            "resumen_es": f"{len(lista)} cliente(s)." + "".join(f"\n • {c.nombre} ({c.nicho})" for c in lista)}

"""Perfil de marca y estilo de grabación, con política de tipografías (FR-002, FR-003)."""

from __future__ import annotations

import fnmatch
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError, field_validator, model_validator

from evp.errores import ErrorValidacion
from evp.modelo_base import Modelo, TextoNFC
from evp.proyecto import almacen
from evp.proyecto.clientes import cargar_cliente, carpeta_cliente

PROHIBIDAS = ("sf pro*", "sf compact*", "new york*", "system-ui", "-apple-system",
              "blinkmacsystemfont", ".sf ns*")
SUGERENCIA = ("SF Pro, SF Compact, New York y la fuente del sistema no tienen licencia válida para "
              "videos comerciales de clientes (la licencia de Apple solo permite maquetas de apps). "
              "Usa Inter (la más parecida a SF Pro), Geist o Source Serif 4 (OFL).")


class Tipografia(Modelo):
    familia: TextoNFC
    rol: Literal["titulos", "texto", "subtitulos", "cifras"]
    licencia: Literal["OFL", "Apache-2.0", "comercial_video", "otra"]
    prueba_licencia: str | None = None
    archivo: str | None = None
    excepcion_adr: str | None = Field(default=None, pattern=r"^ADR-[0-9]{4}$")  # excepción aceptada (docs/adr)
    peso: int | None = Field(default=None, ge=100, le=900)            # p. ej. 500 = Medium
    tracking_em: float | None = Field(default=None, ge=-0.1, le=0.1)  # espaciado entre letras: -0,02 = -2 %


class ColorMarca(Modelo):
    nombre: TextoNFC
    hex: str = Field(pattern=r"^#[0-9A-Fa-f]{6}$")


class Loudness(Modelo):
    I: float = -14.0  # noqa: E741 — nombre del estándar EBU (Integrated)
    TP: float = -1.0


class EstiloGrabacion(Modelo):
    camaras: list[TextoNFC] = Field(default_factory=list)
    microfono: TextoNFC | None = None
    iluminacion: TextoNFC | None = None
    tipos_toma: list[TextoNFC] = Field(default_factory=list)
    notas: TextoNFC | None = None


class PerfilMarca(Modelo):
    colores: list[ColorMarca] = Field(default_factory=list)
    tipografias: list[Tipografia] = Field(default_factory=list)
    personalidad_motion: Literal["clinico_sereno", "lujo_editorial", "cine_epico", "social_premium",
                                 "arquitectonico"]
    formatos: list[Literal["9:16", "16:9", "4:5", "1:1"]] = Field(min_length=1)
    destinos_loudness: dict[str, Loudness] = Field(
        default_factory=lambda: {"redes": Loudness(), "youtube": Loudness()})
    estilo_grabacion: EstiloGrabacion = Field(default_factory=EstiloGrabacion)
    idioma: str = "es-CO"
    moneda: str = "COP"

    @field_validator("tipografias")
    @classmethod
    def _por_defecto_inter(cls, v: list[Tipografia]) -> list[Tipografia]:
        return v or [Tipografia(familia="Inter", rol="texto", licencia="OFL")]

    @model_validator(mode="after")
    def _politica_tipografias(self) -> PerfilMarca:
        for t in self.tipografias:
            nombre = t.familia.strip().lower()
            if any(fnmatch.fnmatch(nombre, patron) for patron in PROHIBIDAS):
                # Solo con una excepción escrita y aceptada por el usuario (ADR-0007: SF en los videos propios de
                # Iteria). Sin los tres campos, el bloqueo sigue igual.
                if not (t.excepcion_adr and t.licencia == "otra" and t.prueba_licencia):
                    raise ValueError(f"TIPOGRAFIA_NO_PERMITIDA|{t.familia}")
            if t.licencia in ("comercial_video", "otra") and not t.prueba_licencia:
                raise ValueError(f"LICENCIA_SIN_PRUEBA|{t.familia}")
        return self


def validar_perfil(datos: dict) -> PerfilMarca:
    try:
        return PerfilMarca.model_validate(datos)
    except ValidationError as e:
        for err in e.errors():
            msg = str(err.get("msg", ""))
            if "TIPOGRAFIA_NO_PERMITIDA|" in msg:
                familia = msg.split("|", 1)[1]
                raise ErrorValidacion("TIPOGRAFIA_NO_PERMITIDA",
                                      f"La tipografía «{familia}» no está permitida. {SUGERENCIA}") from e
            if "LICENCIA_SIN_PRUEBA|" in msg:
                familia = msg.split("|", 1)[1]
                raise ErrorValidacion("LICENCIA_SIN_PRUEBA",
                                      f"La tipografía «{familia}» necesita la prueba de su licencia de "
                                      "video comercial (ruta del PDF o URL de la licencia).") from e
        detalles = "; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors())
        raise ErrorValidacion("PERFIL_INVALIDO", f"Perfil de marca inválido: {detalles}") from e


def ruta_perfil(cliente_id: str) -> Path:
    return carpeta_cliente(cliente_id) / "perfil.json"


def guardar_perfil(cliente_id: str, datos: dict) -> PerfilMarca:
    cargar_cliente(cliente_id)
    perfil = validar_perfil(datos)
    ruta = ruta_perfil(cliente_id)
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, perfil.model_dump(mode="json"))
    return perfil


def cargar_perfil(cliente_id: str) -> PerfilMarca | None:
    ruta = ruta_perfil(cliente_id)
    return PerfilMarca.model_validate(almacen.leer_json(ruta)) if ruta.exists() else None


# --- CLI ---------------------------------------------------------------------------------------
def cli_mostrar(args) -> dict:
    p = cargar_perfil(args.cliente)
    return {"perfil": p.model_dump(mode="json") if p else None,
            "resumen_es": "Perfil de marca cargado." if p else "Este cliente aún no tiene perfil."}


def cli_guardar(args) -> dict:
    try:
        datos = almacen.leer_json(Path(args.archivo))
    except (OSError, ValueError) as e:
        raise ErrorValidacion("ARCHIVO_INVALIDO", "No se pudo leer el archivo de perfil (JSON).") from e
    p = guardar_perfil(args.cliente, datos)
    fuentes = ", ".join(t.familia for t in p.tipografias)
    return {"perfil": p.model_dump(mode="json"),
            "resumen_es": f"✅ Perfil guardado. Tipografías: {fuentes}. Motion: {p.personalidad_motion}."}

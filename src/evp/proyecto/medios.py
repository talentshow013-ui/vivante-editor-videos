"""Entidades de medios compartidas por proyecto e ingesta (data-model.md §MedioOriginal, §DatosTecnicos)."""

from __future__ import annotations

from typing import Literal

from pydantic import Field

from evp.modelo_base import Modelo, Sha256, TextoNFC

EstadoMedio = Literal["pendiente", "no_disponible", "importando", "listo", "revision", "rechazado"]


class Color(Modelo):
    primarios: str | None = None
    transferencia: str | None = None
    matriz: str | None = None
    rango: str | None = None


class DatosVideo(Modelo):
    codec: str | None = None
    perfil: str | None = None
    ancho: int = Field(ge=1)
    alto: int = Field(ge=1)
    rotacion_grados: int = 0
    fps_nominal: str | None = None
    fps_promedio: float | None = None
    fps_destino: str | None = None
    vfr: bool = False
    bits: int | None = None
    pix_fmt: str | None = None
    color: Color = Field(default_factory=Color)
    hdr: Literal["ninguno", "hlg", "pq", "dolby_vision"] = "ninguno"
    log: Literal["ninguno", "apple_log", "slog3", "clog", "desconocido"] = "ninguno"


class DatosAudio(Modelo):
    codec: str | None = None
    canales: int = Field(ge=1)
    frecuencia_hz: int = Field(ge=1)
    duracion_s: float | None = None


class DatosTecnicos(Modelo):
    duracion_s: float = Field(ge=0)
    contenedor: str | None = None
    video: DatosVideo | None = None
    audio: list[DatosAudio] = Field(default_factory=list)


class MedioOriginal(Modelo):
    id: Sha256
    ruta_origen: str
    nombre_original: TextoNFC
    tamano_bytes: int = Field(ge=0)
    mtime: float
    tipo: Literal["video", "audio"]
    estado: EstadoMedio = "pendiente"
    datos_tecnicos: DatosTecnicos | None = None
    sin_voz: bool = False
    transcrito: bool = False
    derivados: dict[str, str] = Field(default_factory=dict)
    # Fase 7: medio GENERADO en el equipo (voz sintética, lienzo). Queda declarado: modelo, semilla, marca de agua.
    sintetico: dict | None = None

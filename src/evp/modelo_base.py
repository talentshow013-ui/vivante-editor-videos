"""Tipos compartidos del modelo de datos (data-model.md §Convenciones)."""

from __future__ import annotations

import re
import unicodedata
from typing import Annotated, Literal

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, PlainSerializer

Sha256 = Annotated[str, Field(pattern=r"^[a-f0-9]{64}$")]
Origen = Literal["usuario", "agente"]

# Caracteres de control de dirección bidi: nunca se aceptan en texto del proyecto.
_BIDI = re.compile("[‪-‮⁦-⁩]")


def nfc(texto: str) -> str:
    if _BIDI.search(texto):
        raise ValueError("el texto contiene caracteres de control de dirección (bidi) no permitidos")
    return unicodedata.normalize("NFC", texto)


TextoNFC = Annotated[str, AfterValidator(nfc)]


def _redondear(v: float) -> float:
    return round(float(v), 6)


Tiempo = Annotated[float, Field(ge=0), PlainSerializer(_redondear, return_type=float)]
Delta = Annotated[float, PlainSerializer(_redondear, return_type=float)]


class Modelo(BaseModel):
    model_config = ConfigDict(extra="forbid", validate_assignment=True)


class Racional(Modelo):
    num: int = Field(ge=1)
    den: int = Field(ge=1)

    @property
    def valor(self) -> float:
        return self.num / self.den

    def __str__(self) -> str:
        return f"{self.num}/{self.den}"


PREFIJOS = {"palabra": ("w", 6), "corte": ("c", 4), "clip": ("k", 4), "ancla": ("a", 4),
            "candidato": ("cand", 4), "pista": ("p", 3), "render": ("r", 4),
            "propuesta": ("e", 4), "insercion": ("b", 4), "grafico": ("g", 4)}


def formatear_id(tipo: str, n: int) -> str:
    prefijo, ancho = PREFIJOS[tipo]
    return f"{prefijo}{n:0{ancho}d}"


class Contadores(Modelo):
    """Contadores de IDs estables por proyecto (se guardan con el proyecto)."""

    palabra: int = 0
    corte: int = 0
    clip: int = 0
    ancla: int = 0
    candidato: int = 0
    pista: int = 0
    render: int = 0
    propuesta: int = 0
    insercion: int = 0
    grafico: int = 0

    def siguiente(self, tipo: str) -> str:
        actual = getattr(self, tipo) + 1
        setattr(self, tipo, actual)
        return formatear_id(tipo, actual)


def slug(texto: str) -> str:
    base = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii").lower()
    base = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    if not base:
        raise ValueError("el nombre no produce un identificador válido")
    return base

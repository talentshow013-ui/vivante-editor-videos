"""Errores con código estable, mensaje en español y código de salida de la CLI (contracts/cli.md)."""

from __future__ import annotations

from typing import Any


class ErrorEVP(Exception):
    salida: int = 10

    def __init__(self, codigo: str, mensaje_es: str, detalle: dict[str, Any] | None = None):
        super().__init__(f"{codigo}: {mensaje_es}")
        self.codigo = codigo
        self.mensaje_es = mensaje_es
        self.detalle = detalle or {}

    def como_dict(self) -> dict[str, Any]:
        return {"codigo": self.codigo, "mensaje_es": self.mensaje_es, "detalle": self.detalle}


class ErrorValidacion(ErrorEVP):
    """Código 1: datos inválidos o uso incorrecto."""

    salida = 1


class ErrorNoDisponible(ErrorEVP):
    """Código 2: el recurso todavía no está disponible (p. ej. archivo solo en línea)."""

    salida = 2


class ErrorSeguridad(ErrorEVP):
    """Código 3: sin aislamiento, consentimiento vencido o intento de red."""

    salida = 3


class ErrorChequeo(ErrorEVP):
    """Código 4: un chequeo obligatorio falló (render no entregable)."""

    salida = 4


class ErrorInterno(ErrorEVP):
    """Código 10: fallo inesperado."""

    salida = 10

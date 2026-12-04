"""Dirección (fase 5): brief, storyboard, puertas de aprobación, estilo de referencias y lecciones aprendidas."""

from __future__ import annotations

from pathlib import Path

from evp.proyecto import proyecto as proy


def carpeta(ref: str) -> Path:
    return proy.carpeta(ref) / "direccion"

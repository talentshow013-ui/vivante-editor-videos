"""Huella SHA-256 por bloques (FR-008)."""

from __future__ import annotations

import hashlib
from collections.abc import Callable
from pathlib import Path

BLOQUE = 8 * 1024 * 1024


def sha256_archivo(ruta: Path, progreso: Callable[[int, int], None] | None = None) -> str:
    ruta = Path(ruta)
    total = ruta.stat().st_size
    h = hashlib.sha256()
    leido = 0
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(BLOQUE), b""):
            h.update(bloque)
            leido += len(bloque)
            if progreso:
                progreso(leido, total)
    return h.hexdigest()

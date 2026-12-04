"""Logs técnicos en JSON lines SIN datos personales (constitución II, FR-043).

Solo se aceptan claves de una lista blanca y valores cortos. Nunca texto de transcripciones,
nombres de personas ni rutas completas de medios.
"""

from __future__ import annotations

import json
import re
from datetime import UTC, datetime
from pathlib import Path

CLAVES_PERMITIDAS = frozenset({
    "evento", "medio_id", "proyecto_id", "cliente_id", "duracion_s", "codigo", "cantidad",
    "version", "render_id", "estado", "etapa", "resultado", "archivo",
})
MAX_TEXTO = 64
_EVENTO = re.compile(r"^[a-z0-9_]{1,48}$")


class Registro:
    def __init__(self, ruta: Path):
        self.ruta = Path(ruta)

    def evento(self, nombre: str, **campos: object) -> None:
        if not _EVENTO.match(nombre):
            raise ValueError("el nombre del evento debe ser un identificador corto (a-z0-9_)")
        for clave, valor in campos.items():
            if clave not in CLAVES_PERMITIDAS:
                raise ValueError(f"clave no permitida en logs: {clave!r}")
            if isinstance(valor, str) and len(valor) > MAX_TEXTO:
                raise ValueError(f"valor demasiado largo para logs en {clave!r}")
            if not isinstance(valor, (str, int, float, bool)) and valor is not None:
                raise ValueError(f"tipo no permitido en logs para {clave!r}")
        if isinstance(campos.get("archivo"), str) and "/" in campos["archivo"]:
            raise ValueError("en logs solo va el nombre del archivo, no la ruta")
        linea = {"fecha": datetime.now(UTC).isoformat(timespec="seconds"), "evento": nombre, **campos}
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        with self.ruta.open("a", encoding="utf-8") as f:
            f.write(json.dumps(linea, ensure_ascii=False) + "\n")

"""Disponibilidad de archivos de Google Drive para escritorio (File Provider) — FR-007.

Un archivo "solo en línea" es un marcador *dataless* (SF_DATALESS). Leerlo dispararía una descarga
implícita y podría entregar un archivo parcial, así que nunca se lee: se avisa al usuario.
"""

from __future__ import annotations

import fnmatch
import os
import time
from pathlib import Path

SF_DATALESS = 0x40000000
PATRONES_TEMPORALES = ("*.tmp", "~$*", ".*.icloud", "*.partial", "*.crdownload", "*.drivedownload",
                       ".DS_Store", "._*", "*.download")
MENSAJE_DATALESS = ("El archivo «{nombre}» está solo en la nube. En Google Drive, haz clic derecho "
                    "→ «Disponible sin conexión», espera a que baje y vuelve a importarlo.")
MENSAJE_CAMBIANDO = ("El archivo «{nombre}» se está sincronizando todavía (su tamaño cambia). "
                     "Espera a que Drive termine y vuelve a importarlo.")


def es_temporal(nombre: str) -> bool:
    return any(fnmatch.fnmatch(nombre, p) for p in PATRONES_TEMPORALES)


def disponible(ruta: Path, espera_s: float = 5.0) -> tuple[bool, str]:
    ruta = Path(ruta)
    st1 = os.stat(ruta)
    if getattr(st1, "st_flags", 0) & SF_DATALESS:
        return False, MENSAJE_DATALESS.format(nombre=ruta.name)
    time.sleep(espera_s)
    st2 = os.stat(ruta)
    if getattr(st2, "st_flags", 0) & SF_DATALESS:
        return False, MENSAJE_DATALESS.format(nombre=ruta.name)
    if st1.st_size != st2.st_size or st1.st_mtime != st2.st_mtime:
        return False, MENSAJE_CAMBIANDO.format(nombre=ruta.name)
    return True, ""

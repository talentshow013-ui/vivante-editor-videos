"""Sustituto mínimo de pkg_resources para evp-voz (código propio del Editor de Videos Pro).

resemble-perth 1.0.1 lo usa para ubicar su carpeta de pesos preentrenados (`resource_filename`). setuptools ≥ 82 ya
no trae pkg_resources y las versiones que sí lo traen tienen GHSA-h35f-9h28-mq5c. En master de Perth ya se quitó.
"""

import importlib
import os


def resource_filename(paquete, recurso: str) -> str:
    nombre = paquete if isinstance(paquete, str) else getattr(paquete, "__name__", str(paquete))
    modulo = importlib.import_module(nombre)
    return os.path.join(os.path.dirname(os.path.abspath(modulo.__file__)), recurso)


__all__ = ["resource_filename"]

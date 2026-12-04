"""Sustituto mínimo de torchaudio para evp-voz (código propio del Editor de Videos Pro).

torchaudio real no se instala: su última versión (2.11) exige torch 2.11, que tiene CVE-2025-3000. Chatterbox y
s3tokenizer lo importan al cargarse, pero solo lo USAN para preparar una voz de referencia (clonación) y para leer
archivos, dos cosas que evp-voz no hace. Aquí solo hay remuestreo real (`transforms.Resample`); lo demás falla con un
mensaje claro en vez de hacer algo a medias.
"""

from . import compliance, transforms

__version__ = "0+evp.sustituto"
__all__ = ["compliance", "transforms", "load"]


def load(*_args, **_kwargs):
    raise RuntimeError("evp-voz no lee archivos con torchaudio (sustituto mínimo).")

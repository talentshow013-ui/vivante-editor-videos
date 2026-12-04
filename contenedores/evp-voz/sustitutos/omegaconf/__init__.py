"""Sustituto mínimo de omegaconf para evp-voz (código propio del Editor de Videos Pro).

Chatterbox solo usa `DictConfig` como diccionario con acceso por atributo en un valor por defecto de s3gen/flow.py.
omegaconf real exige antlr4-python3-runtime 4.9.3, que en PyPI solo existe como código fuente (sin rueda binaria):
por política solo se instalan ruedas con hash.
"""


class DictConfig(dict):
    def __getattr__(self, clave):
        try:
            return self[clave]
        except KeyError as e:
            raise AttributeError(clave) from e


__all__ = ["DictConfig"]

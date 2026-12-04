"""Oídos y diseño sonoro (ADR-0012): earshot y real-sfx dentro del contenedor evp-sonido (sin red, solo lectura).

    uv run python ~/EditorVideosPro/herramientas/sonido/sonido.py earshot describe <archivo>
    uv run python ~/EditorVideosPro/herramientas/sonido/sonido.py earshot critique <mezcla.wav> --video <video.mp4>
    uv run python ~/EditorVideosPro/herramientas/sonido/sonido.py real-sfx <script> …
    uv run python ~/EditorVideosPro/herramientas/sonido/sonido.py versiones

(se ejecuta desde el repo del editor para que `evp` esté disponible)

Las rutas del Mac se traducen solas: EVP_HOME → /evp · MATERIAL → /material · salida → /salida
(salida = ~/EditorVideosPro/cache/sonido; ahí quedan las cachés de earshot, el índice de real-sfx y lo que se
genere). Bibliotecas para real-sfx (solo lectura): /biblioteca/iteria_sfx (SFX de la marca) y /biblioteca/openverse.
"""
import sys
from pathlib import Path

from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto

EVP = config.evp_home()
MATERIAL = Path.home() / "EditorVideosPro/MATERIAL"
SALIDA = EVP / "cache/sonido"
BIBLIO = {"openverse": MATERIAL / "5_RECURSOS/efectos_sonido/openverse"}
# orden importa: lo más específico primero
MAPA = [(str(SALIDA), "/salida"), (str(MATERIAL), "/material"), (str(EVP), "/evp")]


def a_contenedor(arg: str) -> str:
    for host, dentro in MAPA:
        if host in arg:
            return arg.replace(host, dentro)
    return arg


def a_host(txt: str) -> str:
    for host, dentro in MAPA:
        txt = txt.replace(dentro + "/", host + "/")
    return txt


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("earshot", "real-sfx", "versiones"):
        print(__doc__)
        return 2
    SALIDA.mkdir(parents=True, exist_ok=True)
    mont = [Montaje(EVP, "/evp"), Montaje(MATERIAL, "/material"), Montaje(config.carpeta_modelos(), "/modelos")]
    mont += [Montaje(p, f"/biblioteca/{n}") for n, p in BIBLIO.items() if p.exists()]
    r = por_defecto().ejecutar(config.IMAGEN_SONIDO, [a_contenedor(a) for a in argv], montajes=mont,
                               salida_rw=SALIDA, timeout_s=3 * 3600)
    sys.stdout.write(a_host(r.texto))
    if r.codigo:
        sys.stderr.write(a_host(r.errores[-3000:]))
    return r.codigo


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

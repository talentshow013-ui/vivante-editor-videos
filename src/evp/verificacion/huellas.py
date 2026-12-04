"""Huellas de un render: SHA-256 del archivo y de los flujos DECODIFICADOS (FR-034, SC-008)."""

from __future__ import annotations

import re
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno
from evp.ingesta.huella import sha256_archivo
from evp.seguridad.contenedor import Montaje, por_defecto


def _streamhash(ruta: Path, mapa: str) -> str | None:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-i", f"/entrada/{ruta.name}", "-map", mapa,
        "-f", "streamhash", "-hash", "sha256", "-"], montajes=[Montaje(ruta.parent, "/entrada")], timeout_s=3600)
    if r.codigo != 0:
        raise ErrorInterno("HUELLA_FALLIDA", f"No se pudo calcular la huella de «{ruta.name}».")
    m = re.search(r"SHA256=([0-9a-f]{64})", r.texto)
    return m.group(1) if m else None


def huellas_decodificadas(ruta: Path) -> dict[str, str | None]:
    return {"video_sha256": _streamhash(Path(ruta), "0:v:0"), "audio_sha256": _streamhash(Path(ruta), "0:a:0")}


def huella_archivo(ruta: Path) -> dict:
    ruta = Path(ruta)
    return {"ruta": str(ruta), "sha256": sha256_archivo(ruta), "tamano_bytes": ruta.stat().st_size}

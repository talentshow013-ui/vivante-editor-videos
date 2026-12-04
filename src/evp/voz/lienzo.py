"""Lienzo de marca para explicativos sin grabación (FR-706): fondo + narración → un medio de video normal.

El fondo NO es un color plano (delata IA ni una plantilla barata): degradado muy sutil del color de la marca hacia
un casi-negro neutro, que gira con lentitud (~8° en 15 s: el fondo respira, no está congelado), más grano temporal
(textura de cámara). Es oscuro a propósito: los textos claros siempre se leen (el velo de contraste casi nunca hace
falta). Sin morados-azules de IA: el tinte sale SOLO del color de la marca (conocimiento/02 regla 7).

Sin banding (revisor r0001: franjas diagonales): el degradado de 8 bits tiene escalones de un código cada ~100 px y el
grano encima NO los tapa. Se pasa a 16 bits, un desenfoque ancho convierte los escalones en rampa y la conversión a 8
bits va con difusión de error; el grano va después. Determinista: puntos del degradado DENTRO del cuadro (x1 = ancho
hacía que ffmpeg eligiera uno al azar) y semillas fijas.
"""

from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

from evp import config
from evp.audio import wav
from evp.errores import ErrorInterno, ErrorValidacion
from evp.ingesta import carpeta_generados
from evp.ingesta.huella import sha256_archivo
from evp.proyecto import almacen
from evp.seguridad.contenedor import Montaje, por_defecto

TAMANOS = {"16:9": (1920, 1080), "9:16": (1080, 1920), "4:5": (1080, 1350), "1:1": (1080, 1080)}
CASI_NEGRO = (0x0E, 0x0F, 0x12)
NEUTRO = "#2A3444"
FPS = 30
GIRO_POR_CUADRO = 0.0003     # radianes: ~8° en 15 s
CADENA_SIN_BANDING = ("format=gbrp16le,gblur=sigma=90:steps=6,"
                      "scale=out_color_matrix=bt709:out_range=tv:sws_dither=ed,format=yuv420p,"
                      "noise=alls=4:allf=t:all_seed=2026,"
                      "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv")


def _rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def mezcla(color: str, peso_color: float) -> str:
    """`peso_color` de la marca y el resto de casi-negro (en valores codificados)."""
    r, g, b = _rgb(color)
    m = [round(peso_color * c + (1 - peso_color) * n) for c, n in zip((r, g, b), CASI_NEGRO, strict=True)]
    return "0x{:02X}{:02X}{:02X}".format(*m)


def filtro_fondo(ancho: int, alto: int, duracion_s: float, color: str) -> str:
    c0, c1 = mezcla(color, 0.30), mezcla(color, 0.10)
    return (f"gradients=s={ancho}x{alto}:r={FPS}:d={duracion_s:.3f}:c0={c0}:c1={c1}:x0=0:y0=0:x1={ancho - 1}:"
            f"y1={alto - 1}:speed={GIRO_POR_CUADRO}:type=linear:n=2:seed=1")


def crear(ref: str, narracion: Path, formato: str, color: str | None) -> tuple[Path, dict]:
    if formato not in TAMANOS:
        raise ErrorValidacion("FORMATO_INVALIDO", f"Formatos: {', '.join(TAMANOS)}.")
    color = color or NEUTRO
    ancho, alto = TAMANOS[formato]
    duracion = wav.leer_info(narracion).duracion_s
    huella = hashlib.sha256(f"{sha256_archivo(narracion)}|{formato}|{color}|{FPS}|lienzo2".encode()).hexdigest()
    carpeta = carpeta_generados(ref) / f"lienzo-{huella[:12]}"
    salida = carpeta / "lienzo.mov"
    if salida.exists():
        return salida, almacen.leer_json(carpeta / "lienzo.json")
    tmp = carpeta_generados(ref) / f".tmp-lienzo-{huella[:12]}"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    try:
        r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
            "ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i", filtro_fondo(ancho, alto, duracion, color),
            "-i", f"/entrada/{narracion.name}", "-map", "0:v", "-map", "1:a",
            "-vf", CADENA_SIN_BANDING,
            "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-g", str(FPS * 2), "-pix_fmt", "yuv420p",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv",
            "-c:a", "pcm_s24le", "-ar", "48000", "-shortest", "/salida/lienzo.mov"],
            montajes=[Montaje(narracion.parent, "/entrada")], salida_rw=tmp, timeout_s=3600)
        if r.codigo != 0 or not (tmp / "lienzo.mov").exists():
            raise ErrorInterno("LIENZO_FALLIDO", "No se pudo crear el lienzo.", {"final": r.errores[-500:]})
        datos = {"tipo": "lienzo", "version": "lienzo2", "formato": formato, "ancho": ancho, "alto": alto,
                 "color_base": color, "duracion_s": round(duracion, 3),
                 "descripcion": "degradado sutil del color de la marca (16 bits, sin banding) + grano"}
        with almacen.bloqueo(tmp / "lienzo.json"):
            almacen.escribir_json_atomico(tmp / "lienzo.json", datos)
        shutil.rmtree(carpeta, ignore_errors=True)
        tmp.rename(carpeta)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return salida, datos

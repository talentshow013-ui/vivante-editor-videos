"""Sonda técnica con ffprobe (en contenedor) → DatosTecnicos (FR-009, research R9–R10)."""

from __future__ import annotations

import json
import statistics
from fractions import Fraction
from pathlib import Path

from evp import config
from evp.errores import ErrorValidacion
from evp.proyecto.medios import Color, DatosAudio, DatosTecnicos, DatosVideo
from evp.seguridad.contenedor import Contenedor, Montaje, por_defecto

TRANSFERENCIAS_LOG = {"log", "log_sqrt", "log100", "log316"}


def _fraccion(texto: str | None) -> Fraction | None:
    if not texto or texto in ("0/0", "0/1"):
        return None
    try:
        f = Fraction(texto)
    except (ValueError, ZeroDivisionError):
        return None
    return f if f > 0 else None


def cadencia_estandar(fps: float) -> str:
    num, den = min(config.CADENCIAS_ESTANDAR, key=lambda c: abs(c[0] / c[1] - fps))
    return f"{num}/{den}"


def _es_vfr(paquetes: dict, r: Fraction | None, avg: Fraction | None) -> tuple[bool, float]:
    pts = sorted(float(p["pts_time"]) for p in paquetes.get("packets", []) if p.get("pts_time"))
    difs = [b - a for a, b in zip(pts, pts[1:], strict=False) if b > a]
    if len(difs) < 2:
        return False, 0.0
    rel = statistics.pstdev(difs) / statistics.mean(difs)
    umbral = config.CONFIG.umbrales.vfr_desviacion_relativa
    if rel > umbral:
        return True, rel
    if r and avg and abs(float(r) - float(avg)) / float(avg) > umbral and rel > umbral / 5:
        return True, rel
    return False, rel


def interpretar(ffprobe: dict, paquetes: dict) -> DatosTecnicos:
    streams = ffprobe.get("streams", [])
    if not streams:
        raise ValueError("ffprobe no devolvió pistas")
    fmt = ffprobe.get("format", {})
    video = None
    v = next((s for s in streams if s.get("codec_type") == "video"
              and not s.get("disposition", {}).get("attached_pic")), None)
    if v:
        r = _fraccion(v.get("r_frame_rate"))
        avg = _fraccion(v.get("avg_frame_rate")) or r
        vfr, _ = _es_vfr(paquetes, r, avg)
        side = v.get("side_data_list", [])
        rot = next((int(sd["rotation"]) for sd in side if "rotation" in sd), 0)
        trc = v.get("color_transfer")
        hdr = "hlg" if trc == "arib-std-b67" else "pq" if trc == "smpte2084" else "ninguno"
        if any("DOVI" in str(sd.get("side_data_type", "")) for sd in side):
            hdr = "dolby_vision"
        log = "desconocido" if trc in TRANSFERENCIAS_LOG else "ninguno"
        bits = v.get("bits_per_raw_sample")
        fps_prom = float(avg) if avg else None
        video = DatosVideo(
            codec=v.get("codec_name"), perfil=v.get("profile"), ancho=int(v["width"]), alto=int(v["height"]),
            rotacion_grados=rot, fps_nominal=v.get("r_frame_rate"), fps_promedio=fps_prom,
            fps_destino=(cadencia_estandar(fps_prom) if vfr else str(avg)) if fps_prom else None,
            vfr=vfr, bits=int(bits) if bits and str(bits).isdigit() else None, pix_fmt=v.get("pix_fmt"),
            color=Color(primarios=v.get("color_primaries"), transferencia=trc, matriz=v.get("color_space"),
                        rango=v.get("color_range")),
            hdr=hdr, log=log)
    audio = [DatosAudio(codec=s.get("codec_name"), canales=int(s.get("channels") or 1),
                        frecuencia_hz=int(s.get("sample_rate") or 48000),
                        duracion_s=float(s["duration"]) if s.get("duration") else None)
             for s in streams if s.get("codec_type") == "audio"]
    if video is None and not audio:
        raise ValueError("sin pistas de video ni audio legibles")
    return DatosTecnicos(duracion_s=float(fmt.get("duration") or 0), contenedor=fmt.get("format_name"),
                         video=video, audio=audio)


def ffprobe_json(ruta: Path, extra: list[str], c: Contenedor | None = None) -> dict:
    c = c or por_defecto()
    ruta = Path(ruta)
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffprobe", "-v", "error", "-print_format", "json", *extra,
                                         f"/entrada/{ruta.name}"],
                   montajes=[Montaje(ruta.parent, "/entrada")], timeout_s=600)
    if r.codigo != 0:
        raise ErrorValidacion("MEDIO_CORRUPTO",
                              f"No se pudo leer «{ruta.name}»: el archivo está dañado o incompleto.")
    try:
        return json.loads(r.texto)
    except json.JSONDecodeError as e:
        raise ErrorValidacion("MEDIO_CORRUPTO", f"No se pudo leer «{ruta.name}».") from e


def sondear(ruta: Path, c: Contenedor | None = None) -> DatosTecnicos:
    base = ffprobe_json(ruta, ["-show_format", "-show_streams"], c)
    paquetes = {"packets": []}
    if any(s.get("codec_type") == "video" for s in base.get("streams", [])):
        paquetes = ffprobe_json(ruta, ["-select_streams", "v:0", "-show_entries",
                                       "packet=pts_time,duration_time"], c)
    try:
        return interpretar(base, paquetes)
    except (ValueError, KeyError) as e:
        raise ErrorValidacion("MEDIO_NO_SOPORTADO",
                              f"«{Path(ruta).name}» no tiene pistas de video o audio utilizables.") from e

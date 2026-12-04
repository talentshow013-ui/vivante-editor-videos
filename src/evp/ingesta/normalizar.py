"""Normalización de medios (FR-011 a FR-014, research R9–R11).

Construye listas de argumentos de ffmpeg (nunca shell) y las ejecuta en evp-media sin red.
Toda cadena de video de salida termina en `setparams` bt709 (lección R10: FFmpeg 9 etiqueta
según las propiedades del fotograma).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno
from evp.proyecto.medios import DatosTecnicos
from evp.seguridad.contenedor import Contenedor, Montaje, por_defecto

SETPARAMS_709 = "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv"
ETIQUETAS_709 = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                 "-color_range", "tv"]
CADENA_HDR_A_SDR = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
                    "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv")


@dataclass
class Plan:
    crear_copia: bool
    fps_destino: str | None
    conversiones: list[dict] = field(default_factory=list)
    advertencias: list[dict] = field(default_factory=list)
    filtros_video: list[str] = field(default_factory=list)
    revision: bool = False

    @property
    def gop(self) -> int:
        return max(1, round(float(Fraction(self.fps_destino)))) if self.fps_destino else 30


def planificar(dt: DatosTecnicos) -> Plan:
    v = dt.video
    if v is None:
        return Plan(crear_copia=False, fps_destino=None)
    plan = Plan(crear_copia=False, fps_destino=v.fps_destino)
    if v.vfr:
        plan.crear_copia = True
        plan.filtros_video.append(f"fps={v.fps_destino}")
        plan.conversiones.append({"tipo": "vfr_a_cfr", "de_fps": round(v.fps_promedio or 0, 3),
                                  "a_fps": v.fps_destino})
    if v.hdr != "ninguno":
        plan.crear_copia = True
        plan.filtros_video.append(CADENA_HDR_A_SDR)
        plan.conversiones.append({"tipo": "hdr_a_sdr",
                                  "de": f"{v.hdr}/{v.color.primarios or 'desconocido'}",
                                  "a": "bt709/tv", "curva": "hable"})
        if v.hdr == "dolby_vision":
            plan.advertencias.append({"codigo": "DOLBY_VISION_CAPA_BASE",
                                      "mensaje_es": "Dolby Vision: se usó la capa base HDR; revisa el color."})
    if v.log != "ninguno":
        plan.revision = True
        plan.advertencias.append({"codigo": "LOG_NO_RECONOCIDO",
                                  "mensaje_es": "El material parece log con un perfil no reconocido: "
                                                "no se convierte automáticamente para no aplicar una curva "
                                                "equivocada. Queda en revisión."})
    return plan


def args_copia(entrada: str, plan: Plan, tiene_audio: bool) -> list[str]:
    vf = ",".join([*plan.filtros_video, "format=yuv420p10le", SETPARAMS_709])
    args = ["ffmpeg", "-nostdin", "-hide_banner", "-y", "-threads", "8", "-i", entrada,
            "-map", "0:v:0", "-vf", vf, "-fps_mode", "cfr",
            "-c:v", "libx264", "-profile:v", "high10", "-pix_fmt", "yuv420p10le", "-crf", "14",
            "-preset", "veryfast", "-g", str(plan.gop), *ETIQUETAS_709]
    if tiene_audio:
        args += ["-map", "0:a:0", "-af", "aresample=async=1:first_pts=0,aresample=48000",
                 "-c:a", "pcm_s24le", "-ar", "48000"]
    return [*args, "/salida/copia_trabajo.mov"]


def args_proxy(entrada: str, plan: Plan, tiene_audio: bool, desde_copia: bool) -> list[str]:
    escala = "scale='if(gt(iw,ih),-2,720)':'if(gt(iw,ih),720,-2)'"
    filtros = [] if desde_copia else [f for f in plan.filtros_video if not f.startswith("zscale")]
    vf = ",".join([*filtros, escala, "format=yuv420p", SETPARAMS_709])
    args = ["ffmpeg", "-nostdin", "-hide_banner", "-y", "-threads", "8", "-i", entrada,
            "-map", "0:v:0", "-vf", vf, "-c:v", "libx264", "-crf", "23", "-preset", "veryfast",
            "-g", str(max(1, plan.gop // 2)), "-pix_fmt", "yuv420p", *ETIQUETAS_709]
    if plan.fps_destino:
        args += ["-fps_mode", "cfr", "-r", plan.fps_destino]
    if tiene_audio:
        args += ["-map", "0:a:0", "-c:a", "aac", "-b:a", "128k", "-ar", "48000"]
    return [*args, "-movflags", "+faststart", "/salida/proxy.mp4"]


def args_audio(entrada: str) -> list[str]:
    return ["ffmpeg", "-nostdin", "-hide_banner", "-y", "-i", entrada, "-map", "0:a:0", "-vn",
            "-af", "aresample=48000", "-c:a", "pcm_s24le", "-ar", "48000", "/salida/audio_trabajo.wav"]


def args_muestra(entrada: str, t: float, salida: str) -> list[str]:
    return ["ffmpeg", "-nostdin", "-hide_banner", "-y", "-ss", f"{t:.3f}", "-i", entrada,
            "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "3", salida]


def ejecutar(args: list[str], original: Path, salida: Path, c: Contenedor | None = None,
             timeout_s: float = 4 * 3600) -> None:
    c = c or por_defecto()
    r = c.ejecutar(config.IMAGEN_MEDIA, args, montajes=[Montaje(original.parent, "/entrada")],
                   salida_rw=salida, timeout_s=timeout_s)
    if r.codigo != 0:
        raise ErrorInterno("NORMALIZACION_FALLIDA",
                           f"Falló el procesamiento de «{original.name}».",
                           {"final": r.errores[-800:]})

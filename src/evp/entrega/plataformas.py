"""Versiones por plataforma (FR-801…805) desde el máster YA verificado y con las cuatro puertas vigentes.

- Si el máster cumple el perfil (aspecto, resolución y fps), se COPIA sin recomprimir: cero pérdida y el mismo
  loudness exacto (FR-802). Solo se reordena el contenedor para que arranque rápido (`+faststart`).
- Si no cabe (4K para Reels, o WhatsApp ≤ 16 MB), se recodifica: H.264 High con etiquetas bt709 y audio copiado
  (sin volver a mezclar). WhatsApp va en dos pasadas con la tasa de bits calculada por duración.
- Cada archivo se verifica (códec, tamaño, fps, duración, peso, loudness y color) y queda con su SHA-256.
Los límites de duración de las plataformas cambian: son avisos, no errores (research R801).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno, ErrorValidacion
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.seguridad.contenedor import por_defecto
from evp.verificacion import huellas

MARGEN_PESO = 0.95          # WhatsApp: se apunta al 95 % del límite (contenedor y variación de la tasa)
AUDIO_WHATSAPP_KBPS = 128
VIDEO_MIN_KBPS = 350
TOLERANCIA_LU = 1.0


@dataclass(frozen=True)
class Perfil:
    nombre: str
    aspecto: str | None          # None: cualquiera (WhatsApp)
    max_largo: int               # lado largo máximo en px
    max_corto: int
    fps_max: float
    max_s: float | None
    max_mb: float | None = None
    audio_kbps: int | None = None   # None: se copia el audio del máster


PERFILES: dict[str, Perfil] = {
    "reels": Perfil("Instagram Reels", "9:16", 1920, 1080, 60.0, 180.0),
    "tiktok": Perfil("TikTok", "9:16", 1920, 1080, 60.0, 600.0),
    "shorts": Perfil("YouTube Shorts", "9:16", 1920, 1080, 60.0, 180.0),
    "youtube": Perfil("YouTube", "16:9", 3840, 2160, 60.0, None),
    "whatsapp": Perfil("WhatsApp", None, 1280, 720, 30.0, None, max_mb=16.0, audio_kbps=AUDIO_WHATSAPP_KBPS),
}
ASPECTOS = {"9:16": 9 / 16, "16:9": 16 / 9, "4:5": 4 / 5, "1:1": 1.0}


def _fps(texto: str) -> float:
    num, _, den = str(texto).partition("/")
    return float(num) / float(den or 1)


def plan(perfil: Perfil, ancho: int, alto: int, fps: float, duracion_s: float, codec: str) -> dict:
    """Qué hacer con el máster para esta plataforma (función pura)."""
    avisos = []
    if perfil.aspecto and abs(ancho / alto - ASPECTOS[perfil.aspecto]) / ASPECTOS[perfil.aspecto] > 0.02:
        raise ErrorValidacion("RENDER_DE_OTRO_FORMATO", f"{perfil.nombre} pide {perfil.aspecto} y el máster es "
                                                        f"{ancho}×{alto}: renderiza esa versión (con `evp reencuadre` "
                                                        "si el material es horizontal).")
    if perfil.max_s is not None and duracion_s > perfil.max_s + 1e-6:
        avisos.append({"codigo": "DURACION_PLATAFORMA", "mensaje_es": f"{perfil.nombre} acepta hasta "
                                                                      f"{perfil.max_s:.0f} s y el video dura "
                                                                      f"{duracion_s:.0f} s."})
    largo, corto = max(ancho, alto), min(ancho, alto)
    escala = min(1.0, perfil.max_largo / largo, perfil.max_corto / corto)
    w, h = 2 * round(ancho * escala / 2), 2 * round(alto * escala / 2)
    fps_salida = fps if fps <= perfil.fps_max + 1e-6 else perfil.fps_max
    if perfil.max_mb is None and escala >= 1.0 and fps_salida == fps and codec == "h264":
        return {"metodo": "copia", "ancho": ancho, "alto": alto, "fps": fps, "avisos": avisos}
    salida = {"metodo": "recodificado", "ancho": w, "alto": h, "fps": fps_salida, "avisos": avisos}
    if perfil.max_mb is not None:
        audio = perfil.audio_kbps or 128
        total_kbps = perfil.max_mb * 1024 * 1024 * 8 * MARGEN_PESO / 1000 / max(0.1, duracion_s)
        video = math.floor(total_kbps - audio - 0.01 * total_kbps)
        if video < VIDEO_MIN_KBPS:
            avisos.append({"codigo": "NO_CABE_EN_PLATAFORMA", "mensaje_es": f"El video es largo para {perfil.nombre}"
                                                                           f" ({perfil.max_mb:.0f} MB): la calidad "
                                                                           "quedaría muy baja. Mejor un enlace."})
            video = VIDEO_MIN_KBPS
        salida.update(video_kbps=video, audio_kbps=audio)
    return salida


def _ffmpeg(carpeta: Path, args: list[str]) -> None:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *args], montajes=[],
                               salida_rw=carpeta, timeout_s=6 * 3600)
    if r.codigo != 0:
        raise ErrorInterno("EXPORTACION_FALLIDA", "Falló la exportación a la plataforma.", {"final": r.errores[-500:]})


ETIQUETAS = ["-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv"]


def _codificar(carpeta: Path, maestro: str, destino: str, p: dict) -> None:
    """Todo dentro de la carpeta del render (montada en /salida): el máster ya está ahí."""
    base = ["-i", f"/salida/{maestro}", "-map", "0:v:0", "-map", "0:a:0", "-map_metadata", "-1"]
    if p["metodo"] == "copia":
        _ffmpeg(carpeta, [*base, "-c", "copy", "-movflags", "+faststart", f"/salida/{destino}"])
        return
    vf = (f"scale={p['ancho']}:{p['alto']}:flags=lanczos,fps={p['fps']:.6f},format=yuv420p,"
          "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv")
    video = ["-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-pix_fmt", "yuv420p", *ETIQUETAS]
    audio = ["-c:a", "copy"] if not p.get("audio_kbps") else ["-c:a", "aac", "-b:a", f"{p['audio_kbps']}k",
                                                               "-ar", "48000"]
    if "video_kbps" not in p:
        _ffmpeg(carpeta, [*base, "-vf", vf, *video, "-crf", "18", *audio, "-movflags", "+faststart",
                          f"/salida/{destino}"])
        return
    tasa = ["-b:v", f"{p['video_kbps']}k", "-maxrate", f"{int(p['video_kbps'] * 1.3)}k",
            "-bufsize", f"{p['video_kbps'] * 2}k"]
    _ffmpeg(carpeta, [*base, "-vf", vf, *video, *tasa, "-pass", "1", "-passlogfile", "/salida/.dospasadas", "-an",
                      "-f", "null", "/dev/null"])
    try:
        _ffmpeg(carpeta, [*base, "-vf", vf, *video, *tasa, "-pass", "2", "-passlogfile", "/salida/.dospasadas",
                          *audio, "-movflags", "+faststart", f"/salida/{destino}"])
    finally:
        for f in carpeta.glob(".dospasadas*"):
            f.unlink(missing_ok=True)


def _tecnico(ruta: Path) -> dict:
    from evp.verificacion.informe import _tecnico as tecnico_final

    t, dur_v, dur_a = tecnico_final(ruta)
    return {**t, "duracion_video_s": dur_v, "duracion_audio_s": dur_a}


def verificar_exporte(ruta: Path, perfil: Perfil, p: dict, maestro: dict) -> list[str]:
    from evp.verificacion.informe import _loudness_final

    t = _tecnico(ruta)
    fallos = []
    if t["codec"] != "h264":
        fallos.append(f"códec {t['codec']}")
    if (t["ancho"], t["alto"]) != (p["ancho"], p["alto"]):
        fallos.append(f"tamaño {t['ancho']}×{t['alto']}")
    if abs(_fps(t["fps"]) - p["fps"]) > 0.01:
        fallos.append(f"fps {t['fps']}")
    if abs(t["duracion_s"] - maestro["duracion_s"]) > 2 / max(1.0, p["fps"]):
        fallos.append(f"duración {t['duracion_s']:.3f} s")
    c = t.get("color", {})
    if (c.get("primarios"), c.get("transferencia"), c.get("matriz")) != ("bt709", "bt709", "bt709"):
        fallos.append("etiquetas de color")
    if perfil.max_mb is not None and ruta.stat().st_size > perfil.max_mb * 1024 * 1024:
        fallos.append(f"pesa {ruta.stat().st_size / 1024 / 1024:.1f} MB")
    lo = _loudness_final(ruta)["integrado_lufs"]
    if abs(lo - maestro["loudness_lufs"]) > TOLERANCIA_LU:
        fallos.append(f"loudness {lo:.1f} LUFS")
    return fallos


def exportar(ref: str, render_id: str, plataformas: list[str]) -> dict:
    from evp.direccion import puertas

    desconocidas = [x for x in plataformas if x not in PERFILES]
    if desconocidas or not plataformas:
        raise ErrorValidacion("PLATAFORMA_DESCONOCIDA", f"Plataformas: {', '.join(PERFILES)}.")
    carpeta = proy.carpeta(ref) / "renders" / render_id
    if not (carpeta / "verificacion.json").exists():
        raise ErrorValidacion("SIN_VERIFICACION", "Primero verifica el máster (`evp verificar`).")
    inf = almacen.leer_json(carpeta / "verificacion.json")
    ruta = Path(inf["archivo"]["ruta"])
    if inf["veredicto"] != "entregable" or huellas.huella_archivo(ruta)["sha256"] != inf["archivo"]["sha256"]:
        raise ErrorValidacion("NO_ENTREGABLE", "Este render no es entregable (o cambió después de verificarse).")
    faltan = puertas.faltantes(ref, render_id)
    if faltan:
        raise ErrorValidacion("PUERTAS_PENDIENTES", "Faltan aprobaciones del usuario: " + "; ".join(faltan) + ".",
                              {"puertas": faltan})
    t = inf["tecnico"]
    maestro = {"duracion_s": t["duracion_s"], "loudness_lufs": inf["loudness"]["integrado_lufs"]}
    exportes = carpeta / "exportes"
    exportes.mkdir(exist_ok=True)
    registro_ruta = carpeta / "exportes.json"
    registro = almacen.leer_json(registro_ruta) if registro_ruta.exists() else {}
    avisos: list[dict] = []
    for nombre in plataformas:
        perfil = PERFILES[nombre]
        pl = plan(perfil, t["ancho"], t["alto"], _fps(t["fps"]), t["duracion_s"], t["codec"])
        avisos += pl["avisos"]
        destino = f"exportes/{nombre}.mp4"
        (carpeta / destino).unlink(missing_ok=True)
        _codificar(carpeta, ruta.name, destino, pl)
        fallos = verificar_exporte(carpeta / destino, perfil, pl, maestro)
        if fallos:
            (carpeta / destino).unlink(missing_ok=True)
            raise ErrorInterno("EXPORTE_NO_CUMPLE", f"La versión para {perfil.nombre} no cumple: {', '.join(fallos)}.")
        registro[nombre] = {"archivo": destino, "sha256": huellas.huella_archivo(carpeta / destino)["sha256"],
                            "bytes": (carpeta / destino).stat().st_size, "metodo": pl["metodo"],
                            "ancho": pl["ancho"], "alto": pl["alto"], "fps": round(pl["fps"], 5),
                            "avisos": [a["codigo"] for a in pl["avisos"]],
                            "fecha": datetime.now(UTC).isoformat(timespec="seconds")}
    with almacen.bloqueo(registro_ruta):
        almacen.escribir_json_atomico(registro_ruta, registro)
    return {"exportes": {k: registro[k] for k in plataformas}, "_advertencias": avisos}


def cargar(ref: str, render_id: str) -> dict:
    ruta = proy.carpeta(ref) / "renders" / render_id / "exportes.json"
    return almacen.leer_json(ruta) if ruta.exists() else {}


# --- CLI ---------------------------------------------------------------------------------------
def cli_plataformas(args) -> dict:
    r = exportar(args.proyecto, args.render, [x.strip() for x in args.plataformas.split(",") if x.strip()])
    lineas = [f"📦 {PERFILES[k].nombre}: {v['ancho']}×{v['alto']} · {v['bytes'] / 1024 / 1024:.1f} MB · "
              + ("copia exacta del máster" if v["metodo"] == "copia" else "recodificado")
              for k, v in r["exportes"].items()]
    return {**r, "resumen_es": "\n".join(["✅ Versiones verificadas (quedan en el equipo; para subirlas: "
                                          "`evp entregar … --plataformas … --confirmo`)."] + lineas)}

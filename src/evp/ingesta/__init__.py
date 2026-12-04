"""Ingesta segura (US2): huella → sonda → normalización → informe → registro en el proyecto."""

from __future__ import annotations

import os
import re
import shutil
from fractions import Fraction
from pathlib import Path

from evp import config
from evp.errores import ErrorEVP, ErrorNoDisponible, ErrorValidacion
from evp.ingesta import drive, huella, informe, normalizar, sonda
from evp.proyecto import proyecto as proy
from evp.proyecto.clientes import cargar_cliente
from evp.proyecto.medios import MedioOriginal
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.seguridad.registro import Registro

EXT_VIDEO = {".mov", ".mp4", ".m4v"}
EXT_AUDIO = {".wav", ".mp3", ".m4a", ".aac"}
UMBRAL_SIN_VOZ_DB = -60.0


def _dentro(ruta: Path, base: Path) -> bool:
    try:
        ruta.resolve().relative_to(base.resolve())
        return True
    except ValueError:
        return False


def _expandir(rutas: list[Path]) -> list[Path]:
    salida: list[Path] = []
    for r in rutas:
        r = Path(r)
        if r.is_dir():
            for raiz, dirs, archivos in os.walk(r, followlinks=False):
                dirs[:] = sorted(d for d in dirs if not d.startswith("."))
                salida += [Path(raiz) / a for a in sorted(archivos)]
        else:
            salida.append(r)
    return [p for p in salida if not drive.es_temporal(p.name) and not p.is_symlink()]


def _volumen_medio_db(wav: Path) -> float | None:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-hide_banner", "-i", f"/entrada/{wav.name}", "-af", "volumedetect",
        "-f", "null", "-"], montajes=[Montaje(wav.parent, "/entrada")], timeout_s=1800)
    m = re.search(r"mean_volume:\s*(-?[\d.]+|-inf)\s*dB", r.errores)
    if not m:
        return None
    return float("-inf") if m.group(1) == "-inf" else float(m.group(1))


def _desfase(copia: Path, fps: str) -> tuple[float, float]:
    d = sonda.ffprobe_json(copia, ["-show_streams"])
    dur = {s["codec_type"]: float(s["duration"]) for s in d["streams"] if s.get("duration")}
    limite = 1 / float(Fraction(fps))
    if "video" in dur and "audio" in dur:
        return abs(dur["video"] - dur["audio"]), limite
    return 0.0, limite


def _color_de(archivo: Path) -> str:
    d = sonda.ffprobe_json(archivo, ["-show_streams", "-select_streams", "v:0"])
    v = d["streams"][0]
    return "/".join(str(v.get(k)) for k in ("color_primaries", "color_transfer", "color_space",
                                             "color_range"))


def _importar_uno(ref: str, ruta: Path, espera_drive_s: float, sintetico: dict | None = None
                  ) -> tuple[dict, list[dict]]:
    p = proy.cargar(ref)
    advertencias: list[dict] = []
    ok, msg = drive.disponible(ruta, espera_s=espera_drive_s)
    if not ok:
        raise ErrorNoDisponible("MEDIO_NO_DISPONIBLE", msg)
    sha = huella.sha256_archivo(ruta)
    existente = next((m for m in p.medios if m.id == sha), None)
    if existente and existente.estado in ("listo", "revision"):
        advertencias.append({"codigo": "MEDIO_DUPLICADO",
                             "mensaje_es": f"«{ruta.name}» ya estaba importado; se reutiliza el registro."})
        return existente.model_dump(mode="json"), advertencias
    dt = sonda.sondear(ruta)
    tipo = "video" if dt.video else "audio"
    plan = normalizar.planificar(dt)
    advertencias += plan.advertencias
    carpeta = proy.carpeta(ref) / "ingesta" / sha
    tmp = proy.carpeta(ref) / "ingesta" / f".tmp-{sha}"
    if tmp.exists():
        shutil.rmtree(tmp)
    (tmp / "muestras").mkdir(parents=True)
    entrada = f"/entrada/{ruta.name}"
    tiene_audio = bool(dt.audio)
    derivados: dict[str, str] = {}
    verificaciones: dict = {"original_intacto": True}
    muestras: list[dict] = []
    try:
        if plan.crear_copia:
            normalizar.ejecutar(normalizar.args_copia(entrada, plan, tiene_audio), ruta, tmp)
            derivados["copia_trabajo"] = "copia_trabajo.mov"
            desfase, limite = _desfase(tmp / "copia_trabajo.mov", plan.fps_destino)
            verificaciones.update(desfase_av_final_s=round(desfase, 4), limite_desfase_s=round(limite, 4))
            verificaciones["copia_color"] = _color_de(tmp / "copia_trabajo.mov")
        fuente_trabajo = "/salida/copia_trabajo.mov" if plan.crear_copia else entrada
        if dt.video:
            normalizar.ejecutar(normalizar.args_proxy(fuente_trabajo, plan, tiene_audio,
                                                      desde_copia=plan.crear_copia), ruta, tmp)
            derivados["proxy"] = "proxy.mp4"
        sin_voz = True
        if tiene_audio:
            normalizar.ejecutar(normalizar.args_audio(fuente_trabajo), ruta, tmp)
            derivados["audio_trabajo"] = "audio_trabajo.wav"
            vol = _volumen_medio_db(tmp / "audio_trabajo.wav")
            sin_voz = vol is None or vol < UMBRAL_SIN_VOZ_DB
        if any(c["tipo"] == "hdr_a_sdr" for c in plan.conversiones):
            for i, frac in enumerate((0.1, 0.5, 0.9)):
                t = dt.duracion_s * frac
                a, d = f"muestras/{i:02d}_antes.jpg", f"muestras/{i:02d}_despues.jpg"
                normalizar.ejecutar(normalizar.args_muestra(entrada, t, f"/salida/{a}"), ruta, tmp)
                normalizar.ejecutar(normalizar.args_muestra("/salida/copia_trabajo.mov", t, f"/salida/{d}"),
                                    ruta, tmp)
                muestras.append({"t_s": round(t, 3), "antes": a, "despues": d})
        if huella.sha256_archivo(ruta) != sha:
            raise ErrorValidacion("ORIGINAL_CAMBIO", f"«{ruta.name}» cambió durante la importación.")
        if carpeta.exists():
            shutil.rmtree(carpeta)
        os.replace(tmp, carpeta)
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    veredicto = "revision" if plan.revision else "listo"
    herramientas = {"imagen": f"evp-media@{por_defecto().digest_esperado(config.IMAGEN_MEDIA)}",
                    "ffmpeg": "9.0.2"}
    derivados_inf = [{"tipo": k, "ruta": v, "sha256": huella.sha256_archivo(carpeta / v)}
                     for k, v in derivados.items()]
    inf = informe.construir(sha, ruta.name, veredicto, dt, plan.conversiones, derivados_inf,
                            verificaciones, muestras, plan.advertencias, herramientas)
    informe.guardar(carpeta, inf)
    st = ruta.stat()
    medio = MedioOriginal(id=sha, ruta_origen=str(ruta), nombre_original=ruta.name,
                          tamano_bytes=st.st_size, mtime=st.st_mtime, tipo=tipo, estado=veredicto,
                          datos_tecnicos=dt, sin_voz=sin_voz, derivados=derivados, sintetico=sintetico)
    proy.registrar_medio(ref, medio)
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento(
        "ingesta_completa", medio_id=sha, estado=veredicto, duracion_s=round(dt.duracion_s, 2))
    return medio.model_dump(mode="json"), advertencias


def importar(ref: str, rutas: list[Path | str], espera_drive_s: float | None = None) -> dict:
    p = proy.cargar(ref)
    cliente = cargar_cliente(p.cliente_id)
    espera = config.CONFIG.umbrales.estabilidad_drive_s if espera_drive_s is None else espera_drive_s
    medios, advertencias, errores = [], [], []
    for ruta in _expandir([Path(r).expanduser() for r in rutas]):
        try:
            if not _dentro(ruta, cliente.carpeta_medios):
                raise ErrorValidacion("RUTA_FUERA_DEL_CLIENTE",
                                      f"«{ruta.name}» no está dentro de la carpeta de este cliente en Drive.")
            if ruta.suffix.lower() not in EXT_VIDEO | EXT_AUDIO:
                raise ErrorValidacion("MEDIO_NO_SOPORTADO",
                                      f"«{ruta.name}»: formato no soportado (MOV, MP4, WAV, MP3, M4A).")
            m, adv = _importar_uno(ref, ruta, espera)
            medios.append(m)
            advertencias += adv
        except ErrorEVP as e:
            errores.append(e)
    if errores and not medios:
        raise errores[0]
    advertencias += [{"codigo": e.codigo, "mensaje_es": e.mensaje_es} for e in errores]
    resumen = f"✅ {len(medios)} medio(s) importado(s)." + (
        f" ⚠️ {len(errores)} con problemas." if errores else "")
    return {"medios": medios, "resumen_es": resumen, "_advertencias": advertencias}


def carpeta_generados(ref: str) -> Path:
    """Medios generados en el equipo (fase 7): viven DENTRO del proyecto, nunca en Drive (no se suben a la nube)."""
    return proy.carpeta(ref) / "generados"


def importar_generado(ref: str, ruta: Path, sintetico: dict) -> dict:
    """Ingesta segura de un medio generado por el propio editor (voz sintética, lienzo). Solo desde `generados/`."""
    ruta = Path(ruta)
    if ruta.is_symlink() or not ruta.is_file() or not _dentro(ruta, carpeta_generados(ref)):
        raise ErrorValidacion("GENERADO_FUERA_DEL_PROYECTO", "Solo se importan medios generados dentro de la "
                                                            "carpeta «generados» del proyecto.")
    if ruta.suffix.lower() not in EXT_VIDEO | EXT_AUDIO:
        raise ErrorValidacion("MEDIO_NO_SOPORTADO", f"«{ruta.name}»: formato no soportado.")
    if not sintetico or not sintetico.get("tipo"):
        raise ErrorValidacion("SINTETICO_SIN_DECLARAR", "Un medio generado debe declarar qué es sintético.")
    medio, advertencias = _importar_uno(ref, ruta, 0.0, sintetico)
    return {"medio": medio, "_advertencias": advertencias}


def estado(ref: str) -> dict:
    p = proy.cargar(ref)
    return {"medios": [{"id": m.id, "nombre": m.nombre_original, "estado": m.estado,
                        "sin_voz": m.sin_voz, "derivados": sorted(m.derivados)} for m in p.medios],
            "resumen_es": f"{len(p.medios)} medio(s) en el proyecto."}


# --- CLI ---------------------------------------------------------------------------------------
def cli_importar(args) -> dict:
    return importar(args.proyecto, args.rutas)


def cli_estado(args) -> dict:
    return estado(args.proyecto)

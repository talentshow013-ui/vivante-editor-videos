"""Informe de verificación de un render y entrega explícita a Drive (US6, FR-039, FR-040)."""

from __future__ import annotations

import re
import shutil
from datetime import UTC, datetime
from fractions import Fraction
from pathlib import Path

import numpy as np

from evp import config
from evp import linea_tiempo as lt_ops
from evp.audio.wav import leer as leer_wav
from evp.errores import ErrorInterno, ErrorValidacion
from evp.ingesta import sonda
from evp.linea_tiempo import recalculo, validacion, versiones
from evp.proyecto import almacen, licencias
from evp.proyecto import proyecto as proy
from evp.proyecto.clientes import cargar_cliente
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.seguridad.registro import Registro
from evp.verificacion import chequeos, clics, huecos, huellas, imagen, sincronia


def _carpeta_render(ref: str, render_id: str) -> Path:
    carpeta = proy.carpeta(ref) / "renders" / render_id
    if not (carpeta / "render.json").exists():
        raise ErrorValidacion("RENDER_NO_EXISTE", f"No existe el render {render_id}.")
    return carpeta


def _tecnico(ruta: Path) -> tuple[dict, float, float]:
    d = sonda.ffprobe_json(ruta, ["-show_streams", "-show_format"])
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    a = next(s for s in d["streams"] if s["codec_type"] == "audio")
    tecnico = {"ancho": v["width"], "alto": v["height"], "fps": v.get("avg_frame_rate"), "codec": v["codec_name"],
               "perfil": v.get("profile"), "pix_fmt": v.get("pix_fmt"),
               "color": {"primarios": v.get("color_primaries"), "transferencia": v.get("color_transfer"),
                         "matriz": v.get("color_space"), "rango": v.get("color_range")},
               "duracion_s": float(d["format"]["duration"]),
               "audio": {"codec": a["codec_name"], "canales": int(a["channels"]),
                         "frecuencia_hz": int(a["sample_rate"])}}
    return tecnico, float(v.get("duration") or 0), float(a.get("duration") or 0)


def _loudness_final(ruta: Path) -> dict:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-hide_banner", "-i", f"/entrada/{ruta.name}", "-map", "0:a:0",
        "-af", "ebur128=peak=true", "-f", "null", "-"], montajes=[Montaje(ruta.parent, "/entrada")], timeout_s=3600)
    resumen = r.errores[r.errores.rfind("Summary:"):]

    def valor(etiqueta: str) -> float:
        m = re.findall(rf"{etiqueta}:\s*(-?[\d.]+|-inf)", resumen)
        if not m:
            raise ErrorInterno("LOUDNESS_FINAL_FALLIDO", "No se pudo medir el loudness del archivo final.")
        return float("-inf") if m[-1] == "-inf" else float(m[-1])

    return {"integrado_lufs": valor("I"), "lra": valor("LRA"), "true_peak_dbtp": valor("Peak")}


def _cuadros_decodificados(ruta: Path) -> int:
    """Cuadros de video que de verdad se decodifican (no los que declara el contenedor)."""
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries", "stream=nb_read_frames",
        "-of", "csv=p=0", f"/entrada/{ruta.name}"], montajes=[Montaje(ruta.parent, "/entrada")], timeout_s=3600)
    try:
        return int(r.texto.strip().splitlines()[-1].strip(","))
    except (ValueError, IndexError) as e:
        raise ErrorInterno("CUADROS_NO_CONTADOS", "No se pudieron contar los cuadros del archivo final.") from e


def _voz_intacta(ref: str, m, final_48k: np.ndarray) -> dict:
    """Onda contra onda: la voz que el montaje dice que debe sonar contra la que de verdad suena (sincronia.py)."""
    from evp.audio.wav import LectorWav
    from evp.render.ejecutar import audio_trabajo

    p = proy.cargar(ref)
    medios = {x.id: x for x in p.medios}
    lectores: dict = {}

    def fuente(mid: str, a: int, b: int):
        if mid not in lectores:
            ruta = audio_trabajo(ref, medios[mid]) if mid in medios else None
            lectores[mid] = LectorWav(ruta) if ruta else None
        lec = lectores[mid]
        return None if lec is None else lec.leer(a, b).mean(axis=1)

    esperada = sincronia.voz_esperada(m.audio, round(m.duracion_s * 48000), fuente)
    if not np.any(esperada):
        return {"aplica": False, "motivo": "el programa no tiene voz"}
    return {"aplica": True, **sincronia.comparar(sincronia.a_16k(final_48k), sincronia.a_16k(esperada), float(m.fps))}


def _audio_final(ruta: Path, puntos: list[float], con_huecos: bool) -> tuple[dict, dict, np.ndarray]:
    """Extrae el PCM del archivo final (en el contenedor): clics y huecos de room tone en los cortes, y la señal
    decodificada para medir su duración real y la voz."""
    sin_huecos = {"aplica": False, "motivo": "render sin room tone"}
    wav = ruta.parent / ".pcm_verificacion.wav"
    try:
        r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
            "ffmpeg", "-nostdin", "-hide_banner", "-y", "-i", f"/salida/{ruta.name}", "-map", "0:a:0",
            "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", f"/salida/{wav.name}"], montajes=[],
            salida_rw=ruta.parent, timeout_s=3600)
        if r.codigo != 0:
            raise ErrorInterno("CLICS_FALLIDO", "No se pudo extraer el audio para revisar clics.")
        x, _ = leer_wav(wav)
        x = x[:, 0].astype(np.float64)
        if not puntos:
            return {"revisados": 0, "fallidos": []}, sin_huecos, x
        return (clics.detectar(x, 48000, puntos), (huecos.detectar(x, 48000, puntos) if con_huecos else sin_huecos),
                x)
    finally:
        wav.unlink(missing_ok=True)


def _extraer(ruta: Path, args_vf: list[str], nombre: str) -> Path:
    destino = ruta.parent / nombre
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i",
                                                     f"/salida/{ruta.name}", *args_vf, "-f", "rawvideo",
                                                     f"/salida/{nombre}"], montajes=[], salida_rw=ruta.parent,
                               timeout_s=3600)
    if r.codigo != 0:
        raise ErrorInterno("IMAGEN_FALLIDA", "No se pudieron extraer los cuadros para el QA de imagen.")
    return destino


def _imagen_final(ruta: Path, fps: float, registro: dict, ancho: int, alto: int) -> dict:
    """Destellos, cuadros negros sueltos, cuadros fantasma y contraste del texto (FR-407/408)."""
    chico = _extraer(ruta, ["-an", "-vf", "scale=64:36:flags=area,format=gray"], ".qa_luma.gray")
    try:
        y = np.fromfile(chico, dtype=np.uint8).reshape(-1, 36, 64).astype(np.float64)
    finally:
        chico.unlink(missing_ok=True)
    y = np.clip((y - 16) / 219, 0, 1)  # rango tv → 0–1
    salida = {"destellos": imagen.destellos(imagen.lineal(y), fps),
              "cuadros_negros": imagen.cuadros_negros(y.mean(axis=(1, 2)), fps),
              "cuadros_fantasma": imagen.cuadros_fantasma(y), "contraste": []}
    g = registro.get("graficos") or {}
    cajas = g.get("cajas") or []
    elegidas = [c for c in cajas if c.get("tipo") != "subtitulo"]
    subs = [c for c in cajas if c.get("tipo") == "subtitulo"]
    elegidas += subs[:: max(1, len(subs) // 6)][:6]
    if elegidas:
        cuadros = sorted({min(int(round(c["t"] * fps)), 10 ** 9) for c in elegidas})
        seleccion = "+".join(f"eq(n,{n})" for n in cuadros)  # entre comillas simples: la coma no se escapa
        crudo = _extraer(ruta, ["-an", "-vf", f"select='{seleccion}',scale=in_color_matrix=bt709:in_range=tv,"
                                               "format=rgb24", "-fps_mode", "passthrough"], ".qa_cuadros.rgb")
        try:
            datos = np.fromfile(crudo, dtype=np.uint8).reshape(-1, alto, ancho, 3)
        finally:
            crudo.unlink(missing_ok=True)
        indice = {n: i for i, n in enumerate(cuadros)}
        color = imagen.hex_a_rgb(g.get("color_texto", "#F7F4EE"))
        for c in elegidas:
            i = indice.get(int(round(c["t"] * fps)))
            if i is None or i >= len(datos):
                continue
            if c.get("tipo") == "tarjeta":   # trae su propio fondo oscuro: se mide contra él, no contra la pared
                razon = imagen.razon_contraste(np.array([imagen.FONDO_TARJETA_PEOR] * 64, dtype=np.float64), color)
            else:
                razon = imagen.contraste(datos[i], (c["x0"], c["y0"], c["x1"], c["y1"]), color)
            minimo = imagen.minimo_contraste(c.get("tipo"))
            salida["contraste"].append({"elemento": c["id"], "t_s": c["t"], "razon": razon, "minimo": minimo,
                                        "falla": razon is not None and razon < minimo})
    return salida


def _tramos_cortos(m) -> list[float]:
    f = float(m.fps)
    return [round(p.cuadro_programa / f, 3) for p in m.video if p.tipo == "principal" and p.cuadros < 4]


def _brief(ref: str, final_s: float) -> dict | None:
    from evp.direccion import brief

    b = brief.cargar(ref)
    return {"objetivo_s": b["campos"]["duracion_s"]["valor"], "final_s": round(final_s, 3)} if b else None


def planos(m) -> int:
    """Planos visibles: piezas de video; dos piezas seguidas del mismo medio sin salto de origen son un solo plano."""
    f = float(m.fps)
    n, previa = 0, None
    for pz in m.video:
        seguido = (previa is not None and pz.medio_id == previa.medio_id and pz.escala == previa.escala
                   and abs(pz.desde_s - (previa.desde_s + previa.cuadros / f)) <= 1 / f + 1e-9)
        n += 0 if seguido else 1
        previa = pz
    return max(1, n)


def _ritmo(ref: str, m) -> dict | None:
    from evp.direccion import brief
    from evp.plantillas.catalogo import PLANTILLAS

    b = brief.cargar(ref)
    pl = PLANTILLAS.get((b or {}).get("campos", {}).get("plantilla", {}).get("valor", ""))
    if pl is None:
        return None
    return {"plantilla": pl.id, "asl_s": round(m.duracion_s / planos(m), 3), "rango": list(pl.asl_s)}


def _revisor(ref: str, render_id: str) -> dict:
    from evp.qa import revisor

    return revisor.estado(ref, render_id) or {}


def _privacidad(ref: str, lt) -> dict:
    from evp.qa import privacidad

    return privacidad.estado(ref, lt)


def _legal(ref: str, registro: dict) -> dict:
    from evp.qa import legal

    estados = tuple(registro.get("estados_cortes", ["aprobado"]))
    return legal.para_proyecto(ref, registro["version_linea_tiempo"], estados)


def _contexto_musica(registro: dict, cliente_id: str, fps: Fraction) -> dict:
    m = registro.get("musica")
    if not m:
        return {}
    uso = licencias.USO_DE_DESTINO.get(registro.get("destino", "redes"), "redes")
    return {"bombeo": {"aplica": True, "bombeos": m.get("bombeos", [])},
            "licencia_musica": licencias.estado(cliente_id, m["medio_id"], uso),
            "final_musica": {"aplica": m.get("final") == "natural", "desfase_s": m.get("final_desfase_s", 0.0),
                             "limite_s": round(float(1 / fps), 4)}}


def verificar(ref: str, render_id: str) -> dict:
    carpeta = _carpeta_render(ref, render_id)
    registro = almacen.leer_json(carpeta / "render.json")
    if registro.get("estado") != "completo":
        raise ErrorValidacion("RENDER_INCOMPLETO",
                              f"El render {render_id} no está completo ({registro.get('estado')}).")
    ruta = Path(registro["ruta"])
    p = proy.cargar(ref)
    lt = versiones.cargar_version(ref, registro["version_linea_tiempo"])
    duraciones, palabras = lt_ops._contexto(ref)
    resuelta = recalculo.resolver(lt, palabras, tuple(registro.get("estados_cortes", ["aprobado"])))
    tecnico, dur_v, dur_a = _tecnico(ruta)
    fps = Fraction(tecnico["fps"]) if tecnico["fps"] and tecnico["fps"] != "0/0" else Fraction(lt.fps.num, lt.fps.den)
    objetivo = config.CONFIG.loudness.get(registro.get("destino", "redes"), config.CONFIG.loudness["redes"])
    lo = _loudness_final(ruta)
    lo["objetivo"] = {"I": objetivo.integrado_lufs, "TP": objetivo.true_peak_dbtp}
    puntos = registro.get("transiciones_audio_s")
    if puntos is None:  # renders de la fase 1
        puntos = [s["inicio_edit_s"] for s in resuelta["segmentos"][1:]]
    con_room = bool(registro.get("room_tone", {}).get("parches"))
    from evp.render.ejecutar import construir_montaje

    m_render, _, _ = construir_montaje(ref, lt, tuple(registro.get("estados_cortes", ["aprobado"])))
    qa_imagen = _imagen_final(ruta, float(fps), registro, tecnico["ancho"], tecnico["alto"])
    qa_imagen["tramos_cortos"] = _tramos_cortos(m_render)
    resultado_clics, resultado_huecos, pcm_final = _audio_final(ruta, puntos, con_room)
    integridad = {"cuadros": _cuadros_decodificados(ruta), "cuadros_esperados": m_render.cuadros_totales,
                  "audio_s": round(len(pcm_final) / 48000, 3), "video_s": round(m_render.duracion_s, 3),
                  "limite_s": round(float(1 / fps), 4)}
    voz = _voz_intacta(ref, m_render, pcm_final)
    split = registro.get("montaje", {}).get("split", {})
    errores_lt = validacion.validar(lt, duraciones, palabras)
    consentimiento = "no_aplica" if not p.contiene_datos_salud else (
        "vigente" if proy.consentimiento_vigente(p) else "vencido")
    ctx = {"tecnico": tecnico, "loudness": lo,
           "sincronia": {"desfase_s": round(abs(dur_v - dur_a), 4), "limite_s": round(float(1 / fps), 4)},
           "clics": resultado_clics, "huecos": resultado_huecos,
           "split": {"aplica": split.get("total", 0) >= 3,
                     "porcentaje": round(100 * (split.get("j", 0) + split.get("l", 0)) / max(1, split.get("total", 0)),
                                         1)},
           **_contexto_musica(registro, p.cliente_id, fps),
           "graficos": registro.get("graficos"), "imagen": qa_imagen,
           "privacidad": _privacidad(ref, lt) if p.contiene_datos_salud else None,
           "revisor": _revisor(ref, render_id) if registro["modo"] == "master" else None,
           "legal": _legal(ref, registro),
           "cortes_fuera_de_palabras": not any(e.codigo == "CORTE_DENTRO_DE_PALABRA" for e in errores_lt),
           "aislamiento_sin_red": True, "medios_huella_vigente": not proy.medios_con_huella_cambiada(p),
           "consentimiento": consentimiento, "brief": _brief(ref, tecnico["duracion_s"]),
           "ritmo": _ritmo(ref, m_render), "integridad": integridad, "voz": voz}
    evaluacion = chequeos.evaluar(ctx)
    for ch in evaluacion["chequeos"]:
        if ch["id"] == "aislamiento_sin_red":
            ch["evidencia"] = "contenedor --network none; ffmpeg compilado con --disable-network"
    c = por_defecto()
    informe = {
        "tipo": "informe_verificacion", "esquema_version": "1.0.0", "render_id": render_id,
        "version_linea_tiempo": lt.version, "modo": registro["modo"], "destino": registro.get("destino", "redes"),
        "archivo": huellas.huella_archivo(ruta), "huellas_decodificadas": huellas.huellas_decodificadas(ruta),
        "tecnico": tecnico, "loudness": lo, "sincronia": ctx["sincronia"], "clics": ctx["clics"],
        "huecos": ctx["huecos"], "integridad": integridad, "voz": voz,
        "montaje": registro.get("montaje"), "legal": ctx["legal"], "imagen": qa_imagen,
        **evaluacion,
        "versiones": {"imagen_media": f"evp-media@{c.digest_esperado(config.IMAGEN_MEDIA)}", "ffmpeg": "9.0.2",
                      "whisper_cpp": "v1.9.4 (927cfce)", "evp": "0.1.0"},
        "creado": datetime.now(UTC).isoformat(timespec="seconds"),
    }
    ruta_json, ruta_md = carpeta / "verificacion.json", carpeta / "verificacion.md"
    with almacen.bloqueo(ruta_json), almacen.bloqueo(ruta_md):
        almacen.escribir_json_atomico(ruta_json, informe)
        almacen.escribir_bytes_atomico(ruta_md, a_markdown(informe).encode("utf-8"))
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("verificacion", render_id=render_id,
                                                              resultado=informe["veredicto"])
    return informe


def a_markdown(inf: dict) -> str:
    ok = inf["veredicto"] == "entregable"
    lineas = [f"# {'✅ Entregable' if ok else '⛔ No entregable'} — render {inf['render_id']} "
              f"(v{inf['version_linea_tiempo']}, {inf['modo']})", ""]
    if not ok:
        lineas += [f"**Motivos:** {', '.join(inf['motivos'])}", ""]
    lineas += ["| Chequeo | Resultado | Valor | Esperado |", "|---|---|---|---|"]
    for c in inf["chequeos"]:
        icono = {"pasa": "✅", "falla": "⛔", "no_aplica": "—", "pendiente": "⏳"}[c["resultado"]]
        lineas.append(f"| {c['nombre']} | {icono} | {c['valor']} | {c['esperado']} |")
    lo = inf["loudness"]
    sinc = inf["sincronia"]
    lineas += ["", f"- Loudness: {lo['integrado_lufs']} LUFS · true peak {lo['true_peak_dbtp']} dBTP · "
                   f"LRA {lo['lra']} LU",
               f"- Sincronía: {sinc['desfase_s'] * 1000:.1f} ms (límite {sinc['limite_s'] * 1000:.1f} ms)",
               f"- Archivo: `{inf['archivo']['sha256'][:16]}…` · {inf['archivo']['tamano_bytes'] / 1e6:.1f} MB",
               f"- Huellas decodificadas: video `{(inf['huellas_decodificadas']['video_sha256'] or '')[:16]}…`, "
               f"audio `{(inf['huellas_decodificadas']['audio_sha256'] or '')[:16]}…`",
               f"- Herramientas: {inf['versiones']['imagen_media'][:40]}… · FFmpeg {inf['versiones']['ffmpeg']}"]
    return "\n".join(lineas) + "\n"


def entregar(ref: str, render_id: str, confirmo: bool, plataformas: list[str] | None = None) -> dict:
    if not confirmo:
        raise ErrorValidacion("FALTA_CONFIRMACION",
                              "Entregar copia el video a la carpeta 04-entregas de Google Drive, es decir, lo "
                              "SUBE A LA NUBE. Repite con --confirmo si el usuario lo aprueba.")
    carpeta = _carpeta_render(ref, render_id)
    ruta_json = carpeta / "verificacion.json"
    if not ruta_json.exists():
        raise ErrorValidacion("SIN_VERIFICACION", "Primero verifica el render (`evp verificar`).")
    inf = almacen.leer_json(ruta_json)
    ruta = Path(inf["archivo"]["ruta"])
    if inf["veredicto"] != "entregable" or huellas.huella_archivo(ruta)["sha256"] != inf["archivo"]["sha256"]:
        raise ErrorValidacion("NO_ENTREGABLE", "Este render no es entregable (o cambió después de verificarse).")
    registro = almacen.leer_json(carpeta / "render.json")
    if registro["modo"] == "master":
        rv = _revisor(ref, render_id)
        serios = [h for h in rv.get("hallazgos", []) if h["severidad"] in ("alta", "media")]
        if not rv:
            raise ErrorValidacion("FALTA_REVISION_INDEPENDIENTE",
                                  "Antes de entregar un máster lo revisa un revisor independiente (constitución VII): "
                                  "`evp revisor paquete` + subagente «revisor-video» + `evp revisor registrar`.")
        if rv["veredicto"] == "corregir" or serios:
            raise ErrorValidacion("REVISION_CON_HALLAZGOS", "El revisor independiente pidió corregir: "
                                                            + "; ".join(f"cuadro {h['cuadro']} {h['regla']}"
                                                                        for h in serios[:5]))
    lg = _legal(ref, registro)
    if lg["estado"] == "falla":
        malos = [i["id"] for i in lg["items"] if i["resultado"] == "falla"]
        raise ErrorValidacion("NO_ENTREGABLE_LEGAL", f"Hay riesgos legales sin resolver: {', '.join(malos)}. "
                                                     "Corrígelos o, si un abogado lo revisó, acéptalos con nota "
                                                     "(`evp legal confirmar --acepto-riesgo`).", {"legal": lg})
    if lg["estado"] == "pendiente":
        pendientes = [i["id"] for i in lg["items"] if i["resultado"] == "pendiente"]
        raise ErrorValidacion("CHECKLIST_LEGAL_PENDIENTE", "Faltan confirmaciones del usuario antes de entregar: "
                                                           f"{', '.join(pendientes)} (`evp legal revisar`).",
                              {"legal": lg})
    from evp.direccion import puertas

    faltan = puertas.faltantes(ref, render_id)
    if faltan:
        raise ErrorValidacion("PUERTAS_PENDIENTES", "Faltan aprobaciones del usuario (constitución VII: el silencio no "
                                                    "es aprobación): " + "; ".join(faltan) + ". Mira `evp puerta "
                                                    "estado` y aprueba solo lo que el usuario apruebe.",
                              {"puertas": faltan})
    versiones_ok: dict[str, Path] = {}
    if plataformas:  # fase 8: solo versiones YA exportadas y verificadas, sin cambios desde entonces
        from evp.entrega import plataformas as mod_plat

        exportes = mod_plat.cargar(ref, render_id)
        for nombre in plataformas:
            e = exportes.get(nombre)
            if e is None:
                raise ErrorValidacion("EXPORTE_FALTANTE", f"No hay versión verificada para «{nombre}»: primero "
                                                          "`evp exportar plataformas`.")
            archivo = carpeta / e["archivo"]
            if not archivo.exists() or huellas.huella_archivo(archivo)["sha256"] != e["sha256"]:
                raise ErrorValidacion("EXPORTE_CAMBIO", f"La versión para «{nombre}» cambió después de "
                                                        "verificarla: expórtala de nuevo.")
            versiones_ok[nombre] = archivo
    p = proy.cargar(ref)
    cliente = cargar_cliente(p.cliente_id)
    sufijo = "-PENDIENTE-REVISION-LEGAL" if lg["pendiente_revision_legal"] else ""
    destino = cliente.carpeta_medios / "04-entregas" / f"{p.id}-{render_id}{sufijo}.mp4"
    destino.parent.mkdir(exist_ok=True)
    shutil.copy2(ruta, destino)
    destinos_plat = {}
    for nombre, archivo in versiones_ok.items():
        d = cliente.carpeta_medios / "04-entregas" / f"{p.id}-{render_id}-{nombre}{sufijo}.mp4"
        shutil.copy2(archivo, d)
        destinos_plat[nombre] = str(d)
    fecha = datetime.now(UTC).isoformat(timespec="seconds")
    constancia = {"render_id": render_id, "destino": str(destino), "fecha": fecha,
                  "aprobado_por": "usuario (evp entregar --confirmo)", "sha256": inf["archivo"]["sha256"],
                  "pendiente_revision_legal": lg["pendiente_revision_legal"],
                  "puertas": {k: v.get("fecha") for k, v in puertas.cargar(ref).items()},
                  "plataformas": destinos_plat,
                  "sintetico": [m.id[:12] for m in p.medios if m.sintetico]}
    with almacen.bloqueo(carpeta / "entregado.json"):
        almacen.escribir_json_atomico(carpeta / "entregado.json", constancia)
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        p.aprobaciones.append({"tipo": "entrega", "render_id": render_id, "fecha": fecha})
        proy.guardar(p)
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("entrega", render_id=render_id)
    return {**constancia, "resumen_es": f"✅ Entregado en Drive: 04-entregas/{destino.name}"}


# --- CLI ---------------------------------------------------------------------------------------
def cli_verificar(args) -> dict:
    inf = verificar(args.proyecto, args.render)
    return {**inf, "resumen_es": a_markdown(inf)}


def cli_entregar(args) -> dict:
    plataformas = [x.strip() for x in args.plataformas.split(",") if x.strip()] if args.plataformas else None
    return entregar(args.proyecto, args.render, args.confirmo, plataformas)

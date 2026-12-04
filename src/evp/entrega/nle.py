"""Exportar la línea de tiempo a Premiere, DaVinci Resolve y Final Cut (FR-806/807), sin dependencias nuevas.

Se parte del MISMO montaje del render (versión de la línea de tiempo del máster) y se escribe:
- **OTIO** (OpenTimelineIO, JSON): V1 = tramos del corte principal; V2 = B-roll; A1 = voz al sample (con J/L); A2 =
  música editada; marcadores con los gráficos.
- **FCPXML 1.10** (Final Cut y DaVinci): un `gap` de programa con clips conectados por carriles (V1=1, V2=2, A1=-1,
  A2=-2), tiempos racionales exactos (`1001/30000s` en video, `/48000s` en audio) y marcadores.
- **EDL CMX3600** (Premiere y DaVinci): la imagen del programa aplanada (lo que se ve) y la voz en A, a cuadro.
Además se copia el `.srt`. Los medios apuntan a la copia de trabajo cuando existe (VFR/HDR normalizados: sus tiempos son
los del editor) o al original. Todo lo sintético va anotado.
"""

from __future__ import annotations

import json
import shutil
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy

SR = 48000


# --- Representación intermedia (pura) ---------------------------------------------------------------
def _ruta_medio(ref: str, medio) -> Path:
    base = proy.carpeta(ref) / "ingesta" / medio.id
    if "copia_trabajo" in medio.derivados and (base / medio.derivados["copia_trabajo"]).exists():
        return base / medio.derivados["copia_trabajo"]
    return Path(medio.ruta_origen)


def linea(ref: str, render_id: str) -> dict:
    """Todo lo que un editor necesita, en cuadros del programa (video) y samples (audio)."""
    from evp.audio.musica import mapa_programa
    from evp.graficos import render as graf
    from evp.render.ejecutar import construir_montaje

    carpeta = proy.carpeta(ref) / "renders" / render_id
    if not (carpeta / "render.json").exists():
        raise ErrorValidacion("RENDER_NO_EXISTE", f"No existe el render {render_id}.")
    registro = almacen.leer_json(carpeta / "render.json")
    if registro.get("estado") != "completo":
        raise ErrorValidacion("RENDER_INCOMPLETO", "El render no está completo.")
    lt = versiones.cargar_version(ref, registro["version_linea_tiempo"])
    estados = tuple(registro.get("estados_cortes", ["aprobado"]))
    musica = registro.get("musica")
    m, _, palabras = construir_montaje(ref, lt, estados, (musica or {}).get("beats_programa"))
    p = proy.cargar(ref)
    medios = {x.id: x for x in p.medios}
    fps = Fraction(m.fps.numerator, m.fps.denominator)
    usados = {pz.medio_id for pz in m.video} | {pz.medio_id for pz in m.audio}
    if musica:
        usados.add(musica["medio_id"])
    tabla = {}
    for mid in sorted(usados):
        md = medios[mid]
        v = md.datos_tecnicos.video if md.datos_tecnicos else None
        tabla[mid] = {"nombre": md.nombre_original, "ruta": str(_ruta_medio(ref, md)),
                      "duracion_s": md.datos_tecnicos.duracion_s if md.datos_tecnicos else 0.0,
                      "tiene_video": v is not None, "tiene_audio": bool(md.datos_tecnicos and md.datos_tecnicos.audio),
                      "sintetico": bool(md.sintetico)}
    v1 = [{"medio": t.medio_id, "origen": t.cuadro_origen, "cuadros": t.cuadros, "programa": t.cuadro_programa}
          for t in m.tramos]
    v2 = [{"medio": pz.medio_id, "origen": round(pz.desde_s * fps), "cuadros": pz.cuadros,
           "programa": pz.cuadro_programa} for pz in m.video if pz.tipo == "broll"]
    plano = [{"medio": pz.medio_id, "origen": round(pz.desde_s * fps), "cuadros": pz.cuadros,
              "programa": pz.cuadro_programa} for pz in m.video]
    a1 = [{"medio": pz.medio_id, "origen": pz.desde_muestra, "muestras": pz.hasta_muestra - pz.desde_muestra,
           "programa": pz.programa_muestra} for pz in m.audio if pz.hasta_muestra > pz.desde_muestra]
    a2 = []
    if musica:
        for a, b, prog in mapa_programa(musica):
            a2.append({"medio": musica["medio_id"], "origen": round(a * SR), "muestras": round((b - a) * SR),
                       "programa": round(prog * SR)})
    marcadores = []
    if lt.graficos:
        per = graf.personalidad(lt, None, None)
        spec, _, _ = graf.construir_especificacion(lt, m, palabras, per)
        for el in spec.elementos:
            if el.tipo == "subtitulo":
                continue
            partes = el.datos.get("lineas") or [el.datos.get(k) for k in ("nombre", "cargo", "texto_final",
                                                                          "etiqueta")]
            texto = " · ".join(str(x) for x in partes if x)
            marcadores.append({"programa": round(el.inicio_s * fps), "cuadros": max(1, round((el.fin_s - el.inicio_s)
                                                                                           * fps)),
                               "texto": f"{el.tipo}: {texto}"[:250]})
    notas = []
    if lt.reencuadre.activo:
        notas.append("Reencuadre vertical del editor: la exportación lleva el cuadro completo; reencuadra en el NLE.")
    if lt.punch_in.activo:
        notas.append("Punch-in del editor: escalas no incluidas; revísalas en el NLE.")
    if any(x["sintetico"] for x in tabla.values()):
        notas.append("Incluye medios SINTÉTICOS (voz o lienzo generados con IA): se declaran al publicar.")
    return {"proyecto": ref, "render": render_id, "version_lt": lt.version, "fps": fps,
            "ancho": lt.resolucion.ancho, "alto": lt.resolucion.alto, "cuadros": m.cuadros_totales,
            "muestras": m.muestras_totales, "medios": tabla, "v1": v1, "v2": v2, "plano": plano, "a1": a1, "a2": a2,
            "marcadores": marcadores, "notas": notas, "srt": carpeta / "subtitulos.srt"}


# --- OTIO -------------------------------------------------------------------------------------------
def _rt(valor: float, tasa: float) -> dict:
    return {"OTIO_SCHEMA": "RationalTime.1", "rate": float(tasa), "value": float(valor)}


def _rango(inicio: float, dur: float, tasa: float) -> dict:
    return {"OTIO_SCHEMA": "TimeRange.1", "start_time": _rt(inicio, tasa), "duration": _rt(dur, tasa)}


def _base(esquema: str, nombre: str = "") -> dict:
    return {"OTIO_SCHEMA": esquema, "metadata": {}, "name": nombre, "effects": [], "markers": [], "enabled": True}


def _pista(nombre: str, tipo: str, eventos: list[dict], medios: dict, tasa: float, largo: str) -> dict:
    hijos, cursor = [], 0
    for e in sorted(eventos, key=lambda x: x["programa"]):
        if e["programa"] > cursor:
            hijos.append({**_base("Gap.1"), "source_range": _rango(0, e["programa"] - cursor, tasa)})
        md = medios[e["medio"]]
        ref = {"OTIO_SCHEMA": "ExternalReference.1", "metadata": {}, "name": md["nombre"],
               "available_range": _rango(0, md["duracion_s"] * tasa, tasa), "available_image_bounds": None,
               "target_url": Path(md["ruta"]).as_uri()}
        hijos.append({**_base("Clip.2", md["nombre"]), "source_range": _rango(e["origen"], e[largo], tasa),
                      "media_references": {"DEFAULT_MEDIA": ref}, "active_media_reference_key": "DEFAULT_MEDIA",
                      "metadata": {"evp": {"medio": e["medio"][:12], "sintetico": md["sintetico"]}}})
        cursor = e["programa"] + e[largo]
    return {**_base("Track.1", nombre), "source_range": None, "children": hijos, "kind": tipo}


def a_otio(d: dict) -> dict:
    tasa = float(d["fps"])
    v1 = _pista("V1", "Video", d["v1"], d["medios"], tasa, "cuadros")
    v1["markers"] = [{"OTIO_SCHEMA": "Marker.2", "metadata": {}, "name": x["texto"], "color": "RED", "comment": "",
                      "marked_range": _rango(x["programa"], x["cuadros"], tasa)} for x in d["marcadores"]]
    pistas = [v1, _pista("V2 (B-roll)", "Video", d["v2"], d["medios"], tasa, "cuadros"),
              _pista("A1 (voz)", "Audio", d["a1"], d["medios"], SR, "muestras")]
    if d["a2"]:
        pistas.append(_pista("A2 (música)", "Audio", d["a2"], d["medios"], SR, "muestras"))
    return {"OTIO_SCHEMA": "Timeline.1", "metadata": {"evp": {"proyecto": d["proyecto"], "render": d["render"],
                                                              "version_linea_tiempo": d["version_lt"],
                                                              "notas": d["notas"]}},
            "name": f"{d['proyecto']} — {d['render']}", "global_start_time": None,
            "tracks": {**_base("Stack.1", "tracks"), "source_range": None, "children": pistas}}


# --- FCPXML -----------------------------------------------------------------------------------------
def _t(n: int, base: Fraction) -> str:
    """n unidades de `base` segundos → tiempo racional de FCPXML («1001/30000s», «0s»)."""
    x = Fraction(n) * base
    return "0s" if x == 0 else (f"{x.numerator}s" if x.denominator == 1 else f"{x.numerator}/{x.denominator}s")


def a_fcpxml(d: dict) -> bytes:
    cuadro = 1 / d["fps"]
    muestra = Fraction(1, SR)
    raiz = ET.Element("fcpxml", version="1.10")
    recursos = ET.SubElement(raiz, "resources")
    ET.SubElement(recursos, "format", id="r0", frameDuration=_t(1, cuadro), width=str(d["ancho"]),
                  height=str(d["alto"]), colorSpace="1-1-1 (Rec. 709)")
    ids = {}
    for i, (mid, md) in enumerate(d["medios"].items(), 1):
        ids[mid] = f"a{i}"
        a = ET.SubElement(recursos, "asset", id=f"a{i}", name=md["nombre"], uid=mid[:32], start="0s",
                          duration=_t(round(md["duracion_s"] * SR), muestra),
                          hasVideo="1" if md["tiene_video"] else "0", hasAudio="1" if md["tiene_audio"] else "0",
                          audioSources="1", audioChannels="2", audioRate="48000",
                          **({"format": "r0"} if md["tiene_video"] else {}))
        ET.SubElement(a, "media-rep", kind="original-media", src=Path(md["ruta"]).as_uri())
    biblioteca = ET.SubElement(raiz, "library")
    evento = ET.SubElement(biblioteca, "event", name="Editor de Videos Pro")
    proyecto = ET.SubElement(evento, "project", name=f"{d['proyecto']} — {d['render']}")
    secuencia = ET.SubElement(proyecto, "sequence", format="r0", duration=_t(d["cuadros"], cuadro), tcStart="0s",
                              tcFormat="NDF", audioLayout="stereo", audioRate="48k")
    espina = ET.SubElement(secuencia, "spine")
    gap = ET.SubElement(espina, "gap", name="Programa", offset="0s", start="0s", duration=_t(d["cuadros"], cuadro))
    for carril, eventos, base, largo, habilitar in ((1, d["v1"], cuadro, "cuadros", "video"),
                                                    (2, d["v2"], cuadro, "cuadros", "video"),
                                                    (-1, d["a1"], muestra, "muestras", "audio"),
                                                    (-2, d["a2"], muestra, "muestras", "audio")):
        for e in eventos:
            ET.SubElement(gap, "asset-clip", ref=ids[e["medio"]], lane=str(carril), offset=_t(e["programa"], base),
                          start=_t(e["origen"], base), duration=_t(e[largo], base), srcEnable=habilitar,
                          name=d["medios"][e["medio"]]["nombre"])
    for x in d["marcadores"]:
        ET.SubElement(gap, "marker", start=_t(x["programa"], cuadro), duration=_t(x["cuadros"], cuadro),
                      value=x["texto"])
    for n in d["notas"]:
        ET.SubElement(gap, "marker", start="0s", duration=_t(1, cuadro), value=f"NOTA: {n}")
    ET.indent(raiz)
    return b'<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE fcpxml>\n' + ET.tostring(raiz, encoding="utf-8")


# --- EDL CMX3600 ------------------------------------------------------------------------------------
def tc(cuadros: int, nominal: int) -> str:
    s, f = divmod(int(cuadros), nominal)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}:{f:02d}"


def a_edl(d: dict) -> str:
    nominal = round(float(d["fps"]))
    lineas = [f"TITLE: {d['proyecto']} {d['render']}"[:70], "FCM: NON-DROP FRAME", ""]
    n = 0

    def evento(e: dict, canal: str, dur: int, programa: int, origen: int) -> None:
        nonlocal n
        n += 1
        md = d["medios"][e["medio"]]
        lineas.append(f"{n:03d}  AX       {canal:<5} C        {tc(origen, nominal)} {tc(origen + dur, nominal)} "
                      f"{tc(programa, nominal)} {tc(programa + dur, nominal)}")
        lineas.append(f"* FROM CLIP NAME: {md['nombre']}")
        lineas.append(f"* SOURCE FILE: {md['ruta']}")
        if md["sintetico"]:
            lineas.append("* SINTETICO: generado con IA (declarar al publicar)")
        lineas.append("")

    for e in d["plano"]:
        evento(e, "V", e["cuadros"], e["programa"], e["origen"])
    f = float(d["fps"])
    for e in d["a1"]:
        ini, fin = round(e["programa"] / SR * f), round((e["programa"] + e["muestras"]) / SR * f)
        if fin > ini:
            evento(e, "AA", fin - ini, ini, round(e["origen"] / SR * f))
    for nota in d["notas"]:
        lineas.append(f"* NOTA: {nota}")
    if float(d["fps"]) != nominal:
        lineas.append(f"* NOTA: {float(d['fps']):.3f} fps con timecode non-drop de {nominal} cuadros.")
    return "\n".join(lineas).rstrip() + "\n"


# --- Orquestación -----------------------------------------------------------------------------------
FORMATOS = ("otio", "fcpxml", "edl")


def exportar(ref: str, render_id: str, formatos: list[str] | None = None) -> dict:
    formatos = formatos or list(FORMATOS)
    malos = [x for x in formatos if x not in FORMATOS]
    if malos:
        raise ErrorValidacion("FORMATO_NLE_INVALIDO", f"Formatos: {', '.join(FORMATOS)}.")
    d = linea(ref, render_id)
    carpeta = proy.carpeta(ref) / "renders" / render_id / "nle"
    carpeta.mkdir(exist_ok=True)
    nombre = Path(ref).name
    archivos = {}
    if "otio" in formatos:
        archivos["otio"] = carpeta / f"{nombre}.otio"
        contenido = json.dumps(a_otio(d), ensure_ascii=False, indent=2).encode("utf-8")
        with almacen.bloqueo(archivos["otio"]):
            almacen.escribir_bytes_atomico(archivos["otio"], contenido)
    if "fcpxml" in formatos:
        archivos["fcpxml"] = carpeta / f"{nombre}.fcpxml"
        with almacen.bloqueo(archivos["fcpxml"]):
            almacen.escribir_bytes_atomico(archivos["fcpxml"], a_fcpxml(d))
    if "edl" in formatos:
        archivos["edl"] = carpeta / f"{nombre}.edl"
        with almacen.bloqueo(archivos["edl"]):
            almacen.escribir_bytes_atomico(archivos["edl"], a_edl(d).encode("utf-8"))
    if d["srt"].exists():
        archivos["srt"] = carpeta / f"{nombre}.srt"
        shutil.copy2(d["srt"], archivos["srt"])
    return {"carpeta": str(carpeta), "archivos": {k: str(v) for k, v in archivos.items()},
            "eventos": {"v1": len(d["v1"]), "v2": len(d["v2"]), "a1": len(d["a1"]), "a2": len(d["a2"]),
                        "marcadores": len(d["marcadores"])}, "notas": d["notas"]}


def cli_nle(args) -> dict:
    formatos = [x.strip() for x in args.formatos.split(",")] if args.formatos else None
    r = exportar(args.proyecto, args.render, formatos)
    e = r["eventos"]
    return {**r, "resumen_es": f"🎞️ Línea de tiempo exportada para Premiere, DaVinci y Final Cut en {r['carpeta']}: "
                               f"{e['v1']} tramos en V1, {e['v2']} B-roll en V2, {e['a1']} piezas de voz en A1"
                               + (f", {e['a2']} de música en A2" if e["a2"] else "")
                               + f" y {e['marcadores']} marcadores de gráficos."}

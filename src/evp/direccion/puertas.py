"""Las cuatro puertas de aprobación (constitución VII; FR-504/505/506, research R502).

brief → storyboard → primer_corte → master, EN CADENA: cada una exige la anterior vigente. Cada aprobación queda atada
a la huella de lo que se aprobó y a la nota del usuario (sus palabras). Un cambio posterior la deja «caducada».
El agente nunca aprueba por su cuenta: `aprobar` se ejecuta SOLO cuando el usuario lo dice en la conversación.
"""

from __future__ import annotations

from datetime import UTC, datetime

from evp.direccion import brief as mod_brief
from evp.direccion import carpeta
from evp.direccion import storyboard as mod_sb
from evp.errores import ErrorValidacion
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.seguridad.registro import Registro

PUERTAS = ("brief", "storyboard", "primer_corte", "master")
NOMBRE = {"brief": "brief (puerta 1)", "storyboard": "storyboard (puerta 2)", "primer_corte": "primer corte (puerta 3)",
          "master": "máster (puerta 4)"}


def _ruta(ref: str):
    return carpeta(ref) / "puertas.json"


def cargar(ref: str) -> dict:
    r = _ruta(ref)
    return almacen.leer_json(r) if r.exists() else {}


def huella_edicion(lt) -> str:
    """El CORTE: clips, cortes aprobados (bordes y split) e inserciones. Gráficos y mezcla no cuentan."""
    video = lt.pista_video()
    clips = [{"medio": c.medio_id, "entrada": c.entrada_s, "salida": c.salida_s, "orden": c.orden}
             for c in (video.clips if video else [])]
    cortes = sorted(([c.clip_id, c.inicio_ajustado_s, c.fin_ajustado_s, c.inicio_audio_s, c.fin_audio_s, c.split_s]
                     for c in lt.cortes if c.estado == "aprobado"), key=lambda x: (x[0], x[1]))
    inserciones = [i.model_dump(mode="json", exclude={"origen", "bloqueado"}) for i in lt.inserciones]
    return almacen.sha256_de_json({"clips": clips, "cortes": cortes, "inserciones": inserciones})


def _render(ref: str, render_id: str) -> dict:
    ruta = proy.carpeta(ref) / "renders" / render_id / "render.json"
    if not ruta.exists():
        raise ErrorValidacion("RENDER_NO_EXISTE", f"No existe el render {render_id}.")
    registro = almacen.leer_json(ruta)
    if registro.get("estado") != "completo":
        raise ErrorValidacion("RENDER_NO_EXISTE", f"El render {render_id} no está completo.")
    return registro


def _verificacion(ref: str, render_id: str) -> dict | None:
    ruta = proy.carpeta(ref) / "renders" / render_id / "verificacion.json"
    return almacen.leer_json(ruta) if ruta.exists() else None


def _lt_de(ref: str, version: int):
    from evp.linea_tiempo import versiones

    return versiones.cargar_version(ref, version)


def estado(ref: str, render_id: str | None = None) -> dict:
    """{puerta: {estado: pendiente|vigente|caducada, motivo, ...aprobación}}. Con `render_id`, el primer corte y el
    máster se evalúan para ESE render (lo que se va a entregar)."""
    from evp.linea_tiempo import versiones

    ap = cargar(ref)
    salida: dict[str, dict] = {}
    anterior_ok = True

    def poner(puerta: str, ok: bool | None, motivo: str = "") -> None:
        nonlocal anterior_ok
        if puerta not in ap:
            salida[puerta] = {"estado": "pendiente", "motivo": "sin aprobar"}
            anterior_ok = False
            return
        if not anterior_ok:
            ok, motivo = False, "la puerta anterior no está vigente"
        salida[puerta] = {**ap[puerta], "estado": "vigente" if ok else "caducada", "motivo": motivo}
        anterior_ok = anterior_ok and bool(ok)

    b = mod_brief.cargar(ref)
    if "brief" in ap:
        if b is None or mod_brief.huella(b) != ap["brief"]["huella"]:
            poner("brief", False, "el brief cambió después de aprobarlo")
        elif mod_brief.pendientes(b):
            poner("brief", False, "hay campos inferidos sin confirmar")
        else:
            poner("brief", True)
    else:
        poner("brief", None)
    sb = mod_sb.cargar(ref)
    if "storyboard" in ap:
        ok = sb is not None and mod_sb.huella(sb) == ap["storyboard"]["huella"] and b is not None \
            and sb["brief_huella"] == b["huella"]
        poner("storyboard", ok, "" if ok else "el storyboard (o su brief) cambió después de aprobarlo")
    else:
        poner("storyboard", None)
    registro = None
    if render_id:
        try:
            registro = _render(ref, render_id)
        except ErrorValidacion:
            registro = None
    lt = _lt_de(ref, registro["version_linea_tiempo"]) if registro else versiones.actual(ref)
    if "primer_corte" in ap:
        ok = huella_edicion(lt) == ap["primer_corte"]["huella"]
        poner("primer_corte", ok, "" if ok else "el corte cambió después de aprobarlo")
    else:
        poner("primer_corte", None)
    if "master" in ap:
        m = ap["master"]
        v = _verificacion(ref, m["render_id"])
        ok, motivo = True, ""
        if render_id and m["render_id"] != render_id:
            ok, motivo = False, f"el máster aprobado es {m['render_id']}, no {render_id}"
        elif v is None or v.get("archivo", {}).get("sha256") != m["huella"]:
            ok, motivo = False, "el archivo del máster cambió después de aprobarlo"
        poner("master", ok, motivo)
    else:
        poner("master", None)
    return salida


def faltantes(ref: str, render_id: str) -> list[str]:
    e = estado(ref, render_id)
    return [f"{NOMBRE[p]}: {e[p]['estado']} ({e[p]['motivo']})" for p in PUERTAS if e[p]["estado"] != "vigente"]


def _exigir_anterior(ref: str, puerta: str, render_id: str | None = None) -> None:
    i = PUERTAS.index(puerta)
    if i == 0:
        return
    previa = PUERTAS[i - 1]
    e = estado(ref, render_id)[previa]
    if e["estado"] != "vigente":
        raise ErrorValidacion("PUERTA_ANTERIOR_NO_VIGENTE", f"Antes hay que aprobar el {NOMBRE[previa]} "
                                                            f"({e['estado']}: {e['motivo']}).")


def _decisiones_master(registro: dict) -> dict:
    g = registro.get("graficos") or {}
    decidi = [f"Personalidad de motion: {g['personalidad']}" if g.get("personalidad") else "Sin gráficos",
              f"Loudness al destino «{registro.get('destino')}»"]
    if (g.get("velo_contraste") or {}).get("velos"):
        decidi.append(f"Velo de contraste en {len(g['velo_contraste']['velos'])} texto(s) que no se leían")
    if registro.get("musica"):
        decidi.append(f"Música editada a la imagen ({registro['musica'].get('bpm', 0):.0f} BPM) con ducking")
    rt = registro.get("room_tone") or {}
    if rt.get("parches"):
        decidi.append(f"Room tone en {rt['parches']} corte(s)")
    return {"pediste": [f"Máster {registro['id']} ({registro['modo']})"], "decidi_yo": decidi}


def aprobar(ref: str, puerta: str, nota: str, render_id: str | None = None) -> dict:
    if puerta not in PUERTAS:
        raise ErrorValidacion("PUERTA_INVALIDA", f"Puertas: {', '.join(PUERTAS)}.")
    if not (nota or "").strip() or len(nota.strip()) < 3:
        raise ErrorValidacion("FALTA_NOTA", "Aprobar exige --nota con lo que dijo el usuario (constitución VII: el "
                                            "silencio no es aprobación).")
    from evp.linea_tiempo import versiones

    datos: dict = {"por": "usuario", "nota": nota.strip()[:500],
                   "fecha": datetime.now(UTC).isoformat(timespec="seconds")}
    if puerta == "brief":
        b = mod_brief.cargar(ref)
        if b is None:
            raise ErrorValidacion("SIN_BRIEF", "Este proyecto aún no tiene brief (`evp brief guardar`).")
        faltan = mod_brief.pendientes(b)
        if faltan:
            raise ErrorValidacion("BRIEF_CON_INFERIDOS", "El brief tiene campos inferidos sin confirmar: "
                                                         f"{', '.join(mod_brief.CAMPOS[k][0] for k in faltan)}.")
        datos.update(huella=mod_brief.huella(b), resumen=mod_brief.decisiones(b))
    elif puerta == "storyboard":
        _exigir_anterior(ref, puerta)
        sb = mod_sb.cargar(ref)
        if sb is None:
            raise ErrorValidacion("SIN_STORYBOARD", "Primero guarda el storyboard (`evp storyboard guardar`).")
        mod_sb.validar(ref, {k: v for k, v in sb.items() if k != "huella"})
        datos.update(huella=mod_sb.huella(sb), resumen=mod_sb.decisiones(sb, mod_brief.cargar(ref)))
    else:
        if not render_id:
            raise ErrorValidacion("FALTA_RENDER", f"El {NOMBRE[puerta]} se aprueba sobre un render: usa --render.")
        registro = _render(ref, render_id)
        if puerta == "primer_corte":
            _exigir_anterior(ref, puerta)
            h = huella_edicion(_lt_de(ref, registro["version_linea_tiempo"]))
            if h != huella_edicion(versiones.actual(ref)):
                raise ErrorValidacion("RENDER_DE_OTRO_CORTE", f"El render {render_id} no muestra el corte actual: "
                                                              "renderiza de nuevo antes de aprobar.")
            from evp import edicion

            try:
                prop = edicion.cargar_propuesta(ref)
                resumen = {"pediste": [prop["lo_que_pediste"]], "decidi_yo": list(prop["decisiones_implicitas"])}
            except ErrorValidacion:
                resumen = {"pediste": ["Corte hecho a mano"], "decidi_yo": []}
            datos.update(huella=h, render_id=render_id, version_linea_tiempo=registro["version_linea_tiempo"],
                         resumen=resumen)
        else:
            _exigir_anterior(ref, puerta, render_id)
            if registro["modo"] != "master":
                raise ErrorValidacion("RENDER_NO_ES_MASTER", f"El render {render_id} es una previsualización: el "
                                                             "máster se aprueba sobre un render --modo master.")
            v = _verificacion(ref, render_id)
            if v is None or v.get("veredicto") != "entregable":
                raise ErrorValidacion("RENDER_NO_VERIFICADO", f"El render {render_id} no está verificado como "
                                                              "entregable (`evp verificar`).")
            datos.update(huella=v["archivo"]["sha256"], render_id=render_id, resumen=_decisiones_master(registro))
    ruta = _ruta(ref)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with almacen.bloqueo(ruta):
        ap = cargar(ref)
        ap[puerta] = datos
        almacen.escribir_json_atomico(ruta, ap)
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("puerta_aprobada", estado=puerta,
                                                              render_id=render_id or "")
    return datos


# --- CLI ---------------------------------------------------------------------------------------
ICONO = {"vigente": "✅", "caducada": "⚠️", "pendiente": "⏳"}


def cli_estado(args) -> dict:
    e = estado(args.proyecto, getattr(args, "render", None))
    lineas = [f"{ICONO[e[p]['estado']]} {NOMBRE[p]}: {e[p]['estado']}" + (f" — {e[p]['motivo']}" if e[p]["estado"]
                                                                          != "vigente" else "") for p in PUERTAS]
    return {"puertas": e, "resumen_es": "\n".join(lineas)}


def cli_aprobar(args) -> dict:
    d = aprobar(args.proyecto, args.puerta, args.nota, args.render)
    r = d.get("resumen") or {}
    texto = [f"✅ {NOMBRE[args.puerta].capitalize()} aprobado por el usuario.", "**Lo que pediste:**",
             *(f"• {x}" for x in r.get("pediste", [])), "**Lo que decidí yo:**",
             *(f"• {x}" for x in r.get("decidi_yo", []) or ["—"])]
    return {"aprobacion": d, "resumen_es": "\n".join(texto)}

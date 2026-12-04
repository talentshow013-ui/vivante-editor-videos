"""`evp crear explicativo` (FR-706): guion → voz local → lienzo de marca → ingesta segura → transcripción → línea de
tiempo. Desde ahí el proyecto es uno normal: subtítulos, rótulos, títulos, cifras, B-roll con licencia, música,
puertas, verificación y entrega. Todo lo sintético queda declarado en el medio y en el checklist legal.
"""

from __future__ import annotations

from pathlib import Path

from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.ingesta import importar_generado
from evp.linea_tiempo import versiones
from evp.proyecto import proyecto as proy
from evp.voz import generar, inteligibilidad, lienzo
from evp.voz import texto as tx

WER_MAXIMO = 0.15
COLA_MAXIMA_S = 3.0     # lo que puede sobrar después de la voz: la placa de cierre (lo ideal, 1,5–2,5 s)


def _formato_por_defecto(ref: str) -> str:
    from evp.direccion import brief
    from evp.proyecto.perfil import cargar_perfil

    b = brief.cargar(ref)
    formatos = ((b or {}).get("campos", {}).get("formatos") or {}).get("valor") or []
    if formatos:
        return formatos[0]
    perfil = cargar_perfil(proy.cargar(ref).cliente_id)
    return perfil.formatos[0] if perfil and perfil.formatos else "16:9"


def _color_de_marca(ref: str) -> str | None:
    from evp.proyecto.perfil import cargar_perfil

    perfil = cargar_perfil(proy.cargar(ref).cliente_id)
    return perfil.colores[0].hex if perfil and perfil.colores else None


def _duracion_del_brief(ref: str) -> float | None:
    from evp.direccion import brief

    b = brief.cargar(ref)
    return ((b or {}).get("campos", {}).get("duracion_s") or {}).get("valor")


def avisos_duracion(voz_s: float, objetivo: float | None) -> list[dict]:
    """La voz debe llenar el video: si sobra más de 3 s, la cola queda muerta (revisor r0001: 3,3 s con un título
    congelado). Si falta, hay que acortar el guion."""
    if not objetivo:
        return []
    if objetivo + 1e-6 < voz_s:
        return [{"codigo": "GUION_MAS_LARGO_QUE_EL_OBJETIVO",
                 "mensaje_es": f"La voz dura {voz_s:.1f} s y el objetivo es {objetivo:g} s: acorta el guion."}]
    if objetivo - voz_s > COLA_MAXIMA_S + 1e-6:
        return [{"codigo": "GUION_CORTO_PARA_EL_OBJETIVO",
                 "mensaje_es": f"La voz dura {voz_s:.1f} s y el video {objetivo:g} s: sobran {objetivo - voz_s:.1f} s. "
                               "Alarga el guion: lo ideal es que la voz termine 1,5–2,5 s antes, para el cierre."}]
    return []


def explicativo(ref: str, guion: str, estilo: str = "natural", formato: str | None = None,
                semilla: int | None = None, duracion_s: float | None = None) -> dict:
    from evp.transcripcion import cargar, transcribir

    if versiones.existe(ref):
        raise ErrorValidacion("LT_EXISTE", "Este proyecto ya tiene línea de tiempo: crea el explicativo en un proyecto "
                                           "nuevo (así no se mezcla con material grabado).")
    formato = formato or _formato_por_defecto(ref)
    voz = generar.generar(ref, guion, estilo, semilla)
    narracion = Path(voz["ruta"])
    objetivo = duracion_s or _duracion_del_brief(ref)
    avisos_tiempo = avisos_duracion(voz["duracion_s"], objetivo)
    if objetivo and objetivo + 1e-6 >= voz["duracion_s"]:   # el espacio que sobra queda para el cierre de marca
        narracion = generar.alargar(narracion, float(objetivo), voz["semilla"])
    ruta, datos_lienzo = lienzo.crear(ref, narracion, formato, _color_de_marca(ref))
    sintetico = {"tipo": "voz+lienzo", "voz": {k: voz[k] for k in ("modelo", "revisiones", "marca_de_agua", "semilla",
                                                                    "estilo", "huella")},
                 "imagen": datos_lienzo["descripcion"], "declarar": "voz sintética: se declara como generada con IA"}
    r = importar_generado(ref, ruta, sintetico)
    medio = r["medio"]["id"]
    transcribir(ref, medio)
    lt = lt_ops.crear(ref, [medio])
    oido = " ".join(w.texto for w in cargar(ref, medio).palabras)
    error = inteligibilidad.wer(" ".join(f.texto for f in tx.frases(guion)), oido)
    avisos = list(voz.get("_advertencias", [])) + list(r.get("_advertencias", [])) + avisos_tiempo
    if error > WER_MAXIMO:
        avisos.append({"codigo": "VOZ_POCO_INTELIGIBLE",
                       "mensaje_es": f"La transcripción local difiere un {100 * error:.0f} % del guion: escúchala "
                                     "antes de seguir."})
    return {"medio": medio, "version": lt.version, "formato": formato, "resolucion": f"{lt.resolucion.ancho}x"
            f"{lt.resolucion.alto}", "duracion_s": voz["duracion_s"], "duracion_video_s": datos_lienzo["duracion_s"],
            "frases": len(voz["frases"]), "wer": error,
            "voz_reutilizada": voz["reutilizada"], "_advertencias": avisos}


# --- CLI ---------------------------------------------------------------------------------------
def _guion(args) -> str:
    if getattr(args, "texto", None):
        return args.texto
    ruta = Path(args.guion).expanduser()
    if not ruta.is_file() or ruta.is_symlink() or ruta.stat().st_size > 200_000:
        raise ErrorValidacion("GUION_INVALIDO", "No encuentro el guion (o es un enlace o es muy grande).")
    return ruta.read_text(encoding="utf-8")


def cli_voz_generar(args) -> dict:
    v = generar.generar(args.proyecto, _guion(args), args.estilo, args.semilla)
    adv = v.pop("_advertencias", [])
    return {**v, "_advertencias": adv,
            "resumen_es": f"🎙️ Narración {'reutilizada' if v['reutilizada'] else 'generada'} en el equipo (sin red): "
                          f"{v['duracion_s']:.1f} s, {len(v['frases'])} frase(s), estilo {v['estilo']}, marca de agua "
                          f"verificada. Es SINTÉTICA: se declara en la plataforma."}


def cli_crear_explicativo(args) -> dict:
    r = explicativo(args.proyecto, _guion(args), args.estilo, args.formato, args.semilla, args.duracion_s)
    return {**r, "resumen_es": f"🎬 Explicativo listo para editar: {r['duracion_s']:.1f} s de voz local "
                               f"(video de {r['duracion_video_s']:.1f} s) en "
                               f"{r['formato']} ({r['resolucion']}), línea de tiempo v{r['version']}. Inteligibilidad: "
                               f"WER {100 * r['wer']:.0f} %. Sigue con subtítulos y gráficos."}

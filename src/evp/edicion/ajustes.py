"""Ajustes de la línea de tiempo (audio, punch-in, resolución) y J/L de un corte (FR-217/219/229)."""

from __future__ import annotations

import re

from evp import linea_tiempo as lt_ops
from evp.edicion import split as mod_split
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.linea_tiempo.modelo import LineaTiempo, Resolucion
from evp.proyecto import proyecto as proy


def ajustar(ref: str, cadena_voz: str | None = None, room_tone: bool | None = None, fundido_ms: float | None = None,
            punch_in: bool | None = None, escala: float | None = None, resolucion: str | None = None) -> dict:
    cambios: list[str] = []

    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        if cadena_voz is not None:
            lt.audio.cadena_voz = cadena_voz
            cambios.append(f"cadena de voz {cadena_voz}")
        if room_tone is not None:
            lt.audio.room_tone = room_tone
            cambios.append("room tone " + ("sí" if room_tone else "no"))
        if fundido_ms is not None:
            lt.audio.fundido_ms = fundido_ms
            cambios.append(f"micro-fundido {fundido_ms:g} ms")
        if punch_in is not None:
            lt.punch_in.activo = punch_in
            cambios.append("punch-in " + ("sí" if punch_in else "no"))
        if escala is not None:
            lt.punch_in.escala = escala
            cambios.append(f"escala de punch-in {escala:g}")
        if resolucion is not None:
            m = re.fullmatch(r"(\d{2,5})x(\d{2,5})", resolucion)
            if not m or int(m.group(1)) % 2 or int(m.group(2)) % 2:
                raise ErrorValidacion("RESOLUCION_INVALIDA", "Usa ANCHOxALTO con números pares, p. ej. 1920x1080.")
            lt.resolucion = Resolucion(ancho=int(m.group(1)), alto=int(m.group(2)))
            cambios.append(f"resolución {resolucion}")
        if not cambios:
            raise ErrorValidacion("SIN_CAMBIOS", "No indicaste ningún ajuste.")
        return "Ajustes: " + ", ".join(cambios)

    try:
        lt, info = lt_ops._operar(ref, "usuario", cambio)
    except ValueError as e:  # validación de rango de pydantic (p. ej. escala 1.5)
        raise ErrorValidacion("AJUSTE_FUERA_DE_RANGO", f"Ajuste fuera del rango de oficio: {e}") from e
    return {"version": info["version"], "audio": lt.audio.model_dump(), "punch_in": lt.punch_in.model_dump(),
            "resolucion": lt.resolucion.model_dump(), "resumen_es": "✅ " + ", ".join(cambios) + "."}


def fijar_split(ref: str, corte_id: str, desfase_s: float, origen: str = "usuario") -> dict:
    salida: dict = {}

    def cambio(lt: LineaTiempo, palabras: dict) -> str:
        c = lt.corte(corte_id)
        if c is None:
            raise ErrorValidacion("CORTE_NO_EXISTE", f"No existe el corte {corte_id}.")
        versiones.verificar_permiso(c, origen)
        if abs(c.inicio_audio_s - c.inicio_ajustado_s) > 1e-4 or abs(c.fin_audio_s - c.fin_ajustado_s) > 1e-4:
            raise ErrorValidacion("SPLIT_NO_FACTIBLE", "Este corte tiene el borde de audio silenciado (δ): "
                                                       "no admite J/L sin hacer sonar lo quitado.")
        clip = lt.clip(c.clip_id)
        ws = palabras.get(clip.medio_id, [])
        p = proy.cargar(ref)
        dur = next(m.datos_tecnicos.duracion_s for m in p.medios if m.id == clip.medio_id)
        m = mod_split.margen(c.inicio_ajustado_s, ws, dur, c.fin_ajustado_s, ws, dur)
        acotado = mod_split.acotar(desfase_s, m)
        if abs(acotado - desfase_s) > 1e-6:
            raise ErrorValidacion("SPLIT_NO_FACTIBLE",
                                  f"Ese J/L haría sonar o callar una palabra. Margen: J hasta {m.max_j_s:.3f} s, "
                                  f"L hasta {m.max_l_s:.3f} s.", {"max_j_s": m.max_j_s, "max_l_s": m.max_l_s})
        c.split_s = desfase_s
        if origen == "usuario":
            c.bloqueado = True
        salida["corte"] = c
        tipo = "J" if desfase_s < 0 else "L" if desfase_s > 0 else "recto"
        return f"Corte {c.id}: {tipo} de {abs(desfase_s) * 1000:.0f} ms ({origen})"

    _, info = lt_ops._operar(ref, origen, cambio)
    c = salida["corte"]
    return {"corte": c.model_dump(mode="json"), "version": info["version"],
            "resumen_es": f"✅ Corte {c.id}: desfase de audio {c.split_s * 1000:+.0f} ms."}


def cli_ajustes(args) -> dict:
    si_no = {"si": True, "no": False, None: None}
    return ajustar(args.proyecto, args.cadena_voz, si_no[args.room_tone], args.fundido_ms, si_no[args.punch_in],
                   args.escala, args.resolucion)


def cli_corte_split(args) -> dict:
    return fijar_split(args.proyecto, args.corte, args.desfase_s, args.origen)


def reencuadre(ref: str, activo: bool | None = None, pista: str | None = None, zona_muerta: float | None = None,
               velocidad_max: float | None = None) -> dict:
    """Camarógrafo virtual para la versión vertical (fase 6). La pista debe existir en la detección de caras."""
    from evp.linea_tiempo.modelo import Reencuadre
    from evp.qa import privacidad

    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        datos = lt.reencuadre.model_dump()
        for clave, valor in (("activo", activo), ("pista", pista), ("zona_muerta", zona_muerta),
                             ("velocidad_max", velocidad_max)):
            if valor is not None:
                datos[clave] = valor
        if pista is not None:
            video = lt.pista_video()
            conocidas = {x["id"] for c in (video.clips if video else [])
                         for x in (privacidad.cargar(ref, c.medio_id) or {}).get("pistas", [])}
            if pista not in conocidas:
                raise ErrorValidacion("PISTA_NO_EXISTE", f"No hay una persona «{pista}» en la detección de caras "
                                                         "(`evp privacidad detectar`).")
        try:
            lt.reencuadre = Reencuadre(**datos)
        except ValueError as e:
            raise ErrorValidacion("REENCUADRE_FUERA_DE_RANGO", f"Ajuste de reencuadre inválido: {e}") from e
        return "Reencuadre: " + ", ".join(f"{k}={v}" for k, v in datos.items() if v is not None)

    lt, info = lt_ops._operar(ref, "usuario", cambio)
    r = lt.reencuadre
    return {"version": info["version"], "reencuadre": r.model_dump(),
            "resumen_es": ("🎥 Reencuadre ACTIVO: la ventana sigue a "
                           + (f"la persona {r.pista}" if r.pista else "la persona titular")
                           + f" (zona muerta {r.zona_muerta:.0%}, velocidad máx. {r.velocidad_max:g} anchos/s). "
                           f"Formato de salida: {lt.resolucion.ancho}×{lt.resolucion.alto}."
                           if r.activo else "🎥 Reencuadre apagado.")}


def cli_reencuadre(args) -> dict:
    si_no = {"si": True, "no": False, None: None}
    return reencuadre(args.proyecto, si_no[args.activo], args.pista, args.zona_muerta, args.velocidad_max)

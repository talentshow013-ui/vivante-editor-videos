"""Subtítulos, gráficos y motion en la línea de tiempo (fase 3). El render y los chequeos viven en `evp.graficos`."""

from __future__ import annotations

import re

from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.linea_tiempo.modelo import Grafico, LineaTiempo, Motion, Subtitulos
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy


def subtitulos(ref: str, activo: bool, estilo: str | None = None, max_caracteres: int | None = None) -> dict:
    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        datos = lt.subtitulos.model_dump()
        datos["activo"] = activo
        if estilo is not None:
            datos["estilo"] = estilo
        if max_caracteres is not None:
            datos["max_caracteres_linea"] = max_caracteres
        try:
            lt.subtitulos = Subtitulos(**datos)
        except ValueError as e:
            raise ErrorValidacion("SUBTITULOS_FUERA_DE_RANGO", f"Ajuste de subtítulos inválido: {e}") from e
        return "Subtítulos " + ("activados" if activo else "desactivados")

    _, info = lt_ops._operar(ref, "usuario", cambio)
    return {"version": info["version"], "resumen_es": "✅ Subtítulos " + ("activados." if activo else "desactivados.")}


def agregar(ref: str, tipo: str, textos: list[str], palabra: str | None = None, tiempo_origen: float | None = None,
            desplazamiento_s: float = 0.0, duracion_s: float | None = None, motivo: str = "",
            origen: str = "agente", fuente: str | None = None, detras_de_persona: bool = False,
            entrada: str = "animada", plantilla: str | None = None, pasos: list[str] | None = None) -> dict:
    if tipo == "cifra" and not re.fullmatch(r"\$?[\d.]+", textos[0].replace(" ", "")):
        raise ErrorValidacion("CIFRA_INVALIDA", "La cifra debe ser un número (p. ej. 1850000 o $1.850.000).")
    if tipo == "cierre" and len(textos) < 2:
        raise ErrorValidacion("CIERRE_SIN_MARCA", "La placa de cierre lleva la acción y la marca (y, si quieres, "
                                                  "el contacto): --texto «Empieza hoy» --texto «Marca» "
                                                  "[--texto «@marca»].")
    salida: dict = {}

    def cambio(lt: LineaTiempo, palabras: dict) -> str:
        if palabra:
            if not any(w["id"] == palabra for ws in palabras.values() for w in ws):
                raise ErrorValidacion("PALABRA_NO_EXISTE", f"No existe la palabra {palabra}.")
            ancla = {"palabra_id": palabra}
        else:
            principal = sorted(lt.pista_video().clips, key=lambda c: c.orden)[0].medio_id
            ancla = {"medio_id": principal, "tiempo_origen_s": tiempo_origen}
        with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
            pp = proy.cargar(ref)
            gid = pp.contadores.siguiente("grafico")
            proy.guardar(pp)
        try:
            g = Grafico(id=gid, tipo=tipo, textos=textos, ancla=ancla, desplazamiento_s=desplazamiento_s,
                        duracion_s=duracion_s, motivo=motivo, fuente=fuente, detras_de_persona=detras_de_persona,
                        entrada=entrada, plantilla=plantilla, pasos=[{"palabra_id": x} for x in pasos or []],
                        origen=origen, bloqueado=origen == "usuario")
        except ValueError as e:
            raise ErrorValidacion("GRAFICO_INVALIDO", f"Gráfico inválido (¿falta el motivo?): {e}") from e
        lt.graficos.append(g)
        salida["grafico"] = g
        return f"Gráfico {gid} ({tipo})"

    _, info = lt_ops._operar(ref, origen, cambio)
    g = salida["grafico"]
    revision = revisar(ref)
    return {"grafico": g.model_dump(mode="json"), "version": info["version"], "anti_ia": revision["fallos"],
            "resumen_es": f"✨ Gráfico {g.id} ({g.tipo}) agregado. " + revision["resumen_es"]}


def quitar(ref: str, grafico_id: str, origen: str = "agente") -> dict:
    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        g = lt.grafico(grafico_id)
        if g is None:
            raise ErrorValidacion("GRAFICO_NO_EXISTE", f"No existe el gráfico {grafico_id}.")
        versiones.verificar_permiso(g, origen)
        lt.graficos = [x for x in lt.graficos if x.id != grafico_id]
        return f"Gráfico {grafico_id} quitado"

    _, info = lt_ops._operar(ref, origen, cambio)
    return {"version": info["version"], "resumen_es": f"Gráfico {grafico_id} quitado."}


def motion(ref: str, personalidad: str | None = None, grano: float | None = None, motion_blur: bool | None = None,
           velo_contraste: bool | None = None) -> dict:
    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        datos = lt.motion.model_dump()
        if personalidad is not None:
            datos["personalidad"] = personalidad
        if grano is not None:
            datos["grano"] = grano
        if motion_blur is not None:
            datos["motion_blur"] = motion_blur
        if velo_contraste is not None:
            datos["velo_contraste"] = velo_contraste
        try:
            lt.motion = Motion(**datos)
        except ValueError as e:
            raise ErrorValidacion("MOTION_FUERA_DE_RANGO", f"Ajuste de motion inválido: {e}") from e
        return "Motion: " + ", ".join(f"{k}={v}" for k, v in datos.items() if v is not None)

    _, info = lt_ops._operar(ref, "usuario", cambio)
    return {"version": info["version"], "resumen_es": "✅ Ajustes de motion guardados."}


def _especificacion(ref: str):
    from evp.graficos import render as graf
    from evp.proyecto.clientes import cargar_cliente
    from evp.proyecto.perfil import cargar_perfil
    from evp.render.ejecutar import construir_montaje

    lt = versiones.actual(ref)
    p = proy.cargar(ref)
    perfil = cargar_perfil(p.cliente_id)
    per = graf.personalidad(lt, perfil, cargar_cliente(p.cliente_id).nicho)
    m, _, palabras = construir_montaje(ref, lt)
    e, avisos, bloques = graf.construir_especificacion(lt, m, palabras, per, graf.es_lienzo(p, m))
    return e, avisos, bloques, per


def revisar(ref: str) -> dict:
    """Chequeos anti-IA de la especificación, sin renderizar."""
    from evp.graficos import anti_ia

    e, avisos, bloques, per = _especificacion(ref)
    fallos = anti_ia.revisar(e)
    texto = ("✅ Pasa los chequeos «¿se ve IA?»." if not fallos else
             "⛔ No pasa los chequeos «¿se ve IA?»: " + "; ".join(f"{f['regla']} {f['nombre']}" for f in fallos[:4]))
    return {"fallos": fallos, "avisos": avisos, "personalidad": per.nombre, "elementos": len(e.elementos),
            "subtitulos": len(bloques), "_advertencias": avisos, "resumen_es": texto}


def listar(ref: str) -> dict:
    e, avisos, bloques, per = _especificacion(ref)
    filas = [{"id": el.id, "tipo": el.tipo, "inicio_s": round(el.inicio_s, 3), "fin_s": round(el.fin_s, 3),
              "hold_s": round(el.hold[1] - el.hold[0], 3)} for el in e.elementos if el.capa == "graficos"]
    return {"graficos": filas, "subtitulos": len(bloques), "personalidad": per.nombre, "_advertencias": avisos,
            "resumen_es": f"{len(filas)} gráfico(s), {len(bloques)} subtítulo(s) · personalidad {per.nombre}."}


# --- CLI ---------------------------------------------------------------------------------------
def cli_subtitulos(args) -> dict:
    return subtitulos(args.proyecto, not args.desactivar, args.estilo, args.max_caracteres)


def cli_agregar(args) -> dict:
    return agregar(args.proyecto, args.tipo, args.texto, args.palabra, args.tiempo_origen, args.desplazamiento_s,
                   args.duracion_s, args.motivo, args.origen, args.fuente, args.detras_de_persona, args.entrada,
                   args.plantilla, args.paso)


def cli_quitar(args) -> dict:
    return quitar(args.proyecto, args.grafico, args.origen)


def cli_listar(args) -> dict:
    return listar(args.proyecto)


def cli_revisar(args) -> dict:
    return revisar(args.proyecto)


def cli_motion(args) -> dict:
    si_no = {"si": True, "no": False, None: None}
    return motion(args.proyecto, args.personalidad, args.grano, si_no[args.motion_blur], si_no[args.velo])

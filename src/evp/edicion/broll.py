"""B-roll atado a palabras (US5, FR-226 a FR-228). La resolución a tiempo de programa vive en `render.montaje`,
así el B-roll se mueve solo cuando cambian los cortes (constitución III)."""

from __future__ import annotations

from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.linea_tiempo.modelo import Insercion, LineaTiempo
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy

MOTIVOS = {"ancla_eliminada": "la palabra ancla quedó dentro de un corte",
           "solapada": "se solapa con otro B-roll", "fuera_de_programa": "queda fuera del programa o dura < 1,2 s",
           "medio_sin_video": "ese medio no tiene video"}


def _estado(ref: str, lt: LineaTiempo, insercion_id: str) -> dict:
    from evp.render.ejecutar import construir_montaje

    m, _, _ = construir_montaje(ref, lt)
    return next(r for r in m.inserciones if r["id"] == insercion_id)


def agregar(ref: str, medio_id: str, palabra: str | None = None, tiempo_origen: float | None = None,
            desplazamiento_s: float = 0.0, duracion_s: float = 2.0, entrada_s: float = 0.0, audio: str = "ambiente",
            nivel_db: float = -20.0, ajustar_a_tiempo: bool = True, origen: str = "agente") -> dict:
    p = proy.cargar(ref)
    medio = proy.medio(p, medio_id)
    if medio.tipo != "video" or medio.datos_tecnicos is None or medio.datos_tecnicos.video is None:
        raise ErrorValidacion("BROLL_SIN_VIDEO", "El B-roll debe ser un medio de video del proyecto.")
    if entrada_s + duracion_s > medio.datos_tecnicos.duracion_s + 1e-3:
        raise ErrorValidacion("BROLL_CORTO", f"El B-roll dura {medio.datos_tecnicos.duracion_s:.2f} s: no alcanza "
                                             "desde esa entrada.")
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
            bid = pp.contadores.siguiente("insercion")
            proy.guardar(pp)
        try:
            b = Insercion(id=bid, medio_id=medio.id, entrada_s=entrada_s, ancla=ancla,
                          desplazamiento_s=desplazamiento_s, duracion_s=duracion_s, audio=audio,
                          nivel_ambiente_db=nivel_db,
                          ajustar_a_tiempo=ajustar_a_tiempo, origen=origen, bloqueado=origen == "usuario")
        except ValueError as e:
            raise ErrorValidacion("BROLL_FUERA_DE_RANGO", f"B-roll fuera del rango de oficio (1,2–8 s): {e}") from e
        lt.inserciones.append(b)
        r = _estado(ref, lt, bid)
        if r["estado"] != "vigente":
            motivo = MOTIVOS.get(r["estado"], r["estado"])
            raise ErrorValidacion("BROLL_INVALIDO", f"No se puede poner ese B-roll: {motivo}.")
        salida.update(insercion=b, resuelta=r)
        return f"B-roll {bid} ({medio.nombre_original}) {duracion_s:g} s"

    _, info = lt_ops._operar(ref, origen, cambio)
    r = salida["resuelta"]
    fps = versiones.actual(ref).fps
    ini = r["cuadro_ini"] * fps.den / fps.num
    return {"insercion": salida["insercion"].model_dump(mode="json"), "version": info["version"],
            "resumen_es": f"🎞️ B-roll {salida['insercion'].id} en {ini:.2f} s del programa "
                          f"({(r['cuadro_fin'] - r['cuadro_ini']) * fps.den / fps.num:.2f} s). "
                          "Si es de stock, registra su licencia."}


def quitar(ref: str, insercion_id: str, origen: str = "agente") -> dict:
    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        b = lt.insercion(insercion_id)
        if b is None:
            raise ErrorValidacion("INSERCION_NO_EXISTE", f"No existe el B-roll {insercion_id}.")
        versiones.verificar_permiso(b, origen)
        lt.inserciones = [x for x in lt.inserciones if x.id != insercion_id]
        return f"B-roll {insercion_id} quitado"

    _, info = lt_ops._operar(ref, origen, cambio)
    return {"version": info["version"], "resumen_es": f"B-roll {insercion_id} quitado."}


def listar(ref: str) -> dict:
    from evp.render.ejecutar import construir_montaje

    lt = versiones.actual(ref)
    m, _, _ = construir_montaje(ref, lt)
    f = float(m.fps)
    filas = []
    for r in m.inserciones:
        fila = {"id": r["id"], "estado": r["estado"], "medio_id": r["medio_id"]}
        if r["cuadro_ini"] is not None:
            fila.update(inicio_programa_s=round(r["cuadro_ini"] / f, 3), fin_programa_s=round(r["cuadro_fin"] / f, 3))
        filas.append(fila)
    saltos = m.resumen()["saltos"]
    return {"inserciones": filas, "saltos": saltos,
            "resumen_es": f"{len(filas)} B-roll · saltos: {saltos['total']} ({saltos['cubiertos_broll']} con B-roll, "
                          f"{saltos['punch_in']} con punch-in, {saltos['sin_cubrir']} sin cubrir)."}


# --- CLI ---------------------------------------------------------------------------------------
def cli_agregar(args) -> dict:
    return agregar(args.proyecto, args.medio, args.palabra, args.tiempo_origen, args.desplazamiento_s, args.duracion_s,
                   args.entrada_s, args.audio, args.nivel_db, not args.sin_ajuste_tiempo, args.origen)


def cli_quitar(args) -> dict:
    return quitar(args.proyecto, args.insercion, args.origen)


def cli_listar(args) -> dict:
    return listar(args.proyecto)

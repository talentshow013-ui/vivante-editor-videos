"""Operaciones sobre la línea de tiempo (US4). Toda operación: detectar edición manual → permiso →
aplicar → validar → guardar versión → recalcular la vista resuelta."""

from __future__ import annotations

from collections.abc import Callable
from fractions import Fraction

from evp.errores import ErrorValidacion
from evp.linea_tiempo import recalculo, validacion, versiones
from evp.linea_tiempo.ajuste import ajustar
from evp.linea_tiempo.modelo import ESQUEMA_VIGENTE, Ajuste, Clip, Corte, LineaTiempo, Motivo, Pista
from evp.modelo_base import Racional
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy

CATEGORIA_DE_CANDIDATO = {"muletilla": "muletilla", "retoma": "retoma", "falso_arranque": "falso_arranque",
                          "silencio_largo": "silencio", "sonido_no_transcrito": "otro"}


def _transcripciones(ref: str) -> dict:
    from evp.transcripcion import cargar, ruta_transcripcion

    p = proy.cargar(ref)
    return {m.id: cargar(ref, m.id) for m in p.medios if ruta_transcripcion(ref, m.id).exists()}


def _contexto(ref: str) -> tuple[dict[str, float], dict[str, list[dict]]]:
    p = proy.cargar(ref)
    duraciones = {m.id: m.datos_tecnicos.duracion_s for m in p.medios if m.datos_tecnicos}
    palabras = {mid: [w.model_dump() for w in tr.palabras] for mid, tr in _transcripciones(ref).items()}
    return duraciones, palabras


def _escribir_resuelta(ref: str, lt: LineaTiempo, palabras: dict) -> dict:
    resuelta = recalculo.resolver(lt, palabras)
    ruta = proy.carpeta(ref) / "linea-de-tiempo.resuelta.json"
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, resuelta)
    return resuelta


def _operar(ref: str, autor: str, cambio: Callable[[LineaTiempo, dict], str]) -> tuple[LineaTiempo, dict]:
    with almacen.bloqueo(versiones.ruta_lt(ref)):
        versiones.detectar_edicion_manual(ref)
        lt = versiones.actual(ref)
        duraciones, palabras = _contexto(ref)
        descripcion = cambio(lt, palabras)
        errores = validacion.validar(lt, duraciones, palabras)
        if errores:
            e = errores[0]
            e.detalle = {"errores": [x.como_dict() for x in errores]}
            raise e
        entrada = versiones.guardar_version(ref, lt, autor, descripcion)
        resuelta = _escribir_resuelta(ref, lt, palabras)
    return lt, {"version": entrada["numero"], "duracion_total_s": resuelta["duracion_total_s"]}


def crear(ref: str, medios: list[str]) -> LineaTiempo:
    if versiones.existe(ref):
        raise ErrorValidacion("LT_EXISTE", "Este proyecto ya tiene línea de tiempo.")
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        seleccion = [proy.medio(p, m) for m in medios]
        if not seleccion:
            raise ErrorValidacion("SIN_MEDIOS", "Indica al menos un medio para la línea de tiempo.")
        video = next((m for m in seleccion if m.datos_tecnicos and m.datos_tecnicos.video), None)
        fps = Fraction(video.datos_tecnicos.video.fps_destino or "30000/1001") if video else Fraction(30, 1)
        if video:
            v = video.datos_tecnicos.video
            ancho, alto = (v.alto, v.ancho) if abs(v.rotacion_grados) % 180 == 90 else (v.ancho, v.alto)
        else:
            ancho, alto = 1920, 1080
        clips = [Clip(id=p.contadores.siguiente("clip"), medio_id=m.id, entrada_s=0.0,
                      salida_s=m.datos_tecnicos.duracion_s, orden=i, origen="agente", bloqueado=False)
                 for i, m in enumerate(seleccion)]
        pistas = [Pista(id=p.contadores.siguiente("pista"), tipo="video", clips=clips)]
        pistas += [Pista(id=p.contadores.siguiente("pista"), tipo=t, clips=[])
                   for t in ("audio", "musica", "graficos", "subtitulos")]
        proy.guardar(p)
    lt = LineaTiempo(esquema_version=ESQUEMA_VIGENTE, proyecto_id=ref, version=1,
                     fps=Racional(num=fps.numerator, den=fps.denominator), resolucion={"ancho": ancho, "alto": alto},
                     frecuencia_audio_hz=48000, pistas=pistas, cortes=[], anclas=[])
    duraciones, palabras = _contexto(ref)
    errores = validacion.validar(lt, duraciones, palabras)
    if errores:
        raise errores[0]
    versiones.guardar_version(ref, lt, "agente", "Línea de tiempo creada")
    _escribir_resuelta(ref, lt, palabras)
    return lt


def _buscar_candidato(ref: str, candidato_id: str):
    from evp.transcripcion import guardar

    for mid, tr in _transcripciones(ref).items():
        for c in tr.candidatos:
            if c.id == candidato_id:
                return mid, tr, c, guardar
    raise ErrorValidacion("CANDIDATO_NO_EXISTE", f"No existe el candidato {candidato_id}.")


def proponer_corte(ref: str, clip_id: str | None, inicio: float | None, fin: float | None,
                   categoria: str | None, motivo: str | None, confianza: float = 1.0, origen: str = "agente",
                   desde_candidato: str | None = None) -> Corte:
    resultado: dict = {}
    tr_candidato = None
    if desde_candidato:
        medio_id, tr, cand, guardar_tr = _buscar_candidato(ref, desde_candidato)
        if cand.estado != "pendiente":
            raise ErrorValidacion("CANDIDATO_NO_PENDIENTE", f"El candidato {cand.id} ya está {cand.estado}.")
        inicio, fin = cand.rango.inicio_s, cand.rango.fin_s
        categoria, motivo, confianza = CATEGORIA_DE_CANDIDATO[cand.tipo], cand.motivo, cand.confianza
        tr_candidato = (tr, cand, guardar_tr, medio_id)
    if inicio is None or fin is None or not categoria or not motivo:
        raise ErrorValidacion("CORTE_INCOMPLETO", "Un corte necesita inicio, fin, categoría y motivo.")

    def cambio(lt: LineaTiempo, palabras: dict) -> str:
        nonlocal clip_id
        if tr_candidato:
            clip = next((c for c in lt.pista_video().clips if c.medio_id == tr_candidato[3]), None)
            if clip is None:
                raise ErrorValidacion("MEDIO_SIN_CLIP",
                                      "Ese candidato es de un medio que no está en la línea de tiempo.")
            clip_id = clip.id
        clip = lt.clip(clip_id or "")
        if clip is None:
            raise ErrorValidacion("CLIP_NO_EXISTE", f"No existe el clip {clip_id}.")
        ini, fn, a_ini, a_fin, aj = ajustar(inicio, fin, palabras.get(clip.medio_id, []),
                                            (lt.fps.num, lt.fps.den), (clip.entrada_s, clip.salida_s))
        with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
            p = proy.cargar(ref)
            nuevo_id = p.contadores.siguiente("corte")
            proy.guardar(p)
        corte = Corte(id=nuevo_id, clip_id=clip.id, inicio_s=inicio, fin_s=fin, inicio_ajustado_s=ini,
                      fin_ajustado_s=fn, inicio_audio_s=a_ini, fin_audio_s=a_fin, ajuste=Ajuste(**aj),
                      motivo=Motivo(categoria=categoria, texto=motivo),
                      confianza=confianza, origen=origen, estado="candidato",
                      candidato_id=desde_candidato, bloqueado=origen == "usuario")
        lt.cortes.append(corte)
        resultado["corte"] = corte
        return f"Corte {corte.id} propuesto ({categoria})"

    _operar(ref, origen, cambio)
    if tr_candidato:
        tr, cand, guardar_tr, _ = tr_candidato
        cand.estado = "convertido_en_corte"
        guardar_tr(ref, tr)
    return resultado["corte"]


def _cambiar_estado(ref: str, corte_id: str, origen: str, estado: str) -> Corte:
    salida = {}

    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        c = lt.corte(corte_id)
        if c is None:
            raise ErrorValidacion("CORTE_NO_EXISTE", f"No existe el corte {corte_id}.")
        versiones.verificar_permiso(c, origen)
        c.estado = estado
        if origen == "usuario":
            c.bloqueado = True
        salida["corte"] = c
        return f"Corte {c.id} {estado} por {origen}"

    _operar(ref, origen, cambio)
    return salida["corte"]


def aprobar(ref: str, corte_id: str, origen: str = "agente") -> Corte:
    return _cambiar_estado(ref, corte_id, origen, "aprobado")


def rechazar(ref: str, corte_id: str, origen: str = "agente") -> Corte:
    return _cambiar_estado(ref, corte_id, origen, "rechazado")


def editar_usuario(ref: str, corte_id: str, inicio: float, fin: float) -> Corte:
    salida = {}

    def cambio(lt: LineaTiempo, palabras: dict) -> str:
        c = lt.corte(corte_id)
        if c is None:
            raise ErrorValidacion("CORTE_NO_EXISTE", f"No existe el corte {corte_id}.")
        clip = lt.clip(c.clip_id)
        ini, fn, a_ini, a_fin, aj = ajustar(inicio, fin, palabras.get(clip.medio_id, []),
                                            (lt.fps.num, lt.fps.den), (clip.entrada_s, clip.salida_s))
        c.inicio_s, c.fin_s, c.inicio_ajustado_s, c.fin_ajustado_s = inicio, fin, ini, fn
        c.inicio_audio_s, c.fin_audio_s = a_ini, a_fin
        c.ajuste = Ajuste(**aj)
        c.origen, c.bloqueado = "usuario", True
        salida["corte"] = c
        return f"Corte {c.id} editado por el usuario"

    _operar(ref, "usuario", cambio)
    return salida["corte"]


def volver(ref: str, numero: int, autor: str = "usuario") -> LineaTiempo:
    with almacen.bloqueo(versiones.ruta_lt(ref)):
        versiones.detectar_edicion_manual(ref)
        lt = versiones.cargar_version(ref, numero)
        _, palabras = _contexto(ref)
        versiones.guardar_version(ref, lt, autor, f"Vuelta a la versión {numero}")
        _escribir_resuelta(ref, lt, palabras)
    return lt


def deshacer(ref: str, autor: str = "usuario") -> LineaTiempo:
    indice = versiones.listar(ref)
    if len(indice) < 2:
        raise ErrorValidacion("NADA_QUE_DESHACER", "No hay una versión anterior a la que volver.")
    return volver(ref, indice[-2]["numero"], autor)


# --- CLI ---------------------------------------------------------------------------------------
def cli_crear(args) -> dict:
    lt = crear(args.proyecto, args.medios)
    return {"version": lt.version, "clips": len(lt.pista_video().clips),
            "resumen_es": f"✅ Línea de tiempo creada con {len(lt.pista_video().clips)} clip(s)."}


def cli_mostrar(args) -> dict:
    if args.resuelta:
        return {"resuelta": almacen.leer_json(proy.carpeta(args.proyecto) / "linea-de-tiempo.resuelta.json")}
    lt = versiones.cargar_version(args.proyecto, args.version) if args.version else versiones.actual(args.proyecto)
    return {"linea_tiempo": lt.model_dump(mode="json")}


def cli_corte_proponer(args) -> dict:
    c = proponer_corte(args.proyecto, args.clip, args.inicio, args.fin, args.categoria, args.motivo,
                       args.confianza, args.origen, args.desde_candidato)
    return {"corte": c.model_dump(mode="json"),
            "resumen_es": f"✅ Corte {c.id} propuesto (pendiente de aprobación); ajuste: {c.ajuste.motivo}."}


def cli_corte_aprobar(args) -> dict:
    c = aprobar(args.proyecto, args.corte, args.origen)
    return {"corte": c.model_dump(mode="json"), "resumen_es": f"✅ Corte {c.id} aprobado."}


def cli_corte_rechazar(args) -> dict:
    c = rechazar(args.proyecto, args.corte, args.origen)
    return {"corte": c.model_dump(mode="json"), "resumen_es": f"Corte {c.id} rechazado."}


def cli_corte_editar(args) -> dict:
    c = editar_usuario(args.proyecto, args.corte, args.inicio, args.fin)
    return {"corte": c.model_dump(mode="json"), "resumen_es": f"✅ Corte {c.id} editado (bloqueado para el agente)."}


def cli_deshacer(args) -> dict:
    lt = deshacer(args.proyecto)
    return {"version": lt.version, "resumen_es": f"↩️ Deshecho: ahora en la versión {lt.version}."}


def cli_versiones(args) -> dict:
    v = versiones.listar(args.proyecto)
    return {"versiones": v, "resumen_es": "\n".join(f" v{x['numero']} · {x['autor']} · {x['descripcion']}" for x in v)}


def cli_volver(args) -> dict:
    lt = volver(args.proyecto, args.version)
    resumen = f"↩️ Contenido de la versión {args.version} restaurado como v{lt.version}."
    return {"version": lt.version, "resumen_es": resumen}


def cli_validar(args) -> dict:
    lt = versiones.actual(args.proyecto)
    duraciones, palabras = _contexto(args.proyecto)
    errores = validacion.validar(lt, duraciones, palabras)
    if errores:
        raise errores[0]
    return {"valida": True, "resumen_es": "✅ Línea de tiempo válida."}

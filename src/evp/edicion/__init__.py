"""Edición de metraje real (fase 2): el editor PROPONE el primer corte; el usuario decide (constitución VII).

`proponer` convierte los candidatos de la fase 1 en cortes `candidato` con motivo, respiración de oficio y
J/L; nunca aprueba nada. `aprobar_propuesta` solo se usa por instrucción explícita del usuario.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from evp import linea_tiempo as lt_ops
from evp.edicion import propuesta as mod_propuesta
from evp.edicion import split as mod_split
from evp.edicion.estilos import ESTILOS
from evp.errores import ErrorValidacion
from evp.linea_tiempo import recalculo, versiones
from evp.linea_tiempo.ajuste import ajustar
from evp.linea_tiempo.modelo import Ajuste, Corte, LineaTiempo, Motivo
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.seguridad.registro import Registro

AVISO_QUITADO = 60.0


def carpeta_propuestas(ref: str) -> Path:
    return proy.carpeta(ref) / "propuestas"


def _ruta_propuesta(ref: str, pid: str) -> Path:
    return carpeta_propuestas(ref) / f"{pid}.json"


def cargar_propuesta(ref: str, pid: str | None = None) -> dict:
    carpeta = carpeta_propuestas(ref)
    if pid is None:
        archivos = sorted(carpeta.glob("e[0-9][0-9][0-9][0-9].json")) if carpeta.exists() else []
        if not archivos:
            raise ErrorValidacion("SIN_PROPUESTA", "Este proyecto aún no tiene una propuesta (`evp editar proponer`).")
        pid = archivos[-1].stem
    ruta = _ruta_propuesta(ref, pid)
    if not ruta.exists():
        raise ErrorValidacion("PROPUESTA_NO_EXISTE", f"No existe la propuesta {pid}.")
    return almacen.leer_json(ruta)


def _candidatos_por_corte(ref: str) -> dict[str, list[str]]:
    carpeta = carpeta_propuestas(ref)
    mapa: dict[str, list[str]] = {}
    for ruta in sorted(carpeta.glob("e[0-9][0-9][0-9][0-9].json")) if carpeta.exists() else []:
        mapa.update(almacen.leer_json(ruta).get("candidatos_por_corte", {}))
    return mapa


def huella_propuesta(datos: dict) -> str:
    return almacen.sha256_de_json({k: v for k, v in datos.items() if k != "huella"})


def _fmt(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def _restar_aprobados(bordes: tuple[float, float, float, float], aprobados: list, fps: float
                      ) -> list[tuple[tuple[float, float, float, float], list[str]]]:
    """Quita de un rango propuesto (video_ini, video_fin, audio_ini, audio_fin) los cortes YA aprobados que toca o
    solapa. Los trozos que quedan terminan EXACTAMENTE en los bordes del corte aprobado (video y audio): así no queda
    ninguna isla entre los dos. Un trozo pegado de menos de un cuadro de video se descarta (no deja isla)."""
    eps = 1e-6
    piezas: list[tuple[tuple[float, float, float, float], list[str]]] = [(bordes, [])]
    for k in aprobados:
        nuevas = []
        for (vi, vf, ai, af), vecinos in piezas:
            toca = ai <= k.fin_audio_s + eps and k.inicio_audio_s <= af + eps
            solapa = vi < k.fin_ajustado_s - eps and k.inicio_ajustado_s < vf - eps
            if not (toca or solapa):
                nuevas.append(((vi, vf, ai, af), vecinos))
                continue
            if ai < k.inicio_audio_s - eps and k.inicio_ajustado_s - vi >= 1 / fps - eps:
                nuevas.append(((vi, k.inicio_ajustado_s, ai, k.inicio_audio_s), [*vecinos, k.id]))
            if af > k.fin_audio_s + eps and vf - k.fin_ajustado_s >= 1 / fps - eps:
                nuevas.append(((k.fin_ajustado_s, vf, k.fin_audio_s, af), [*vecinos, k.id]))
        piezas = nuevas
    return piezas


def _motivo_pegado(texto: str, vecinos: list[str]) -> str:
    if not vecinos:
        return texto
    return (texto + f" · Pegado a tu corte {', '.join(dict.fromkeys(vecinos))} (sin islas de imagen)")[:500]


def _estilo_por_defecto(ref: str) -> tuple[str, str]:
    """Sin estilo pedido: el de las referencias de la marca (fase 5) o youtube."""
    from evp.direccion import referencias

    sugerido = referencias.estilo_sugerido(proy.cargar(ref).cliente_id)
    return sugerido or ("youtube", "no hay referencias analizadas de la marca: usé youtube, el punto medio")


def proponer(ref: str, estilo: str | None = "redes", con_split: bool = True) -> dict:
    motivo_estilo = None
    if estilo is None:
        estilo, motivo_estilo = _estilo_por_defecto(ref)
    if estilo not in ESTILOS:
        raise ErrorValidacion("ESTILO_INVALIDO", "Estilos: redes, youtube o premium.")
    e = ESTILOS[estilo]
    from evp.transcripcion import cargar, guardar, ruta_transcripcion

    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        pid = p.contadores.siguiente("propuesta")
        proy.guardar(p)
    salida: dict = {}
    transcripciones: dict = {}

    def cambio(lt: LineaTiempo, palabras: dict) -> str:
        video = lt.pista_video()
        if video is None or not video.clips:
            raise ErrorValidacion("SIN_CLIPS", "La línea de tiempo no tiene clips de video.")
        # 1) Se retiran los candidatos anteriores del agente (los decididos o del usuario quedan intactos).
        retirados = [c for c in lt.cortes if c.estado == "candidato" and c.origen == "agente" and not c.bloqueado]
        lt.cortes = [c for c in lt.cortes if c not in retirados]
        previos = _candidatos_por_corte(ref)
        cands_retirados = {x for c in retirados for x in previos.get(c.id, [c.candidato_id] if c.candidato_id else [])}
        nuevos: list[Corte] = []
        por_corte: dict[str, list[str]] = {}
        transiciones: list[mod_split.Transicion] = []
        total_s = 0.0
        usados: set[str] = set()
        rangos_todos = []
        for clip in sorted(video.clips, key=lambda c: c.orden):
            total_s += clip.salida_s - clip.entrada_s
            if not ruta_transcripcion(ref, clip.medio_id).exists():
                continue
            tr = transcripciones.setdefault(clip.medio_id, cargar(ref, clip.medio_id))
            for c in tr.candidatos:  # los candidatos de cortes retirados vuelven a estar pendientes
                if c.estado == "convertido_en_corte" and c.id in cands_retirados:
                    c.estado = "pendiente"
            ws = palabras.get(clip.medio_id, [])
            del_clip = [k for k in lt.cortes if k.clip_id == clip.id]
            aprobados = sorted((k for k in del_clip if k.estado == "aprobado"), key=lambda k: k.inicio_audio_s)
            bloqueados = [(k.inicio_ajustado_s, k.fin_ajustado_s) for k in del_clip if k.estado != "aprobado"]
            rangos = mod_propuesta.proponer(ws, [r.model_dump() for r in tr.regiones],
                                            [c.model_dump() for c in tr.candidatos], e,
                                            (clip.entrada_s, clip.salida_s), bloqueados,
                                            [(k.inicio_audio_s, k.fin_audio_s) for k in aprobados])
            dur = next(m.datos_tecnicos.duracion_s for m in proy.cargar(ref).medios if m.id == clip.medio_id)
            piezas = []
            for r in rangos:
                bordes = ajustar(r.inicio_s, r.fin_s, ws, (lt.fps.num, lt.fps.den), (clip.entrada_s, clip.salida_s))
                piezas += [(r, b, vecinos, bordes[4]) for b, vecinos in
                           _restar_aprobados(bordes[:4], aprobados, lt.fps.num / lt.fps.den)]
            for r, (ini, fin, a_ini, a_fin), vecinos, aj in piezas:
                if fin - ini <= 1e-9 and abs(a_fin - a_ini) <= 1e-9:
                    continue
                with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
                    pp = proy.cargar(ref)
                    cid = pp.contadores.siguiente("corte")
                    proy.guardar(pp)
                corte = Corte(id=cid, clip_id=clip.id, inicio_s=a_ini if vecinos else r.inicio_s,
                              fin_s=a_fin if vecinos else r.fin_s, inicio_ajustado_s=ini,
                              fin_ajustado_s=fin, inicio_audio_s=a_ini, fin_audio_s=a_fin, ajuste=Ajuste(**aj),
                              motivo=Motivo(categoria=r.categoria, texto=_motivo_pegado(r.motivo(), vecinos)),
                              confianza=r.confianza,
                              origen="agente", estado="candidato",
                              candidato_id=r.candidatos[0] if r.candidatos else None, bloqueado=False,
                              propuesta_id=pid)
                nuevos.append(corte)
                usados.update(r.candidatos)
                por_corte[cid] = list(r.candidatos)
                rangos_todos.append(r)
                limpio = abs(a_ini - ini) < 1e-4 and abs(a_fin - fin) < 1e-4
                if con_split and limpio and not vecinos and clip.entrada_s + 1e-6 < ini and fin < clip.salida_s - 1e-6:
                    m = mod_split.margen(ini, ws, dur, fin, ws, dur)
                    transiciones.append(mod_split.Transicion(len(nuevos) - 1, m, r.fin_de_frase_antes, True, True))
        elegidos = mod_split.elegir(transiciones, lt.fps.num / lt.fps.den) if con_split else {}
        for i, d in elegidos.items():
            nuevos[i].split_s = d
        lt.cortes.extend(nuevos)
        for tr in transcripciones.values():
            for c in tr.candidatos:
                if c.id in usados:
                    c.estado = "convertido_en_corte"
        salida.update(nuevos=nuevos, retirados=retirados, rangos=rangos_todos, total_s=total_s,
                      splits=elegidos, por_corte=por_corte,
                      transiciones=mod_split.factibles(transiciones, lt.fps.num / lt.fps.den))
        return f"Propuesta {pid} ({estilo}): {len(nuevos)} corte(s) candidato"

    lt, info = lt_ops._operar(ref, "agente", cambio)
    for tr in transcripciones.values():
        guardar(ref, tr)
    _, palabras = lt_ops._contexto(ref)
    despues = recalculo.resolver(lt, palabras, ("aprobado", "candidato"))["duracion_total_s"]
    nuevos, rangos = salida["nuevos"], salida["rangos"]
    por_categoria: dict[str, int] = {}
    for c in nuevos:
        por_categoria[c.motivo.categoria] = por_categoria.get(c.motivo.categoria, 0) + 1
    decididos = [c for c in lt.cortes if c.estado != "candidato" or c.origen == "usuario"]
    quitado = 100 * (salida["total_s"] - despues) / salida["total_s"] if salida["total_s"] else 0.0
    respiraciones = sorted(r.respiracion_s for r in rangos if r.respiracion_s is not None)
    j = sum(1 for d in salida["splits"].values() if d < 0)
    lval = sum(1 for d in salida["splits"].values() if d > 0)
    decisiones = [
        f"Estilo {estilo}: respiraciones de {_fmt(e.respiracion[0])}–{_fmt(e.respiracion[2])} s según el contexto"
        + (f" (quedaron entre {_fmt(respiraciones[0])} y {_fmt(respiraciones[-1])} s)" if respiraciones else ""),
        f"Solo quité muletillas con confianza ≥ {_fmt(e.confianza_min)}; las dudosas quedan para que decidas "
        "(`evp candidatos listar`)",
        "En retomas y falsos arranques me quedé con la última toma completa",
        f"Puse {j} J y {lval} L de {len(nuevos)} cortes (objetivo de oficio 30–60 %)" if con_split
        else "Sin cortes J/L (pedido)",
        f"No toqué {len(decididos)} corte(s) que ya estaban decididos o son tuyos",
    ]
    if motivo_estilo:
        decisiones.insert(0, f"Elegí el estilo {estilo}: {motivo_estilo}")
    advertencias = []
    if quitado > AVISO_QUITADO:
        advertencias.append({"codigo": "PROPUESTA_QUITA_MUCHO",
                             "mensaje_es": f"La propuesta quitaría el {quitado:.0f} % del material. "
                                           "Revísala con calma."})
    dudosas = [(r, mid) for mid, tr in transcripciones.items()
               for r in mod_propuesta.voz_sin_transcribir([x.model_dump() for x in tr.regiones])]
    if dudosas:
        tramos = ", ".join(f"{r['inicio_s']:.1f}–{r['fin_s']:.1f} s" for r, _ in dudosas)
        advertencias.append({"codigo": "VOZ_SIN_TRANSCRIBIR",
                             "mensaje_es": f"Hay voz sin palabras escritas en {tramos}: no la corté como silencio. "
                                           "Vuelve a escuchar (puede ser un tropiezo o una repetición)."})
    datos = {
        "id": pid, "estilo": estilo, "creado": datetime.now(UTC).isoformat(timespec="seconds"),
        "version_linea_tiempo": info["version"],
        "parametros": {"respiracion": list(e.respiracion), "umbral_silencio_s": e.umbral_silencio_s,
                       "colchon_antes_s": e.colchon_antes_s, "colchon_despues_s": e.colchon_despues_s,
                       "confianza_min": e.confianza_min, "split": con_split},
        "cortes": [c.id for c in nuevos],
        "candidatos_por_corte": salida["por_corte"],
        "resumen": {"duracion_antes_s": round(salida["total_s"], 3), "duracion_despues_s": round(despues, 3),
                    "porcentaje_quitado": round(quitado, 1), "por_categoria": por_categoria,
                    "split": {"j": j, "l": lval, "factibles": salida["transiciones"], "total": len(nuevos)}},
        "lo_que_pediste": f"Primer corte en estilo {estilo}" if not motivo_estilo else "Primer corte",
        "decisiones_implicitas": decisiones,
    }
    datos["huella"] = huella_propuesta(datos)
    ruta = _ruta_propuesta(ref, pid)
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, datos)
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("propuesta", version=info["version"],
                                                              cantidad=len(nuevos), estado=estilo)
    r = datos["resumen"]
    texto = (f"📝 Propuesta {pid} ({estilo}): {len(nuevos)} corte(s) PROPUESTOS, ninguno aplicado.\n"
             f"   Duración: {_fmt(r['duracion_antes_s'])} s → {_fmt(r['duracion_despues_s'])} s "
             f"(−{r['porcentaje_quitado']:.0f} %).\n"
             f"   Lo que pediste: {datos['lo_que_pediste']}.\n   Lo que decidí yo:\n"
             + "\n".join(f"    • {d}" for d in decisiones))
    from evp.direccion import lecciones

    aplican = lecciones.listar(proy.cargar(ref).cliente_id, "edicion")
    if aplican:
        texto += "\n   🧠 Lecciones que tengo en cuenta:\n" + "\n".join(f"    • {x['sintoma']} → {x['solucion']}"
                                                                    for x in aplican[:5])
    return {"propuesta": datos, "version": info["version"], "_advertencias": advertencias, "resumen_es": texto,
            "lecciones": aplican}


def cortes_de(lt: LineaTiempo, pid: str) -> list[Corte]:
    return [c for c in lt.cortes if c.propuesta_id == pid]


def aplicar_decisiones(ref: str, pid: str, decisiones: dict[str, str], autor: str = "usuario") -> dict:
    """Aplica {corte: aprobado|rechazado} de UNA propuesta, todo o nada, con origen usuario."""
    resultado: dict = {}

    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        propios = {c.id: c for c in cortes_de(lt, pid)}
        for cid, estado in decisiones.items():
            c = propios.get(cid)
            if c is None:
                raise ErrorValidacion("CORTE_AJENO", f"El corte {cid} no es de la propuesta {pid}.")
            if c.estado != "candidato":
                raise ErrorValidacion("CORTE_NO_PENDIENTE", f"El corte {cid} ya está {c.estado}.")
            if estado not in ("aprobado", "rechazado"):
                raise ErrorValidacion("DECISION_INVALIDA", f"Decisión inválida para {cid}: {estado}.")
        for cid, estado in decisiones.items():
            propios[cid].estado = estado
            propios[cid].bloqueado = True
        resultado["aprobados"] = sorted(k for k, v in decisiones.items() if v == "aprobado")
        resultado["rechazados"] = sorted(k for k, v in decisiones.items() if v == "rechazado")
        return (f"Revisión de {pid} por el usuario: {len(resultado['aprobados'])} aprobado(s), "
                f"{len(resultado['rechazados'])} rechazado(s)")

    _, info = lt_ops._operar(ref, autor, cambio)
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        p.aprobaciones.append({"tipo": "revision_propuesta", "propuesta_id": pid,
                               "aprobados": len(resultado["aprobados"]), "rechazados": len(resultado["rechazados"]),
                               "fecha": datetime.now(UTC).isoformat(timespec="seconds")})
        proy.guardar(p)
    return {**resultado, "version": info["version"]}


def aprobar_propuesta(ref: str, pid: str, excepto: list[str] = (), rechazar_excepto: bool = False) -> dict:
    lt = versiones.actual(ref)
    pendientes = [c.id for c in cortes_de(lt, pid) if c.estado == "candidato"]
    if not pendientes:
        raise ErrorValidacion("PROPUESTA_SIN_PENDIENTES", f"La propuesta {pid} no tiene cortes pendientes.")
    desconocidos = [x for x in excepto if x not in pendientes]
    if desconocidos:
        raise ErrorValidacion("CORTE_AJENO", f"Estos cortes no están pendientes en {pid}: {', '.join(desconocidos)}.")
    decisiones = {c: ("rechazado" if c in excepto else "aprobado") for c in pendientes
                  if c not in excepto or rechazar_excepto}
    return aplicar_decisiones(ref, pid, decisiones)


def mostrar(ref: str, pid: str | None = None) -> dict:
    datos = cargar_propuesta(ref, pid)
    lt = versiones.actual(ref)
    _, palabras = lt_ops._contexto(ref)
    clips = {c.id: c for p in lt.pistas for c in p.clips}
    filas = []
    for c in cortes_de(lt, datos["id"]):
        ws = palabras.get(clips[c.clip_id].medio_id, [])
        antes = [w["texto"] for w in ws if w["fin_s"] <= c.inicio_ajustado_s + 1e-6][-5:]
        dentro = [w["texto"] for w in ws
                  if c.inicio_audio_s - 1e-6 <= w["inicio_s"] and w["fin_s"] <= c.fin_audio_s + 1e-6]
        despues = [w["texto"] for w in ws if w["inicio_s"] >= c.fin_ajustado_s - 1e-6][:5]
        filas.append({"corte": c.id, "estado": c.estado, "categoria": c.motivo.categoria, "motivo": c.motivo.texto,
                      "confianza": c.confianza, "inicio_s": c.inicio_ajustado_s, "fin_s": c.fin_ajustado_s,
                      "split_s": c.split_s,
                      "contexto": f"{' '.join(antes)} [{' '.join(dentro) or '···'}] {' '.join(despues)}".strip()})
    return {"propuesta": datos, "cortes": filas}


# --- CLI ---------------------------------------------------------------------------------------
def cli_proponer(args) -> dict:
    return proponer(args.proyecto, args.estilo, not args.sin_split)


def cli_mostrar(args) -> dict:
    d = mostrar(args.proyecto, args.propuesta)
    lineas = [f" • [{f['corte']}] {f['estado']:<10} {f['categoria']:<14} {f['confianza']:.2f}  «{f['contexto']}»"
              for f in d["cortes"]]
    return {**d, "resumen_es": f"Propuesta {d['propuesta']['id']} ({d['propuesta']['estilo']}):\n" + "\n".join(lineas)}


def cli_aprobar(args) -> dict:
    if not args.todos:
        raise ErrorValidacion("FALTA_TODOS", "Usa --todos (y --excepto si hace falta). Para cortes sueltos: "
                                             "`evp lt corte aprobar --origen usuario`.")
    excepto = [x.strip() for x in (args.excepto or "").split(",") if x.strip()]
    r = aprobar_propuesta(args.proyecto, args.propuesta, excepto, args.rechazar_excepto)
    return {**r, "resumen_es": f"✅ {len(r['aprobados'])} corte(s) aprobados y {len(r['rechazados'])} rechazados "
                               f"por el usuario (v{r['version']})."}

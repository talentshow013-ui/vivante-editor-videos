"""Render aislado, determinista y reanudable de una versión de la línea de tiempo (US5 fase 1; fase 2).

Orden: validar → resolver → montaje exacto (cuadros y muestras) → camas de audio en el host (room tone,
música, ambiente; solo WAV propios) → medición de loudness y render final en `evp-media` sin red.
"""

from __future__ import annotations

import os
import shutil
from datetime import UTC, datetime
from pathlib import Path

from evp import config
from evp import linea_tiempo as lt_ops
from evp.audio import room_tone
from evp.errores import ErrorInterno, ErrorSeguridad, ErrorValidacion
from evp.linea_tiempo import recalculo, validacion, versiones
from evp.proyecto import almacen, cache
from evp.proyecto import proyecto as proy
from evp.render import camas, loudness, montaje
from evp.render.plan_render import MARCA_LOUDNORM, planificar
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.seguridad.registro import Registro


def _entrada_de(ref: str, medio, modo: str) -> Path:
    base = proy.carpeta(ref) / "ingesta" / medio.id
    if modo == "previsualizacion" and "proxy" in medio.derivados:
        return base / medio.derivados["proxy"]
    if "copia_trabajo" in medio.derivados:
        return base / medio.derivados["copia_trabajo"]
    return Path(medio.ruta_origen)


def audio_trabajo(ref: str, medio) -> Path | None:
    nombre = medio.derivados.get("audio_trabajo")
    ruta = proy.carpeta(ref) / "ingesta" / medio.id / nombre if nombre else None
    return ruta if ruta and ruta.exists() else None


def _resolucion(lt, modo: str) -> tuple[int, int]:
    ancho, alto = lt.resolucion.ancho, lt.resolucion.alto
    if modo == "previsualizacion":
        factor = 720 / min(ancho, alto)
        if factor < 1:
            ancho, alto = int(round(ancho * factor / 2) * 2), int(round(alto * factor / 2) * 2)
    return ancho, alto


def _aviso_franjas(p, lt, m) -> list[dict]:
    """Salida vertical con material horizontal y sin reencuadre: quedaría con franjas negras (FR-607)."""
    if lt.resolucion.ancho >= lt.resolucion.alto:
        return []
    medios = {x.id: x for x in p.medios}
    for mid in {pz.medio_id for pz in m.video if pz.tipo == "principal"}:
        v = medios[mid].datos_tecnicos.video if medios[mid].datos_tecnicos else None
        if v and (v.alto if abs(v.rotacion_grados) % 180 == 90 else v.ancho) > \
                (v.ancho if abs(v.rotacion_grados) % 180 == 90 else v.alto):
            return [{"codigo": "REENCUADRE_RECOMENDADO",
                     "mensaje_es": "La salida es vertical y el material es horizontal: sin reencuadre quedan franjas "
                                   "negras. Actívalo con `evp reencuadre -p <ref> --activo si`."}]
    return []


def info_medios(p) -> dict[str, montaje.MedioInfo]:
    salida = {}
    for m in p.medios:
        dt = m.datos_tecnicos
        if dt is None:
            continue
        v = dt.video
        salida[m.id] = montaje.MedioInfo(dt.duracion_s, v.ancho if v else 0, v.alto if v else 0,
                                         v.rotacion_grados if v else 0, v is not None)
    return salida


def construir_montaje(ref: str, lt, estados: tuple[str, ...] = ("aprobado",), beats_programa=None
                      ) -> tuple[montaje.Montaje, dict, dict]:
    p = proy.cargar(ref)
    duraciones, palabras = lt_ops._contexto(ref)
    errores = validacion.validar(lt, duraciones, palabras)
    if errores:
        raise errores[0]
    resuelta = recalculo.resolver(lt, palabras, estados)
    cortes = [c for c in lt.cortes if c.estado in estados]
    m = montaje.construir(lt, resuelta["segmentos"], cortes, palabras, info_medios(p),
                          (lt.resolucion.ancho, lt.resolucion.alto), beats_programa)
    return m, resuelta, palabras


def _perfil_room_tone(ref: str, medio, audio: Path) -> dict | None:
    from evp.transcripcion import cargar, ruta_transcripcion

    if not ruta_transcripcion(ref, medio.id).exists():
        return None
    regiones = [r.model_dump() for r in cargar(ref, medio.id).regiones]
    huella = almacen.sha256_de_json(regiones)
    datos = cache.obtener(ref, "room_tone", medio.id, room_tone.VERSION,
                          lambda: {"perfil": room_tone.perfil(audio, regiones)}, {"regiones": huella})
    return datos["perfil"]


def _registrar(carpeta: Path, datos: dict) -> None:
    ruta = carpeta / "render.json"
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, datos)


def render(ref: str, modo: str, version: int | None = None, destino: str = "redes",
           estados: tuple[str, ...] = ("aprobado",), proposito: str = "render") -> dict:
    p = proy.cargar(ref)
    if not proy.consentimiento_vigente(p):
        raise ErrorSeguridad("CONSENTIMIENTO_VENCIDO",
                             "El consentimiento del titular está vencido: no se renderiza material de salud.")
    cambiados = proy.medios_con_huella_cambiada(p)
    if cambiados:
        raise ErrorValidacion("MEDIO_CAMBIADO", f"Estos medios cambiaron en Drive: {', '.join(cambiados)}. "
                                                "Revísalos antes de renderizar.")
    c = por_defecto()
    if not c.servicio_activo():
        raise ErrorSeguridad("SIN_AISLAMIENTO", f"El entorno aislado no está activo ({c.PISTA_ARRANQUE}). "
                                                "No se renderiza fuera del aislamiento.")
    lt = versiones.cargar_version(ref, version) if version else versiones.actual(ref)
    m, _, palabras = construir_montaje(ref, lt, estados)
    plan_musica = None
    if lt.musica is not None:
        from evp.edicion import musica as musica_lt

        plan_musica = musica_lt.plan_para_render(ref, lt, m, palabras)
        m, _, _ = construir_montaje(ref, lt, estados, plan_musica["beats_programa"])
    info_reencuadre, avisos_reencuadre = None, []
    if lt.reencuadre.activo:  # fase 6: la ventana vertical sigue a la persona (antes de gráficos, silueta y caras)
        from evp.render import reencuadre

        m, info_reencuadre, avisos_reencuadre = reencuadre.aplicar(ref, lt, m)
    else:
        avisos_reencuadre = _aviso_franjas(p, lt, m)
    spec = None
    if lt.subtitulos.activo or lt.graficos:  # fase 3: se revisa ANTES de gastar tiempo de render
        from evp.graficos import anti_ia
        from evp.graficos import render as graf
        from evp.proyecto.clientes import cargar_cliente
        from evp.proyecto.perfil import cargar_perfil

        perfil = cargar_perfil(p.cliente_id)
        per = graf.personalidad(lt, perfil, cargar_cliente(p.cliente_id).nicho)
        spec, avisos_graficos, bloques = graf.construir_especificacion(lt, m, palabras, per, graf.es_lienzo(p, m))
        fallos = anti_ia.revisar(spec)
        if fallos:
            resumen = "; ".join(f"{x['regla']} {x['nombre']} ({x['detalle']})" for x in fallos[:4])
            raise ErrorValidacion("GRAFICOS_SE_VEN_IA", f"Los gráficos no pasan los chequeos anti-IA: {resumen}.",
                                  {"fallos": fallos})
        estilo = graf.estilo_de(perfil, per.nombre)
    medios = {x.id: x for x in p.medios}
    orden_usados = list(dict.fromkeys(x.medio_id for x in [*m.video, *m.audio]))
    montajes: dict[Path, str] = {}
    rutas_contenedor: dict[str, str] = {}
    for mid in orden_usados:
        ruta = _entrada_de(ref, medios[mid], modo)
        if not ruta.exists():
            raise ErrorValidacion("ENTRADA_NO_EXISTE", f"Falta el archivo de trabajo de «{ruta.name}».")
        destino_dir = montajes.setdefault(ruta.parent, f"/in{len(montajes)}")
        rutas_contenedor[mid] = f"{destino_dir}/{ruta.name}"
    objetivo = config.CONFIG.loudness.get(destino, config.CONFIG.loudness["redes"])

    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        render_id = p.contadores.siguiente("render")
        p.renders.append(render_id)
        proy.guardar(p)
    renders = proy.carpeta(ref) / "renders"
    tmp, final = renders / f".tmp-{render_id}", renders / render_id
    tmp.mkdir(parents=True, exist_ok=True)
    registro = {"id": render_id, "version_linea_tiempo": lt.version, "modo": modo, "destino": destino,
                "proposito": proposito, "estados_cortes": list(estados),
                "estado": "en_curso", "inicio": datetime.now(UTC).isoformat(timespec="seconds"),
                "herramientas": {"imagen_media": f"evp-media@{c.digest_esperado(config.IMAGEN_MEDIA)}",
                                 "ffmpeg": "9.0.2"}, "segmentos": len(m.tramos),
                "montaje": m.resumen(), "transiciones_audio_s": m.transiciones_audio_s(),
                "inserciones": [{k: r[k] for k in ("id", "estado", "cuadro_ini", "cuadro_fin")}
                                for r in m.inserciones],
                "advertencias": [*m.advertencias, *avisos_reencuadre], "reencuadre": info_reencuadre}
    log = Registro(proy.carpeta(ref) / "logs" / "evp.jsonl")
    try:
        room = None
        if lt.audio.room_tone:
            fuentes = {}
            for mid in {x.medio_id for x in m.audio}:
                audio = audio_trabajo(ref, medios[mid])
                perfil = _perfil_room_tone(ref, medios[mid], audio) if audio else None
                if perfil:
                    fuentes[mid] = (audio, perfil["inicio_s"], perfil["fin_s"])
            if fuentes:
                registro["room_tone"] = camas.generar_room(tmp / "room.wav", m, fuentes)
                room = "/salida/room.wav"
            else:
                registro["room_tone"] = {"parches": 0, "motivo": "sin_pausas_limpias"}
        ambientes = {r["medio_id"]: a for r in m.inserciones if r["estado"] == "vigente" and r["audio"] == "ambiente"
                     and (a := audio_trabajo(ref, medios[r["medio_id"]])) is not None}
        cama = None
        if plan_musica or ambientes:
            camas.generar_camas(tmp / "camas.wav", m, plan_musica, ambientes)
            cama = "/salida/camas.wav"
        if plan_musica:
            registro["musica"] = {k: v for k, v in plan_musica.items() if k not in ("audio", "curva")}
        capas, grano = None, 0.0
        if spec is not None and spec.elementos:
            velos_info = None
            if lt.motion.velo_contraste:  # FR-408: se mide el fondo real detrás del texto; velo solo donde falta
                from evp.graficos import velo as mod_velo
                from evp.verificacion.imagen import hex_a_rgb

                previa = graf.renderizar(tmp, spec, estilo, per, m.cuadros_totales, lt.motion.motion_blur, render_id,
                                         solo_auditar=True)
                medidas = mod_velo.medir(tmp, spec, m, previa["cajas"], rutas_contenedor,
                                         [Montaje(o, d) for o, d in montajes.items()], hex_a_rgb(estilo.texto))
                spec.velos = mod_velo.velos(spec, medidas)
                velos_info = {"medidos": len(medidas),
                              "velos": [{"id": v["id"], "elementos": v["elementos"], "alfa": v["alfa"]}
                                        for v in spec.velos],
                              "sin_velo_bajo_minimo": sorted(k for k, x in medidas.items()
                                                             if x["razon_sin_velo"] < x["minimo"])}
            g = graf.renderizar(tmp, spec, estilo, per, m.cuadros_totales, lt.motion.motion_blur, render_id)
            capas = g["capas"]
            grano = lt.motion.grano if lt.motion.grano is not None else per.grano
            registro["graficos"] = {"personalidad": per.nombre, "elementos": len(spec.elementos),
                                    "subtitulos": len(bloques), "capas": [c["nombre"] for c in capas],
                                    "renderizados": g["renderizados"], "navegador": g["navegador"],
                                    "segundos": g["segundos"], "fallos_auditoria": g["fallos_auditoria"],
                                    "avisos": avisos_graficos, "grano": grano, "cajas": g["cajas"],
                                    "color_texto": g["color_texto"], "velo_contraste": velos_info}
            if bloques:
                graf.escribir_srt(tmp / "subtitulos.srt", bloques)
        privacidad = None
        if lt.privacidad.difuminar:
            from evp.qa import privacidad as priv

            ancho_r, alto_r = _resolucion(lt, modo)
            privacidad = priv.plan_difuminado(ref, lt, m, ancho_r, alto_r)
            for i, pz in enumerate(privacidad, 1):
                lineas = [f"{t:.4f} crop@pc{i} x {x}, crop@pc{i} y {y}, overlay@po{i} x {x}, overlay@po{i} y {y};"
                          for t, x, y in pz["posiciones"]]
                (tmp / f"privacidad_{i}.cmd").write_text("\n".join(lineas) + "\n", encoding="utf-8")
                pz["comandos"] = f"/salida/privacidad_{i}.cmd"
            registro["privacidad"] = {"difuminadas": [pz["clave"][:12] + pz["clave"][64:] for pz in privacidad],
                                      "cuadros": sum(len(pz["posiciones"]) for pz in privacidad)}
        detras = None
        if spec is not None and any(x.capa == "detras" for x in spec.elementos):
            from evp.graficos import detras as mod_detras

            lista = mod_detras.tramos(spec, m)
            detras = mod_detras.calcular_mates(tmp, m, lista, rutas_contenedor,
                                               [Montaje(o, d) for o, d in montajes.items()], _resolucion(lt, modo))
            registro["detras_de_persona"] = [{"elemento": x["elemento"], "cuadros": x["cuadro_fin"] - x["cuadro_ini"]}
                                             for x in detras]
        plan = planificar(m, rutas_contenedor, _resolucion(lt, modo), modo, lt.audio.cadena_voz, room, cama,
                          capas, grano, privacidad, detras)
        entradas = [x for ruta in plan.entradas for x in (ruta if isinstance(ruta, list) else ["-i", ruta])]
        vols = [Montaje(origen, destino_c) for origen, destino_c in montajes.items()]
        (tmp / "grafo_audio.txt").write_text(
            plan.grafo_audio.replace(MARCA_LOUDNORM, loudness.filtro_primera_pasada(objetivo)), encoding="utf-8")
        r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-hide_banner", *entradas,
                                             "-/filter_complex", "/salida/grafo_audio.txt", "-map", "[aout]",
                                             "-f", "null", "-"], montajes=vols, salida_rw=tmp)
        if r.codigo != 0:
            raise ErrorInterno("RENDER_FALLIDO", "Falló la medición de loudness.", {"final": r.errores[-600:]})
        medicion = loudness.parsear_medicion(r.errores)
        (tmp / "grafo.txt").write_text(
            plan.grafo.replace(MARCA_LOUDNORM, loudness.filtro_segunda_pasada(medicion, objetivo)), encoding="utf-8")
        salida = f"{render_id}.mp4"
        r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-hide_banner", "-y", *entradas,
                                             "-/filter_complex", "/salida/grafo.txt", *plan.argumentos_salida,
                                             f"/salida/{salida}"], montajes=vols, salida_rw=tmp)
        if r.codigo != 0 or not (tmp / salida).exists():
            raise ErrorInterno("RENDER_FALLIDO", "Falló el render.", {"final": r.errores[-800:]})
        for intermedio in ("room.wav", "camas.wav"):
            (tmp / intermedio).unlink(missing_ok=True)
        shutil.rmtree(tmp / "graficos", ignore_errors=True)  # cuadros PNG: se conserva solo la composición
        shutil.rmtree(tmp / "mates", ignore_errors=True)
        if final.exists():
            shutil.rmtree(final)
        os.replace(tmp, final)
        registro.update(estado="completo", fin=datetime.now(UTC).isoformat(timespec="seconds"),
                        ruta=str(final / salida), medicion_loudness=medicion)
        _registrar(final, registro)
        log.evento("render_completo", render_id=render_id, version=lt.version,
                   duracion_s=round(plan.duracion_s, 2))
        return {**registro, "resumen_es": f"✅ Render {render_id} listo ({modo}, v{lt.version})."}
    except BaseException as e:
        shutil.rmtree(tmp, ignore_errors=True)
        final.mkdir(parents=True, exist_ok=True)
        estado = "interrumpido" if isinstance(e, KeyboardInterrupt) else "fallido"
        registro.update(estado=estado, fin=datetime.now(UTC).isoformat(timespec="seconds"))
        _registrar(final, registro)
        log.evento("render_" + estado, render_id=render_id)
        raise


# --- CLI ---------------------------------------------------------------------------------------
def cli_render(args) -> dict:
    resultado = render(args.proyecto, args.modo, args.version, args.destino)
    from evp.verificacion import informe

    verificacion = informe.verificar(args.proyecto, resultado["id"])
    resultado["verificacion"] = verificacion["veredicto"]
    resultado["resumen_es"] += (" Verificación: ✅ entregable." if verificacion["veredicto"] == "entregable"
                                else f" Verificación: ⛔ no entregable ({', '.join(verificacion['motivos'])}).")
    return resultado

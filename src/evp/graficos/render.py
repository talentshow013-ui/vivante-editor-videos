"""Render de gráficos (FR-314/315): especificación → composición → evp-motion (sin red) → capas PNG con alfa.

- `construir_especificacion`: subtítulos y gráficos de la línea de tiempo en tiempo de PROGRAMA (montaje).
- `plan_capa`: por cuadro, transparente (v), copiar un cuadro idéntico (c) o renderizar (r) — research R303.
- `renderizar`: escribe la composición autocontenida, ejecuta el renderizador aislado y audita los cuadros.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno, ErrorValidacion
from evp.graficos import anti_ia, composicion, subtitulos
from evp.graficos import especificacion as es
from evp.graficos import tokens as tk
from evp.linea_tiempo.modelo import LineaTiempo, ObjetivoPalabra
from evp.proyecto import almacen
from evp.seguridad.contenedor import Montaje, por_defecto

SUBCUADROS_BLUR = tk.SUBCUADROS_BLUR
RECURSOS_FUENTE = {"inter": "inter", "geist": "geist", "source serif 4": "source-serif-4"}
BLANCO_CALIDO = {"lujo_editorial": "#F5F1EA", "clinico_sereno": "#F7F4EE"}


def carpeta_recursos() -> Path:
    return config.evp_home() / "recursos"


def _leer_recurso(rid: str, nombre: str) -> bytes:
    ruta = carpeta_recursos() / rid / nombre
    if not ruta.exists():
        raise ErrorValidacion("RECURSOS_FALTAN", "Faltan los recursos gráficos (GSAP y fuentes). Instálalos con "
                                                 "`evp recursos descargar --confirmo`.")
    return ruta.read_bytes()


def _verificar_recursos() -> None:
    from evp import entorno

    malos = [r for r in entorno._descargar_mod().verificar_recursos() if not r["ok"]]
    if malos:
        raise ErrorValidacion("RECURSOS_ALTERADOS", "Los recursos gráficos no coinciden con RECURSOS.lock "
                                                    "(o faltan): `evp recursos descargar --confirmo`.")


def _fuente_de(familia: str, archivo: str | None, rol: str) -> composicion.Fuente:
    css = {"titulos": "EVP Titulos", "texto": "EVP Texto", "subtitulos": "EVP Subtitulos", "cifras": "EVP Cifras"}[rol]
    clave = familia.strip().lower()
    if clave in RECURSOS_FUENTE:
        rid = RECURSOS_FUENTE[clave]
        return composicion.Fuente(css, [(_leer_recurso(rid, f"{rid}-latin-wght-normal.woff2"), composicion.LATIN),
                                        (_leer_recurso(rid, f"{rid}-latin-ext-wght-normal.woff2"),
                                         composicion.LATIN_EXT)])
    if archivo and Path(archivo).suffix.lower() in (".woff2", ".ttf", ".otf") and Path(archivo).is_file():
        return composicion.Fuente(css, [(Path(archivo).read_bytes(), "")])
    raise ErrorValidacion("FUENTE_NO_DISPONIBLE",
                          f"La tipografía «{familia}» no está entre los recursos verificados (Inter, Geist, Source "
                          "Serif 4) ni tiene su archivo .woff2 con licencia en el perfil.")


def estilo_de(perfil, personalidad: str) -> composicion.Estilo:
    familias = {t.rol: (t.familia, t.archivo) for t in (perfil.tipografias if perfil else [])}
    texto = familias.get("texto", ("Inter", None))
    fuentes = {rol: _fuente_de(*familias.get(rol, texto), rol) for rol in composicion.ROLES}
    for t in (perfil.tipografias if perfil else []):   # peso y espaciado de la marca, por rol
        if t.rol in fuentes:
            fuentes[t.rol].peso, fuentes[t.rol].tracking_em = t.peso, t.tracking_em
    acento = perfil.colores[0].hex if perfil and perfil.colores else "#D9D4C7"
    acento2 = perfil.colores[1].hex if perfil and len(perfil.colores) > 1 else None
    return composicion.Estilo(texto=BLANCO_CALIDO.get(personalidad, "#F7F4EE"), acento=acento, acento2=acento2,
                              fuentes=fuentes)


def es_lienzo(p, m) -> bool:
    """¿La imagen del programa es un lienzo generado (explicativo sin grabación)?"""
    usados = {t.medio_id for t in m.tramos}
    return any((x.sintetico or {}).get("tipo") == "voz+lienzo" for x in p.medios if x.id in usados)


def personalidad(lt: LineaTiempo, perfil, nicho: str | None) -> tk.Personalidad:
    return tk.personalidad_para(lt.motion.personalidad or (perfil.personalidad_motion if perfil else None), nicho)


def _bordes_en_programa(m, mid: str, w: dict, fps: float) -> tuple[float | None, float | None]:
    """Inicio y fin de una palabra en tiempo de programa. Los cortes de imagen caen en la rejilla de cuadros: un corte
    que empieza justo donde termina la palabra (12,41 s) se redondea a 12,40 s y su último centésimo queda «dentro»
    del corte. La palabra se oye entera, así que se tolera hasta 2 cuadros en cada borde (Iteria video 01: se perdía
    «prestar» del subtítulo)."""
    ini, fin = w["inicio_s"], max(w["inicio_s"], w["fin_s"] - 1e-3)
    a = next((x for d in (0, 1, 2) if (x := m.programa_de(mid, min(fin, ini + d / fps))) is not None), None)
    b = next((x for d in (0, 1, 2) if (x := m.programa_de(mid, max(ini, fin - d / fps))) is not None), None)
    if a is not None and b is not None and b < a:
        return None, None            # el corte se llevó el centro de la palabra: no es la misma palabra
    return a, b


def construir_especificacion(lt: LineaTiempo, m, palabras: dict[str, list[dict]], p: tk.Personalidad,
                             lienzo: bool = False) -> tuple[es.Especificacion, list[dict], list[subtitulos.Bloque]]:
    """`lienzo`: la imagen es un fondo generado (explicativo): el cuadro 0 debe mostrar el gancho."""
    ancho, alto = lt.resolucion.ancho, lt.resolucion.alto
    fps = float(m.fps)
    plat = tk.factor_plataforma(ancho, alto)
    e = es.Especificacion(ancho, alto, fps, round(m.duracion_s, 6), p.nombre)
    avisos: list[dict] = []
    bloques: list[subtitulos.Bloque] = []
    medios_principales = {t.medio_id for t in m.tramos}
    en_programa = []
    for mid in medios_principales:
        for w in palabras.get(mid, []):
            a, b = _bordes_en_programa(m, mid, w, fps)
            if a is not None and b is not None:
                en_programa.append({"id": w["id"], "texto": subtitulos.cifras_es_co(w["texto"]), "inicio_s": a,
                                    "fin_s": b + 1e-3})
    en_programa.sort(key=lambda w: w["inicio_s"])
    if lt.subtitulos.activo:
        max_linea = min(lt.subtitulos.max_caracteres_linea, composicion.capacidad_subtitulo(ancho, alto))
        bloques = subtitulos.segmentar(en_programa, fps, lt.subtitulos.estilo or p.captions, max_linea,
                                       lt.subtitulos.max_lineas)
        e.palabras = [dict(w) for w in en_programa]
        for i, b in enumerate(bloques, 1):
            el, tw = es.subtitulo(f"s{i:04d}", b, p, fps)
            e.elementos.append(el)
            e.tweens += tw
    posicion_palabra = {w["id"]: (mid, w["inicio_s"]) for mid, ws in palabras.items() for w in ws}
    for g in lt.graficos:
        if isinstance(g.ancla, ObjetivoPalabra):
            origen = posicion_palabra.get(g.ancla.palabra_id)
            t = m.programa_de(*origen) if origen else None
        else:
            t = m.programa_de(g.ancla.medio_id, g.ancla.tiempo_origen_s)
        if t is None:
            avisos.append({"codigo": "GRAFICO_ANCLA_ELIMINADA", "mensaje_es": f"El gráfico {g.id} quedó dentro de un "
                                                                              "corte: no se dibuja (revísalo)."})
            continue
        inicio = max(0.0, t + g.desplazamiento_s)
        duracion = max(0.0, e.duracion_s - tk.a_rejilla(inicio, fps)) if g.tipo == "cierre" else g.duracion_s
        textos = list(g.textos)
        if g.tipo == "titulo":
            textos = composicion.lineas_de_titulo(textos, ancho, alto)
            if len(textos) != len(g.textos):
                avisos.append({"codigo": "TITULO_PARTIDO", "t_s": round(inicio, 3),
                               "mensaje_es": f"{g.id}: una línea no cabía y se partió por sentido en "
                                             f"{len(textos)} líneas ({' / '.join(textos)}). Si prefieres otro corte, "
                                             "escribe tú las líneas (más de 2 pesa en 9:16)."})
        if g.tipo == "tarjeta":
            pasos_s = []
            for paso in g.pasos:      # cada paso ocurre cuando se dice su palabra
                origen_p = posicion_palabra.get(paso.palabra_id)
                tp = m.programa_de(*origen_p) if origen_p else None
                if tp is None:
                    avisos.append({"codigo": "PASO_SIN_PALABRA", "mensaje_es": f"Un paso de {g.id} quedó dentro "
                                                                              "de un corte: se reparte solo."})
                else:
                    pasos_s.append(tp)
            el, tw = es.tarjeta(g.id, textos, inicio, p, fps, plat, alto, duracion, g.motivo, g.plantilla,
                                sorted(pasos_s))
        else:
            el, tw = es.CONSTRUCTORES[g.tipo](g.id, textos, inicio, p, fps, plat, alto, duracion, g.motivo)
        el.datos.update({"ancla_s": round(t, 6), "entrada": g.entrada})
        if g.entrada == "compuesta":
            el, tw = es.compuesto(el, tw)
        if g.detras_de_persona and g.tipo == "titulo":
            el.capa = "detras"
        if g.tipo != "cierre" and el.fin_s > e.duracion_s + 1e-6:
            avisos.append({"codigo": "GRAFICO_CORTADO", "mensaje_es": f"El gráfico {g.id} termina después del final "
                                                                      "del video: muévelo antes."})
        e.elementos.append(el)
        e.tweens += tw
    avisos += anti_ia.avisos_subtitulos(e)
    frases = [(f[0]["inicio_s"], f[-1]["fin_s"]) for f in subtitulos.frases(en_programa)]
    avisos += anti_ia.avisos_sincronia(e, frases) + anti_ia.avisos_tipografia(e)
    avisos += anti_ia.avisos_gancho_y_cierre(e, en_programa[-1]["fin_s"] if en_programa else None, lienzo)
    return e, avisos, bloques


def plan_capa(e: es.Especificacion, capa: str, fps_capa: float, total: int) -> list[list]:
    elementos = [x for x in e.elementos if x.capa == capa]
    ids = {x.id for x in elementos}
    tweens = [t for t in e.tweens if t.elemento in ids]
    velos = [v for v in e.velos if v["capa"] == capa]
    acciones: list[list] = []
    clave_previa, ultimo = None, None
    for n in range(total):
        t = n / fps_capa
        visibles = frozenset([*(x.id for x in elementos if x.inicio_s - 1e-9 <= t < x.fin_s - 1e-9),
                              *(v["id"] for v in velos if v["inicio_s"] - 1e-9 <= t < v["fin_s"] - 1e-9)])
        if not visibles:
            acciones.append(["v"])
            clave_previa = None
            continue
        activo = any(tw.inicio_s - 1e-9 <= t <= tw.fin_s + 1e-9 for tw in tweens if tw.elemento in visibles) or any(
            v["id"] in visibles and not (v["hold0"] + 1e-9 <= t <= v["hold1"] - 1e-9) for v in velos)
        clave = None if activo else visibles
        if clave is not None and clave == clave_previa and ultimo is not None:
            acciones.append(["c", ultimo])
        else:
            acciones.append(["r", round(t, 6)])
            ultimo = n
        clave_previa = clave
    return acciones


def renderizar(tmp: Path, e: es.Especificacion, estilo: composicion.Estilo, p: tk.Personalidad, total_cuadros: int,
               motion_blur: bool, id_composicion: str, solo_auditar: bool = False) -> dict:
    """`solo_auditar`: no pinta ningún cuadro; solo devuelve las cajas de texto de cada hold (para medir el fondo)."""
    _verificar_recursos()
    gsap_js = _leer_recurso("gsap", "gsap.min.js").decode("utf-8")
    ease_js = _leer_recurso("gsap", "CustomEase.min.js").decode("utf-8")
    comp = tmp / "graficos_comp"
    comp.mkdir(parents=True, exist_ok=True)
    (comp / "composicion.html").write_text(composicion.construir(e, estilo, gsap_js, ease_js, id_composicion),
                                           encoding="utf-8")
    capas = []
    if not solo_auditar and any(x.capa == "subtitulos" for x in e.elementos):
        capas.append({"nombre": "subtitulos", "fps": e.fps, "blur": False})
    blur = motion_blur and p.motion_blur
    for nombre in ("graficos", "detras"):
        if not solo_auditar and any(x.capa == nombre for x in e.elementos):
            capas.append({"nombre": nombre, "fps": e.fps * (SUBCUADROS_BLUR if blur else 1), "blur": blur})
    auditar = [{"t": round((x.hold[0] + x.hold[1]) / 2, 6), "capa": x.capa, "elemento": x.id}
               for x in e.elementos if x.hold[1] > x.hold[0]]
    # Barrido denso (cada 0,25 s, máx. 1200 instantes): textos que se enciman DE VERDAD en el cuadro, en movimiento.
    paso = max(0.25, e.duracion_s / 1200)
    capas_texto = sorted({x.capa for x in e.elementos})
    auditar += [{"t": round(i * paso, 6), "capa": c, "denso": True} for i in range(int(e.duracion_s / paso) + 1)
                for c in capas_texto]
    trabajo = {"html": "/comp/composicion.html", "ancho": e.ancho, "alto": e.alto,
               "sandbox": por_defecto().sandbox_motion(),
               "capas": [{"nombre": c["nombre"],
                          "acciones": plan_capa(e, c["nombre"], c["fps"],
                                                total_cuadros * (SUBCUADROS_BLUR if c["blur"] else 1))}
                         for c in capas],
               "auditar": auditar}
    (comp / "trabajo.json").write_text(json.dumps(trabajo), encoding="utf-8")
    salida = tmp / "graficos"
    r = por_defecto().ejecutar(config.IMAGEN_MOTION, ["/comp/trabajo.json"], montajes=[Montaje(comp, "/comp")],
                               salida_rw=salida, timeout_s=6 * 3600)
    lineas = [x for x in r.texto.strip().splitlines() if x.startswith("{")]
    informe = json.loads(lineas[-1]) if lineas else {"ok": False, "error": r.errores[-800:]}
    if r.codigo != 0 or not informe.get("ok"):
        raise ErrorInterno("GRAFICOS_FALLIDOS", f"Falló el render de gráficos: {informe.get('error', 'sin detalle')}")
    fallos = anti_ia.auditar_cuadros(informe.get("auditoria") or [], e)
    tipos = {x.id: x.tipo for x in e.elementos}
    cajas = [{"t": a["t"], "tipo": tipos.get(c["id"]), **c} for a in informe.get("auditoria") or []
             if not a.get("denso")    # el contraste se mide con el texto quieto y completo, no en plena entrada
             for c in (a.get("resultado") or {}).get("cajas", [])]
    return {"capas": [{**c, "ruta": f"/salida/graficos/{c['nombre']}/%06d.png"} for c in capas],
            "renderizados": informe.get("capas"), "navegador": informe.get("navegador"),
            "segundos": informe.get("segundos"), "fallos_auditoria": fallos, "cajas": cajas,
            "color_texto": estilo.texto}


def escribir_srt(destino: Path, bloques: list[subtitulos.Bloque]) -> None:
    with almacen.bloqueo(destino):
        almacen.escribir_bytes_atomico(destino, subtitulos.a_srt(bloques).encode("utf-8"))


def limpiar_cuadros(tmp: Path) -> None:
    shutil.rmtree(tmp / "graficos", ignore_errors=True)

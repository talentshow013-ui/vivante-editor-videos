"""Chequeos "¿se ve IA?" (conocimiento/02 §7; FR-311/312). Cada uno tiene su control negativo en las pruebas.

- `revisar(especificacion)`: antes del render, sobre los tweens (Q1, Q2, Q4, Q5, Q7, Q8, Q9, Q10, Q11, Q13, Q29,
  Q30, Q33).
- `auditar_cuadros(auditoria, ...)`: después de dibujar, sobre las cajas medidas en el navegador (Q12, Q19,
  JERARQUIA, zona segura y carga de fuentes).
- `avisos_*`: lo que no bloquea pero el agente debe corregir (sincronía con la voz, puntuación, gancho y cierre).
"""

from __future__ import annotations

from collections import Counter

from evp.graficos import composicion, zonas
from evp.graficos import tokens as tk
from evp.graficos.especificacion import Especificacion, lectura_cierre, lectura_golpe
from evp.graficos.subtitulos import MAX_CPS, MAX_S, MIN_S

NOMBRES = {
    "Q1": "Una misma curva y duración en más del 50 % de las animaciones",
    "Q2": "Curva fuera de las curvas de la marca",
    "Q4": "Curva lineal o prohibida",
    "Q5": "Curva por defecto o sin declarar",
    "Q7": "Más de un protagonista animando a la vez",
    "TITULO_ANCHO": "Una línea de gráfico no cabe en la zona segura: se saldría del cuadro",
    "SUBTITULO_DESFASADO": "Se dice una palabra y su subtítulo no está en pantalla",
    "GRAFICO_ADELANTADO": "Un gráfico entra animado antes de que se diga su palabra",
    "JERARQUIA": "Título y subtítulo casi pegados: ninguno manda (hace falta ≥ 6 % del alto de aire)",
    "ENCIMADOS_EN_CUADRO": "Dos textos se enciman en el cuadro (medido en el navegador, en movimiento)",
    "ENCIMADOS": "Dos gráficos visibles a la vez en la misma zona (se enciman)",
    "Q8": "Demasiados elementos animando a la vez",
    "Q9": "Hold más corto que el tiempo de lectura",
    "Q10": "Título que se lee a más de 13 caracteres por segundo",
    "Q11": "Subtítulo fuera de 0,83–7 s",
    "Q12": "Texto demasiado pequeño",
    "Q13": "Overshoot por encima del techo de la personalidad",
    "Q19": "Los gráficos ocupan demasiado del cuadro",
    "Q29": "Tiempos fuera de la rejilla de cuadros",
    "Q30": "Azar o bucles infinitos (no determinista)",
    "Q33": "Animación sin motivo escrito",
    "ZONA": "Texto fuera de la zona segura de la plataforma",
    "FUENTE": "Una fuente no cargó (se vería la del sistema)",
    "NO_VISIBLE": "Un gráfico no se ve en el momento en que debería leerse",
}
MIN_TWEENS_Q1 = 6
AIRE_JERARQUIA = 0.06       # conocimiento/02 §7.3: entre titular y subtítulo, ≥ 6 % del alto (revisor r0001: 3 %)
INVADE_FRASE_S = 0.5        # un título puede quedarse hasta 0,5 s en la frase siguiente
COLA_SIN_CIERRE_S = 1.5     # después de la última palabra, más de 1,5 s sin placa de cierre es una cola muerta
ADELANTO_MAX_S = 0.2        # un gráfico anticipa su palabra como mucho 0,2 s (6 cuadros): más se siente desfasado
TEXTO_MIN_PX_1080 = 40.0
LEGAL_MIN_PX_1080 = 30.0   # conocimiento/03 §2.3: legales 30 px mínimo en 1080


def _bezier_y_max(curva: str) -> float:
    try:
        _, y1, _, y2 = (float(x) for x in tk.CURVAS[curva].split(","))
    except (KeyError, ValueError):
        return 1.0
    ts = [i / 200 for i in range(201)]
    return max(3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t ** 2 * y2 + t ** 3 for t in ts)


def _fallo(regla: str, detalle: str, t: float | None = None) -> dict:
    fallo = {"regla": regla, "nombre": NOMBRES[regla], "detalle": detalle}
    if t is not None:
        fallo["t_s"] = round(t, 3)
    return fallo


def revisar(e: Especificacion) -> list[dict]:
    p = tk.PERSONALIDADES[e.personalidad]
    fallos: list[dict] = []
    graficos = [t for t in e.tweens if t.rol != "texto"]
    todos = e.tweens
    for t in todos:
        if not t.curva:
            fallos.append(_fallo("Q5", f"{t.selector} sin curva"))
        elif any(t.curva.startswith(x) for x in tk.PROHIBIDAS):
            fallos.append(_fallo("Q4", f"{t.selector} usa «{t.curva}»", t.inicio_s))
        elif t.curva not in tk.CURVAS:
            fallos.append(_fallo("Q2", f"{t.selector} usa «{t.curva}», que no es un token"))
        if not (t.motivo or "").strip():
            fallos.append(_fallo("Q33", f"{t.selector} no dice por qué se mueve"))
        for x in (t.inicio_s, t.duracion_s):
            if abs(x * e.fps - round(x * e.fps)) > 1e-3:
                fallos.append(_fallo("Q29", f"{t.selector}: {x:.4f} s no cae en un cuadro", t.inicio_s))
                break
        for clave in ("repeat", "yoyo", "random"):
            if clave in t.desde or clave in t.hasta:
                fallos.append(_fallo("Q30", f"{t.selector} usa «{clave}»"))
        if t.curva in tk.CURVAS and _bezier_y_max(t.curva) > 1 + p.overshoot_max + 1e-6:
            fallos.append(_fallo("Q13", f"{t.selector}: overshoot de la curva «{t.curva}»"))
    for t in graficos:
        if t.curva in tk.CURVAS and t.curva not in p.curvas:
            fallos.append(_fallo("Q2", f"{t.selector} usa «{t.curva}», que no es de la personalidad {p.nombre}"))
    if len(graficos) >= MIN_TWEENS_Q1:
        pares = Counter((t.curva, round(t.duracion_s, 3)) for t in graficos)
        par, n = pares.most_common(1)[0]
        if n / len(graficos) > 0.5:
            fallos.append(_fallo("Q1", f"«{par[0]}» de {par[1]} s en {n} de {len(graficos)} animaciones"))
    # Concurrencia (Q7, Q8), muestreando cada cuadro donde empieza algo.
    entradas = [t for t in graficos if t.tipo != "salida"]
    for inicio in sorted({t.inicio_s for t in entradas}):
        activos = [t for t in entradas if t.inicio_s <= inicio + 1e-9 < t.fin_s]
        heroes = {t.elemento for t in activos if t.rol == "hero"}
        if len(heroes) > 1:
            fallos.append(_fallo("Q7", f"protagonistas a la vez: {', '.join(sorted(heroes))}", inicio))
        elementos = {t.elemento for t in activos}
        if len(elementos) > p.max_simultaneos:
            fallos.append(_fallo("Q8", f"{len(elementos)} elementos animando a la vez (máx. {p.max_simultaneos})",
                                 inicio))
    # Dos gráficos quietos en la misma zona a la vez se enciman (Q7/Q8 solo miran lo que se ANIMA): el siguiente
    # entra cuando el anterior ya salió; se toleran 2 cuadros de cruce.
    zona = {"titulo": "centro", "cifra": "centro", "cierre": "centro", "golpe": "centro", "tarjeta": "centro",
            "rotulo": "rotulo", "legal": "legal"}
    visibles = sorted((el for el in e.elementos if el.capa in ("graficos", "detras") and el.tipo in zona),
                      key=lambda x: x.inicio_s)
    for i, a in enumerate(visibles):
        for b in visibles[i + 1:]:
            if zona[a.tipo] == zona[b.tipo] and b.inicio_s < a.fin_s - 2 / e.fps - 1e-9:
                fallos.append(_fallo("ENCIMADOS", f"{a.id} y {b.id} a la vez ({b.inicio_s:.2f}–{a.fin_s:.2f} s)",
                                     b.inicio_s))
    fallos += _sincronia_con_la_voz(e)
    util = composicion.ancho_util(e.ancho, e.alto)
    for el in e.elementos:
        for parte, (px, tracking) in composicion.tamanos_texto(el.tipo, e.ancho, e.alto).items():
            valor = el.datos.get(parte)
            for linea in (valor if isinstance(valor, list) else [valor or ""]):
                estimado = composicion.ancho_estimado(linea, px, tracking)
                if estimado > util:
                    fallos.append(_fallo("TITULO_ANCHO", f"{el.id}: «{linea}» (~{estimado:.0f} px de {util}): "
                                                         "pártela en dos líneas o acórtala", el.inicio_s))
    for el in e.elementos:
        quieto = el.hold[1] - el.hold[0]
        if el.capa in ("graficos", "detras") and el.tipo == "cierre":
            quieto = min(el.hold[1], e.duracion_s) - el.hold[0]      # lo que de verdad se ve antes del final
            minimo = lectura_cierre(el.caracteres)
            if quieto + 1e-6 < minimo:
                fallos.append(_fallo("Q9", f"{el.id}: la placa de cierre se ve {quieto:.2f} s formada (mínimo "
                                           f"{minimo:.2f} s): ánclala antes o acorta el texto", el.inicio_s))
        elif el.capa in ("graficos", "detras") and el.tipo in ("golpe", "tarjeta"):
            minimo = (lectura_golpe(el.caracteres) if el.tipo == "golpe"
                      else 1.5 + 0.5 * max(1, len(el.datos.get("items", []))))
            if quieto + 1e-6 < minimo:
                fallos.append(_fallo("Q9", f"{el.id}: se ve {quieto:.2f} s (mínimo {minimo:.2f} s)", el.inicio_s))
        elif el.capa in ("graficos", "detras") and el.tipo == "legal":
            minimo = max(3.0, el.caracteres / 12 + 1.0)   # conocimiento/03 §2.5: legales caracteres/12 + 1 s
            if quieto + 1e-6 < minimo:
                fallos.append(_fallo("Q9", f"{el.id}: texto legal {quieto:.2f} s (mínimo {minimo:.2f} s)", el.inicio_s))
        elif el.capa in ("graficos", "detras"):
            minimo = tk.hold_lectura(el.caracteres, p)
            if quieto + 1e-6 < minimo:
                fallos.append(_fallo("Q9", f"{el.id}: hold de {quieto:.2f} s (mínimo {minimo:.2f} s)", el.inicio_s))
            if el.tipo == "titulo" and quieto > 0 and el.caracteres / quieto > tk.LECTURA_TITULOS_CPS:
                fallos.append(_fallo("Q10", f"{el.id}: {el.caracteres / quieto:.1f} caracteres/s", el.inicio_s))
        else:
            dur = el.fin_s - el.inicio_s
            minimo = 2 / e.fps if el.datos.get("estilo") == "palabra" else MIN_S   # 1 palabra: no es un subtítulo de TV
            if dur < minimo - 1 / e.fps - 1e-6 or dur > MAX_S + 1 / e.fps + 1e-6:
                fallos.append(_fallo("Q11", f"{el.id}: {dur:.2f} s en pantalla", el.inicio_s))
    return fallos


def _sincronia_con_la_voz(e: Especificacion) -> list[dict]:
    """Subtítulos: cada palabra dicha está en pantalla mientras se dice (± 2 cuadros). Gráficos animados atados a una
    palabra: no entran más de 0,2 s antes de que se diga (el gancho «compuesto» del cuadro 0 queda fuera)."""
    fallos = []
    tol = 2 / e.fps
    # al salir: el hueco obligatorio de 2 cuadros entre subtítulos (Netflix) + 1 de rejilla. Si la palabra siguiente
    # empieza 13 ms después («cuesta $180.000», fase 7), el subtítulo se va 70 ms antes y no se nota.
    tol_fin = 3 / e.fps
    bloques = {w: el for el in e.elementos if el.tipo == "subtitulo" for w in el.datos.get("palabras", [])}
    malas = []
    for w in e.palabras:
        el = bloques.get(w["id"])
        if el is None or el.inicio_s > w["inicio_s"] + tol or el.fin_s < w["fin_s"] - tol_fin:
            malas.append(w)
    if malas:
        ejemplo = ", ".join(f"«{w['texto']}» {w['inicio_s']:.2f} s" for w in malas[:3])
        fallos.append(_fallo("SUBTITULO_DESFASADO", f"{len(malas)} palabra(s): {ejemplo}", malas[0]["inicio_s"]))
    for el in e.elementos:
        ancla = el.datos.get("ancla_s")
        if el.capa in ("graficos", "detras") and ancla is not None and el.datos.get("entrada") != "compuesta" \
                and el.inicio_s < ancla - ADELANTO_MAX_S - 1e-6:
            fallos.append(_fallo("GRAFICO_ADELANTADO", f"{el.id} entra {ancla - el.inicio_s:.2f} s antes de su palabra",
                                 el.inicio_s))
    return fallos


def avisos_sincronia(e: Especificacion, frases: list[tuple[float, float]]) -> list[dict]:
    """Cada título o cifra acompaña a UNA frase de la voz: se va antes de que la siguiente avance más de 0,5 s
    (revisor r0001: «Responde. Organiza. Ahorra.» seguía en pantalla con «Empieza hoy…»). `frases`: (inicio, fin)
    en tiempo de programa. Además, la puntuación final de los títulos debe ser una sola."""
    avisos = []
    orden = sorted(frases)
    for el in e.elementos:
        if el.capa not in ("graficos", "detras") or el.tipo not in ("titulo", "cifra"):
            continue
        # su frase es la que está sonando cuando entra (o la próxima, si entra en una pausa o antes de la voz)
        propia = next((i for i, (_, b) in enumerate(orden) if b > el.inicio_s + 1e-6), None)
        siguiente = orden[propia + 1][0] if propia is not None and propia + 1 < len(orden) else None
        if siguiente is not None and el.fin_s > siguiente + INVADE_FRASE_S + 1e-6:
            avisos.append({"codigo": "TITULO_INVADE_FRASE", "t_s": round(siguiente, 3),
                           "mensaje_es": f"{el.id} sigue en pantalla {el.fin_s - siguiente:.1f} s dentro de la frase "
                                         "siguiente: acórtalo (menos texto) o cámbialo en el mismo golpe que la voz."})
    return avisos


def avisos_tipografia(e: Especificacion) -> list[dict]:
    """Títulos: una sola forma de puntuación final, y ninguna línea (salvo la última) termina en palabra funcional
    («IA para / tu pyme» → «IA / para tu pyme»), como en los subtítulos."""
    from evp.graficos.subtitulos import FUNCIONALES, limpio

    avisos = []
    titulos = [x for x in e.elementos if x.tipo == "titulo" and x.datos.get("lineas")]
    ultimas = [x.datos["lineas"][-1].rstrip() for x in titulos]
    finales = {"punto" if u.endswith(".") else "sin" for u in ultimas if not u.endswith(("?", "!"))}
    if len(finales) > 1:
        avisos.append({"codigo": "PUNTUACION_TITULOS", "mensaje_es": "Unos títulos terminan en punto y otros no: "
                                                                      "elige una sola forma (lo usual: sin punto)."})
    for x in titulos:
        for linea in x.datos["lineas"][:-1]:
            if linea.split() and limpio(linea.split()[-1]) in FUNCIONALES:
                avisos.append({"codigo": "CORTE_DE_LINEA", "t_s": round(x.inicio_s, 3),
                               "mensaje_es": f"{x.id}: «{linea}» termina en «{linea.split()[-1]}»: pasa esa palabra "
                                             "a la línea siguiente."})
    return avisos


def avisos_gancho_y_cierre(e: Especificacion, fin_voz: float | None, lienzo: bool) -> list[dict]:
    """Sobre un lienzo (explicativo sin grabación) el cuadro 0 es la miniatura y el primer impacto: debe verse el
    gancho ya formado (entrada «compuesta»). Y tras la última palabra, la pieza termina en una placa de cierre."""
    avisos = []
    graficos = [x for x in e.elementos if x.capa in ("graficos", "detras")]
    if lienzo and not any(x.inicio_s <= 1e-6 and x.hold[0] <= 1e-6 for x in graficos):
        avisos.append({"codigo": "PRIMER_CUADRO_VACIO", "t_s": 0.0,
                       "mensaje_es": "El cuadro 0 es solo el fondo: ancla el título gancho a 0 s con --entrada "
                                     "compuesta (es la miniatura y lo primero que se ve en el feed)."})
    if fin_voz is not None and e.duracion_s - fin_voz > COLA_SIN_CIERRE_S:
        if not any(x.tipo == "cierre" and x.fin_s >= e.duracion_s - 1e-6 for x in graficos):
            avisos.append({"codigo": "COLA_SIN_CIERRE", "t_s": round(fin_voz, 3),
                           "mensaje_es": f"Después de la voz quedan {e.duracion_s - fin_voz:.1f} s sin placa de "
                                         "cierre: agrega una (--tipo cierre: acción, marca y contacto)."})
    return avisos


def avisos_subtitulos(e: Especificacion) -> list[dict]:
    salida = []
    for el in e.elementos:
        dur = el.fin_s - el.inicio_s
        if el.capa == "subtitulos" and el.datos.get("estilo") != "palabra" and dur > 0 \
                and el.caracteres / dur > MAX_CPS + 0.5:
            salida.append({"codigo": "SUBTITULO_RAPIDO", "t_s": round(el.inicio_s, 3),
                           "mensaje_es": "Habla muy rápida: el subtítulo supera 17 caracteres por segundo."})
    return salida


def auditar_cuadros(auditoria: list[dict], e: Especificacion) -> list[dict]:
    """`auditoria`: [{t, capa, resultado: {cajas: [{id, x0, y0, x1, y1, fuente_px}], fuentes_ok: bool}}]."""
    p = tk.PERSONALIDADES[e.personalidad]
    fallos: list[dict] = []
    escala = min(e.ancho, e.alto) / 1080
    area_total = e.ancho * e.alto
    for a in auditoria or []:
        if a.get("denso"):
            continue          # el barrido denso solo sirve para los encimados (abajo)
        r = a.get("resultado") or {}
        cajas = r.get("cajas", [])
        if a.get("elemento") and not any(c["id"] == a["elemento"] for c in cajas):
            fallos.append(_fallo("NO_VISIBLE", f"{a['elemento']} no aparece en su hold", a["t"]))
        if r.get("fuentes_ok") is False:
            fallos.append(_fallo("FUENTE", f"fuentes sin cargar: {', '.join(r.get('fuentes_faltantes', []))}", a["t"]))
        tipos = {el.id: el.tipo for el in e.elementos}
        for c in cajas:
            minimo = (LEGAL_MIN_PX_1080 if tipos.get(c["id"]) == "legal" else TEXTO_MIN_PX_1080) * escala
            if c.get("fuente_px") and c["fuente_px"] + 1e-6 < minimo:
                fallos.append(_fallo("Q12", f"{c['id']}: {c['fuente_px']:.0f} px", a["t"]))
            if not zonas.dentro((c["x0"], c["y0"], c["x1"], c["y1"]), e.ancho, e.alto):
                fallos.append(_fallo("ZONA", f"{c['id']} sale de la zona segura", a["t"]))
        if a.get("capa") in ("graficos", "detras") and cajas:
            area = _area_union([(c["x0"], c["y0"], c["x1"], c["y1"]) for c in cajas])
            if area / area_total > p.ocupacion_max + 1e-6:
                fallos.append(_fallo("Q19", f"ocupación {100 * area / area_total:.0f} % (máx. "
                                            f"{100 * p.ocupacion_max:.0f} %)", a["t"]))
    return fallos + _jerarquia([a for a in auditoria or [] if not a.get("denso")], e) + _encimados(auditoria, e)


def _encimados(auditoria: list[dict], e: Especificacion) -> list[dict]:
    """Con el barrido denso: dos elementos cuyas cajas se cruzan más del 10 % (de la menor) en ≥ 2 instantes
    (≥ 0,5 s). Un cruce de un instante es una transición; dos ya se ven."""
    por_t: dict[float, list[dict]] = {}
    for a in auditoria or []:
        if a.get("denso"):
            por_t.setdefault(a["t"], []).extend((a.get("resultado") or {}).get("cajas", []))
    tipos = {el.id: el.tipo for el in e.elementos}
    veces: dict[tuple[str, str], list[float]] = {}
    for t, cajas in sorted(por_t.items()):
        for i, a in enumerate(cajas):
            for b in cajas[i + 1:]:
                if a["id"] == b["id"] or (tipos.get(a["id"]) == tipos.get(b["id"]) == "subtitulo"):
                    continue
                ancho = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"])
                alto = min(a["y1"], b["y1"]) - max(a["y0"], b["y0"])
                if ancho <= 0 or alto <= 0:
                    continue
                menor = min((a["x1"] - a["x0"]) * (a["y1"] - a["y0"]), (b["x1"] - b["x0"]) * (b["y1"] - b["y0"]))
                if ancho * alto > 0.1 * max(menor, 1):
                    veces.setdefault(tuple(sorted((a["id"], b["id"]))), []).append(t)
    return [_fallo("ENCIMADOS_EN_CUADRO", f"{x} y {y} se enciman desde {ts[0]:.2f} s", ts[0])
            for (x, y), ts in sorted(veces.items()) if len(ts) >= 2]


def _jerarquia(auditoria: list[dict], e: Especificacion) -> list[dict]:
    """Titular (título, cifra o cierre) y subtítulo visibles a la vez necesitan aire entre sí. Las cajas no se mueven
    durante el hold, así que se comparan las medidas de cada uno en su propio hold."""
    cajas: dict[str, dict] = {}
    for a in auditoria or []:
        for c in (a.get("resultado") or {}).get("cajas", []):
            cajas.setdefault(c["id"], c)
    elementos = {el.id: el for el in e.elementos}
    fallos = []
    for gid, g in cajas.items():
        eg = elementos.get(gid)
        if eg is None or eg.tipo not in ("titulo", "cifra", "cierre", "golpe", "tarjeta"):
            continue
        for sid, s in cajas.items():
            es_ = elementos.get(sid)
            if es_ is None or es_.tipo != "subtitulo" or not (es_.inicio_s < eg.fin_s and eg.inicio_s < es_.fin_s):
                continue
            aire = s["y0"] - g["y1"]
            if aire < AIRE_JERARQUIA * e.alto - 1e-6:
                fallos.append(_fallo("JERARQUIA", f"{gid} y {sid}: {100 * aire / e.alto:.1f} % de aire",
                                     max(eg.inicio_s, es_.inicio_s)))
    return fallos


def _area_union(cajas: list[tuple[float, float, float, float]]) -> float:
    xs = sorted({x for c in cajas for x in (c[0], c[2])})
    area = 0.0
    for x0, x1 in zip(xs, xs[1:], strict=False):
        tramos = sorted((c[1], c[3]) for c in cajas if c[0] <= x0 and c[2] >= x1)
        largo, fin = 0.0, None
        for a, b in tramos:
            if fin is None or a > fin:
                largo += b - a
                fin = b
            elif b > fin:
                largo += b - fin
                fin = b
        area += largo * (x1 - x0)
    return area

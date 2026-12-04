"""Composición HTML autocontenida (research R302, FR-314/316): contrato de HyperFrames, sin red.

- `data-composition-id`, `data-width`, `data-height`, `data-duration` y `window.__timelines[id]` (GSAP pausado).
- GSAP, CustomEase y las fuentes van EN LÍNEA (las fuentes como data: en @font-face).
- CSP: `default-src 'none'`, scripts y estilo solo por hash, fuentes solo data:. Sin `connect-src`.
- Texto del cliente: escapado en el HTML y en el bloque JSON (nunca se ejecuta).
- Runtime `window.__evp`: capa(n), seek(t), fuentes(), auditar(t, capa).
- Velos de contraste (velo.py): van ANTES de los elementos (se pintan debajo), su geometría y su degradado se fijan
  por CSSOM (la CSP no permite atributos style) y su opacidad sube y baja con el texto usando la curva «std».
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
from dataclasses import dataclass, field

from evp.graficos import tokens as tk
from evp.graficos import zonas
from evp.graficos.especificacion import Especificacion

LATIN = ("U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, "
         "U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD")
LATIN_EXT = ("U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, "
             "U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF")
ROLES = ("titulos", "texto", "subtitulos", "cifras")
# Las líneas NO se parten solas (white-space: nowrap): lo que decide la segmentación es lo que se ve, y una línea que
# no cabe se parte por sentido (títulos) o se detecta antes de renderizar (TITULO_ANCHO).
# Subtítulos: ancho medio 0,54 em por carácter (medido 0,51 em en Inter 600, render r0001, + margen) → 9:16 ≈ 26.
ANCHO_MEDIO_EM = 0.54
# Títulos y placas: ancho por letra (Inter/Geist 600–650, em). Medido en r0001: error < 2 %; se deja 4 % de margen.
_ANCHOS_EM = {**dict.fromkeys("iíìïljIÍ.,;:'!|¡", 0.28), " ": 0.27, **dict.fromkeys("frt()-¿?\"«»", 0.38),
              **dict.fromkeys("mwMW", 0.85)}
MARGEN_ANCHO = 1.04
TRACKING_EM = {"titulo": -0.025, "accion": -0.025, "marca": -0.01, "nombre": -0.01, "texto_final": -0.02,
               "contacto": 0.02, "cargo": 0.02, "etiqueta": 0.02}


@dataclass
class Fuente:
    familia_css: str                      # "EVP Texto", etc.
    archivos: list[tuple[bytes, str]]     # (woff2, unicode-range o "")
    peso: int | None = None               # del perfil de marca (p. ej. 500 = Medium)
    tracking_em: float | None = None      # espaciado entre letras del perfil (p. ej. -0,02)


@dataclass
class Estilo:
    texto: str = "#F7F4EE"
    acento: str = "#D9D4C7"
    acento2: str | None = None       # segundo color de la marca (p. ej. el morado de Iteria): degradado del subrayado
    sombra: str = "0 2px 14px rgba(0,0,0,.38)"
    fuentes: dict[str, Fuente] = field(default_factory=dict)   # rol → fuente


RUNTIME = r"""
(function(){
"use strict";
// Evaluación SIN ESTADO: cada cuadro depende solo de t (nunca del orden de los seeks). Los `set` de un timeline
// GSAP guardan su estado inicial de forma perezosa y, al saltar hacia atrás, dejaban elementos ocultos.
var D = JSON.parse(document.getElementById("evp-datos").textContent);
gsap.registerPlugin(CustomEase);
var curva = {};
Object.keys(D.curvas).forEach(function(n){ CustomEase.create(n, D.curvas[n]); curva[n] = gsap.parseEase(n); });
function cop(v){ var n = Math.round(v); return "$" + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
var nodos = {}, velos = {};
D.elementos.forEach(function(e){ nodos[e.id] = document.getElementById(e.id); });
D.velos.forEach(function(v){
  var n = document.getElementById(v.id); velos[v.id] = n;
  n.style.left = v.x0 + "px"; n.style.top = v.y0 + "px";
  n.style.width = (v.x1 - v.x0) + "px"; n.style.height = (v.y1 - v.y0) + "px"; n.style.background = v.fondo; });
function tramo(t, a, b){ return curva.std(Math.min(1, Math.max(0, (t - a) / Math.max(1e-6, b - a)))); }
var grupos = {}, orden = [];
D.tweens.forEach(function(t){
  if (!grupos[t.selector]) { grupos[t.selector] = {nodos: document.querySelectorAll(t.selector), tweens: []};
                             orden.push(t.selector); }
  grupos[t.selector].tweens.push(t);
});
orden.forEach(function(k){ grupos[k].tweens.sort(function(a, b){ return a.inicio_s - b.inicio_s; }); });
function evaluar(t){
  D.elementos.forEach(function(e){
    nodos[e.id].style.visibility = (t >= e.inicio_s - 1e-9 && t < e.fin_s - 1e-9) ? "inherit" : "hidden"; });
  D.velos.forEach(function(v){
    var n = velos[v.id], vis = t >= v.inicio_s - 1e-9 && t < v.fin_s - 1e-9, k = 1;
    n.style.visibility = vis ? "inherit" : "hidden";
    if (!vis) { return; }
    if (t < v.hold0) { k = tramo(t, v.inicio_s, v.hold0); } else if (t > v.hold1) { k = 1 - tramo(t, v.hold1, v.fin_s); }
    n.style.opacity = String(v.alfa * k); });
  orden.forEach(function(k){
    var g = grupos[k], props = {}, texto = null;
    g.tweens.forEach(function(tw){
      if (t < tw.inicio_s - 1e-9) {
        Object.keys(tw.desde).forEach(function(p){ if (!(p in props)) { props[p] = tw.desde[p]; } });
        return;
      }
      var q = curva[tw.curva](tw.duracion_s > 0 ? Math.min(1, (t - tw.inicio_s) / tw.duracion_s) : 1);
      Object.keys(tw.hasta).forEach(function(p){ props[p] = tw.desde[p] + (tw.hasta[p] - tw.desde[p]) * q; });
    });
    if ("v" in props) { texto = cop(props.v); delete props.v; }
    if (Object.keys(props).length) { gsap.set(g.nodos, props); }
    if (texto !== null) { g.nodos.forEach(function(n){ n.textContent = texto; }); }
  });
}
// Contrato de HyperFrames: un timeline pausado; cualquier seek sobre él evalúa sin estado.
var tl = gsap.timeline({paused: true, onUpdate: function(){ evaluar(tl.totalTime()); }});
tl.to({}, {duration: D.duracion_s});
window.__timelines = window.__timelines || {};
window.__timelines[D.id] = tl;
evaluar(0);
D.familias.forEach(function(f){ document.fonts.load("400 40px \"" + f + "\"", "ÁÉÍÓÚÑ¿¡áéíóúñ$0123456789"); });
window.__evp = {
  capa: function(nombre){
    document.querySelectorAll("[data-capa]").forEach(function(n){
      n.style.display = (n.getAttribute("data-capa") === nombre) ? "" : "none"; });
    return true; },
  seek: function(t){ evaluar(Math.max(0, Math.min(t, D.duracion_s))); return true; },
  fuentes: function(){ var r = []; document.fonts.forEach(function(f){ r.push({familia: f.family, estado: f.status}); });
    return r; },
  auditar: function(t, capa){
    this.capa(capa); this.seek(t);
    var cajas = [], faltan = [];
    document.querySelectorAll("[data-capa='" + capa + "']").forEach(function(n){
      var cs = getComputedStyle(n);
      if (cs.visibility === "hidden" || parseFloat(cs.opacity) < 0.01) { return; }
      var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9, px = 1e9;
      n.querySelectorAll(".texto").forEach(function(tx){
        var r = tx.getBoundingClientRect(); if (r.width === 0) { return; }
        // lo que la máscara de entrada aún esconde no está en pantalla: se recorta a su máscara
        var L = r.left, T = r.top, R = r.right, B = r.bottom, m = tx.closest(".mascara");
        if (m) { var q = m.getBoundingClientRect(); L = Math.max(L, q.left); T = Math.max(T, q.top);
                 R = Math.min(R, q.right); B = Math.min(B, q.bottom); if (R - L < 1 || B - T < 1) { return; } }
        x0 = Math.min(x0, L); y0 = Math.min(y0, T); x1 = Math.max(x1, R); y1 = Math.max(y1, B);
        px = Math.min(px, parseFloat(getComputedStyle(tx).fontSize)); });
      if (x1 > x0) { cajas.push({id: n.id, x0: x0, y0: y0, x1: x1, y1: y1, fuente_px: px}); }
    });
    D.familias.forEach(function(f){ if (!document.fonts.check("40px \"" + f + "\"", "Áá")) { faltan.push(f); } });
    return {cajas: cajas, fuentes_ok: faltan.length === 0, fuentes_faltantes: faltan}; }
};
})();
"""


def _hash(texto: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(texto.encode("utf-8")).digest()).decode("ascii") + "'"


def _json_seguro(datos: dict) -> str:
    return (json.dumps(datos, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def _e(texto: str) -> str:
    return html.escape(texto, quote=True)


def _medidas(ancho: int, alto: int) -> dict:
    s = min(ancho, alto) / 1080
    vertical = alto > ancho
    base = ({"caption": 60, "nombre": 56, "cargo": 40, "h1": 112, "cifra": 150, "etiqueta": 40} if vertical else
            {"caption": 56, "nombre": 52, "cargo": 40, "h1": 104, "cifra": 140, "etiqueta": 40})
    base["legal"] = 32 if vertical else 30
    return {k: round(v * s) for k, v in base.items()} | {"escala": s}


def ancho_estimado(texto: str, fuente_px: float, tracking_em: float = 0.0) -> float:
    """Ancho aproximado (px) de una línea sin partir, con el margen de seguridad."""
    em = 0.0
    for ch in texto:
        em += _ANCHOS_EM.get(ch, 0.60 if ch.isdigit() else 0.68 if ch.isupper() else 0.58)
    return (em + tracking_em * len(texto)) * fuente_px * MARGEN_ANCHO


def partir_linea(texto: str, fuente_px: float, util: float, tracking_em: float = 0.0,
                 max_lineas: int = 3) -> list[str]:
    """Una línea de título que no cabe se parte por sentido: ninguna línea termina en palabra funcional («Agenda /
    tu primera cita», nunca «Agenda tu / …»), lo más parejas posible, en las menos líneas posibles y aprovechando
    la puntuación. Si no hay forma (una sola palabra enorme), se devuelve igual y TITULO_ANCHO lo avisa."""
    from itertools import combinations

    from evp.graficos.subtitulos import _PUNTUACION, FUNCIONALES, limpio

    palabras = texto.split()
    if ancho_estimado(texto, fuente_px, tracking_em) <= util or len(palabras) < 2:
        return [texto]
    n = len(palabras)
    for k in range(2, max_lineas + 1):
        mejor, mejor_pen = None, None
        for cortes in combinations(range(1, n), k - 1):
            lineas = [" ".join(palabras[a:b]) for a, b in zip((0, *cortes), (*cortes, n), strict=True)]
            anchos = [ancho_estimado(x, fuente_px, tracking_em) for x in lineas]
            if max(anchos) > util or any(limpio(x.split()[-1]) in FUNCIONALES for x in lineas[:-1]):
                continue
            pen = (max(anchos) - min(anchos)) / util - sum(0.3 for x in lineas[:-1] if _PUNTUACION.search(x))
            if mejor_pen is None or pen < mejor_pen:
                mejor, mejor_pen = lineas, pen
        if mejor:
            return mejor
    return [texto]


def lineas_de_titulo(textos: list[str], ancho: int, alto: int) -> list[str]:
    px, util = _medidas(ancho, alto)["h1"], ancho_util(ancho, alto)
    return [y for x in textos for y in partir_linea(x, px, util, TRACKING_EM["titulo"])]


def ancho_util(ancho: int, alto: int) -> int:
    x0, _, x1, _ = zonas.caja_segura(ancho, alto).px(ancho, alto)
    return x1 - x0


def capacidad_subtitulo(ancho: int, alto: int) -> int:
    """Caracteres por línea de subtítulo que caben en la zona segura: 9:16 ≈ 26 (el estándar de 42 es de TV y en
    vertical el navegador partía cada línea en dos: 3 líneas en pantalla, revisor r0001); 16:9 ≈ 57 (manda el 42)."""
    return max(12, int(ancho_util(ancho, alto) // (ANCHO_MEDIO_EM * _medidas(ancho, alto)["caption"])))


def tamanos_texto(el_tipo: str, ancho: int, alto: int) -> dict[str, tuple[int, float]]:
    """(tamaño en px, tracking en em) de cada parte de un gráfico, para estimar su ancho antes de renderizar."""
    m = _medidas(ancho, alto)
    partes = {"titulo": {"lineas": ("h1", "titulo")},
              "cifra": {"texto_final": ("cifra", "texto_final"), "etiqueta": ("etiqueta", "etiqueta")},
              "cierre": {"accion": ("h1", "accion"), "marca": ("nombre", "marca"), "contacto": ("cargo", "contacto")},
              "rotulo": {"nombre": ("nombre", "nombre"), "cargo": ("cargo", "cargo")}}.get(el_tipo, {})
    return {parte: (m[medida], TRACKING_EM[tracking]) for parte, (medida, tracking) in partes.items()}


def _alto_titulo(ancho: int, alto: int) -> int:
    """Títulos, cifras y cierre: en vertical al ~26 % del alto (tercio superior), lejos de los subtítulos (≥ 6 % de
    aire, regla JERARQUIA); en horizontal, algo por encima del centro."""
    _, y0, _, y1 = zonas.caja_segura(ancho, alto).px(ancho, alto)
    return round(y0 + (y1 - y0) * (0.24 if alto > ancho else 0.36))


def _css_iteria(e: Especificacion, estilo: Estilo, m: dict, x0: int, y0: int, x1: int, s: float, fam) -> str:
    """Palabra que golpea y tarjetas flotantes (1.7.0). Van en la franja de arriba (sobre la cabeza, nunca encima de
    la cara): la palabra grande se ajusta al ancho útil para no salirse nunca."""
    util = x1 - x0
    alto_golpe = round(min(210 * s, 0.3 * (e.alto - y0)))
    reglas = [f".golpe{{left:{x0}px;width:{util}px;top:{y0 + round(30 * s)}px;text-align:center}}",
              f".golpe .chica{{display:block;font:600 {round(52 * s)}px/1.1 {fam('texto')};letter-spacing:-.01em}}",
              # blanco (se lee sobre cualquier pared, con el velo de contraste) + subrayado de la marca, como en el logo
              f".golpe .grande{{display:block;font:900 {alto_golpe}px/.95 {fam('titulos')};letter-spacing:-.04em;"
              f"color:{estilo.texto};white-space:nowrap;transform-origin:50% 60%}}",
              f".golpe .raya{{display:block;margin:{round(14 * s)}px auto 0;width:42%;height:{max(4, round(10 * s))}px;"
              f"border-radius:{max(2, round(5 * s))}px;transform-origin:0 50%;background:linear-gradient(90deg,"
              f"{estilo.acento} 0%,{estilo.acento} 50%,{estilo.acento2 or estilo.acento} 50%,"
              f"{estilo.acento2 or estilo.acento} 100%)}}",
              f".tarjeta{{left:{x0}px;width:{util}px;top:{y0 + round(20 * s)}px;padding:{round(30 * s)}px "
              f"{round(34 * s)}px;border-radius:{round(34 * s)}px;background:rgba(10,10,26,.93);"
              f"border:{max(1, round(2 * s))}px solid rgba(255,255,255,.12);box-shadow:0 {round(30 * s)}px "
              f"{round(70 * s)}px rgba(0,0,0,.45)}}",
              f".tarjeta .cab{{display:flex;align-items:center;gap:{round(14 * s)}px;font:600 {round(40 * s)}px/1.1 "
              f"{fam('texto')};margin-bottom:{round(18 * s)}px}}",
              f".tarjeta .cab i{{display:block;width:{round(18 * s)}px;height:{round(18 * s)}px;border-radius:50%;"
              f"background:{estilo.acento}}}",
              f".tarjeta .fila{{display:flex;align-items:center;gap:{round(20 * s)}px;font:500 {round(42 * s)}px/1.2 "
              f"{fam('texto')};padding:{round(12 * s)}px 0;border-top:1px solid rgba(255,255,255,.08)}}",
              f".tarjeta .caja{{position:relative;flex:none;width:{round(46 * s)}px;height:{round(46 * s)}px;"
              f"border-radius:50%;border:{max(2, round(3 * s))}px solid rgba(255,255,255,.35)}}",
              f".tarjeta .marca{{position:absolute;inset:-{max(2, round(3 * s))}px;border-radius:50%;"
              f"background:{estilo.acento}}}",
              f".tarjeta .numeros{{position:relative;height:{round(250 * s)}px;overflow:hidden}}",
              f".tarjeta .num{{position:absolute;left:0;top:0;font:850 {round(240 * s)}px/1 {fam('cifras')};"
              f"letter-spacing:-.04em;color:{estilo.acento}}}",
              f".tarjeta .msg{{display:block;width:fit-content;max-width:86%;margin:{round(10 * s)}px 0;"
              f"padding:{round(16 * s)}px {round(24 * s)}px;font:500 {round(40 * s)}px/1.2 {fam('texto')};"
              f"border-radius:{round(26 * s)}px {round(26 * s)}px {round(26 * s)}px {round(8 * s)}px;"
              f"background:#ECE8DF;color:#14161C}}",
              f".tarjeta .msg.yo{{margin-left:auto;background:{estilo.acento};color:#06140F;"
              f"border-radius:{round(26 * s)}px {round(26 * s)}px {round(8 * s)}px {round(26 * s)}px}}",
              f".tarjeta .sello{{display:inline-block;margin-top:{round(18 * s)}px;padding:{round(8 * s)}px "
              f"{round(20 * s)}px;border:{max(3, round(5 * s))}px solid {estilo.acento};color:{estilo.acento};"
              f"font:850 {round(48 * s)}px/1 {fam('titulos')};letter-spacing:.04em;transform:rotate(-7deg)}}",
              f".tarjeta .nota{{display:block;margin-top:{round(18 * s)}px;font:600 {round(42 * s)}px/1.2 "
              f"{fam('texto')};color:{estilo.acento}}}"]
    for el in e.elementos:          # la palabra grande nunca se sale: se achica hasta caber
        if el.tipo == "golpe":
            px = min(alto_golpe, int(util * 0.96 / max(1e-6, ancho_estimado(el.datos["grande"], 1, -0.04))))
            reglas.append(f"#{el.id} .grande{{font-size:{px}px}}")
    return "\n".join(reglas)


def _css(e: Especificacion, estilo: Estilo) -> str:
    m = _medidas(e.ancho, e.alto)
    x0, y0, x1, y1 = zonas.caja_segura(e.ancho, e.alto).px(e.ancho, e.alto)
    s = m["escala"]
    zona_subs = round(2 * m["caption"] * 1.18 + 24 * s)
    top_titulo = _alto_titulo(e.ancho, e.alto)
    fsub = estilo.fuentes.get("subtitulos") or estilo.fuentes.get("texto")
    peso_sub = (fsub.peso if fsub and fsub.peso else 600)
    tracking_sub = round(fsub.tracking_em if fsub and fsub.tracking_em is not None else 0.0, 4)
    fuentes = []
    vistas: set[str] = set()
    for f in estilo.fuentes.values():
        if f.familia_css in vistas:
            continue
        vistas.add(f.familia_css)
        for datos, rango in f.archivos:
            b64 = base64.b64encode(datos).decode("ascii")
            mime, formato = (("font/woff2", "woff2") if datos[:4] == b"wOF2" else
                             ("font/otf", "opentype") if datos[:4] == b"OTTO" else ("font/ttf", "truetype"))
            fuentes.append(f"@font-face{{font-family:\"{f.familia_css}\";src:url(data:{mime};base64,{b64}) "
                           f"format(\"{formato}\");font-weight:100 900;font-style:normal;font-display:block;"
                           + (f"unicode-range:{rango};" if rango else "") + "}")

    def fam(rol: str) -> str:
        f = estilo.fuentes.get(rol) or estilo.fuentes.get("texto")
        return f"\"{f.familia_css}\"" if f else "\"EVP Texto\""

    return "".join(fuentes) + f"""
*{{box-sizing:border-box;margin:0;padding:0;font-synthesis:none;font-kerning:normal}}
html,body{{width:{e.ancho}px;height:{e.alto}px;background:transparent;overflow:hidden}}
#raiz{{position:absolute;inset:0;color:{estilo.texto}}}
.el{{position:absolute;visibility:hidden}}
.velo{{position:absolute;visibility:hidden}}
.texto{{text-shadow:{estilo.sombra}}}
.sub{{left:{x0}px;right:{e.ancho - x1}px;bottom:{e.alto - y1 + round(12 * s)}px;text-align:center;
font:{peso_sub} {m['caption']}px/1.18 {fam('subtitulos')};letter-spacing:{tracking_sub}em;white-space:nowrap}}
.sub.palabra{{font-size:{round(m['caption'] * 0.82)}px;line-height:1.1}}
.sub .clave{{color:{estilo.acento}}}
.rotulo{{left:{x0}px;bottom:{e.alto - y1 + zona_subs + round(24 * s)}px;display:inline-block}}
.rotulo .barra{{height:{max(3, round(4 * s))}px;background:{estilo.acento};transform-origin:left center;
margin-bottom:{round(14 * s)}px;width:100%}}
.mascara{{overflow:hidden;display:block;padding-bottom:.08em}}
.rotulo .nombre{{display:block;font:600 {m['nombre']}px/1.1 {fam('titulos')};letter-spacing:-.01em}}
.rotulo .cargo{{display:block;font:500 {m['cargo']}px/1.2 {fam('texto')};letter-spacing:.02em;margin-top:{round(6 * s)}px}}
.titulo{{left:{x0}px;top:{top_titulo}px}}
.titulo .linea{{display:block;font:650 {m['h1']}px/1.1 {fam('titulos')};letter-spacing:-.025em;white-space:nowrap}}
.cifra{{left:{x0}px;top:{top_titulo}px}}
.cifra .valor{{display:block;font:650 {m['cifra']}px/1.05 {fam('cifras')};font-variant-numeric:tabular-nums lining-nums;
letter-spacing:-.02em}}
.cifra .etiqueta{{display:block;font:500 {m['etiqueta']}px/1.2 {fam('texto')};letter-spacing:.02em;margin-top:{round(10 * s)}px}}
.legal{{left:{x0}px;top:{y0}px;max-width:{round((x1 - x0) * 0.7)}px;font:500 {m['legal']}px/1.3 {fam('texto')};
letter-spacing:.01em;opacity:.92}}
.legal .linea{{display:block}}
{_css_iteria(e, estilo, m, x0, y0, x1, s, fam)}
.cierre{{left:{x0}px;top:{top_titulo}px}}
.cierre .accion{{display:block;font:650 {m['h1']}px/1.1 {fam('titulos')};letter-spacing:-.025em;white-space:nowrap}}
.cierre .barra{{width:{round(96 * s)}px;height:{max(3, round(6 * s))}px;background:{estilo.acento};
transform-origin:left center;margin:{round(34 * s)}px 0 {round(22 * s)}px}}
.cierre .marca{{display:block;font:600 {m['nombre']}px/1.1 {fam('titulos')};letter-spacing:-.01em;white-space:nowrap}}
.cierre .contacto{{display:block;font:500 {m['cargo']}px/1.25 {fam('texto')};letter-spacing:.02em;
margin-top:{round(8 * s)}px;white-space:nowrap}}
"""


def _marcado(e: Especificacion) -> str:
    partes = [f'<div id="{_e(v["id"])}" class="velo" data-capa="{_e(v["capa"])}" aria-hidden="true"></div>'
              for v in e.velos]
    for el in e.elementos:
        d = el.datos
        clase = el.tipo if el.tipo != "subtitulo" else ("sub palabra" if d.get("estilo") == "palabra" else "sub")
        base = f'<div id="{_e(el.id)}" class="el {clase}" data-capa="{el.capa}"'
        if el.tipo == "subtitulo":
            if d.get("clave") is not None and len(d["lineas"]) == 1:
                palabras = d["lineas"][0].split(" ")
                html_lineas = " ".join(f'<span class="{"clave" if i == d["clave"] else ""}">{_e(w)}</span>'
                                       for i, w in enumerate(palabras))
                cuerpo = f'<span class="texto">{html_lineas}</span>'
            else:
                cuerpo = "<br>".join(f'<span class="texto">{_e(x)}</span>' for x in d["lineas"])
            partes.append(f'{base} lang="es">{cuerpo}</div>')
        elif el.tipo == "rotulo":
            partes.append(f'{base} lang="es"><div class="barra"></div><span class="mascara"><span class="nombre texto">'
                          f'{_e(d["nombre"])}</span></span><span class="cargo texto">{_e(d["cargo"])}</span></div>')
        elif el.tipo == "titulo":
            lineas = "".join(f'<span class="mascara"><span class="linea linea-{i} texto">{_e(x)}</span></span>'
                             for i, x in enumerate(d["lineas"]))
            partes.append(f"{base} lang=\"es\">{lineas}</div>")
        elif el.tipo == "legal":
            lineas = "".join(f'<span class="linea texto">{_e(x)}</span>' for x in d["lineas"])
            partes.append(f"{base} lang=\"es\">{lineas}</div>")
        elif el.tipo == "golpe":
            chica = f'<span class="mascara"><span class="chica texto">{_e(d["chica"])}</span></span>' if d["chica"] else ""
            partes.append(f'{base} lang="es">{chica}<span class="grande texto">{_e(d["grande"])}</span>'
                          f'<span class="raya"></span></div>')
        elif el.tipo == "tarjeta":
            partes.append(f'{base} lang="es">{_tarjeta_html(d)}</div>')
        elif el.tipo == "cierre":
            contacto = (f'<span class="contacto texto">{_e(d["contacto"])}</span>' if d.get("contacto") else "")
            partes.append(f'{base} lang="es"><span class="mascara"><span class="accion texto">{_e(d["accion"])}</span>'
                          f'</span><div class="barra"></div><span class="mascara"><span class="marca texto">'
                          f'{_e(d["marca"])}</span></span>{contacto}</div>')
        elif el.tipo == "cifra":
            partes.append(f'{base} lang="es"><span class="valor texto">{_e(d["texto_final"])}</span>'
                          f'<span class="etiqueta texto">{_e(d["etiqueta"])}</span></div>')
    return "".join(partes)


def _tarjeta_html(d: dict) -> str:
    cab = f'<div class="cab"><i></i><span class="texto">{_e(d["titulo"])}</span></div>'
    items, plantilla = d["items"], d["plantilla"]
    if plantilla in ("lista", "calendario"):
        cuerpo = "".join(f'<div class="fila fila-{i}"><span class="caja"><span class="marca"></span></span>'
                         f'<span class="texto">{_e(x)}</span></div>' for i, x in enumerate(items))
    elif plantilla == "contador":
        cuerpo = '<div class="numeros">' + "".join(f'<span class="num num-{i} texto">{_e(x)}</span>'
                                                   for i, x in enumerate(items)) + "</div>"
    elif plantilla == "chat":
        cuerpo = "".join(f'<span class="msg msg-{i}{" yo" if i % 2 else ""} texto">{_e(x)}</span>'
                         for i, x in enumerate(items))
    else:   # factura: [concepto, sello, nota]
        concepto, sello, nota = (items + ["", "", ""])[:3]
        cuerpo = (f'<div class="cuerpo"><div class="fila fila-0"><span class="texto">{_e(concepto)}</span></div>'
                  + (f'<span class="sello texto">{_e(sello)}</span>' if sello else "") + "</div>"
                  + (f'<span class="nota texto">{_e(nota)}</span>' if nota else ""))
    return cab + cuerpo


def construir(e: Especificacion, estilo: Estilo, gsap_js: str, custom_ease_js: str, id_composicion: str) -> str:
    for js in (gsap_js, custom_ease_js):
        if "</script" in js.lower():
            raise ValueError("un script incrustado contiene «</script»: se rechaza")
    datos = {"id": id_composicion, "duracion_s": e.duracion_s, "curvas": tk.CURVAS,
             "familias": sorted({f.familia_css for f in estilo.fuentes.values()}),
             "elementos": [{"id": x.id, "inicio_s": x.inicio_s, "fin_s": x.fin_s} for x in e.elementos],
             "velos": [{k: v[k] for k in ("id", "x0", "y0", "x1", "y1", "fondo", "alfa", "inicio_s", "hold0", "hold1",
                                          "fin_s")} for v in e.velos],
             "tweens": [{"elemento": t.elemento, "selector": t.selector, "desde": t.desde, "hasta": t.hasta,
                         "inicio_s": t.inicio_s, "duracion_s": t.duracion_s, "curva": t.curva, "tipo": t.tipo}
                        for t in e.tweens]}
    css = _css(e, estilo)
    csp = ("default-src 'none'; script-src " + " ".join(_hash(x) for x in (gsap_js, custom_ease_js, RUNTIME))
           + "; style-src " + _hash(css) + "; font-src data:; img-src data:; base-uri 'none'; form-action 'none'")
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8">'
            f'<meta http-equiv="Content-Security-Policy" content="{csp}">'
            f"<style>{css}</style></head><body>"
            f'<div id="raiz" data-composition-id="{_e(id_composicion)}" data-width="{e.ancho}" data-height="{e.alto}" '
            f'data-start="0" data-duration="{e.duracion_s:.6f}">{_marcado(e)}</div>'
            f'<script id="evp-datos" type="application/json">{_json_seguro(datos)}</script>'
            f"<script>{gsap_js}</script><script>{custom_ease_js}</script><script>{RUNTIME}</script>"
            "</body></html>")

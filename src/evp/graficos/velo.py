"""Velo de contraste adaptativo (FR-408; conocimiento/03 §legibilidad): lo que haría el motion designer.

El texto claro sobre un fondo claro no se lee. En vez de oscurecer todo el video o poner cajas duras, se mide el
fondo REAL que queda detrás de cada texto (los cuadros exactos del programa, sin gráficos) y, SOLO donde hace falta,
se pone un velo con la opacidad justa para llegar al contraste WCAG con margen. La forma es la de un motion designer:
- texto abajo (subtítulos, rótulos) → degradado desde el borde inferior; texto arriba → desde el borde superior;
- texto al centro (títulos, cifras) → óvalo suave, como una viñeta;
siempre con curva de degradado suavizada (sin banda ni borde duro). El velo entra y sale con su texto (curva «std»);
no es un tween ni cuenta en la ocupación. Los subtítulos seguidos comparten un solo velo (no «respira»).
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from evp.graficos.detras import reconstruir
from evp.seguridad.contenedor import Montaje
from evp.verificacion import imagen

ANCHO_MUESTRA = 480
MARGEN = 1.25            # objetivo = mínimo WCAG × margen (grano, compresión y movimiento dentro del hold)
ALFA_MAX = 0.8           # más oscuro ya es una caja: si no alcanza, lo dice la verificación
PASO = 0.05
ANILLO_PX = 48           # borde exterior del anillo de medida: ahí el velo ya está a opacidad plena
SUAVE_PX = 240           # largo del degradado (× escala del cuadro)
ABAJO, ARRIBA = 0.62, 0.30   # centro vertical de la caja (fracción del alto) → forma del velo
CURVA = ((0.0, 0.0), (0.25, 0.08), (0.5, 0.3), (0.75, 0.7), (1.0, 1.0))   # degradado suavizado (no lineal)
UNION_SUBTITULOS_S = 1.5   # una pausa corta entre frases no apaga el velo


def alfa_necesaria(fondo: np.ndarray, color_texto: tuple[int, int, int], minimo: float) -> float | None:
    """Opacidad mínima (múltiplo de PASO, ≤ ALFA_MAX) de un velo negro para que el texto llegue a minimo×MARGEN.

    `fondo`: píxeles RGB (N, 3) de 0 a 255. El velo se compone en valores codificados: v' = v·(1 − α)."""
    fondo = np.asarray(fondo, dtype=np.float64)
    if imagen.razon_contraste(fondo, color_texto) is None:
        return None
    objetivo = minimo * MARGEN
    for a in np.arange(0.0, ALFA_MAX + 1e-9, PASO):
        razon = imagen.razon_contraste(fondo * (1 - a), color_texto)
        if razon is not None and razon >= objetivo:
            return round(float(a), 2)
    return ALFA_MAX


def _muestras(el) -> list[float]:
    """Tiempos de medida dentro del hold: el fondo se mueve, se toma el peor caso."""
    a, b = el.hold
    if el.tipo == "subtitulo" or b - a < 0.2:
        return [round((a + b) / 2, 6)]
    return [round(a + 0.05, 6), round((a + b) / 2, 6), round(b - 0.05, 6)]


def medir(tmp: Path, spec, m, cajas: list[dict], rutas: dict[str, str], montajes: list[Montaje],
          color_texto: tuple[int, int, int]) -> dict[str, dict]:
    """elemento → {alfa, razon_sin_velo, caja} midiendo el fondo del programa detrás de cada caja de texto."""
    # La caja de cada elemento es la de SU hold (en el hold de otro elemento podría estar entrando o saliendo).
    medio_hold = {el.id: round((el.hold[0] + el.hold[1]) / 2, 6) for el in spec.elementos}
    propios = {el.id for el in spec.elementos if el.tipo == "tarjeta"}   # las tarjetas traen su fondo: sin velo
    por_id = {c["id"]: c for c in cajas if c["id"] in medio_hold and c["id"] not in propios
              and abs(c["t"] - medio_hold[c["id"]]) < 1e-6}
    elementos = [el for el in spec.elementos if el.id in por_id]
    if not elementos:
        return {}
    f = float(m.fps)
    pedidos = [(el.id, min(m.cuadros_totales - 1, max(0, int(round(t * f))))) for el in elementos
               for t in _muestras(el)]
    cuadros = sorted({n for _, n in pedidos})
    crudo, alto_m = reconstruir(tmp, m, [(n, n + 1) for n in cuadros], rutas, montajes, (spec.ancho, spec.alto),
                                ANCHO_MUESTRA, "velo_muestras")
    try:
        datos = np.fromfile(crudo, dtype=np.uint8).reshape(-1, alto_m, ANCHO_MUESTRA, 3)
    finally:
        crudo.unlink(missing_ok=True)
    indice = {n: i for i, n in enumerate(cuadros)}
    k = ANCHO_MUESTRA / spec.ancho
    tipos = {el.id: el.tipo for el in elementos}
    salida: dict[str, dict] = {}
    for eid, n in pedidos:
        c = por_id[eid]
        i = indice[n]
        fondo = imagen.anillo(datos[i], (c["x0"] * k, c["y0"] * k, c["x1"] * k, c["y1"] * k), 20 * k, 48 * k)
        minimo = imagen.minimo_contraste(tipos[eid])
        alfa = alfa_necesaria(fondo, color_texto, minimo)
        razon = imagen.razon_contraste(fondo, color_texto)
        if alfa is None or razon is None:
            continue
        previo = salida.get(eid)
        if previo is None:
            salida[eid] = {"alfa": alfa, "razon_sin_velo": razon, "minimo": minimo,
                           "caja": [c["x0"], c["y0"], c["x1"], c["y1"]]}
        else:  # peor caso entre las muestras del hold
            previo["alfa"] = max(previo["alfa"], alfa)
            previo["razon_sin_velo"] = min(previo["razon_sin_velo"], razon)
    return salida


def _lineal(direccion: str, suave: float) -> str:
    paradas = ", ".join(f"rgba(0,0,0,{a:g}) {round(f * suave)}px" for f, a in CURVA)
    return f"linear-gradient({direccion}, {paradas}, rgba(0,0,0,1) 100%)"


def _radial(p: float) -> str:
    paradas = ", ".join(f"rgba(0,0,0,{a:g}) {round(100 * (p + (1 - p) * (1 - f)), 1)}%" for f, a in reversed(CURVA))
    return f"radial-gradient(ellipse closest-side, {paradas})"


def geometria(cajas: list[list[float]], ancho: int, alto: int) -> dict:
    """Forma y caja del velo que cubre, a opacidad plena, el anillo de medida de todas las cajas."""
    escala = min(ancho, alto) / 1080
    suave = SUAVE_PX * escala
    x0, y0 = min(c[0] for c in cajas), min(c[1] for c in cajas)
    x1, y1 = max(c[2] for c in cajas), max(c[3] for c in cajas)
    centro = (y0 + y1) / 2 / alto
    if centro >= ABAJO:
        return {"forma": "abajo", "x0": 0, "y0": round(y0 - ANILLO_PX - suave, 1), "x1": ancho, "y1": alto,
                "fondo": _lineal("to bottom", suave)}
    if centro <= ARRIBA:
        return {"forma": "arriba", "x0": 0, "y0": 0, "x1": ancho, "y1": round(y1 + ANILLO_PX + suave, 1),
                "fondo": _lineal("to top", suave)}
    w, h = (x1 - x0) / 2, (y1 - y0) / 2
    extra = ANILLO_PX + suave
    while True:  # la esquina del anillo debe quedar dentro de la zona plena del óvalo (≤ 85 % del radio)
        r = ((w + ANILLO_PX) / (w + extra)) ** 2 + ((h + ANILLO_PX) / (h + extra)) ** 2
        if r ** 0.5 <= 0.85:
            break
        extra += 20 * escala
    plena = min(0.9, r ** 0.5 + 0.02)
    return {"forma": "centro", "x0": round(x0 - extra, 1), "y0": round(y0 - extra, 1), "x1": round(x1 + extra, 1),
            "y1": round(y1 + extra, 1), "fondo": _radial(plena)}


def velos(spec, medidas: dict[str, dict]) -> list[dict]:
    """Velos para la composición (coordenadas de la especificación).

    Los subtítulos se agrupan en rachas (bloques seguidos, separados menos de UNION_SUBTITULOS_S): si algún bloque
    de la racha necesita velo, la racha entera comparte uno solo, estable, con la opacidad del peor bloque."""
    salida: list[dict] = []

    def cerrar(g: list) -> None:
        salida.append({"id": f"v-{g[0].id}", "elementos": [x.id for x in g], "capa": g[0].capa,
                       **geometria([medidas[x.id]["caja"] for x in g], spec.ancho, spec.alto),
                       "alfa": max(medidas[x.id]["alfa"] for x in g), "inicio_s": g[0].inicio_s,
                       "hold0": g[0].hold[0], "hold1": g[-1].hold[1], "fin_s": g[-1].fin_s})

    medidos = sorted((el for el in spec.elementos if el.id in medidas), key=lambda x: x.inicio_s)
    rachas: list[list] = []
    for el in (x for x in medidos if x.tipo == "subtitulo"):
        if rachas and el.inicio_s - rachas[-1][-1].fin_s < UNION_SUBTITULOS_S:
            rachas[-1].append(el)
        else:
            rachas.append([el])
    for g in rachas:
        if any(medidas[x.id]["alfa"] > 0 for x in g):
            cerrar(g)
    for el in medidos:
        if el.tipo != "subtitulo" and medidas[el.id]["alfa"] > 0:
            cerrar([el])
    return sorted(salida, key=lambda v: v["inicio_s"])

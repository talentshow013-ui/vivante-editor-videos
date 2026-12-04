"""Cortes J/L (split edits) — research R202, FR-217/218. Funciones puras.

En una transición el video cambia en T y el audio en T + d: d < 0 es J (el audio siguiente entra antes) y
d > 0 es L (la cola anterior sigue sobre la imagen nueva). Cada segmento conserva su sincronía; solo se
mueve el punto de cambio de audio dentro de tramos SIN VOZ. Nunca suena una palabra quitada ni se
silencia una conservada.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

ZONA_ANTES_S = 0.02
ZONA_DESPUES_S = 0.04
MIN_CUADROS = 2
MAX_CUADROS_MISMO_PLANO = 3
MAX_CUADROS_ENTRE_PLANOS = 8
OBJETIVO = (0.30, 0.60)


def _zonas(palabras: list[dict]) -> list[tuple[float, float]]:
    return sorted((w["inicio_s"] - ZONA_ANTES_S, w["fin_s"] + ZONA_DESPUES_S) for w in palabras)


def _libre_adelante(t: float, zonas: list[tuple[float, float]], limite: float) -> float:
    """Cuánto tiempo sin voz hay desde t hacia adelante (0 si t cae en una zona de voz)."""
    siguiente = limite
    for a, b in zonas:
        if a <= t < b:
            return 0.0
        if a >= t:
            siguiente = min(siguiente, a)
            break
    return max(0.0, siguiente - t)


def _libre_atras(t: float, zonas: list[tuple[float, float]], limite: float = 0.0) -> float:
    anterior = limite
    for a, b in zonas:
        if a < t <= b:
            return 0.0
        if b <= t:
            anterior = max(anterior, b)
    return max(0.0, t - anterior)


@dataclass(frozen=True)
class Margen:
    max_j_s: float  # cuánto puede adelantarse el audio siguiente
    max_l_s: float  # cuánto puede seguir el audio anterior


def margen(v_fin_ant: float, palabras_ant: list[dict], duracion_ant: float,
           v_ini_sig: float, palabras_sig: list[dict], duracion_sig: float) -> Margen:
    """Margen de J/L en una transición: fin del segmento anterior (origen A) → inicio del siguiente (origen B)."""
    za, zb = _zonas(palabras_ant), _zonas(palabras_sig)
    # L: suena [v_fin, v_fin + d] de A (tramo quitado) y deja de sonar [v_ini, v_ini + d] de B.
    max_l = min(_libre_adelante(v_fin_ant, za, duracion_ant), _libre_adelante(v_ini_sig, zb, duracion_sig))
    # J: deja de sonar [v_fin − d, v_fin] de A y suena [v_ini − d, v_ini] de B (tramo quitado).
    max_j = min(_libre_atras(v_fin_ant, za), _libre_atras(v_ini_sig, zb))
    return Margen(round(max_j, 6), round(max_l, 6))


def acotar(d: float, m: Margen) -> float:
    """Recorta un desfase pedido al margen disponible (se usa en el render si algo cambió)."""
    if d < 0:
        return -min(-d, m.max_j_s)
    return min(d, m.max_l_s)


@dataclass(frozen=True)
class Transicion:
    indice: int
    margen: Margen
    fin_de_frase: bool      # el segmento anterior termina en . ? !
    mismo_plano: bool       # salto dentro del mismo medio (jump cut)
    con_corte: bool         # nace de un corte (no es un cambio de clip)


def factibles(transiciones: list[Transicion], fps: float) -> int:
    """Cuántas transiciones tienen margen para un J o un L de al menos 2 cuadros."""
    return sum(1 for t in transiciones
               if max(math.floor(t.margen.max_j_s * fps + 1e-6), math.floor(t.margen.max_l_s * fps + 1e-6))
               >= MIN_CUADROS)


def elegir(transiciones: list[Transicion], fps: float) -> dict[int, float]:
    """Elige J/L deterministas apuntando al 30–60 % (≈45 %). Devuelve {indice: d_s}."""
    if not transiciones:
        return {}
    cuadro = 1 / fps
    factibles = []
    for t in transiciones:
        tope = MAX_CUADROS_MISMO_PLANO if t.mismo_plano else MAX_CUADROS_ENTRE_PLANOS
        preferida = "l" if t.fin_de_frase else "j"
        opciones = {"j": math.floor(t.margen.max_j_s * fps + 1e-6), "l": math.floor(t.margen.max_l_s * fps + 1e-6)}
        tipo = preferida if opciones[preferida] >= MIN_CUADROS else ("l" if preferida == "j" else "j")
        if opciones[tipo] < MIN_CUADROS:
            continue
        cuadros = min(tope, opciones[tipo])
        factibles.append((t.indice, (-1 if tipo == "j" else 1) * cuadros * cuadro))
    total = len(transiciones)
    objetivo = max(math.ceil(OBJETIVO[0] * total), round(0.45 * total))
    objetivo = min(objetivo, math.floor(OBJETIVO[1] * total), len(factibles))
    if objetivo <= 0:
        return {}
    # Reparto uniforme sobre las factibles (determinista, sin azar): no agrupa todos los J/L al principio.
    paso = len(factibles) / objetivo
    elegidas = {factibles[min(len(factibles) - 1, int(i * paso))] for i in range(objetivo)}
    return {i: round(d, 6) for i, d in sorted(elegidas)}

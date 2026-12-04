"""Tokens de motion y personalidades de marca (conocimiento/02 §2 y §6; research R306).

Las curvas son `CustomEase` con nombre (nunca el ease por defecto de GSAP). Las duraciones se escalan por
personalidad y plataforma y se redondean a la rejilla de cuadros.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

CURVAS: dict[str, str] = {
    "in-hero": "0.16,1,0.3,1",   # llegada muy larga (expo-out)
    "in": "0.25,1,0.5,1",        # entradas secundarias (quart-out)
    "out": "0.7,0,0.84,0",       # salidas que aceleran (expo-in)
    "camera": "0.45,0,0.55,1",   # cámara y drift
    "std": "0.2,0,0,1",          # M3 standard = AE 20/100
}
PROHIBIDAS = ("none", "linear", "bounce", "elastic", "power1.out", "rough", "slow", "steps")


@dataclass(frozen=True)
class Personalidad:
    nombre: str
    k: float                    # multiplicador de duración
    overshoot_max: float        # fracción del recorrido
    hold_s: float               # hold mínimo tras un reveal
    max_simultaneos: int
    curvas: tuple[str, ...]     # curvas de la marca (Q2)
    ocupacion_max: float        # fracción del cuadro (Q19)
    stagger_lineas_s: float
    distancia_vh: float         # recorrido típico de entrada
    motion_blur: bool
    grano: float                # intensidad del filtro noise de ffmpeg (0 = sin grano)
    entrada: str = "in"
    entrada_hero: str = "in-hero"
    salida: str = "out"
    captions: str = "frase"
    extras: dict = field(default_factory=dict)


PERSONALIDADES: dict[str, Personalidad] = {
    "clinico_sereno": Personalidad("clinico_sereno", 1.2, 0.0, 1.5, 2, ("std", "in", "out", "camera"), 0.30, 0.12,
                                   3.0, False, 0.0, entrada="std", entrada_hero="in"),
    "lujo_editorial": Personalidad("lujo_editorial", 1.5, 0.0, 2.5, 2, ("in-hero", "in", "out", "camera"), 0.20,
                                   0.20, 1.5, False, 3.0),
    "arquitectonico": Personalidad("arquitectonico", 1.1, 0.02, 2.0, 2, ("in", "in-hero", "out", "camera"), 0.30,
                                   0.12, 4.0, False, 2.0),
    "cine_epico": Personalidad("cine_epico", 1.0, 0.0, 2.0, 2, ("in-hero", "out", "camera", "in"), 0.25, 0.10, 8.0,
                               True, 5.0),
    "social_premium": Personalidad("social_premium", 0.8, 0.05, 0.8, 3, ("in-hero", "in", "out", "std"), 0.35, 0.06,
                                   5.0, True, 0.0, captions="palabra_clave"),
}
POR_NICHO = {"clinica_medica": "clinico_sereno", "clinica_estetica": "clinico_sereno",
             "inmobiliario": "arquitectonico", "cine_marca": "cine_epico", "otro": "social_premium"}
BASE_S = {"micro": 0.3, "s": 0.5, "m": 0.7, "l": 1.0, "xl": 1.6}
SALIDA_RATIO = 0.75
LECTURA_TITULOS_CPS = 13.0
# Motion blur (research R303/R304): 12 subcuadros por cuadro y promedio de 7 = obturador de 180°. Con 4 y 3 una
# entrada expo-out (≈80 px en su primer cuadro) se veía DESDOBLADA: copias a 20 px (revisor, render r0001).
SUBCUADROS_BLUR = 12
MUESTRAS_OBTURADOR = 7


def factor_plataforma(ancho: int, alto: int) -> float:
    """9:16 social ×0,8 · 16:9 ×1,0 (conocimiento/02 §2.5)."""
    return 0.8 if alto > ancho else 1.0


def a_rejilla(t: float, fps: float) -> float:
    return round(t * fps) / fps


def duracion(tamano: str, p: Personalidad, fps: float, plataforma: float = 1.0, distancia_vh: float = 10.0) -> float:
    base = BASE_S[tamano] * math.sqrt(max(distancia_vh, 1.0) / 10.0) * p.k * plataforma
    return max(1 / fps, a_rejilla(base, fps))


def hold_lectura(caracteres: int, p: Personalidad) -> float:
    """Hold mínimo: max(hold de la personalidad, 2 × lectura a 13 caracteres/s) (FR-308, Q9)."""
    return max(p.hold_s, 1.0, 2 * caracteres / LECTURA_TITULOS_CPS)


def personalidad_para(nombre: str | None, nicho: str | None) -> Personalidad:
    if nombre and nombre in PERSONALIDADES:
        return PERSONALIDADES[nombre]
    return PERSONALIDADES[POR_NICHO.get(nicho or "otro", "social_premium")]

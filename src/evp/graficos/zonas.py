"""Zonas seguras por formato (conocimiento/03 §2.7). Cajas en fracción del cuadro: (izq, arriba, der, abajo)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Caja:
    izquierda: float
    arriba: float
    derecha: float
    abajo: float

    def px(self, ancho: int, alto: int) -> tuple[int, int, int, int]:
        """(x0, y0, x1, y1) en píxeles de la caja útil."""
        return (round(self.izquierda * ancho), round(self.arriba * alto),
                round(ancho - self.derecha * ancho), round(alto - self.abajo * alto))


# 9:16 — caja universal "ADS" (Meta Reels + TikTok + Shorts): 270/672/72/140 px en 1080×1920.
VERTICAL_ADS = Caja(72 / 1080, 270 / 1920, 140 / 1080, 672 / 1920)
# 16:9 — title/graphics-safe 90 % (EBU R95): 96/54 px en 1920×1080.
HORIZONTAL_90 = Caja(0.05, 0.05, 0.05, 0.05)
# 4:5 y 1:1 (feed): 6 % a los lados y 8 % arriba y abajo [criterio de oficio].
FEED = Caja(0.06, 0.08, 0.06, 0.08)


def caja_segura(ancho: int, alto: int) -> Caja:
    r = ancho / alto
    if r < 0.7:
        return VERTICAL_ADS
    if r > 1.2:
        return HORIZONTAL_90
    return FEED


def dentro(bbox: tuple[float, float, float, float], ancho: int, alto: int, tolerancia_px: float = 1.0) -> bool:
    x0, y0, x1, y1 = caja_segura(ancho, alto).px(ancho, alto)
    a, b, c, d = bbox
    return a >= x0 - tolerancia_px and b >= y0 - tolerancia_px and c <= x1 + tolerancia_px and d <= y1 + tolerancia_px

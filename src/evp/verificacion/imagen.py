"""Chequeos de imagen sobre el archivo FINAL (FR-407/408). Funciones puras sobre cuadros reducidos.

- Destellos (WCAG 2.3.1, aproximación de "general flash"): cambios opuestos de luminancia relativa ≥ 0,1 con el
  estado oscuro < 0,8, en ≥ 25 % del área; falla si hay más de 3 destellos en cualquier segundo.
- Cuadros negros sueltos: tramos negros de menos de 12 cuadros fuera del inicio y del final (un fundido a negro
  deliberado dura más).
- Cuadros fantasma: un cuadro que difiere mucho de sus dos vecinos mientras esos dos se parecen entre sí.
- Contraste WCAG del texto contra el fondo que tiene debajo (≥ 4,5:1; ≥ 3:1 en texto grande de display).
"""

from __future__ import annotations

import numpy as np

AREA_DESTELLO = 0.25
DESTELLOS_MAX_POR_S = 3
NEGRO_Y = 0.035
NEGRO_MIN_DELIBERADO = 12
FANTASMA_DIF = 0.08
FANTASMA_VECINOS = 0.025


def lineal(v: np.ndarray) -> np.ndarray:
    """sRGB (0–1) → luminancia lineal."""
    v = np.asarray(v, dtype=np.float64)
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def luminancia_relativa(rgb: np.ndarray) -> np.ndarray:
    x = lineal(np.asarray(rgb, dtype=np.float64) / 255.0)
    return 0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2]


def destellos(luma: np.ndarray, fps: float) -> dict:
    """`luma`: (n, alto, ancho) luminancia relativa 0–1."""
    n = len(luma)
    eventos: list[tuple[int, int]] = []  # (cuadro, signo)
    for i in range(1, n):
        a, b = luma[i - 1], luma[i]
        d = b - a
        cambio = (np.abs(d) >= 0.1) & (np.minimum(a, b) < 0.8)
        frac = float(cambio.mean())
        if frac >= AREA_DESTELLO:
            signo = int(np.sign(np.mean(d[cambio])))
            eventos.append((i, signo))
    flashes = [e2[0] for e1, e2 in zip(eventos, eventos[1:], strict=False) if e1[1] != e2[1] and e2[0] - e1[0] <= fps]
    peor, t_peor = 0, None
    for f in flashes:
        dentro = sum(1 for g in flashes if f <= g < f + fps)
        if dentro > peor:
            peor, t_peor = dentro, f / fps
    return {"maximo_por_segundo": peor, "t_s": round(t_peor, 3) if t_peor is not None else None,
            "falla": peor > DESTELLOS_MAX_POR_S}


def cuadros_negros(y: np.ndarray, fps: float) -> list[int]:
    """`y`: luminancia media por cuadro (0–1, Y' en rango completo). Devuelve el primer cuadro de cada tramo suelto."""
    negro = y < NEGRO_Y
    n, sueltos, i = len(y), [], 0
    margen = int(0.5 * fps)
    while i < n:
        if negro[i]:
            j = i
            while j < n and negro[j]:
                j += 1
            if j - i < NEGRO_MIN_DELIBERADO and i > margen and j < n - margen:
                sueltos.append(i)
            i = j
        else:
            i += 1
    return sueltos


def cuadros_fantasma(cuadros: np.ndarray) -> list[int]:
    """`cuadros`: (n, alto, ancho) 0–1. Cuadro que no se parece a ninguno de sus vecinos, que sí se parecen."""
    salida = []
    for i in range(1, len(cuadros) - 1):
        antes = float(np.mean(np.abs(cuadros[i] - cuadros[i - 1])))
        despues = float(np.mean(np.abs(cuadros[i] - cuadros[i + 1])))
        vecinos = float(np.mean(np.abs(cuadros[i + 1] - cuadros[i - 1])))
        if antes > FANTASMA_DIF and despues > FANTASMA_DIF and vecinos < FANTASMA_VECINOS:
            salida.append(i)
    return salida


def minimo_contraste(tipo: str | None) -> float:
    """WCAG: 3:1 para el texto grande de display (títulos y cifras) y 4,5:1 para todo lo demás."""
    return 3.0 if tipo in ("titulo", "cifra", "golpe") else 4.5


FONDO_TARJETA_PEOR = (27, 27, 42)   # Cosmos al 93 % sobre blanco puro: el peor fondo posible de una tarjeta


def anillo(cuadro: np.ndarray, caja: tuple[float, float, float, float], desde_px: float = 20,
           hasta_px: float = 48) -> np.ndarray:
    """Píxeles RGB (N, 3) de un ANILLO alrededor de la caja del texto, fuera del alcance de la sombra suave."""
    alto, ancho = cuadro.shape[:2]
    x0, y0, x1, y1 = (int(round(v)) for v in caja)

    def rect(m: float) -> tuple[int, int, int, int]:
        m = int(round(m))
        return max(0, x0 - m), max(0, y0 - m), min(ancho, x1 + m), min(alto, y1 + m)

    mascara = np.zeros((alto, ancho), bool)
    a0, b0, a1, b1 = rect(hasta_px)
    mascara[b0:b1, a0:a1] = True
    c0, d0, c1, d1 = rect(desde_px)
    mascara[d0:d1, c0:c1] = False
    return cuadro[mascara].reshape(-1, 3)


def razon_contraste(fondo: np.ndarray, color_texto: tuple[int, int, int]) -> float | None:
    """Razón WCAG entre el color del texto y el fondo más claro (p90) de los píxeles dados."""
    if len(fondo) < 50:
        return None
    l_fondo = float(np.percentile(luminancia_relativa(fondo), 90))
    l_texto = float(luminancia_relativa(np.array(color_texto, dtype=np.float64)))
    claro, oscuro = max(l_fondo, l_texto), min(l_fondo, l_texto)
    return round((claro + 0.05) / (oscuro + 0.05), 2)


def contraste(cuadro: np.ndarray, caja: tuple[float, float, float, float], color_texto: tuple[int, int, int],
              desde_px: int = 20, hasta_px: int = 48) -> float | None:
    """Razón WCAG del texto contra el fondo de un anillo alrededor de su caja (así no hace falta separar texto y
    fondo por color)."""
    return razon_contraste(anillo(cuadro, caja, desde_px, hasta_px), color_texto)


def hex_a_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)

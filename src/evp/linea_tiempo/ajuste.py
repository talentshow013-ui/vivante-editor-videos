"""Ajuste de bordes de corte (FR-028): límite de palabra → rejilla de cuadros → límite del clip.

Doble borde, como en un NLE profesional:
- VIDEO en la rejilla de cuadros (audio y video cortan en el mismo cuadro: sin desfase acumulado).
- AUDIO exacto en el hueco entre palabras. Si el hueco es menor que un cuadro, el borde de video
  entra hasta un cuadro en la palabra QUE SE QUITA (nunca en una que se conserva) y ese tramo se
  silencia en el render con el micro-fundido. Así nunca se oye media palabra.
"""

from __future__ import annotations

import math

PRIORIDAD = {"limite_palabra": 3, "limite_clip": 2, "rejilla_cuadros": 1, "sin_ajuste": 0}
EPS = 1e-9


def _dentro(t: float, palabras: list[dict]) -> dict | None:
    for w in palabras:
        if w["inicio_s"] + EPS < t < w["fin_s"] - EPS:
            return w
    return None


def _a_limite(t: float, palabras: list[dict]) -> float:
    w = _dentro(t, palabras)
    if w is None:
        return t
    return w["inicio_s"] if t - w["inicio_s"] <= w["fin_s"] - t else w["fin_s"]


def ajustar(inicio: float, fin: float, palabras: list[dict], fps: tuple[int, int] | object,
            rango_clip: tuple[float, float]) -> tuple[float, float, float, float, dict]:
    """Devuelve (video_ini, video_fin, audio_ini, audio_fin, ajuste)."""
    f = fps[0] / fps[1] if isinstance(fps, tuple) else fps.num / fps.den
    motivos: list[str] = []
    a, b = _a_limite(inicio, palabras), _a_limite(fin, palabras)
    if b <= a:  # el corte pedido cae dentro de una sola palabra: se quita la palabra completa
        w = _dentro(inicio, palabras) or _dentro(fin, palabras)
        if w is not None:
            a, b = w["inicio_s"], w["fin_s"]
    if abs(a - inicio) > EPS or abs(b - fin) > EPS:
        motivos.append("limite_palabra")
    a, b = max(a, rango_clip[0]), min(b, rango_clip[1])
    conservadas = [w for w in palabras if w["fin_s"] <= a + EPS or w["inicio_s"] >= b - EPS]

    abajo, arriba = math.floor(a * f + EPS) / f, math.ceil(a * f - EPS) / f
    if _dentro(abajo, conservadas) is None and abajo >= rango_clip[0] - EPS:
        v_ini, a_ini = abajo, abajo          # el cuadro cae en el hueco: audio y video iguales
    else:
        v_ini, a_ini = arriba, a             # el video entra en la palabra que se quita; audio exacto
    arriba_b, abajo_b = math.ceil(b * f - EPS) / f, math.floor(b * f + EPS) / f
    limite_clip = math.floor(rango_clip[1] * f + EPS) / f
    if _dentro(arriba_b, conservadas) is None and arriba_b <= limite_clip + EPS:
        v_fin, a_fin = arriba_b, arriba_b
    else:
        v_fin, a_fin = abajo_b, b
    if abs(v_ini - a) > EPS or abs(v_fin - b) > EPS:
        motivos.append("rejilla_cuadros")
    if v_ini < rango_clip[0] or v_fin > limite_clip or inicio < rango_clip[0] or fin > rango_clip[1]:
        motivos.append("limite_clip")
    v_ini, v_fin = max(v_ini, math.ceil(rango_clip[0] * f - EPS) / f), min(v_fin, limite_clip)
    a_ini, a_fin = max(a_ini, rango_clip[0]), min(a_fin, rango_clip[1])
    if v_fin - v_ini < 1 / f - EPS:
        # Lo que se quita dura menos de un cuadro: se intenta un cuadro completo sin tocar palabras
        # conservadas; si no cabe, el corte de video es un punto de empalme (duración 0) y el audio
        # se silencia con precisión de muestra entre a_ini y a_fin.
        extendido = min(limite_clip, v_ini + 1 / f)
        if _dentro(extendido, conservadas) is None and extendido > v_ini:
            v_fin = extendido
        else:
            opciones = [x for x in (math.floor(a * f + EPS) / f, math.ceil(a * f - EPS) / f,
                                    math.floor(b * f + EPS) / f, math.ceil(b * f - EPS) / f)
                        if _dentro(x, conservadas) is None and rango_clip[0] - EPS <= x <= limite_clip + EPS]
            punto = min(opciones, key=lambda x: abs(x - (a + b) / 2)) if opciones else v_ini
            v_ini = v_fin = punto
    motivo = max(motivos, key=PRIORIDAD.get) if motivos else "sin_ajuste"
    r = lambda x: round(x, 6)  # noqa: E731
    return (r(v_ini), r(v_fin), r(a_ini), r(a_fin),
            {"motivo": motivo, "delta_inicio_s": r(v_ini - inicio), "delta_fin_s": r(v_fin - fin)})

"""Música editada a la imagen y ducking por automatización (research R205/R206, FR-223/224). Funciones puras.

- Backtiming: el final natural (golpe final + cola) termina en el último cuadro del programa.
- Se quitan o repiten COMPASES ENTEROS entre tiempos fuertes (conservando 4 al principio y 4 al final), con
  empalmes 10 ms antes del transiente y fundidos de potencia constante de 12 ms.
- La entrada cae en un tiempo; el residuo (< 1 tiempo) se absorbe retrasando la entrada.
- Ducking: bloques de voz (huecos < 1,2 s no suben), pre-duck completo 200 ms antes de la voz, rampas de
  300 ms y liberación de 600 ms después de la última palabra.
"""

from __future__ import annotations

import math
from collections.abc import Callable

import numpy as np

SR = 48000
ANTES_TRANSIENTE_S = 0.010
CRUCE_S = 0.012
COMPASES_PROTEGIDOS = 4
FUNDIDO_FINAL_S = 2.0
FUNDIDO_SIN_PULSO_S = 1.0
HUECO_SIN_SUBIR_S = 1.2
PRE_INICIO_S, PRE_FIN_S = 0.5, 0.2
POST_INICIO_S, POST_FIN_S = 0.2, 0.8


def _siguiente_tiempo(t: float, tiempos: list[float], tope: float) -> float:
    for x in tiempos:
        if x >= t - 1e-6:
            return x if x - t <= tope else t
    return t


def _elegir_bloque(fuertes: list[float], k: int, desde: float, hasta: float,
                   rasgos: Callable[[float], np.ndarray] | None) -> int | None:
    """Índice a del bloque [fuertes[a], fuertes[a+k]) dentro de [desde, hasta] con el empalme más parecido."""
    opciones = [a for a in range(len(fuertes) - k) if fuertes[a] >= desde - 1e-6 and fuertes[a + k] <= hasta + 1e-6]
    if not opciones:
        return None
    if rasgos is None:
        return opciones[len(opciones) // 2]

    def distancia(a: int) -> float:
        return float(np.linalg.norm(rasgos(fuertes[a]) - rasgos(fuertes[a + k])))

    return min(opciones, key=lambda a: (round(distancia(a), 6), a))


def _fusionar(segmentos: list[list[float]]) -> list[list[float]]:
    salida: list[list[float]] = []
    for a, b in segmentos:
        if salida and abs(salida[-1][1] - a) < 1e-6:
            salida[-1][1] = b
        elif b - a > 1e-6:
            salida.append([a, b])
    return salida


def planificar_edicion(analisis: dict, duracion_programa_s: float, inicio_programa_s: float = 0.0,
                       final: str = "natural", rasgos: Callable[[float], np.ndarray] | None = None) -> dict:
    avisos: list[dict] = []
    largo = duracion_programa_s - inicio_programa_s
    inicio, fin = analisis["inicio_s"], analisis["fin_natural_s"]
    natural = fin - inicio
    tiempos, fuertes = analisis["tiempos_s"], analisis["fuertes_s"]
    beat = 60.0 / analisis["bpm"]
    compas = analisis["compas_s"]
    base = {"entrada_programa_s": inicio_programa_s, "cruce_s": CRUCE_S, "fundido_entrada_s": 0.0,
            "fundido_salida_s": 0.0, "final_efectivo": final}
    if largo <= 1.0:
        return {**base, "segmentos": [], "avisos": [{"codigo": "PROGRAMA_MUY_CORTO",
                                                     "mensaje_es": "El programa es muy corto para música."}]}
    if not analisis["pulso_claro"] or len(fuertes) < 2 * COMPASES_PROTEGIDOS + 1:
        avisos.append({"codigo": "PULSO_NO_CLARO",
                       "mensaje_es": "La pista no tiene un pulso claro: no se fuerza la rejilla; entra con un "
                                     "fundido de 1 s y termina en su final natural."})
        if natural >= largo:
            segs = [[fin - largo, fin]]
            entrada = inicio_programa_s
        else:
            segs = [[inicio, fin]]
            entrada = duracion_programa_s - natural
            avisos.append({"codigo": "MUSICA_CORTA",
                           "mensaje_es": "La pista es más corta que el video: entra más tarde."})
        return {**base, "segmentos": segs, "entrada_programa_s": round(entrada, 6),
                "fundido_entrada_s": FUNDIDO_SIN_PULSO_S, "avisos": avisos,
                "final_efectivo": final if final == "fundido" else "natural",
                "fundido_salida_s": FUNDIDO_FINAL_S if final == "fundido" else 0.0}
    medio_desde = inicio + COMPASES_PROTEGIDOS * compas
    medio_hasta = analisis["golpe_final_s"] - COMPASES_PROTEGIDOS * compas
    if final == "fundido" and natural >= largo:  # pedido explícito: desde el principio y fundido al final
        return {**base, "segmentos": [[inicio, inicio + largo]], "fundido_salida_s": min(FUNDIDO_FINAL_S, largo / 4),
                "avisos": avisos}
    if natural >= largo:
        quitar = natural - largo
        k = math.floor(quitar / compas + 1e-9)
        s = inicio + (quitar - k * compas)
        s_alineado = _siguiente_tiempo(s, tiempos, beat)
        entrada = inicio_programa_s + (s_alineado - s)
        segs = [[s_alineado, fin]]
        if k > 0:
            a = _elegir_bloque(fuertes, k, max(medio_desde, s_alineado + COMPASES_PROTEGIDOS * compas), medio_hasta,
                               rasgos)
            if a is None:
                # Programa corto (< 8 compases útiles): backtiming puro. La música entra a mitad de la pista, en un
                # tiempo, para que su final natural coincida con el final del video; sin empalmes internos.
                s = fin - largo
                s_alineado = _siguiente_tiempo(s, tiempos, beat)
                entrada = inicio_programa_s + (s_alineado - s)
                avisos.append({"codigo": "MUSICA_ENTRA_A_MITAD",
                               "mensaje_es": "El video es corto para conservar la intro: la música entra a mitad "
                                             "de la pista, en un tiempo, y termina con su final natural."})
                plan = {**base, "segmentos": [[round(s_alineado, 6), round(fin, 6)]],
                        "entrada_programa_s": round(entrada, 6), "fundido_entrada_s": 0.03, "avisos": avisos}
                return plan
            segs = [[s_alineado, fuertes[a] - ANTES_TRANSIENTE_S], [fuertes[a + k] - ANTES_TRANSIENTE_S, fin]]
    else:
        agregar = largo - natural
        k = math.ceil(agregar / compas - 1e-9)
        s = inicio + (k * compas - agregar)
        s_alineado = _siguiente_tiempo(s, tiempos, beat)
        entrada = inicio_programa_s + (s_alineado - s)
        disponibles = [x for x in fuertes if medio_desde - 1e-6 <= x <= medio_hasta + 1e-6]
        m = min(k, len(disponibles) - 1)
        a = _elegir_bloque(fuertes, m, medio_desde, medio_hasta, rasgos) if m >= 1 else None
        if a is None:
            avisos.append({"codigo": "MUSICA_CORTA", "mensaje_es": "La pista es muy corta y no tiene compases "
                                                                   "centrales para repetir: entra más tarde."})
            return {**base, "segmentos": [[inicio, fin]], "entrada_programa_s": duracion_programa_s - natural,
                    "fundido_entrada_s": FUNDIDO_SIN_PULSO_S, "avisos": avisos}
        q, resto = divmod(k, m)
        ea, eb = fuertes[a] - ANTES_TRANSIENTE_S, fuertes[a + m] - ANTES_TRANSIENTE_S
        segs = [[s_alineado, eb]] + [[ea, eb]] * q
        if resto:
            segs.append([fuertes[a + m - resto] - ANTES_TRANSIENTE_S, eb])
        segs.append([eb, fin])
    segs = _fusionar(segs)
    plan = {**base, "segmentos": [[round(a, 6), round(b, 6)] for a, b in segs],
            "entrada_programa_s": round(entrada, 6), "avisos": avisos}
    if final == "fundido":
        plan["fundido_salida_s"] = FUNDIDO_FINAL_S
    return plan


def mapa_programa(plan: dict) -> list[tuple[float, float, float]]:
    """[(origen_ini, origen_fin, programa_ini)] de cada segmento."""
    salida, pos = [], plan["entrada_programa_s"]
    for a, b in plan["segmentos"]:
        salida.append((a, b, pos))
        pos += b - a
    return salida


def completar(plan: dict, analisis: dict, duracion_programa_s: float) -> dict:
    mapa = mapa_programa(plan)
    fin_salida = mapa[-1][2] + (mapa[-1][1] - mapa[-1][0]) if mapa else plan["entrada_programa_s"]
    beats = []
    for a, b, p in mapa:
        beats += [round(p + (t - a), 6) for t in analisis["tiempos_s"] if a + 0.015 <= t < b]
    return {**plan, "empalmes_programa_s": [round(p, 6) for _, _, p in mapa[1:]],
            "empalmes_origen_s": [round(a, 6) for a, _, _ in mapa[1:]],
            "beats_programa": [t for t in beats if 0 <= t <= duracion_programa_s],
            "final_desfase_s": round(fin_salida - duracion_programa_s, 6)}


# --- Ducking --------------------------------------------------------------------------------------
def bloques_voz(palabras_programa: list[tuple[float, float]], hueco_max: float = HUECO_SIN_SUBIR_S
                ) -> list[list[float]]:
    bloques: list[list[float]] = []
    for a, b in sorted(palabras_programa):
        if bloques and a - bloques[-1][1] < hueco_max:
            bloques[-1][1] = max(bloques[-1][1], b)
        else:
            bloques.append([a, b])
    return [[round(a, 6), round(b, 6)] for a, b in bloques]


def ganancia_db(t: np.ndarray, bloques: list[list[float]], profundidad_db: float) -> np.ndarray:
    t = np.asarray(t, dtype=np.float64)
    g = np.zeros_like(t)
    if len(t) == 0:
        return g
    for s, e in bloques:
        if s - PRE_INICIO_S > t[-1] or e + POST_FIN_S < t[0]:
            continue
        env = np.zeros_like(t)
        bajada = (t >= s - PRE_INICIO_S) & (t < s - PRE_FIN_S)
        env[bajada] = -profundidad_db * (t[bajada] - (s - PRE_INICIO_S)) / (PRE_INICIO_S - PRE_FIN_S)
        env[(t >= s - PRE_FIN_S) & (t <= e + POST_INICIO_S)] = -profundidad_db
        subida = (t > e + POST_INICIO_S) & (t < e + POST_FIN_S)
        env[subida] = -profundidad_db * (1 - (t[subida] - (e + POST_INICIO_S)) / (POST_FIN_S - POST_INICIO_S))
        g = np.minimum(g, env)
    return g


def bombeos(palabras_programa: list[tuple[float, float]], bloques: list[list[float]], profundidad_db: float,
            tolerancia_db: float = 1.0) -> list[float]:
    """Huecos de voz < 1,2 s donde la música sube (el error típico de lo automático). Debe ser []."""
    ws = sorted(palabras_programa)
    salida = []
    for (_, b1), (a2, _) in zip(ws, ws[1:], strict=False):
        if 0 < a2 - b1 < HUECO_SIN_SUBIR_S:
            medio = (b1 + a2) / 2
            g = ganancia_db(np.array([b1, medio, a2]), bloques, profundidad_db)
            if g[1] > min(g[0], g[2]) + tolerancia_db:
                salida.append(round(medio, 3))
    return salida


# --- Render por bloques (lo usa render/camas.py) --------------------------------------------------
def renderizar_bloque(lector, plan: dict, a: int, b: int) -> np.ndarray:
    """Muestras de programa [a, b) de la música editada, con fundidos, ganancia y ducking."""
    salida = np.zeros((b - a, 2), dtype=np.float32)
    segs = plan["segmentos"]
    if not segs:
        return salida
    entrada = round(plan["entrada_programa_s"] * SR)
    c2 = round(plan.get("cruce_s", CRUCE_S) / 2 * SR)
    offsets, pos = [], 0
    for x, y in segs:
        n = round((y - x) * SR)
        offsets.append((round(x * SR), n, pos))
        pos += n
    total = pos
    f_in = round(plan.get("fundido_entrada_s", 0.0) * SR)
    f_out = round(plan.get("fundido_salida_s", 0.0) * SR)
    for i, (src, n, o) in enumerate(offsets):
        ea = o - (c2 if i > 0 else 0)
        eb = o + n + (c2 if i < len(offsets) - 1 else 0)
        p0, p1 = max(a, entrada + ea), min(b, entrada + eb)
        if p1 <= p0:
            continue
        rel = np.arange(p0 - entrada, p1 - entrada)          # posición en la salida de la música
        fuente0 = src + (p0 - entrada - o)
        x = lector.leer(max(0, fuente0), fuente0 + (p1 - p0))
        if fuente0 < 0:
            x = np.vstack([np.zeros((-fuente0, x.shape[1]), np.float32), x])
        x = x[: p1 - p0]
        if len(x) < p1 - p0:
            x = np.vstack([x, np.zeros((p1 - p0 - len(x), x.shape[1]), np.float32)])
        x = x if x.shape[1] == 2 else np.repeat(x[:, :1], 2, axis=1)
        g = np.ones(len(rel), dtype=np.float64)
        if i > 0:
            zona = (rel >= o - c2) & (rel < o + c2)
            g[zona] *= np.sin(np.pi / 2 * (rel[zona] - (o - c2)) / (2 * c2))
        if i < len(offsets) - 1:
            zona = (rel >= o + n - c2) & (rel < o + n + c2)
            g[zona] *= np.cos(np.pi / 2 * (rel[zona] - (o + n - c2)) / (2 * c2))
        if f_in:
            g *= np.clip(rel / f_in, 0, 1)
        if f_out:
            g *= np.clip((total - rel) / f_out, 0, 1)
        salida[p0 - a:p1 - a] += (x * g[:, None]).astype(np.float32)
    t = (np.arange(a, b) / SR)
    db = plan.get("ganancia_db", 0.0) + ganancia_db(t, plan.get("bloques_voz", []), plan.get("ducking_db", 14.0))
    return (salida * (10 ** (db / 20))[:, None]).astype(np.float32)

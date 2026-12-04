"""Tiempo de origen → tiempo editado para palabras y anclas (FR-026, FR-027). Lineal en palabras + cortes."""

from __future__ import annotations

import bisect
from collections import defaultdict

from evp.linea_tiempo.modelo import LineaTiempo, ObjetivoPalabra


def _fusionar(rangos: list[tuple[float, float]]) -> list[tuple[float, float]]:
    salida: list[list[float]] = []
    for a, b in sorted(rangos):
        if salida and a <= salida[-1][1]:
            salida[-1][1] = max(salida[-1][1], b)
        else:
            salida.append([a, b])
    return [(a, b) for a, b in salida]


def _en_rangos(t: float, rangos: list[tuple[float, float]]) -> bool:
    i = bisect.bisect_right([a for a, _ in rangos], t) - 1
    return i >= 0 and rangos[i][0] <= t < rangos[i][1]


class _MapaClip:
    """Segmentos conservados de un clip: (desde_origen, hasta_origen, inicio_edit)."""

    def __init__(self, segmentos: list[tuple[float, float, float]]):
        self.segmentos = segmentos
        self.inicios = [s[0] for s in segmentos]

    def mapear(self, t: float, es_fin: bool = False) -> float | None:
        i = bisect.bisect_right(self.inicios, t) - 1
        if es_fin and i >= 0 and t == self.inicios[i] and i > 0:
            i -= 1
        if i < 0:
            return None
        a, b, pos = self.segmentos[i]
        if a <= t < b or (es_fin and a < t <= b):
            return pos + (t - a)
        return None


def resolver(lt: LineaTiempo, palabras_por_medio: dict[str, list[dict]],
             estados: tuple[str, ...] = ("aprobado",)) -> dict:
    """`estados`: qué cortes cuentan. El render normal usa solo los aprobados; la revisión de una propuesta
    renderiza con los candidatos aplicados (`("aprobado", "candidato")`)."""
    video = lt.pista_video()
    clips = sorted(video.clips, key=lambda c: c.orden) if video else []
    cortes_por_clip: dict[str, list[tuple[float, float]]] = defaultdict(list)
    audio_por_clip: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for c in lt.cortes:
        if c.estado in estados:
            cortes_por_clip[c.clip_id].append((c.inicio_ajustado_s, c.fin_ajustado_s))
            audio_por_clip[c.clip_id].append((c.inicio_audio_s, c.fin_audio_s))
    segmentos, mapas, clip_de_medio, audio_quitado = [], {}, {}, {}
    pos = 0.0
    for k in clips:
        quitados = _fusionar([(max(a, k.entrada_s), min(b, k.salida_s)) for a, b in cortes_por_clip[k.id]
                              if b > k.entrada_s and a < k.salida_s])
        propios, t = [], k.entrada_s
        for a, b in quitados + [(k.salida_s, k.salida_s)]:
            if a > t:
                propios.append((t, a, pos))
                segmentos.append({"clip_id": k.id, "medio_id": k.medio_id, "desde_origen_s": round(t, 6),
                                  "hasta_origen_s": round(a, 6), "inicio_edit_s": round(pos, 6)})
                pos += a - t
            t = max(t, b)
        mapas[k.id] = _MapaClip(propios)
        audio_quitado[k.id] = _fusionar(audio_por_clip[k.id])
        clip_de_medio.setdefault(k.medio_id, k)

    palabras_res, edit_palabra = [], {}
    for medio_id, palabras in palabras_por_medio.items():
        k = clip_de_medio.get(medio_id)
        if k is None:
            continue
        mapa = mapas[k.id]
        for w in palabras:
            if w["fin_s"] <= k.entrada_s or w["inicio_s"] >= k.salida_s:
                continue
            ie = mapa.mapear(w["inicio_s"])
            if ie is not None and _en_rangos(w["inicio_s"], audio_quitado[k.id]):
                ie = None
            fe = mapa.mapear(w["fin_s"], es_fin=True) if ie is not None else None
            if ie is not None and fe is None:
                fe = ie + (w["fin_s"] - w["inicio_s"])
            palabras_res.append({"id": w["id"], "medio_id": medio_id, "inicio_origen_s": w["inicio_s"],
                                 "fin_origen_s": w["fin_s"],
                                 "inicio_edit_s": None if ie is None else round(ie, 6),
                                 "fin_edit_s": None if fe is None else round(fe, 6), "eliminada": ie is None})
            edit_palabra[w["id"]] = ie

    anclas_res = []
    for a in lt.anclas:
        if isinstance(a.objetivo, ObjetivoPalabra):
            base = edit_palabra.get(a.objetivo.palabra_id)
        else:
            k = clip_de_medio.get(a.objetivo.medio_id)
            base = mapas[k.id].mapear(a.objetivo.tiempo_origen_s) if k else None
        anclas_res.append({"id": a.id, "inicio_edit_s": None if base is None else round(base + a.desplazamiento_s, 6),
                           "estado": "eliminada" if base is None else "vigente"})
    return {"version": lt.version, "duracion_total_s": round(pos, 6), "segmentos": segmentos,
            "palabras": palabras_res, "anclas": anclas_res}

"""Línea de tiempo resuelta → montaje exacto en cuadros (video) y muestras (audio). Research R210. Función pura.

- Video: cada pieza tiene un número ENTERO de cuadros y una posición de programa en cuadros.
- Audio: posiciones de programa en muestras a 48 kHz, calculadas desde los cuadros acumulados (sin deriva).
  Cada segmento conserva su sincronía: muestra_origen − muestra_programa es constante dentro del segmento.
- J/L (R202): la transición de audio se desplaza `d` sin tocar la sincronía; se acota al margen sin voz.
- Silenciado δ (fase 1): si el borde de video entra menos de un cuadro en lo quitado, ese tramo no suena.
- B-roll (R209): reemplaza la imagen del principal en su rango de programa; la voz del principal sigue.
- Punch-in (R211): alterna la escala en los saltos del mismo plano, solo con resolución de sobra.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction

from evp.edicion import split as mod_split
from evp.errores import ErrorValidacion
from evp.linea_tiempo.modelo import Corte, LineaTiempo, ObjetivoPalabra

SR = 48000
EPS = 1e-6
MARGEN_COBERTURA_CUADROS = 3
MIN_INSERCION_S = 1.2
AJUSTE_TIEMPO_S = 0.25


def muestra_de_cuadro(cuadro: int, fps: Fraction) -> int:
    return math.floor(Fraction(cuadro) * SR / fps + Fraction(1, 2))


@dataclass(frozen=True)
class MedioInfo:
    duracion_s: float
    ancho: int = 0
    alto: int = 0
    rotacion: int = 0
    tiene_video: bool = True

    @property
    def dimensiones(self) -> tuple[int, int]:
        return (self.alto, self.ancho) if abs(self.rotacion) % 180 == 90 else (self.ancho, self.alto)


@dataclass(frozen=True)
class Tramo:
    clip_id: str
    medio_id: str
    cuadro_origen: int      # primer cuadro de origen (en la rejilla de la línea de tiempo)
    cuadros: int
    cuadro_programa: int


@dataclass(frozen=True)
class PiezaVideo:
    medio_id: str
    desde_s: float
    cuadros: int
    escala: float
    tipo: str               # principal | broll
    ref: str
    cuadro_programa: int
    encuadre: dict | None = None   # reencuadre (fase 6): {asp, escala, x (expresión normalizada), claves}


@dataclass(frozen=True)
class PiezaAudio:
    medio_id: str
    desde_muestra: int
    hasta_muestra: int
    programa_muestra: int
    audible_desde: int      # relativo a la pieza: dónde empieza a sonar (fundido de entrada)
    audible_hasta: int      # relativo a la pieza: dónde deja de sonar (fundido de salida)
    fundido: int            # muestras de cada micro-fundido

    @property
    def muestras(self) -> int:
        return self.hasta_muestra - self.desde_muestra


@dataclass
class Montaje:
    fps: Fraction
    cuadros_totales: int
    tramos: list[Tramo]
    video: list[PiezaVideo]
    audio: list[PiezaAudio]
    transiciones: list[dict]
    valles: list[tuple[int, int]]
    inserciones: list[dict]
    advertencias: list[dict] = field(default_factory=list)

    @property
    def muestras_totales(self) -> int:
        return muestra_de_cuadro(self.cuadros_totales, self.fps)

    @property
    def duracion_s(self) -> float:
        return float(self.cuadros_totales / self.fps)

    def programa_de(self, medio_id: str, t: float) -> float | None:
        """Tiempo de programa (s) de un instante de origen, o None si quedó cortado."""
        f = float(self.fps)
        for tr in self.tramos:
            a, b = tr.cuadro_origen / f, (tr.cuadro_origen + tr.cuadros) / f
            if tr.medio_id == medio_id and a - EPS <= t < b - EPS:
                return tr.cuadro_programa / f + (t - a)
        return None

    def programa_de_cualquiera(self, medio_id: str, t: float) -> float | None:
        """Como `programa_de`, pero también en los B-roll vigentes (para difuminar caras donde se VEN)."""
        f = float(self.fps)
        for r in self.inserciones:
            if r["estado"] == "vigente" and r["medio_id"] == medio_id:
                d = (r["cuadro_fin"] - r["cuadro_ini"]) / f
                if r["desde_s"] - EPS <= t < r["desde_s"] + d - EPS:
                    return r["cuadro_ini"] / f + (t - r["desde_s"])
        return self.programa_de(medio_id, t)

    def transiciones_audio_s(self) -> list[float]:
        return [round(t["muestra_audio"] / SR, 6) for t in self.transiciones]

    def resumen(self) -> dict:
        saltos = [t for t in self.transiciones if t["mismo_plano"]]
        return {
            "piezas_video": len(self.video), "piezas_audio": len(self.audio),
            "cuadros": self.cuadros_totales, "duracion_s": round(self.duracion_s, 6),
            "split": {"j": sum(1 for t in self.transiciones if t["split_s"] < 0),
                      "l": sum(1 for t in self.transiciones if t["split_s"] > 0),
                      "recortados": sum(1 for t in self.transiciones if t["split_recortado"]),
                      "total": len(self.transiciones)},
            "saltos": {"total": len(saltos),
                       "cubiertos_broll": sum(1 for t in saltos if t["cobertura"] == "broll"),
                       "punch_in": sum(1 for t in saltos if t["cobertura"] == "punch_in"),
                       "sin_cubrir": sum(1 for t in saltos if t["cobertura"] == "sin_cubrir")},
            "inserciones": {"vigentes": sum(1 for b in self.inserciones if b["estado"] == "vigente"),
                            "omitidas": sum(1 for b in self.inserciones if b["estado"] != "vigente")},
        }


def _dentro_de_palabra(t: float, palabras: list[dict], margen: float) -> dict | None:
    for w in palabras:
        if w["inicio_s"] + margen < t < w["fin_s"] - margen:
            return w
    return None


def _cortes_en_borde(cortes: list[Corte], clip_id: str, fin_ant: float, ini_sig: float
                     ) -> tuple[float, float, Corte | None, Corte | None]:
    """Bordes de audio exactos (doble borde de la fase 1) en una transición dentro de un clip."""
    empiezan = [c for c in cortes if c.clip_id == clip_id and abs(c.inicio_ajustado_s - fin_ant) < 1e-4]
    terminan = [c for c in cortes if c.clip_id == clip_id and abs(c.fin_ajustado_s - ini_sig) < 1e-4]
    a_ini = min([c.inicio_audio_s for c in empiezan], default=fin_ant)
    a_fin = max([c.fin_audio_s for c in terminan], default=ini_sig)
    return a_ini, a_fin, (empiezan[0] if empiezan else None), (terminan[0] if terminan else None)


def _tramos(segmentos: list[dict], fps: Fraction, palabras: dict[str, list[dict]]) -> tuple[list[Tramo], list[dict]]:
    f = float(fps)
    margen = 1 / f
    tramos, avisos, pos = [], [], 0
    for s in segmentos:
        for borde in (s["desde_origen_s"], s["hasta_origen_s"]):
            w = _dentro_de_palabra(borde, palabras.get(s["medio_id"], []), margen)
            if w is not None:
                raise ErrorValidacion("CORTE_DENTRO_DE_PALABRA",
                                      f"El render cortaría dentro de la palabra «{w['texto']}».")
        c0 = math.ceil(s["desde_origen_s"] * f - EPS)
        c1 = math.floor(s["hasta_origen_s"] * f + EPS)
        if c1 <= c0:
            avisos.append({"codigo": "SEGMENTO_MENOR_QUE_UN_CUADRO",
                           "mensaje_es": "Un tramo conservado dura menos de un cuadro y se omitió."})
            continue
        tramos.append(Tramo(s["clip_id"], s["medio_id"], c0, c1 - c0, pos))
        pos += c1 - c0
    return tramos, avisos


def _resolver_inserciones(lt: LineaTiempo, m_parcial: Montaje, palabras: dict[str, list[dict]],
                          medios: dict[str, MedioInfo], beats_programa: list[float]) -> list[dict]:
    fps = m_parcial.fps
    f = float(fps)
    posicion_palabra = {w["id"]: (mid, w["inicio_s"]) for mid, ws in palabras.items() for w in ws}
    total = m_parcial.cuadros_totales
    salida = []
    for b in lt.inserciones:
        r = {"id": b.id, "medio_id": b.medio_id, "desde_s": b.entrada_s, "audio": b.audio,
             "nivel_db": b.nivel_ambiente_db, "cuadro_ini": None, "cuadro_fin": None, "estado": "vigente"}
        if isinstance(b.ancla, ObjetivoPalabra):
            origen = posicion_palabra.get(b.ancla.palabra_id)
            t = m_parcial.programa_de(*origen) if origen else None
        else:
            t = m_parcial.programa_de(b.ancla.medio_id, b.ancla.tiempo_origen_s)
        if t is None:
            r["estado"] = "ancla_eliminada"
            salida.append(r)
            continue
        ini, fin = t + b.desplazamiento_s, t + b.desplazamiento_s + b.duracion_s
        if b.ajustar_a_tiempo and beats_programa:
            cerca = min(beats_programa, key=lambda x: abs(x - ini))
            if abs(cerca - ini) <= AJUSTE_TIEMPO_S:
                fin, ini = fin + (cerca - ini), cerca
            cerca = min(beats_programa, key=lambda x: abs(x - fin))
            if abs(cerca - fin) <= AJUSTE_TIEMPO_S and cerca - ini >= MIN_INSERCION_S - EPS:
                fin = cerca
        c0, c1 = max(0, round(ini * f)), min(total, round(fin * f))
        info = medios.get(b.medio_id)
        disponibles = math.floor((info.duracion_s - b.entrada_s) * f + EPS) if info else 0
        c1 = min(c1, c0 + max(0, disponibles))
        if info is None or not info.tiene_video:
            r["estado"] = "medio_sin_video"
        elif c1 - c0 < round(MIN_INSERCION_S * f):
            r["estado"] = "fuera_de_programa"
        r["cuadro_ini"], r["cuadro_fin"] = c0, c1
        salida.append(r)
    vigentes = sorted((r for r in salida if r["estado"] == "vigente"), key=lambda r: (r["cuadro_ini"], r["id"]))
    fin_anterior = -1
    for r in vigentes:
        if r["cuadro_ini"] < fin_anterior:
            r["estado"] = "solapada"
        else:
            fin_anterior = r["cuadro_fin"]
    return salida


def construir(lt: LineaTiempo, segmentos: list[dict], cortes: list[Corte], palabras: dict[str, list[dict]],
              medios: dict[str, MedioInfo], salida: tuple[int, int], beats_programa: list[float] | None = None,
              fundido_ms: float | None = None) -> Montaje:
    if not segmentos:
        raise ErrorValidacion("SIN_CONTENIDO", "No hay nada que renderizar: la edición quedó vacía.")
    fps = Fraction(lt.fps.num, lt.fps.den)
    f = float(fps)
    tramos, avisos = _tramos(segmentos, fps, palabras)
    if not tramos:
        raise ErrorValidacion("SIN_CONTENIDO", "No hay nada que renderizar: la edición quedó vacía.")
    total = sum(t.cuadros for t in tramos)
    fundido = round(min(30.0, max(5.0, fundido_ms if fundido_ms is not None else lt.audio.fundido_ms)) / 1000 * SR)
    clips = {c.id: c for p in lt.pistas for c in p.clips}

    # --- Transiciones (con J/L acotados al margen sin voz) -------------------------------------
    transiciones, bordes_audio = [], []
    for i, (a, b) in enumerate(zip(tramos, tramos[1:], strict=False)):
        v_fin, v_ini = (a.cuadro_origen + a.cuadros) / f, b.cuadro_origen / f
        pedido, a_ini, a_fin, con_corte = 0.0, v_fin, v_ini, False
        if a.clip_id == b.clip_id:
            a_ini, a_fin, c_empieza, c_termina = _cortes_en_borde(cortes, a.clip_id, v_fin, v_ini)
            elegido = c_empieza or c_termina
            pedido, con_corte = (elegido.split_s if elegido else 0.0), elegido is not None
        elif b.clip_id in clips:  # cambio de clip: entra el primer tramo del clip siguiente
            pedido = clips[b.clip_id].split_s
        limpio = abs(a_ini - v_fin) < 1e-4 and abs(a_fin - v_ini) < 1e-4
        d = 0.0
        if pedido and limpio:
            m = mod_split.margen(v_fin, palabras.get(a.medio_id, []), medios[a.medio_id].duracion_s,
                                 v_ini, palabras.get(b.medio_id, []), medios[b.medio_id].duracion_s)
            d = mod_split.acotar(pedido, m)
        base = muestra_de_cuadro(b.cuadro_programa, fps)
        transiciones.append({"indice": i, "cuadro": b.cuadro_programa, "muestra_video": base,
                             "muestra_audio": base + round(d * SR), "split_s": round(d, 6),
                             "split_pedido_s": round(pedido, 6), "split_recortado": abs(d - pedido) > 1e-6,
                             "mismo_plano": a.medio_id == b.medio_id, "con_corte": con_corte,
                             "cobertura": "no_es_salto"})
        bordes_audio.append((a_ini, a_fin, v_fin, v_ini))

    # Ningún tramo de audio puede quedar de largo ≤ 2 fundidos por culpa de un J/L: se anula ese desfase.
    total_muestras = muestra_de_cuadro(total, fps)
    for i, t in enumerate(transiciones):
        previo = transiciones[i - 1]["muestra_audio"] if i else 0
        siguiente = transiciones[i + 1]["muestra_audio"] if i + 1 < len(transiciones) else total_muestras
        if t["split_s"] and not (previo + 2 * fundido < t["muestra_audio"] < siguiente - 2 * fundido):
            t.update(muestra_audio=t["muestra_video"], split_s=0.0, split_recortado=True)

    # --- Audio ---------------------------------------------------------------------------------
    audio, valles = [], []
    puntos = [0] + [t["muestra_audio"] for t in transiciones] + [total_muestras]
    for i, tr in enumerate(tramos):
        base_prog = muestra_de_cuadro(tr.cuadro_programa, fps)
        base_src = muestra_de_cuadro(tr.cuadro_origen, fps)
        p0, p1 = puntos[i], puntos[i + 1]
        desde, hasta = p0 - base_prog + base_src, p1 - base_prog + base_src
        n = hasta - desde
        audible_desde, audible_hasta = 0, n
        if i > 0 and transiciones[i - 1]["split_s"] == 0.0:
            _, a_fin, _, v_ini = bordes_audio[i - 1]
            audible_desde = max(0, round((a_fin - v_ini) * SR))
        if i < len(transiciones) and transiciones[i]["split_s"] == 0.0:
            a_ini, _, v_fin, _ = bordes_audio[i]
            audible_hasta = n - max(0, round((v_fin - a_ini) * SR))
        audible_hasta = max(audible_desde, min(n, audible_hasta))
        fd = min(fundido, (audible_hasta - audible_desde) // 2)
        if desde < 0:
            raise ErrorValidacion("AUDIO_ANTES_DEL_INICIO", "Un J/L pide audio anterior al inicio del medio.")
        audio.append(PiezaAudio(tr.medio_id, desde, hasta, p0, audible_desde, audible_hasta, fd))
    for i in range(len(transiciones)):
        a, b = audio[i], audio[i + 1]
        valles.append((a.programa_muestra + a.audible_hasta - a.fundido,
                       b.programa_muestra + b.audible_desde + b.fundido))

    m = Montaje(fps, total, tramos, [], audio, transiciones, valles, [], avisos)

    # --- B-roll, saltos y punch-in ---------------------------------------------------------------
    m.inserciones = _resolver_inserciones(lt, m, palabras, medios, beats_programa or [])
    vigentes = [r for r in m.inserciones if r["estado"] == "vigente"]
    for t in transiciones:
        if not t["mismo_plano"]:
            continue
        cubierto = any(r["cuadro_ini"] + MARGEN_COBERTURA_CUADROS <= t["cuadro"] <= r["cuadro_fin"] -
                       MARGEN_COBERTURA_CUADROS for r in vigentes)
        t["cobertura"] = "broll" if cubierto else "sin_cubrir"
    ancho, alto = salida
    esc = lt.punch_in.escala
    escalas = [1.0] * len(tramos)
    for i in range(1, len(tramos)):
        t = transiciones[i - 1]
        if not t["mismo_plano"]:
            escalas[i] = 1.0
            continue
        escalas[i] = escalas[i - 1]
        if t["cobertura"] != "sin_cubrir" or not lt.punch_in.activo:
            continue
        w, h = medios[tramos[i].medio_id].dimensiones
        if w >= ancho * esc - EPS and h >= alto * esc - EPS:
            escalas[i] = esc if escalas[i - 1] == 1.0 else 1.0
            t["cobertura"] = "punch_in"
        else:
            t["motivo_sin_cubrir"] = "sin_resolucion"
    if lt.punch_in.activo and any(t.get("motivo_sin_cubrir") == "sin_resolucion" for t in transiciones):
        m.advertencias.append({"codigo": "PUNCH_IN_SIN_RESOLUCION",
                               "mensaje_es": "No se hizo punch-in: el material no tiene resolución de sobra "
                                             "(sería zoom digital). Cubre esos saltos con B-roll."})

    # --- Piezas de video (el B-roll reemplaza la imagen del principal) ------------------------
    piezas: list[PiezaVideo] = []
    for i, tr in enumerate(tramos):
        c0, c1 = tr.cuadro_programa, tr.cuadro_programa + tr.cuadros
        cortes_b = sorted((max(c0, r["cuadro_ini"]), min(c1, r["cuadro_fin"])) for r in vigentes
                          if r["cuadro_ini"] < c1 and r["cuadro_fin"] > c0)
        cursor = c0
        for x0, x1 in [*cortes_b, (c1, c1)]:
            if x0 > cursor:
                piezas.append(PiezaVideo(tr.medio_id, (tr.cuadro_origen + cursor - c0) / f, x0 - cursor,
                                         escalas[i], "principal", tr.clip_id, cursor))
            cursor = max(cursor, x1)
    for r in vigentes:
        piezas.append(PiezaVideo(r["medio_id"], r["desde_s"], r["cuadro_fin"] - r["cuadro_ini"], 1.0, "broll",
                                 r["id"], r["cuadro_ini"]))
    m.video = sorted(piezas, key=lambda p: p.cuadro_programa)
    if sum(p.cuadros for p in m.video) != total:
        raise ErrorValidacion("MONTAJE_INCONSISTENTE", "El montaje de video no suma la duración del programa.")
    return m


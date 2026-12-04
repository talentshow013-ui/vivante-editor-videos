"""Reencuadre vertical que sigue a la persona (FR-604/605, research R602–R604): un camarógrafo virtual.

La cámara se queda QUIETA mientras la cara titular está dentro de la zona muerta; si sale, se mueve hasta ella con
un movimiento suavizado (smoothstep), velocidad máxima y un poco de anticipación (el editor conoce el futuro). El
recorrido son keyframes en tiempo de ORIGEN y va a FFmpeg como expresión de `crop` antes de `setpts`: vale igual en el
render, en la silueta de «detrás de la persona», en la medida del velo y en el difuminado de caras.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

VERSION = "rc1"
ESCALA_AVISO = 1.5


@dataclass(frozen=True)
class Parametros:
    zona_muerta: float = 0.10      # fracción del ancho del recorte
    velocidad_max: float = 0.6     # anchos de recorte por segundo
    anticipacion_s: float = 0.25
    arranque_s: float = 0.4        # aceleración suave al empezar a seguir
    frenada_s: float = 0.5         # y al detenerse
    quieta: float = 0.08           # anchos por segundo: por debajo, la persona «está quieta»


def recorte(ancho_origen: int, alto_origen: int, ancho_salida: int, alto_salida: int) -> tuple[int, int] | None:
    """(w, h) del recorte en el origen con el aspecto de la salida, o None si el origen ya es igual o más estrecho."""
    aspecto = ancho_salida / alto_salida
    if ancho_origen / alto_origen <= aspecto * 1.02:
        return None
    h = alto_origen
    w = 2 * int(round(h * aspecto / 2))
    return min(w, ancho_origen), h


def _mediana3(v: list[float]) -> list[float]:
    if len(v) < 3:
        return list(v)
    return [v[0], *(sorted(v[i - 1:i + 2])[1] for i in range(1, len(v) - 1)), v[-1]]


def _suavizar(v: list[float], radio: int = 2) -> list[float]:
    return [sum(v[max(0, i - radio):i + radio + 1]) / len(v[max(0, i - radio):i + radio + 1]) for i in range(len(v))]


Clave = tuple[float, float, str]   # (t, x_izquierda, curva del tramo que empieza aquí: «s» suave | «l» lineal)


def camarografo(muestras: list[tuple[float, float]], ancho_origen: int, w: int, p: Parametros | None = None
                ) -> list[Clave]:
    """muestras [(t, centro_x en px del origen)] ordenadas → keyframes (t, x_izquierda, curva).

    Dos estados, como un camarógrafo: QUIETO (la cámara no se mueve mientras la persona siga en la zona muerta) y
    SIGUE (arranca suave, acompaña la trayectoria suavizada con velocidad máxima y frena suave cuando la persona se
    detiene)."""
    p = p or Parametros()
    minimo, maximo = w / 2, ancho_origen - w / 2

    def limitar(c: float) -> float:
        return max(minimo, min(maximo, c))

    if not muestras:
        return [(0.0, (ancho_origen - w) / 2, "s")]
    ts = [t for t, _ in muestras]
    ruta = [limitar(c) for c in _suavizar(_mediana3([c for _, c in muestras]))]
    n = len(ts)

    def velocidad(i: int) -> float:
        a, b = max(0, i - 1), min(n - 1, i + 1)
        return (ruta[b] - ruta[a]) / (ts[b] - ts[a]) if ts[b] > ts[a] else 0.0

    vmax = p.velocidad_max * w
    camara = ruta[0]
    claves: list[list] = [[ts[0], camara, "s"]]
    siguiendo, quieta_desde = False, None
    for i in range(n):
        t, c = ts[i], ruta[i]
        if not siguiendo:
            if abs(c - camara) <= p.zona_muerta * w:
                continue
            inicio = max(claves[-1][0], t - p.anticipacion_s)
            claves.append([inicio, camara, "s"])           # arranque suave
            siguiendo, quieta_desde = True, None
            ultimo_t = inicio + p.arranque_s
            destino = c
            camara = camara + max(-vmax * p.arranque_s, min(vmax * p.arranque_s, destino - camara))
            claves.append([ultimo_t, camara, "l"])
            continue
        if t <= claves[-1][0] + 1e-9:
            continue
        dt = t - claves[-1][0]
        camara = camara + max(-vmax * dt, min(vmax * dt, c - camara))   # acompaña con velocidad máxima
        claves.append([t, camara, "l"])
        if abs(velocidad(i)) < p.quieta * w and abs(c - camara) < p.zona_muerta * w / 2:
            quieta_desde = quieta_desde if quieta_desde is not None else t
            if t - quieta_desde >= 0.5 - 1e-9:
                claves[-2][2] = "s"                           # frenada suave hasta el punto final
                claves[-1] = [t + p.frenada_s, c, "s"]
                camara, siguiendo = c, False
        else:
            quieta_desde = None
    salida: list[Clave] = []
    for t, c, curva in claves:
        x = round(c - w / 2, 6)
        if salida and t - salida[-1][0] < 1e-6:
            salida[-1] = (salida[-1][0], x, curva)
        else:
            salida.append((round(t, 4), x, curva))
    return salida


def _tramo(t0: float, x0: float, t1: float, x1: float, curva: str, t: float) -> float:
    if abs(x1 - x0) < 1e-9 or t1 - t0 < 1e-9:
        return x0
    u = (t - t0) / (t1 - t0)
    return x0 + (x1 - x0) * (u if curva == "l" else 3 * u * u - 2 * u ** 3)


def x_en(claves: list[Clave], t: float) -> float:
    """El mismo recorrido que evalúa FFmpeg (constante por fuera; lineal o smoothstep entre pares)."""
    if t <= claves[0][0]:
        return claves[0][1]
    for (t0, x0, curva), (t1, x1, _) in zip(claves, claves[1:], strict=False):
        if t < t1:
            return _tramo(t0, x0, t1, x1, curva, t)
    return claves[-1][1]


def expresion(claves: list[Clave], desde_s: float, hasta_s: float, desplazamiento: float = 0.0) -> str:
    """Expresión de FFmpeg para `crop` x (con `t` en tiempo de origen), solo con los tramos que tocan [desde, hasta]
    (tramos enteros: la expresión es EXACTAMENTE el mismo recorrido que `x_en`)."""
    i0 = max([i for i, k in enumerate(claves) if k[0] <= desde_s] or [0])
    i1 = min([i for i, k in enumerate(claves) if k[0] >= hasta_s] or [len(claves) - 1])
    usadas = claves[i0:i1 + 1]
    expr = _num(usadas[-1][1] + desplazamiento)
    for (t0, x0, curva), (t1, x1, _) in reversed(list(zip(usadas, usadas[1:], strict=False))):
        if abs(x1 - x0) < 1e-9 or t1 - t0 < 1e-9:
            tramo = _num(x0 + desplazamiento)
        else:
            u = f"(t-{t0:.4f})/{t1 - t0:.4f}"
            forma = u if curva == "l" else f"(3*pow({u},2)-2*pow({u},3))"
            tramo = f"{_num(x0 + desplazamiento)}+{x1 - x0:.6f}*{forma}"
        expr = f"if(lt(t,{t1:.4f}),{tramo},{expr})"
    return f"if(lt(t,{usadas[0][0]:.4f}),{_num(usadas[0][1] + desplazamiento)},{expr})"


def _num(x: float) -> str:
    return f"{x:.6f}"


def movimiento_total(claves: list[Clave], a: float, b: float, paso: float = 1 / 30) -> float:
    """px recorridos por la cámara entre a y b (para medir quietud)."""
    n = max(1, math.ceil((b - a) / paso))
    xs = [x_en(claves, a + i * (b - a) / n) for i in range(n + 1)]
    return sum(abs(q - p) for p, q in zip(xs, xs[1:], strict=False))


# --- Aplicación al montaje del render ------------------------------------------------------------
def _dimensiones(medio) -> tuple[int, int] | None:
    v = medio.datos_tecnicos.video if medio.datos_tecnicos else None
    if v is None:
        return None
    return (v.alto, v.ancho) if abs(v.rotacion_grados) % 180 == 90 else (v.ancho, v.alto)


def _muestras(ref: str, medio_id: str, pista: str | None) -> tuple[list[tuple[float, float]], str | None, bool]:
    """(t, centro_x normalizado) de la pista pedida o de la titular. Detecta las caras si faltan (sin red)."""
    from evp.qa import privacidad

    d = privacidad.cargar(ref, medio_id)
    detectadas = False
    if d is None:
        privacidad.detectar(ref, medio_id)
        d, detectadas = privacidad.cargar(ref, medio_id), True
    pid = pista or (d or {}).get("principal")
    p = next((x for x in (d or {}).get("pistas", []) if x["id"] == pid), None)
    if p is None:
        return [], None, detectadas
    return [(m[0], m[1] + m[3] / 2) for m in p["muestras"]], pid, detectadas


def aplicar(ref: str, lt, m) -> tuple[object, dict, list[dict]]:
    """Pone el encuadre (expresión de `crop` en unidades normalizadas del origen) en las piezas principales."""
    from dataclasses import replace

    from evp.proyecto import proyecto as proy

    asp = lt.resolucion.ancho / lt.resolucion.alto
    medios = {x.id: x for x in proy.cargar(ref).medios}
    r = lt.reencuadre
    params = Parametros(zona_muerta=r.zona_muerta, velocidad_max=r.velocidad_max, anticipacion_s=r.anticipacion_s)
    avisos: list[dict] = []
    info: dict = {"formato": f"{lt.resolucion.ancho}x{lt.resolucion.alto}", "medios": {}}
    claves_de: dict[str, tuple[float, list]] = {}
    for mid in dict.fromkeys(pz.medio_id for pz in m.video if pz.tipo == "principal"):
        dims = _dimensiones(medios[mid])
        if dims is None or dims[0] / dims[1] <= asp * 1.02:
            continue
        w_n = asp / (dims[0] / dims[1])
        muestras, pista, detectadas = _muestras(ref, mid, r.pista)
        if detectadas:
            avisos.append({"codigo": "CARAS_DETECTADAS_PARA_REENCUADRE",
                           "mensaje_es": f"Detecté las caras de {mid[:12]} en el equipo (sin red) para el reencuadre."})
        if not muestras:
            avisos.append({"codigo": "REENCUADRE_SIN_CARAS", "mensaje_es": f"No encontré a la persona en {mid[:12]}: "
                                                                           "el recorte queda al centro."})
        claves = camarografo(muestras, 1.0, w_n, params)
        claves_de[mid] = (w_n, claves)
        escala = lt.resolucion.alto / dims[1]
        if escala > ESCALA_AVISO:
            avisos.append({"codigo": "REENCUADRE_CON_POCA_RESOLUCION",
                           "mensaje_es": f"El recorte vertical se amplía {escala:.2f}× ({dims[0]}×{dims[1]} → "
                                         f"{lt.resolucion.ancho}×{lt.resolucion.alto}): para vertical conviene grabar "
                                         "en 4K."})
        info["medios"][mid[:12]] = {"pista": pista, "keyframes": len(claves), "recorte_ancho": round(w_n, 4),
                                    "escala": round(escala, 3),
                                    "movimiento": round(movimiento_total(claves, 0, medios[mid].datos_tecnicos
                                                                         .duracion_s), 4)}
    f = float(m.fps)
    video = []
    for pz in m.video:
        if pz.tipo == "principal" and pz.medio_id in claves_de:
            w_n, claves = claves_de[pz.medio_id]
            desde, hasta = pz.desde_s, pz.desde_s + pz.cuadros / f
            pz = replace(pz, encuadre={"asp": asp, "escala": pz.escala, "ancho_n": w_n,
                                       "x": expresion(claves, desde, hasta), "claves": claves})
        video.append(pz)
    return replace(m, video=video), info, avisos


def mapear(pieza, t: float, cx: float, cy: float) -> tuple[float, float, float, float]:
    """Punto normalizado del ORIGEN → punto normalizado de la SALIDA, más el factor de tamaño (fx, fy)."""
    e = pieza.encuadre
    escala = max(1.0, pieza.escala)
    if e is None:
        if escala <= 1.0:
            return cx, cy, 1.0, 1.0
        w_n = h_n = 1 / escala
        x0, y0 = (1 - w_n) / 2, (1 - h_n) * 0.45
        return (cx - x0) / w_n, (cy - y0) / h_n, 1 / w_n, 1 / h_n
    w_full = e["ancho_n"]
    w_n, h_n = w_full / escala, 1 / escala
    x0 = x_en(e["claves"], t) + (w_full - w_n) / 2
    y0 = (1 - h_n) * 0.45 if escala > 1.0 else 0.0
    return (cx - x0) / w_n, (cy - y0) / h_n, 1 / w_n, 1 / h_n

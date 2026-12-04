"""Texto detrás de la persona (FR-412): la silueta del sujeto tapa el título. Todo local y sin red.

1. Para el tramo de programa del título, evp-media reconstruye EXACTAMENTE los cuadros del programa (mismas piezas,
   misma escala o punch-in) a 640 px de ancho y los vuelca crudos.
2. evp-vision (MODNet, Apache-2.0) calcula la silueta de cada cuadro.
3. En el render, la persona (el cuadro base con esa silueta como alfa) se compone ENCIMA del título y debajo de los
   subtítulos.
"""

from __future__ import annotations

import math
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno
from evp.render.plan_render import _cadena_video
from evp.seguridad.contenedor import Montaje, por_defecto

ANCHO_MATE = 640


def tramos(spec, m) -> list[dict]:
    f = float(m.fps)
    salida = []
    for el in spec.elementos:
        if el.capa == "detras":
            a = max(0, math.floor(el.inicio_s * f))
            b = min(m.cuadros_totales, math.ceil(el.fin_s * f))
            if b > a:
                salida.append({"elemento": el.id, "cuadro_ini": a, "cuadro_fin": b})
    return salida


def _piezas(m, a: int, b: int) -> list:
    """Piezas de video del programa recortadas a [a, b) cuadros, con su desde_s ajustado."""
    from dataclasses import replace

    f = float(m.fps)
    salida = []
    for p in m.video:
        x0, x1 = max(a, p.cuadro_programa), min(b, p.cuadro_programa + p.cuadros)
        if x1 > x0:
            salida.append(replace(p, desde_s=p.desde_s + (x0 - p.cuadro_programa) / f, cuadros=x1 - x0,
                                  cuadro_programa=x0))
    return salida


def reconstruir(tmp: Path, m, rangos: list[tuple[int, int]], rutas: dict[str, str], montajes: list[Montaje],
                resolucion: tuple[int, int], ancho_salida: int, nombre: str) -> tuple[Path, int]:
    """Reconstruye EXACTAMENTE los cuadros [a, b) del programa (mismas piezas, escala y punch-in) y los vuelca crudos
    en RGB24 a `ancho_salida` px, uno detrás de otro. Devuelve (archivo en tmp, alto de salida)."""
    ancho, alto = resolucion
    alto_salida = 2 * round(ancho_salida * alto / ancho / 2)
    fps = f"{m.fps.numerator}/{m.fps.denominator}"
    piezas = [p for a, b in rangos for p in _piezas(m, a, b)]
    if not piezas:
        raise ErrorInterno("PROGRAMA_VACIO", "No hay cuadros de programa en los tramos pedidos.")
    indice = {mid: k for k, mid in enumerate(dict.fromkeys(p.medio_id for p in piezas))}
    entradas = [x for mid in indice for x in ("-i", rutas[mid])]
    # Cada entrada se reparte con `split` (una salida por pieza). Referenciar la misma entrada varias veces sin
    # split hace que FFmpeg entregue cuadros solo a algunas ramas: salían menos cuadros de los pedidos.
    por_entrada: dict[int, list[int]] = {}
    for k, p in enumerate(piezas):
        por_entrada.setdefault(indice[p.medio_id], []).append(k)
    cabeza = [f"[{n}:v:0]split={len(ks)}" + "".join(f"[e{n}_{j}]" for j in range(len(ks)))
              for n, ks in por_entrada.items()]
    etiqueta = {k: f"e{n}_{j}" for n, ks in por_entrada.items() for j, k in enumerate(ks)}
    cadenas = [f"[{etiqueta[k]}]{_cadena_video(p, fps, ancho, alto, float(m.fps))}[p{k}]"
               for k, p in enumerate(piezas)]
    grafo = ";".join([*cabeza, *cadenas, "".join(f"[p{k}]" for k in range(len(piezas))) +
                      f"concat=n={len(piezas)}:v=1:a=0,setpts=N/({fps})/TB,"
                      f"scale={ancho_salida}:{alto_salida}:flags=area,format=rgb24[o]"])
    (tmp / f"{nombre}.txt").write_text(grafo, encoding="utf-8")
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *entradas,
                                                     "-/filter_complex", f"/salida/{nombre}.txt", "-map", "[o]",
                                                     "-fps_mode", "passthrough", "-f", "rawvideo",
                                                     f"/salida/{nombre}.rgb"], montajes=montajes,
                               salida_rw=tmp, timeout_s=3600)
    (tmp / f"{nombre}.txt").unlink(missing_ok=True)
    crudo = tmp / f"{nombre}.rgb"
    esperados = sum(p.cuadros for p in piezas)
    obtenidos = crudo.stat().st_size // (ancho_salida * alto_salida * 3) if crudo.exists() else 0
    if r.codigo != 0 or obtenidos != esperados:
        crudo.unlink(missing_ok=True)
        raise ErrorInterno("PROGRAMA_FALLIDO", "No se pudieron reconstruir los cuadros del programa.",
                           {"esperados": esperados, "obtenidos": obtenidos, "final": r.errores[-600:]})
    return crudo, alto_salida


def calcular_mates(tmp: Path, m, lista: list[dict], rutas: dict[str, str], montajes: list[Montaje],
                   resolucion: tuple[int, int]) -> list[dict]:
    c = por_defecto()
    for i, t in enumerate(lista, 1):
        crudo, alto_mate = reconstruir(tmp, m, [(t["cuadro_ini"], t["cuadro_fin"])], rutas, montajes, resolucion,
                                       ANCHO_MATE, f"detras_{i}")
        r = c.ejecutar(config.IMAGEN_VISION, ["silueta", f"/entrada/{crudo.name}", str(ANCHO_MATE), str(alto_mate),
                                              "/modelos/modnet/model.onnx", f"/salida/mate_{i}.gray"],
                       montajes=[Montaje(tmp, "/entrada"), Montaje(config.carpeta_modelos(), "/modelos")],
                       salida_rw=tmp / "mates", timeout_s=3600)
        crudo.unlink(missing_ok=True)
        if r.codigo != 0 or not (tmp / "mates" / f"mate_{i}.gray").exists():
            raise ErrorInterno("SILUETA_FALLIDA", "Falló la silueta de la persona (evp-vision).",
                               {"final": r.errores[-600:]})
        t.update(ruta=f"/salida/mates/mate_{i}.gray", ancho=ANCHO_MATE, alto=alto_mate)
    return lista

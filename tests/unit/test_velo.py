"""Velo de contraste adaptativo: opacidad justa, solo donde hace falta, estable en rachas de subtítulos."""

import re

import numpy as np
import pytest

from evp.graficos import composicion, velo
from evp.graficos import especificacion as es
from evp.graficos import render as graf
from evp.graficos import tokens as tk
from evp.graficos.subtitulos import Bloque
from evp.verificacion import imagen

BLANCO = (0xF7, 0xF4, 0xEE)
FPS = 30.0


def _fondo(rgb, n=4000, ruido=0):
    rng = np.random.default_rng(7)
    return np.clip(np.array(rgb, float) + rng.normal(0, ruido, (n, 3)), 0, 255)


@pytest.mark.parametrize("rgb", [(250, 240, 60), (230, 230, 230), (40, 220, 230), (255, 255, 255)])
def test_fondo_claro_pide_velo_y_con_el_llega_al_minimo_con_margen(rgb):
    fondo = _fondo(rgb, ruido=6)
    assert imagen.razon_contraste(fondo, BLANCO) < 4.5          # sin velo no se lee
    a = velo.alfa_necesaria(fondo, BLANCO, 4.5)
    assert 0 < a <= velo.ALFA_MAX
    assert imagen.razon_contraste(fondo * (1 - a), BLANCO) >= 4.5 * velo.MARGEN
    # Es la opacidad JUSTA: un paso menos ya no alcanza el objetivo.
    assert imagen.razon_contraste(fondo * (1 - (a - velo.PASO)), BLANCO) < 4.5 * velo.MARGEN


def test_control_negativo_fondo_oscuro_no_lleva_velo():
    assert velo.alfa_necesaria(_fondo((0x30, 0x30, 0x30), ruido=4), BLANCO, 4.5) == 0.0


def test_titulo_grande_pide_menos_que_texto_normal():
    fondo = _fondo((170, 170, 170))
    assert velo.alfa_necesaria(fondo, BLANCO, 3.0) < velo.alfa_necesaria(fondo, BLANCO, 4.5)


def test_sin_pixeles_de_fondo_no_se_decide():
    assert velo.alfa_necesaria(np.zeros((10, 3)), BLANCO, 4.5) is None


def _spec():
    p = tk.PERSONALIDADES["clinico_sereno"]
    e = es.Especificacion(1920, 1080, FPS, 20.0, p.nombre)
    el, tw = es.rotulo("g0001", ["Dra. Laura Gómez", "Dermatóloga · RM 12345"], 1.0, p, FPS, 1.0, 1080)
    e.elementos.append(el)
    e.tweens += tw
    for i, (a, b) in enumerate([(8.0, 10.0), (10.1, 12.0), (15.0, 17.0)], 1):
        el, tw = es.subtitulo(f"s{i:04d}", Bloque([f"w{i:06d}"], ["¿Cómo está tu piel hoy?"], a, b), p, FPS)
        e.elementos.append(el)
        e.tweens += tw
    return e


def _medidas(alfas):
    return {k: {"alfa": a, "razon_sin_velo": 2.0, "minimo": 4.5, "caja": [700 + i, 900, 1220 - i, 960]}
            for i, (k, a) in enumerate(alfas.items())}


def test_racha_de_subtitulos_comparte_un_solo_velo_y_lo_quieto_no_lleva():
    e = _spec()
    v = velo.velos(e, _medidas({"g0001": 0.0, "s0001": 0.35, "s0002": 0.0, "s0003": 0.0}))
    assert len(v) == 1
    racha = v[0]
    assert racha["elementos"] == ["s0001", "s0002"] and racha["alfa"] == 0.35   # el bloque 2 va en la misma racha
    # subtítulos abajo → degradado desde el borde inferior, a lo ancho, pleno desde 48 px sobre la caja más alta
    assert racha["forma"] == "abajo" and racha["x0"] == 0 and racha["x1"] == 1920 and racha["y1"] == 1080
    assert racha["y0"] == pytest.approx(900 - velo.ANILLO_PX - velo.SUAVE_PX)
    assert racha["fondo"].startswith("linear-gradient(to bottom, rgba(0,0,0,0) 0px")
    s1, s2 = e.elementos[1], e.elementos[2]
    assert racha["inicio_s"] == s1.inicio_s and racha["fin_s"] == s2.fin_s


def test_velo_en_la_composicion_debajo_del_texto_y_sin_estilos_en_linea():
    e = _spec()
    e.velos = velo.velos(e, _medidas({"g0001": 0.4, "s0001": 0.0, "s0002": 0.0, "s0003": 0.0}))
    f = composicion.Fuente("EVP Texto", [(b"wOF2-falso", composicion.LATIN)])
    h = composicion.construir(e, composicion.Estilo(fuentes={r: f for r in composicion.ROLES}), "var gsap={};",
                              "var CustomEase={};", "r0001")
    assert h.index('id="v-g0001"') < h.index('id="g0001"')        # se pinta debajo
    assert not re.search(r"<div[^>]*\sstyle=", h)                  # la CSP no admite atributos style
    assert '"alfa": 0.4' in h and "linear-gradient(to bottom" in h   # la caja de prueba está abajo
    assert "blur(" not in h and "border-radius" not in h.split(".velo{")[1].split("}")[0]


def test_plan_de_cuadros_pinta_la_rampa_del_velo_y_reutiliza_su_hold():
    e = _spec()
    e.velos = velo.velos(e, _medidas({"g0001": 0.0, "s0001": 0.0, "s0002": 0.0, "s0003": 0.5}))
    total = int(20 * FPS)
    subs = graf.plan_capa(e, "subtitulos", FPS, total)
    v = e.velos[0]
    rampa = [n for n in range(total) if v["inicio_s"] <= n / FPS < v["hold0"]]
    assert rampa and all(subs[n][0] == "r" for n in rampa)
    quietos = [n for n in range(total) if v["hold0"] + 0.1 < n / FPS < v["hold1"] - 0.1]
    assert sum(1 for n in quietos if subs[n][0] == "c") >= len(quietos) - 1


@pytest.mark.parametrize("caja,forma", [([700, 930, 1220, 990], "abajo"), ([96, 40, 640, 80], "arriba"),
                                        ([96, 380, 900, 620], "centro"), ([860, 500, 1060, 540], "centro")])
def test_el_anillo_de_medida_queda_a_opacidad_plena(caja, forma):
    g = velo.geometria([caja], 1920, 1080)
    assert g["forma"] == forma
    x0, y0, x1, y1 = caja
    a = velo.ANILLO_PX
    if forma == "abajo":
        assert g["y0"] + velo.SUAVE_PX <= y0 - a + 1e-6 and g["y1"] == 1080
    elif forma == "arriba":
        assert g["y1"] - velo.SUAVE_PX >= y1 + a - 1e-6 and g["y0"] == 0
    else:
        cx, cy = (g["x0"] + g["x1"]) / 2, (g["y0"] + g["y1"]) / 2
        rx, ry = (g["x1"] - g["x0"]) / 2, (g["y1"] - g["y0"]) / 2
        plena = float(g["fondo"].split("rgba(0,0,0,1) ")[1].split("%")[0]) / 100
        for px, py in ((x0 - a, y0 - a), (x1 + a, y0 - a), (x0 - a, y1 + a), (x1 + a, y1 + a)):
            assert ((px - cx) / rx) ** 2 + ((py - cy) / ry) ** 2 <= plena ** 2 + 1e-9   # esquina del anillo


def test_degradado_suavizado_no_lineal():
    g = velo.geometria([[700, 930, 1220, 990]], 1920, 1080)
    alfas = [float(x.split(")")[0]) for x in g["fondo"].split("rgba(0,0,0,")[1:]]
    assert alfas == sorted(alfas) and alfas[1] < 0.25 * alfas[-1]   # arranca muy suave (sin banda dura)

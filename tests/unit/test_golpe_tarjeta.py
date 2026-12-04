"""Palabra que golpea y tarjetas flotantes (Iteria, esquema 1.7.0): sincronía con la voz, anti-IA y composición."""

import re

import pytest

from evp.graficos import anti_ia, composicion
from evp.graficos import especificacion as es
from evp.graficos import tokens as tk
from evp.linea_tiempo.modelo import Grafico

FPS = 30.0
P = tk.PERSONALIDADES["social_premium"]


def spec(*pares):
    e = es.Especificacion(1080, 1920, FPS, 30.0, P.nombre)
    for el, tw in pares:
        e.elementos.append(el)
        e.tweens += tw
    return e


def test_golpe_entra_con_su_palabra_y_pasa_anti_ia():
    el, tw = es.golpe("g0001", ["un gran", "error"], 4.0, P, FPS, 0.8, 1920)
    hero = [t for t in tw if t.rol == "hero"]
    assert len(hero) == 1 and hero[0].inicio_s == pytest.approx(4.0) and hero[0].selector.endswith(".grande")
    assert anti_ia.revisar(spec((el, tw))) == []


def test_pasos_de_la_tarjeta_ocurren_en_sus_palabras():
    pasos = [10.2, 10.9, 11.5, 12.4]                    # «uno, dos, tres, cuatro» en tiempo de programa
    el, tw = es.tarjeta("g0002", ["Compras del cliente", "1", "2", "3", "4"], 9.8, P, FPS, 0.8, 1920, 4.0,
                        "El cliente vuelve a comprar", "contador", pasos)
    entradas = sorted(t.inicio_s for t in tw if ".num-" in t.selector and t.tipo == "entrada")
    assert entradas == pytest.approx([round(x * FPS) / FPS for x in pasos])
    assert anti_ia.revisar(spec((el, tw))) == []
    sin_pasos, tw2 = es.tarjeta("g0003", ["Hoy", "a", "b"], 1.0, P, FPS, 0.8, 1920, 3.0, "x", "lista", [])
    marcas = sorted(t.inicio_s for t in tw2 if ".marca" in t.selector)
    assert len(marcas) == 2 and sin_pasos.hold[0] < marcas[0] < marcas[1] < sin_pasos.hold[1]   # repartidos


def test_control_negativo_tarjeta_demasiado_corta():
    el, tw = es.tarjeta("g0004", ["Lista", "a", "b", "c"], 1.0, P, FPS, 0.8, 1920, 1.0, "x", "lista", [])
    el.hold = (el.hold[0], el.hold[0] + 1.0)                                       # se ve solo 1 s con 3 ítems
    assert "Q9" in {f["regla"] for f in anti_ia.revisar(spec((el, tw)))}


def test_composicion_escapa_el_texto_y_achica_la_palabra_larga():
    g, tg = es.golpe("g0001", ["<b>Inconstitucionalmente</b>"], 1.0, P, FPS, 0.8, 1920)
    t, tt = es.tarjeta("g0002", ["Chat", "¿Cómo va todo?", "¡Súper! & más"], 5.0, P, FPS, 0.8, 1920, 3.0, "x", "chat",
                       [5.6, 6.3])
    f = composicion.Fuente("EVP Texto", [(b"wOF2-falso", composicion.LATIN)])
    h = composicion.construir(spec((g, tg), (t, tt)), composicion.Estilo(fuentes={r: f for r in composicion.ROLES}),
                              "var gsap={};", "var CustomEase={};", "r0001")
    assert "&lt;b&gt;Inconstitucionalmente&lt;/b&gt;" in h and "<b>Inconst" not in h
    assert "¡Súper! &amp; más" in h and 'class="msg msg-1 yo texto"' in h
    css = re.search(r"<style>(.*)</style>", h, re.S).group(1)
    base = int(re.search(r"\.golpe \.grande\{display:block;font:900 (\d+)px", css).group(1))
    ajustada = int(re.search(r"#g0001 \.grande\{font-size:(\d+)px\}", css).group(1))
    assert ajustada < base                                                         # 30 letras: se achica


@pytest.mark.parametrize("cambio", [{"tipo": "tarjeta"}, {"tipo": "titulo", "plantilla": "lista"},
                                    {"tipo": "golpe", "textos": ["a", "b", "c"]}])
def test_control_negativo_grafico_mal_formado(cambio):
    datos = {"id": "g0001", "tipo": "titulo", "textos": ["Hola"], "ancla": {"palabra_id": "w000001"},
             "motivo": "prueba", "origen": "agente", "bloqueado": False, **cambio}
    with pytest.raises(ValueError):
        Grafico.model_validate(datos)


def test_contraste_golpe_como_titulo_y_tarjeta_contra_su_propio_fondo():
    """Video 01 de Iteria: el turquesa sobre la pared clara daba 2,7:1. Ahora el golpe es blanco (con velo) y se mide
    como texto grande (3:1); la tarjeta se mide contra su fondo oscuro, no contra la pared que la rodea."""
    import numpy as np

    from evp.verificacion import imagen

    assert imagen.minimo_contraste("golpe") == 3.0 and imagen.minimo_contraste("tarjeta") == 4.5
    peor = np.array([imagen.FONDO_TARJETA_PEOR] * 64, dtype=np.float64)
    assert imagen.razon_contraste(peor, (247, 244, 238)) >= 12
    g, tg = es.golpe("g0001", ["ERROR"], 1.0, P, FPS, 0.8, 1920)
    f = composicion.Fuente("EVP Texto", [(b"wOF2-falso", composicion.LATIN)])
    h = composicion.construir(spec((g, tg)), composicion.Estilo(acento="#00E5CB", acento2="#7B5EA7",
                                                                fuentes={r: f for r in composicion.ROLES}),
                              "var gsap={};", "var CustomEase={};", "r0001")
    assert re.search(r"\.golpe \.grande\{[^}]*color:#F7F4EE", h) and "#00E5CB 50%,#7B5EA7 50%" in h
    assert '<span class="raya"></span>' in h

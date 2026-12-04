import base64
import hashlib
import json
import re

import pytest

from evp.graficos import composicion
from evp.graficos import especificacion as es
from evp.graficos import render as graf
from evp.graficos import tokens as tk
from evp.graficos.subtitulos import Bloque

FPS = 30.0


def spec(texto_hostil="Dra. Laura Gómez"):
    p = tk.PERSONALIDADES["clinico_sereno"]
    e = es.Especificacion(1920, 1080, FPS, 20.0, p.nombre)
    el, tw = es.rotulo("g0001", [texto_hostil, "Dermatóloga · RM 12345"], 1.0, p, FPS, 1.0, 1080)
    e.elementos.append(el)
    e.tweens += tw
    for i, (a, b) in enumerate([(8.0, 10.0), (10.2, 12.4)], 1):
        el, tw = es.subtitulo(f"s{i:04d}", Bloque([f"w{i:06d}"], ["¿Cómo está tu piel hoy?"], a, b), p, FPS)
        e.elementos.append(el)
        e.tweens += tw
    return e


def estilo():
    f = composicion.Fuente("EVP Texto", [(b"wOF2-falso", composicion.LATIN)])
    return composicion.Estilo(fuentes={r: f for r in composicion.ROLES})


def html(e=None):
    return composicion.construir(e or spec(), estilo(), "var gsap={};", "var CustomEase={};", "r0001")


def test_contrato_hyperframes_y_sin_recursos_de_red():
    h = html()
    assert 'data-composition-id="r0001"' in h and 'data-width="1920"' in h and 'data-duration="20.000000"' in h
    assert "window.__timelines" in composicion.RUNTIME
    assert not re.search(r"(src|href)\s*=\s*[\"']?https?:", h) and "url(http" not in h
    csp = re.search(r'Content-Security-Policy" content="([^"]+)"', h).group(1)
    assert "default-src 'none'" in csp and "font-src data:" in csp and "connect-src" not in csp
    for script in re.findall(r"<script>(.*?)</script>", h, re.S):
        digest = "'sha256-" + base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() + "'"
        assert digest in csp


def test_control_negativo_texto_hostil_escapado():
    hostil = '<img src=x onerror=alert(1)></script><script>alert(2)</script>'
    h = html(spec(hostil))
    assert "<img src=x" not in h and "</script><script>alert(2)" not in h
    datos = json.loads(re.search(r'<script id="evp-datos" type="application/json">(.*?)</script>', h, re.S).group(1))
    assert datos["elementos"][0]["id"] == "g0001"


def test_texto_espanol_y_tipografia_correcta():
    h = html()
    assert 'lang="es"' in h and "font-synthesis:none" in h and "¿Cómo está tu piel hoy?" in h
    assert "system-ui" not in h and "-apple-system" not in h and "SF Pro" not in h


def test_control_negativo_script_con_cierre_se_rechaza():
    try:
        composicion.construir(spec(), estilo(), "var x='</script>';", "", "r0001")
    except ValueError:
        return
    raise AssertionError("debió rechazar un script con </script>")


def test_plan_de_cuadros_reutiliza_lo_quieto():
    e = spec()
    total = int(20 * FPS)
    subs = graf.plan_capa(e, "subtitulos", FPS, total)
    graficos = graf.plan_capa(e, "graficos", FPS, total)
    assert len(subs) == total and len(graficos) == total
    render_subs = sum(1 for a in subs if a[0] == "r")
    assert render_subs <= 16  # 2 bloques: ~4 cuadros de entrada, 1 quieto y ~3 de salida cada uno
    assert sum(1 for a in subs if a[0] == "c") > 100
    assert subs[0] == ["v"] and graficos[int(0.5 * FPS)] == ["v"]
    for n, a in enumerate(subs):
        if a[0] == "c":
            assert subs[a[1]][0] == "r" and a[1] < n


def _vertical(*constructores):
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    for fn, gid, textos, t, extra in constructores:
        el, tw = fn(gid, textos, t, p, FPS, 0.8, 1920, *extra)
        e.elementos.append(el)
        e.tweens += tw
    return e


def test_lineas_fijas_sin_partir_y_titulo_en_el_tercio_superior_en_vertical():
    h = html(_vertical((es.titulo, "g0001", ["IA para", "tu pyme"], 1.0, ())))
    css = re.search(r"<style>(.*)</style>", h, re.S).group(1)
    assert "text-wrap:balance" not in css         # el navegador ya no parte las líneas por su cuenta (r0001)
    assert re.search(r"\.sub\{[^}]*white-space:nowrap", css)
    assert re.search(r"\.titulo \.linea\{[^}]*white-space:nowrap", css)
    top = int(re.search(r"\.titulo\{left:\d+px;top:(\d+)px", css).group(1))
    assert 0.22 <= top / 1920 <= 0.30


def test_control_negativo_placa_de_cierre_con_texto_hostil_escapado():
    h = html(_vertical((es.cierre, "g0003", ["Empieza hoy", "<Marca & Co>", "@marca"], 11.0, (4.0,))))
    assert "&lt;Marca &amp; Co&gt;" in h and "<Marca" not in h
    assert '<div class="barra"></div>' in h and 'class="contacto texto"' in h and ".cierre .barra{" in h


def test_una_linea_que_no_cabe_se_parte_por_sentido():
    from evp.graficos.subtitulos import FUNCIONALES, limpio

    assert composicion.lineas_de_titulo(["Agenda tu primera cita"], 1080, 1920) == ["Agenda", "tu primera cita"]
    assert composicion.lineas_de_titulo(["IA para tu pyme"], 1080, 1920) == ["IA para tu pyme"]
    assert composicion.lineas_de_titulo(["Agenda tu primera cita"], 1920, 1080) == ["Agenda tu primera cita"]
    partes = composicion.lineas_de_titulo(["Agenda tu valoración médica"], 1080, 1920)
    assert len(partes) > 1 and all(limpio(x.split()[-1]) not in FUNCIONALES for x in partes[:-1])
    assert composicion.capacidad_subtitulo(1080, 1920) <= 28 and composicion.capacidad_subtitulo(1920, 1080) >= 42


def test_subtitulos_palabra_con_peso_y_espaciado_de_la_marca():
    """Iteria: «letra Medium, -1 de espaciado, que no sea tan grande» (luego «júntala un milímetro más»: -2 %)."""
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 5.0, p.nombre)
    el, tw = es.subtitulo("s0001", Bloque(["w1"], ["premium"], 1.0, 1.4, estilo="palabra"), p, FPS)
    e.elementos.append(el)
    e.tweens += tw
    f = composicion.Fuente("EVP Texto", [(b"wOF2-falso", composicion.LATIN)], peso=500, tracking_em=-0.02)
    h = composicion.construir(e, composicion.Estilo(fuentes={r: f for r in composicion.ROLES}), "var gsap={};",
                              "var CustomEase={};", "r0001")
    css = re.search(r"<style>(.*)</style>", h, re.S).group(1)
    assert re.search(r"\.sub\{[^}]*font:500 [^}]*letter-spacing:-0\.02em", css)
    grande = int(re.search(r"font:500 (\d+)px", css).group(1))
    chica = int(re.search(r"\.sub\.palabra\{font-size:(\d+)px", css).group(1))
    assert chica < grande and 'class="el sub palabra"' in h
    assert tw[0].duracion_s == pytest.approx(1 / FPS)                                    # entra en seco, 1 cuadro


def test_palabra_al_borde_de_un_corte_no_se_pierde_del_subtitulo():
    """Video 01 de Iteria: el corte empieza donde termina «prestar» (12,41 s) y la rejilla lo redondea a 12,40 s."""
    from fractions import Fraction

    from evp.render.montaje import Montaje, Tramo

    m = Montaje(Fraction(30), 0, [Tramo("k1", "m", 0, 372, 0), Tramo("k1", "m", 383, 300, 372)], [], [], [], [], [])
    w = {"inicio_s": 12.0316, "fin_s": 12.41}
    a, b = graf._bordes_en_programa(m, "m", w, 30.0)
    assert a == pytest.approx(12.0316) and b is not None and b >= 12.35
    dentro = {"inicio_s": 12.45, "fin_s": 12.7}                                  # control: entera dentro del corte
    assert graf._bordes_en_programa(m, "m", dentro, 30.0) == (None, None)

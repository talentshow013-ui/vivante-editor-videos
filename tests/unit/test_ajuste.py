import math
import random

from evp.linea_tiempo.ajuste import ajustar

FPS = (30000, 1001)
F = FPS[0] / FPS[1]


def w(a, b):
    return {"inicio_s": a, "fin_s": b}


def en_rejilla(t):
    return abs(t * F - round(t * F)) < 1e-4


def dentro(t, p):
    return p["inicio_s"] + 1e-9 < t < p["fin_s"] - 1e-9


def test_borde_dentro_de_palabra_va_al_limite_mas_cercano():
    palabras = [w(1.0, 1.4), w(2.0, 2.5)]
    v_ini, v_fin, a_ini, a_fin, ajuste = ajustar(1.1, 2.4, palabras, FPS, (0, 10))
    assert v_ini <= 1.0 + 1e-9 and v_fin >= 2.5 - 1e-9
    assert a_ini <= 1.0 + 1e-9 and a_fin >= 2.5 - 1e-9
    assert ajuste["motivo"] == "limite_palabra"
    assert en_rejilla(v_ini) and en_rejilla(v_fin)


def test_hueco_menor_que_un_cuadro_audio_exacto_video_en_la_palabra_quitada():
    # «eh» entre dos palabras con huecos de 10 ms (< 33 ms de un cuadro).
    palabras = [w(0.500, 0.980), w(0.990, 1.200), w(1.210, 1.600)]
    v_ini, v_fin, a_ini, a_fin, _ = ajustar(0.990, 1.200, palabras, FPS, (0, 5))
    assert a_ini == 0.99 and 1.2 <= a_fin <= 1.21  # audio exacto en el hueco (o en un cuadro dentro del hueco)
    assert en_rejilla(v_ini) and en_rejilla(v_fin)
    assert not dentro(v_ini, palabras[0]) and not dentro(v_fin, palabras[2])
    assert 0.98 - 1e-9 <= v_ini and v_fin <= 1.21 + 1e-9  # el video nunca entra en las palabras vecinas


def test_sin_palabras_solo_rejilla():
    v_ini, v_fin, a_ini, a_fin, ajuste = ajustar(1.01, 2.02, [], FPS, (0, 10))
    assert en_rejilla(v_ini) and en_rejilla(v_fin)
    assert (a_ini, a_fin) == (v_ini, v_fin)
    assert ajuste["motivo"] == "rejilla_cuadros"


def test_limite_del_clip():
    v_ini, v_fin, _, _, ajuste = ajustar(-1.0, 12.0, [], FPS, (0, 10))
    assert v_ini == 0 and v_fin <= 10
    assert ajuste["motivo"] == "limite_clip"


def test_control_negativo_1000_casos_nunca_dentro_de_palabra():
    rnd = random.Random(7)
    for _ in range(1000):
        palabras, t = [], 0.3
        for _ in range(12):
            t += rnd.uniform(0.005, 0.5)  # incluye huecos menores que un cuadro
            d = rnd.uniform(0.08, 0.6)
            palabras.append(w(round(t, 4), round(t + d, 4)))
            t += d
        a = rnd.uniform(0.2, t - 0.5)
        b = a + rnd.uniform(0.1, 3)
        v_ini, v_fin, a_ini, a_fin, _ = ajustar(a, b, palabras, FPS, (0, t + 1))
        assert v_ini <= v_fin and a_ini < a_fin
        assert en_rejilla(v_ini) and en_rejilla(v_fin)
        conservadas = [p for p in palabras if p["fin_s"] <= a_ini + 1e-9 or p["inicio_s"] >= a_fin - 1e-9]
        for p in palabras:  # el audio nunca corta dentro de ninguna palabra
            assert not dentro(a_ini, p) and not dentro(a_fin, p), (a_ini, a_fin, p)
        for p in conservadas:  # el video nunca entra en una palabra que se conserva
            assert not dentro(v_ini, p) and not dentro(v_fin, p), (v_ini, v_fin, p)
        assert math.isclose(v_fin - v_ini, round((v_fin - v_ini) * F) / F, abs_tol=1e-4)

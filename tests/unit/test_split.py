import pytest

from evp.edicion import split


def w(a, b):
    return {"inicio_s": a, "fin_s": b}


def test_margen_en_hueco_limpio():
    # Palabra anterior termina en 1.0, el video corta en 1.5 y vuelve en 3.0; la siguiente palabra empieza en 3.4.
    m = split.margen(1.5, [w(0.5, 1.0), w(3.4, 3.8)], 10, 3.0, [w(0.5, 1.0), w(3.4, 3.8)], 10)
    assert m.max_j_s == pytest.approx(min(1.5 - 1.04, 3.0 - 1.04))
    assert m.max_l_s == pytest.approx(min(3.38 - 1.5, 3.38 - 3.0))


def test_control_negativo_borde_dentro_de_zona_de_voz_no_tiene_margen():
    m = split.margen(1.02, [w(0.5, 1.0), w(3.4, 3.8)], 10, 3.39, [w(0.5, 1.0), w(3.4, 3.8)], 10)
    assert m.max_j_s == 0.0 and m.max_l_s == 0.0


def test_margen_respeta_palabras_quitadas_en_el_hueco():
    ws = [w(0.5, 1.0), w(1.6, 1.8), w(3.4, 3.8)]  # «eh» quitado en 1.6–1.8
    m = split.margen(1.2, ws, 10, 3.0, ws, 10)
    assert m.max_l_s == pytest.approx(1.58 - 1.2)  # la L no puede llegar al «eh»


def test_acotar():
    m = split.Margen(0.05, 0.2)
    assert split.acotar(-0.1, m) == -0.05 and split.acotar(0.1, m) == 0.1 and split.acotar(0.0, m) == 0.0


def _t(i, max_j, max_l, frase=False, mismo=True):
    return split.Transicion(i, split.Margen(max_j, max_l), frase, mismo, True)


def test_elegir_apunta_al_rango_30_60():
    ts = [_t(i, 0.2, 0.2, frase=i % 2 == 0) for i in range(10)]
    d = split.elegir(ts, 30)
    assert 3 <= len(d) <= 6
    assert all(abs(x) <= 3 / 30 + 1e-9 for x in d.values())  # tope de 3 cuadros en el mismo plano
    assert any(x > 0 for x in d.values()) and any(x < 0 for x in d.values())


def test_l_tras_fin_de_frase_y_j_en_los_demas():
    d = split.elegir([_t(0, 0.2, 0.2, frase=True), _t(1, 0.2, 0.2, frase=False)], 30)
    assert d.get(0, 1) > 0 or d.get(1, -1) < 0


def test_sin_margen_no_hay_split_y_entre_planos_permite_mas():
    assert split.elegir([_t(0, 0.04, 0.04)], 30) == {}
    d = split.elegir([_t(0, 0.5, 0.5, mismo=False)] * 3, 30)
    assert max(abs(x) for x in d.values()) == pytest.approx(8 / 30, abs=1e-6)


def test_factibles():
    assert split.factibles([_t(0, 0.04, 0.04), _t(1, 0.1, 0.0)], 30) == 1

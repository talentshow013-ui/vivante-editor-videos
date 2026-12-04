import numpy as np

from evp.verificacion import imagen

FPS = 30.0


def clip(n=90, valor=0.3):
    rnd = np.random.default_rng(1)
    return np.clip(valor + 0.01 * rnd.standard_normal((n, 18, 32)), 0, 1)


def test_clip_limpio_no_tiene_problemas():
    c = clip()
    assert not imagen.destellos(c, FPS)["falla"]
    assert imagen.cuadros_negros(c.mean(axis=(1, 2)), FPS) == []
    assert imagen.cuadros_fantasma(c) == []


def test_control_negativo_cinco_destellos_por_segundo():
    c = clip()
    for k in range(30, 60, 3):  # alterna claro/oscuro cada 3 cuadros → 5 destellos por segundo
        c[k:k + 3] = 0.9 if (k // 3) % 2 else 0.05
    r = imagen.destellos(c, FPS)
    assert r["falla"] and r["maximo_por_segundo"] > 3


def test_dos_destellos_por_segundo_estan_permitidos():
    c = clip()
    c[30:32] = 0.95
    c[60:62] = 0.95
    assert not imagen.destellos(c, FPS)["falla"]


def test_control_negativo_cuadro_negro_suelto_y_fundido_deliberado():
    y = np.full(200, 0.4)
    y[80] = 0.0
    assert imagen.cuadros_negros(y, FPS) == [80]
    y2 = np.full(200, 0.4)
    y2[100:130] = 0.0  # fundido a negro de 1 s: deliberado
    assert imagen.cuadros_negros(y2, FPS) == []


def test_control_negativo_cuadro_fantasma_y_corte_normal():
    c = clip()
    c[45] = 0.9
    assert imagen.cuadros_fantasma(c) == [45]
    corte = clip()
    corte[45:] = 0.8  # un corte normal cambia y se queda: no es fantasma
    assert imagen.cuadros_fantasma(corte) == []


def test_contraste_wcag_contra_el_fondo_que_rodea_el_texto():
    texto = (247, 244, 238)
    oscuro = np.zeros((300, 600, 3), np.uint8) + 48
    oscuro[130:170, 150:450] = texto
    assert imagen.contraste(oscuro, (150, 130, 450, 170), texto) > 10
    cielo = np.zeros((300, 600, 3), np.uint8) + 225   # control negativo: texto blanco sobre cielo blanco
    cielo[130:170, 150:450] = texto
    assert imagen.contraste(cielo, (150, 130, 450, 170), texto) < 1.5

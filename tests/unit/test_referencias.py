"""Análisis de referencias (US4): cortes conocidos, ASL, estilo sugerido y formato. Cuadros sintéticos."""

import numpy as np
import pytest

from evp.direccion import referencias as ref

FPS = 30.0
H, W = ref.ALTO, ref.ANCHO


def _plano(n, semilla, movimiento=0.0):
    """Un plano con textura propia y un paneo lento (movimiento dentro del plano, no es corte)."""
    rng = np.random.default_rng(semilla)
    base = rng.integers(30, 220, (H, W + int(n * movimiento) + 1, 3)).astype(np.float64)
    base = (base + np.roll(base, 1, 1) + np.roll(base, 1, 0)) / 3   # textura suave, sin «dar la vuelta»
    salida = []
    for i in range(n):
        x = int(i * movimiento)
        salida.append(base[:, x:x + W])
    return np.array(salida)


def _video(duraciones_s, fundido_en=None):
    planos = [_plano(round(d * FPS), 10 + k, movimiento=0.4) for k, d in enumerate(duraciones_s)]
    if fundido_en is not None:  # fundido encadenado de 15 cuadros: NO es un corte
        a, b = planos[fundido_en], planos[fundido_en + 1]
        mezcla = [(1 - t) * a[-1] + t * b[0] for t in np.linspace(0, 1, 15)]
        planos[fundido_en] = np.concatenate([a, np.array(mezcla)])
    return np.clip(np.concatenate(planos), 0, 255).astype(np.uint8)


def test_cortes_conocidos_asl_y_estilo_redes():
    duraciones = [1.2, 1.8, 0.9, 2.1, 1.5, 1.4, 1.7, 1.1, 2.0, 1.3]
    v = _video(duraciones)
    esperados = np.cumsum([round(d * FPS) for d in duraciones])[:-1]
    m = ref.metricas(v, FPS)
    detectados = np.round(np.array(m["cortes_s"]) * FPS).astype(int)
    assert len(detectados) == len(esperados)                         # SC-502: ±1 corte (aquí exacto)
    assert np.all(np.abs(detectados - esperados) <= 1)
    assert m["asl_s"] == pytest.approx(np.mean(duraciones), rel=0.10)
    assert m["estilo_sugerido"] == "redes" and m["planos"] == len(duraciones)
    assert m["cortes_por_minuto"] == pytest.approx(9 / (sum(duraciones) / 60), rel=0.02)


def test_control_negativo_fundido_y_movimiento_no_son_cortes():
    m = ref.metricas(_video([2.0, 2.0, 2.0], fundido_en=0), FPS)
    assert len(m["cortes_s"]) == 1   # solo el corte seco entre el 2.º y el 3.er plano
    assert m["estilo_sugerido"] == "youtube"   # (6 s + 0,5 s de fundido) / 2 planos = 3,25 s


def test_plano_secuencia_sugiere_premium():
    m = ref.metricas(_video([12.0]), FPS)
    assert m["cortes_s"] == [] and m["planos"] == 1 and m["asl_s"] == pytest.approx(12.0, abs=0.05)
    assert m["estilo_sugerido"] == "premium"


def test_destello_de_un_cuadro_no_cuenta_doble():
    v = _video([2.0, 2.0])
    v[20] = 255
    m = ref.metricas(v, FPS)
    assert len(m["cortes_s"]) <= 2 and any(abs(t - 2.0) < 0.05 for t in m["cortes_s"])


@pytest.mark.parametrize("ancho,alto,esperado", [(1080, 1920, "9:16"), (1920, 1080, "16:9"), (1080, 1350, "4:5"),
                                                 (1080, 1080, "1:1"), (2560, 1080, "otro")])
def test_formato(ancho, alto, esperado):
    assert ref.formato_de(ancho, alto) == esperado


def test_resumen_usa_la_mediana():
    videos = {str(i): {"asl_s": a, "cortes_s": [1.0], "cortes_por_minuto": 30.0, "formato": "9:16",
                       "loudness_lufs": -14.0} for i, a in enumerate([1.5, 1.8, 6.0])}
    r = ref.resumir(videos)
    assert r["asl_mediana_s"] == 1.8 and r["estilo_sugerido"] == "redes" and r["formatos"] == ["9:16"]

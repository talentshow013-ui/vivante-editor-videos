"""Viterbi CTC propio del alineador (contenedores/evp-alineador/alinear.py), numpy puro."""

import importlib.util
from pathlib import Path

import numpy as np
import pytest

RUTA = Path(__file__).resolve().parents[2] / "contenedores" / "evp-alineador" / "alinear.py"
spec = importlib.util.spec_from_file_location("alinear", RUTA)
alinear = importlib.util.module_from_spec(spec)
spec.loader.exec_module(alinear)

VOCAB = {"<pad>": 0, "|": 1, "a": 2, "b": 3, "c": 4, "ñ": 5}


def emisiones(camino, C=len(VOCAB), p=0.97):
    """Log-probs T x C donde el símbolo de cada cuadro tiene probabilidad p."""
    T = len(camino)
    lp = np.full((T, C), np.log((1 - p) / (C - 1)), dtype=np.float64)
    for t, s in enumerate(camino):
        lp[t, VOCAB[s]] = np.log(p)
    return lp


def test_camino_conocido_una_palabra():
    camino = ["<pad>", "<pad>", "a", "a", "<pad>", "b", "b", "<pad>", "<pad>", "<pad>"]
    r = alinear.alinear_palabras(emisiones(camino), ["ab"], VOCAB, seg_por_cuadro=0.02)
    assert r[0]["alineada"] is True
    assert r[0]["cuadro_inicio"] == 2 and r[0]["cuadro_fin"] == 7
    assert r[0]["inicio_s"] == pytest.approx(0.04) and r[0]["fin_s"] == pytest.approx(0.14)
    assert r[0]["confianza"] > 0.9


def test_dos_palabras_con_separador_y_enie():
    camino = ["<pad>", "a", "<pad>", "|", "|", "ñ", "ñ", "c", "<pad>"]
    r = alinear.alinear_palabras(emisiones(camino), ["a", "ñc"], VOCAB, seg_por_cuadro=0.02)
    assert [x["alineada"] for x in r] == [True, True]
    assert r[0]["cuadro_inicio"] == 1 and r[0]["cuadro_fin"] == 2
    assert r[1]["cuadro_inicio"] == 5 and r[1]["cuadro_fin"] == 8


def test_letras_repetidas_requieren_blanco():
    camino = ["a", "<pad>", "a"]
    r = alinear.alinear_palabras(emisiones(camino), ["aa"], VOCAB, seg_por_cuadro=0.02)
    assert r[0]["alineada"] is True and r[0]["cuadro_fin"] == 3


def test_control_negativo_token_fuera_de_vocabulario_se_interpola():
    camino = ["<pad>", "a", "<pad>", "|", "<pad>", "<pad>", "|", "b", "<pad>"]
    r = alinear.alinear_palabras(emisiones(camino), ["a", "xyz", "b"], VOCAB, seg_por_cuadro=0.02)
    assert r[0]["alineada"] and r[2]["alineada"]
    assert r[1]["alineada"] is False
    assert r[1]["confianza"] < 0.5
    assert r[0]["fin_s"] <= r[1]["inicio_s"] <= r[1]["fin_s"] <= r[2]["inicio_s"]


def test_control_negativo_audio_demasiado_corto_no_alinea():
    r = alinear.alinear_palabras(emisiones(["a"]), ["abc"], VOCAB, seg_por_cuadro=0.02)
    assert all(x["alineada"] is False for x in r)


def test_normalizacion_al_vocabulario():
    assert alinear.normalizar_para_vocab("¿Qué PASÓ, Ñandú?", {**VOCAB, "q": 6, "u": 7, "é": 8})

import numpy as np
import pytest

from evp.audio import lufs

SR = 48000


def seno(f, dbfs, segundos=10, canales=2):
    t = np.arange(int(SR * segundos)) / SR
    x = 10 ** (dbfs / 20) * np.sin(2 * np.pi * f * t)
    return np.repeat(x[:, None], canales, axis=1)


def test_ebu_3341_caso_1_seno_1k_estereo():
    """EBU Tech 3341, caso 1: seno de 1 kHz a −23 dBFS en ambos canales → −23,0 LUFS (±0,1)."""
    assert lufs.integrado(seno(1000, -23)) == pytest.approx(-23.0, abs=0.1)


def test_ebu_3341_caso_2_seno_1k_a_33():
    assert lufs.integrado(seno(1000, -33)) == pytest.approx(-33.0, abs=0.1)


def test_compuerta_relativa_ignora_el_silencio():
    x = np.concatenate([seno(1000, -23, 10), np.zeros((SR * 20, 2))])
    assert lufs.integrado(x) == pytest.approx(-23.0, abs=0.2)


def test_graves_pesan_menos_que_medios():
    assert lufs.integrado(seno(40, -23)) < lufs.integrado(seno(1000, -23)) - 1.0


def test_control_negativo_silencio_es_menos_infinito():
    assert lufs.integrado(np.zeros((SR * 3, 2))) == float("-inf")

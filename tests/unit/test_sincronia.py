"""Voz intacta onda contra onda (demo 2026-09-30: el MP4 decía 15 s de audio y al decodificarlo había 9 s)."""

from dataclasses import dataclass

import numpy as np

from evp.verificacion import chequeos, sincronia

SR48 = 48000


@dataclass
class Pieza:
    medio_id: str
    desde_muestra: int
    hasta_muestra: int
    programa_muestra: int
    audible_desde: int
    audible_hasta: int
    fundido: int = 480


def voz_sintetica(segundos=12.0, semilla=3):
    """Ráfagas tipo sílaba (ruido modulado) con pausas: se parece a la voz en lo que importa aquí."""
    rnd = np.random.default_rng(semilla)
    n = int(segundos * SR48)
    t = np.arange(n) / SR48
    envolvente = (np.sin(2 * np.pi * 4.3 * t) > 0.1) * (np.sin(2 * np.pi * 0.37 * t) > -0.6)
    return (0.2 * rnd.standard_normal(n) * envolvente).astype(np.float32)


def montar(fuente, piezas, total):
    return sincronia.voz_esperada(piezas, total, lambda _m, a, b: fuente[a:b])


def medir(final, esperada, fps=30.0):
    return sincronia.comparar(sincronia.a_16k(final), sincronia.a_16k(esperada), fps)


def test_voz_identica_y_con_musica_encima_pasa():
    fuente = voz_sintetica()
    piezas = [Pieza("m", 0, 5 * SR48, 0, 0, 5 * SR48), Pieza("m", 7 * SR48, 12 * SR48, 5 * SR48, 0, 5 * SR48)]
    esperada = montar(fuente, piezas, 10 * SR48)
    rnd = np.random.default_rng(9)
    final = 0.8 * esperada + 0.05 * rnd.standard_normal(len(esperada)).astype(np.float32)   # cadena de voz + música
    r = medir(final, esperada)
    assert r["ventanas"] >= 6 and r["ventanas_sin_voz"] == 0 and abs(r["desfase_max_s"]) < 0.001
    ctx = {"voz": {"aplica": True, **r}}
    assert chequeos._voz(ctx)[0] == "pasa"


def test_control_negativo_falta_la_mitad_de_la_voz():
    """Lo que pasó en la demo: se pierden ~6 s en el medio y el resto se corre hacia adelante."""
    esperada = montar(voz_sintetica(15.0), [Pieza("m", 0, 15 * SR48, 0, 0, 15 * SR48)], 15 * SR48)
    final = np.concatenate([esperada[:3 * SR48], esperada[9 * SR48:], np.zeros(6 * SR48, np.float32)])
    r = medir(final, esperada)
    assert r["ventanas_sin_voz"] >= 4
    assert chequeos._voz({"voz": {"aplica": True, **r}})[0] == "falla"


def test_control_negativo_voz_corrida_5_cuadros():
    esperada = montar(voz_sintetica(), [Pieza("m", 0, 10 * SR48, 0, 0, 10 * SR48)], 10 * SR48)
    corrimiento = int(5 / 30 * SR48)
    final = np.concatenate([np.zeros(corrimiento, np.float32), esperada[:-corrimiento]])
    r = medir(final, esperada)
    assert abs(r["desfase_max_s"] - 5 / 30) < 0.002
    assert chequeos._voz({"voz": {"aplica": True, **r}})[0] == "falla"


def test_integridad_decodificada_y_su_control_negativo():
    bien = {"cuadros": 450, "cuadros_esperados": 450, "audio_s": 15.0, "video_s": 15.0, "limite_s": 0.0333}
    assert chequeos._integridad({"integridad": bien})[0] == "pasa"
    assert chequeos._integridad({"integridad": {**bien, "cuadros": 447}})[0] == "falla"      # cuadros perdidos
    assert chequeos._integridad({"integridad": {**bien, "audio_s": 9.12}})[0] == "falla"     # audio incompleto


def test_control_negativo_un_tramo_casi_mudo_no_da_correlaciones_imposibles():
    """Fase 8: al final del video la voz se desvanece y la división por una energía casi nula daba r = 227."""
    esperada = montar(voz_sintetica(6.0), [Pieza("m", 0, 6 * SR48, 0, 0, 6 * SR48)], 6 * SR48)
    final = esperada.copy()
    final[5 * SR48:] *= 1e-6                                  # el último segundo, casi en silencio
    r = medir(final, esperada)
    assert abs(r["desfase_max_s"]) < 0.001 and r["ventanas_sin_voz"] == 1
    k, corr = sincronia._correlacion(sincronia.a_16k(esperada)[80000:96000], sincronia.a_16k(final)[76000:96000])
    assert corr <= 1.0 + 1e-6

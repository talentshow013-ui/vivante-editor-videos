import numpy as np

from evp.verificacion import huecos

SR = 48000


def ruido(segundos, nivel_db=-52, semilla=7):
    rnd = np.random.default_rng(semilla)
    return (rnd.standard_normal(int(SR * segundos)) * 10 ** (nivel_db / 20)).astype(np.float32)


def test_sin_huecos_con_room_tone_continuo():
    x = ruido(4)
    r = huecos.detectar(x, SR, [1.0, 2.0, 3.0])
    assert r["aplica"] and r["fallidos"] == []


def test_control_negativo_hueco_de_silencio_digital_de_20_ms():
    x = ruido(4)
    x[int(2.0 * SR):int(2.02 * SR)] = 0.0
    r = huecos.detectar(x, SR, [1.0, 2.01, 3.0])
    assert r["fallidos"] == [2.01]


def test_control_negativo_micro_fundido_sin_relleno():
    x = ruido(4)
    c, f = int(2.0 * SR), 480
    x[c - f:c] *= np.cos(np.linspace(0, np.pi / 2, f))
    x[c:c + f] *= np.sin(np.linspace(0, np.pi / 2, f))
    assert huecos.detectar(x, SR, [2.0])["fallidos"] == [2.0]


def test_relleno_de_potencia_constante_no_es_hueco():
    x = ruido(4)
    relleno = ruido(4, semilla=9)
    c, f = int(2.0 * SR), 480
    g = np.ones_like(x)
    g[c - f:c] = np.cos(np.linspace(0, np.pi / 2, f))
    g[c:c + f] = np.sin(np.linspace(0, np.pi / 2, f))
    y = x * g + relleno * np.sqrt(1 - g ** 2)
    assert huecos.detectar(y, SR, [2.0])["fallidos"] == []


def test_origen_con_silencio_digital_no_aplica():
    x = np.zeros(SR * 3, dtype=np.float32)
    x[SR:SR + 4800] = 0.3
    r = huecos.detectar(x, SR, [1.5])
    assert r["aplica"] is False


def test_corte_apretado_casi_todo_voz_no_da_falso_hueco():
    """Iteria video 01: tras quitar los silencios casi todo es voz; el ruido de sala (-42 dBFS) no es un «hueco»."""
    rnd = np.random.default_rng(5)
    sr = 48000
    n = sr * 10
    voz = 0.2 * rnd.standard_normal(n) * (np.sin(2 * np.pi * 3.1 * np.arange(n) / sr) > -0.9)   # 97 % del tiempo hay voz
    sala = 10 ** (-42 / 20) * rnd.standard_normal(n)
    x = (voz + sala).astype(np.float32)
    x[5 * sr - 4800:5 * sr + 4800] = sala[5 * sr - 4800:5 * sr + 4800]                     # en el corte, solo sala
    assert huecos.detectar(x, sr, [5.0])["fallidos"] == []
    x[5 * sr:5 * sr + 960] = 0.0                                                             # control: 20 ms digitales
    assert huecos.detectar(x, sr, [5.0])["fallidos"] == [5.0]

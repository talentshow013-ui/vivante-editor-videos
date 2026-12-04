import numpy as np

from evp.verificacion import clics

SR = 48000


def seno(dur, f=440, fase=0.0, amp=0.5):
    t = np.arange(int(dur * SR)) / SR
    return amp * np.sin(2 * np.pi * f * t + fase)


def fundido(x, ms=10, entrada=True):
    n = int(SR * ms / 1000)
    rampa = np.linspace(0, 1, n) if entrada else np.linspace(1, 0, n)
    y = x.copy()
    if entrada:
        y[:n] *= rampa
    else:
        y[-n:] *= rampa
    return y


def test_discontinuidad_en_el_corte_se_detecta():
    x = np.concatenate([seno(0.5), seno(0.5, fase=np.pi / 2)])
    r = clics.detectar(x, SR, [0.5])
    assert r["revisados"] == 1 and r["fallidos"] == [0.5]


def test_mismo_corte_con_fundido_de_10ms_no_se_detecta():
    x = np.concatenate([fundido(seno(0.5), entrada=False), fundido(seno(0.5, fase=np.pi / 2), entrada=True)])
    assert clics.detectar(x, SR, [0.5])["fallidos"] == []


def test_control_negativo_ruido_rosa_continuo_sin_falsos_positivos():
    rng = np.random.default_rng(3)
    blanco = rng.standard_normal(SR * 3)
    espectro = np.fft.rfft(blanco)
    frec = np.fft.rfftfreq(len(blanco), 1 / SR)
    frec[0] = 1
    rosa = np.fft.irfft(espectro / np.sqrt(frec), n=len(blanco))
    rosa = 0.3 * rosa / np.max(np.abs(rosa))
    puntos = [0.5, 1.0, 1.5, 2.0, 2.5]
    assert clics.detectar(rosa, SR, puntos)["fallidos"] == []


def test_estereo_se_promedia():
    x = np.concatenate([seno(0.5), seno(0.5, fase=np.pi / 2)])
    r = clics.detectar(np.stack([x, x], axis=1), SR, [0.5])
    assert r["fallidos"] == [0.5]

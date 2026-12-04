import numpy as np
import pytest

from evp.audio import ritmo

SR = 48000


def pista(bpm, compases=16, final=True, cola_s=2.0, silencio_s=1.5, inicio_s=0.25, semilla=1):
    """Batería sintética 4/4: bombo grave en el 1, hi-hat en todos los tiempos, golpe final y cola."""
    rnd = np.random.default_rng(semilla)
    beat = 60 / bpm
    n_beats = compases * 4
    dur = inicio_s + n_beats * beat + (beat if final else 0) + cola_s + silencio_s
    x = np.zeros(int(dur * SR))
    tiempos = [inicio_s + i * beat for i in range(n_beats)]
    for i, t in enumerate(tiempos):
        a = int(t * SR)
        n = int(0.03 * SR)
        hat = rnd.standard_normal(n) * np.exp(-np.arange(n) / (0.004 * SR)) * 0.3
        x[a:a + n] += hat
        if i % 4 == 0:
            m = int(0.12 * SR)
            k = np.arange(m) / SR
            x[a:a + m] += 0.8 * np.sin(2 * np.pi * 55 * k) * np.exp(-k / 0.05)
    golpe = inicio_s + n_beats * beat
    if final:
        m = int(cola_s * SR)
        k = np.arange(m) / SR
        acorde = sum(np.sin(2 * np.pi * f * k) for f in (110, 220, 277, 330)) / 4
        a = int(golpe * SR)
        x[a:a + m] += 0.7 * acorde * np.exp(-k / (cola_s / 7))
        x[a:a + int(0.02 * SR)] += rnd.standard_normal(int(0.02 * SR)) * 0.5
    fuertes = tiempos[::4]
    return np.stack([x, x], axis=1).astype(np.float32), tiempos, fuertes, golpe


@pytest.mark.parametrize("bpm", [100.0, 120.0, 128.0])
def test_tempo_y_tiempos(bpm):
    x, tiempos, fuertes, _ = pista(bpm)
    a = ritmo.analizar_senal(x, SR)
    assert a["pulso_claro"] and a["bpm"] == pytest.approx(bpm, abs=1.0)
    detectados = np.array(a["tiempos_s"])
    errores = [np.min(np.abs(detectados - t)) for t in tiempos[1:-1]]
    assert np.percentile(errores, 90) < 0.030
    fuertes_det = np.array(a["fuertes_s"])
    assert all(np.min(np.abs(fuertes_det - t)) < 0.030 for t in fuertes[1:-1])


def test_final_natural_y_cola():
    x, _, _, golpe = pista(120.0, cola_s=2.0)
    a = ritmo.analizar_senal(x, SR)
    assert a["golpe_final_s"] == pytest.approx(golpe, abs=0.03)
    assert golpe + 0.8 < a["fin_natural_s"] <= golpe + 2.05
    assert a["inicio_s"] == pytest.approx(0.25, abs=0.06)
    assert a["compas_s"] == pytest.approx(2.0, abs=0.02)


def test_control_negativo_sin_pulso_claro():
    rnd = np.random.default_rng(3)
    t = np.arange(SR * 20) / SR
    pad = 0.2 * (np.sin(2 * np.pi * 220 * t) + np.sin(2 * np.pi * 330 * t)) + 0.01 * rnd.standard_normal(len(t))
    a = ritmo.analizar_senal(np.stack([pad, pad], axis=1).astype(np.float32), SR)
    assert a["pulso_claro"] is False


def test_determinista():
    x, *_ = pista(120.0, compases=8)
    assert ritmo.analizar_senal(x, SR) == ritmo.analizar_senal(x, SR)


def test_control_negativo_colchon_con_modulacion_lenta_no_tiene_pulso():
    t = np.arange(SR * 30) / SR
    pad = 0.15 * sum(np.sin(2 * np.pi * f * t) for f in (220, 277.2, 329.6)) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t))
    a = ritmo.analizar_senal(np.stack([pad, pad], axis=1).astype(np.float32), SR)
    assert a["pulso_claro"] is False and a["fuerza_ataques"] < ritmo.FUERZA_MIN

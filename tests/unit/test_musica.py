import numpy as np
import pytest

from evp.audio import musica

SR = 48000


def analisis(bpm=120.0, compases=16, inicio=0.25, cola=2.0, claro=True):
    beat = 60 / bpm
    tiempos = [round(inicio + i * beat, 6) for i in range(compases * 4)]
    golpe = inicio + compases * 4 * beat
    return {"bpm": bpm, "pulso_claro": claro, "tiempos_s": tiempos + [golpe], "fuertes_s": tiempos[::4] + [golpe],
            "compas_s": 4 * beat, "inicio_s": inicio, "golpe_final_s": golpe, "fin_natural_s": golpe + cola,
            "duracion_s": golpe + cola + 1}


def plan(duracion, **kw):
    a = analisis(**{k: v for k, v in kw.items() if k in ("bpm", "compases", "inicio", "cola", "claro")})
    p = musica.planificar_edicion(a, duracion, kw.get("inicio_programa", 0.0), kw.get("final", "natural"))
    return musica.completar(p, a, duracion), a


def largo(p):
    return sum(b - a for a, b in p["segmentos"])


@pytest.mark.parametrize("duracion", [20.0, 21.3, 25.9])
def test_pista_larga_se_acorta_con_compases_enteros_y_termina_con_el_video(duracion):
    p, a = plan(duracion)
    assert abs(p["final_desfase_s"]) < 1e-6
    for t in p["empalmes_origen_s"]:
        assert min(abs(t - f) for f in a["fuertes_s"]) <= 0.020  # empalmes en tiempo fuerte
    assert 0 <= p["entrada_programa_s"] < 0.5 + 1e-9  # residuo < 1 tiempo
    assert min(abs(p["segmentos"][0][0] - t) for t in a["tiempos_s"] + [a["inicio_s"]]) < 1e-6  # entra en un tiempo
    quitado = (a["fin_natural_s"] - a["inicio_s"]) - largo(p)
    assert quitado > 0


@pytest.mark.parametrize("duracion", [50.0, 80.0])
def test_pista_corta_se_alarga_repitiendo_compases(duracion):
    p, a = plan(duracion)
    assert abs(p["final_desfase_s"]) < 1e-6 and largo(p) > a["fin_natural_s"] - a["inicio_s"]
    for t in p["empalmes_origen_s"]:
        assert min(abs(t - f) for f in a["fuertes_s"]) <= 0.020


def test_se_conservan_los_primeros_y_ultimos_compases():
    p, a = plan(20.0)
    primero, ultimo = p["segmentos"][0], p["segmentos"][-1]
    assert primero[1] - primero[0] >= 4 * a["compas_s"] - 0.02
    assert a["golpe_final_s"] - ultimo[0] >= 4 * a["compas_s"] - 0.02


def test_final_fundido_si_se_pide():
    p, _ = plan(20.0, final="fundido")
    assert p["fundido_salida_s"] > 0 and p["segmentos"][0][0] == pytest.approx(0.25)


def test_sin_pulso_claro_no_fuerza_rejilla():
    p, _ = plan(20.0, claro=False)
    assert len(p["segmentos"]) == 1 and p["fundido_entrada_s"] == 1.0
    assert any(x["codigo"] == "PULSO_NO_CLARO" for x in p["avisos"])
    assert abs(p["final_desfase_s"]) < 1e-6


def test_inicio_en_el_programa():
    p, _ = plan(30.0, inicio_programa=5.0)
    assert p["entrada_programa_s"] >= 5.0 and abs(p["final_desfase_s"]) < 1e-6


def test_beats_en_programa_para_ajustar_broll():
    p, _ = plan(20.0)
    b = np.array(p["beats_programa"])
    assert len(b) > 30 and b.min() >= 0 and b.max() <= 20.0 and np.all(np.diff(b) > 0.3)


# --- Ducking ------------------------------------------------------------------------------------
PALABRAS = [(1.0, 1.3), (1.4, 1.8), (2.6, 3.0), (6.0, 6.4)]  # hueco de 0,8 s (no sube) y de 3 s (sí sube)


def test_bloques_no_suben_en_huecos_cortos():
    assert musica.bloques_voz(PALABRAS) == [[1.0, 3.0], [6.0, 6.4]]


def test_curva_de_ducking():
    bl = musica.bloques_voz(PALABRAS)
    g = musica.ganancia_db(np.array([0.3, 0.65, 0.85, 2.2, 3.5, 4.5, 5.9]), bl, 14)
    assert g[0] == 0 and -14 < g[1] < 0 and g[2] == -14 and g[3] == -14  # pre-duck completo 200 ms antes
    assert -14 < g[4] < 0 and g[5] == 0 and g[6] == -14
    assert musica.bombeos(PALABRAS, bl, 14) == []


def test_control_negativo_bloques_sin_fusionar_bombean():
    sin_fusionar = [[a, b] for a, b in PALABRAS]
    assert musica.bombeos(PALABRAS, sin_fusionar, 14) != []


class Lector:
    def __init__(self, x):
        self.x = x

    def leer(self, a, b):
        return self.x[max(0, a):max(0, b)]


def test_render_por_bloques_igual_que_completo_y_sin_saltos_en_empalmes():
    p, a = plan(20.0)
    t = np.arange(int(40 * SR)) / SR
    tono = (0.3 * np.sin(2 * np.pi * 220 * t)).astype(np.float32)
    lector = Lector(np.stack([tono, tono], axis=1))
    p = {**p, "ganancia_db": 0.0, "bloques_voz": [], "ducking_db": 14}
    total = int(20 * SR)
    completo = musica.renderizar_bloque(lector, p, 0, total)
    partes = np.concatenate([musica.renderizar_bloque(lector, p, i, min(total, i + 77777))
                             for i in range(0, total, 77777)])
    assert np.allclose(completo, partes, atol=1e-6)
    for e in p["empalmes_programa_s"]:  # potencia constante: el nivel no se hunde en el empalme
        c = int(e * SR)
        ventana = completo[c - 300:c + 300, 0]
        assert np.sqrt(np.mean(ventana ** 2)) > 0.15


def test_programa_corto_hace_backtiming_puro_entrando_en_un_tiempo():
    p, a = plan(12.0)
    assert len(p["segmentos"]) == 1 and abs(p["final_desfase_s"]) < 1e-6
    assert min(abs(p["segmentos"][0][0] - t) for t in a["tiempos_s"]) < 1e-6
    assert 0 <= p["entrada_programa_s"] < 0.5 and p["fundido_entrada_s"] > 0
    assert any(x["codigo"] == "MUSICA_ENTRA_A_MITAD" for x in p["avisos"])

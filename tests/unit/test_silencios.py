import numpy as np

from evp.transcripcion import silencios

VENTANA = 0.01


def rms_db(segmentos, total_s):
    """segmentos: (inicio, fin, dB) sobre un fondo de -70 dB."""
    n = int(round(total_s / VENTANA))
    arr = np.full(n, -70.0)
    for a, b, db in segmentos:
        arr[int(a / VENTANA):int(b / VENTANA)] = db
    return arr


def w(t, a, b, i):
    return {"id": f"w{i:06d}", "texto": t, "inicio_s": a, "fin_s": b}


def test_silencio_respiracion_y_sonido_no_transcrito():
    palabras = [w("hola", 0.0, 0.5, 0), w("qué", 1.5, 1.8, 1), w("tal", 2.3, 2.6, 2), w("bien", 3.6, 3.9, 3)]
    energia = rms_db([(0.0, 0.5, -20), (1.5, 1.8, -20), (2.0, 2.2, -50), (2.3, 2.6, -20),
                      (2.8, 3.4, -22), (3.6, 3.9, -20)], 4.0)
    regiones = silencios.detectar(palabras, energia, VENTANA)
    tipos = [(r["tipo"], round(r["inicio_s"], 1)) for r in regiones]
    assert ("silencio", 0.5) in tipos
    assert ("respiracion", 1.8) in tipos
    assert ("sonido_no_transcrito", 2.6) in tipos


def test_control_negativo_hueco_corto_no_es_silencio():
    palabras = [w("hola", 0.0, 0.5, 0), w("qué", 0.7, 1.0, 1)]
    energia = rms_db([(0.0, 0.5, -20), (0.7, 1.0, -20)], 1.2)
    assert [r for r in silencios.detectar(palabras, energia, VENTANA) if r["tipo"] == "silencio"] == []


def test_silencio_largo_genera_candidato():
    palabras = [w("hola", 0.0, 0.5, 0), w("qué", 2.0, 2.3, 1)]
    energia = rms_db([(0.0, 0.5, -20), (2.0, 2.3, -20)], 2.5)
    cands = silencios.candidatos(silencios.detectar(palabras, energia, VENTANA))
    assert [c["tipo"] for c in cands] == ["silencio_largo"]


def test_refinar_finales_extiende_la_cola_sin_cruzar_la_siguiente():
    palabras = [w("minutos", 0.0, 0.40, 0), w("hoy", 0.55, 0.9, 1)]
    energia = rms_db([(0.0, 0.52, -20), (0.55, 0.9, -20)], 1.2)
    assert silencios.refinar_finales(palabras, energia, VENTANA) >= 1
    assert 0.5 <= palabras[0]["fin_s"] <= 0.54
    assert palabras[0]["fin_s"] < palabras[1]["inicio_s"]


def test_control_negativo_refinar_no_extiende_en_silencio():
    palabras = [w("hola", 0.0, 0.5, 0), w("qué", 1.5, 1.8, 1)]
    energia = rms_db([(0.0, 0.5, -20), (1.5, 1.8, -20)], 2.0)
    silencios.refinar_finales(palabras, energia, VENTANA)
    assert palabras[0]["fin_s"] == 0.5

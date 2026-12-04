from evp.transcripcion import retomas


def frase(texto, inicio, dur_palabra=0.3, offset_id=0):
    ps, t = [], inicio
    for i, w in enumerate(texto.split()):
        ps.append({"id": f"w{offset_id + i:06d}", "texto": w, "inicio_s": round(t, 3),
                   "fin_s": round(t + dur_palabra - 0.02, 3)})
        t += dur_palabra
    return ps


def test_frase_repetida_es_retoma_y_conserva_la_ultima():
    ps = frase("La consulta dura treinta minutos.", 0.0) + frase("La consulta dura treinta minutos.", 3.0, offset_id=10)
    c = retomas.detectar(ps)
    assert len(c) == 1 and c[0]["tipo"] == "retoma"
    assert c[0]["rango"]["inicio_s"] == 0.0 and c[0]["rango"]["fin_s"] == 3.0
    assert c[0]["conserva"]["inicio_s"] == 3.0


def test_falso_arranque():
    ps = frase("Hoy vamos.", 0.0) + frase("Hoy vamos a hablar del tratamiento.", 1.5, offset_id=10)
    c = retomas.detectar(ps)
    assert [x["tipo"] for x in c] == ["falso_arranque"]


def test_motivo_conserva_tildes():
    ps = frase("La evaluación es gratis.", 0.0) + frase("La evaluación es gratis.", 2.0, offset_id=10)
    assert "evaluación" in retomas.detectar(ps)[0]["motivo"]


def test_control_negativo_frases_distintas_con_palabras_vacias():
    ps = frase("La consulta es de la mañana.", 0.0) + frase("La cita de la tarde es corta.", 3.0, offset_id=10)
    assert retomas.detectar(ps) == []


def test_control_negativo_fuera_de_ventana_temporal():
    ps = frase("La consulta dura treinta minutos.", 0.0) + frase("La consulta dura treinta minutos.", 60.0, offset_id=10)
    assert retomas.detectar(ps) == []


def _palabras(texto, t=0.0):
    salida = []
    for i, x in enumerate(texto.split()):
        salida.append({"id": f"w{i:06d}", "texto": x, "inicio_s": round(t, 3), "fin_s": round(t + 0.3, 3)})
        t += 0.36
    return salida


def test_repeticion_dentro_de_una_frase_con_comas():
    """Iteria video 01: «…la automatización, si quiere mejoras, si quiere mejoras, si no quiere mejoras…»."""
    ps = _palabras("cómo va toda la automatización, si quiere mejoras, si quiere mejoras, si no quiere mejoras y yo")
    c = [x for x in retomas.detectar(ps) if x["tipo"] == "retoma"]
    assert len(c) == 1
    assert c[0]["palabras"] == ["w000005", "w000006", "w000007"]                     # el primer «si quiere mejoras,»
    assert c[0]["rango"]["fin_s"] == ps[8]["inicio_s"]                                # conserva el segundo


def test_control_negativo_frases_parecidas_o_muletillas_no_son_retoma():
    for texto in ("si quiere mejoras, si no quiere mejoras", "uno, dos, tres, cuatro cosas", "es muy muy importante"):
        assert not [x for x in retomas.detectar(_palabras(texto)) if x["tipo"] == "retoma"], texto


def test_palabra_estirada_avisa_un_falso_arranque_que_whisper_no_escribio():
    # caso real (Iteria video 01): «importante» quedó de 1,33 s porque faltaban 8 palabras
    from evp.transcripcion.retomas import palabras_estiradas
    ws = [{"texto": "muy", "inicio_s": 37.53, "fin_s": 37.86}, {"texto": "importante", "inicio_s": 37.86, "fin_s": 39.19},
          {"texto": "automatización", "inicio_s": 40.0, "fin_s": 41.0}, {"texto": "que", "inicio_s": 41.0, "fin_s": 41.2}]
    malas = palabras_estiradas(ws)
    assert [m["texto"] for m in malas] == ["importante"]   # una palabra larga dicha lento NO es alarma

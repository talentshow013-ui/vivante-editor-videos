from evp.transcripcion import muletillas


def palabras(*items):
    """items: (texto, inicio, fin) → formato de palabra de la transcripción."""
    return [{"id": f"w{i:06d}", "texto": t, "inicio_s": a, "fin_s": b} for i, (t, a, b) in enumerate(items)]


def textos_marcados(cands, ps):
    ids = {i for c in cands for i in c["palabras"]}
    return [p["texto"] for p in ps if p["id"] in ids]


def test_este_demostrativo_no_se_marca():
    ps = palabras(("Este", 0.0, 0.25), ("producto", 0.27, 0.8), ("es", 0.82, 0.9), ("bueno.", 0.92, 1.2))
    assert textos_marcados(muletillas.detectar(ps), ps) == []


def test_este_con_pausa_se_marca():
    ps = palabras(("este", 0.0, 0.25), ("lo", 0.5, 0.6), ("que", 0.61, 0.7), ("quiero", 0.71, 1.0))
    assert textos_marcados(muletillas.detectar(ps), ps) == ["este"]


def test_este_alargado_se_marca():
    ps = palabras(("es", 0.0, 0.1), ("esteee", 0.12, 0.6), ("la", 0.62, 0.7), ("clínica", 0.71, 1.2))
    assert textos_marcados(muletillas.detectar(ps), ps) == ["esteee"]


def test_este_con_coma_y_eh():
    ps = palabras(("Este,", 0.0, 0.25), ("eh,", 0.3, 0.45), ("lo", 0.5, 0.6), ("que", 0.61, 0.7))
    assert textos_marcados(muletillas.detectar(ps), ps) == ["Este,", "eh,"]


def test_o_sea_bigrama():
    ps = palabras(("O", 0.0, 0.1), ("sea,", 0.11, 0.3), ("es", 0.5, 0.6), ("sencillo.", 0.61, 1.0))
    c = muletillas.detectar(ps)
    assert textos_marcados(c, ps) == ["O", "sea,"]
    assert c[0]["tipo"] == "muletilla" and "o sea" in c[0]["motivo"]


def test_bueno_inicial_si_es_bueno_no():
    ps = palabras(("Bueno,", 0.0, 0.3), ("empecemos.", 0.5, 1.0))
    assert textos_marcados(muletillas.detectar(ps), ps) == ["Bueno,"]
    ps2 = palabras(("Esto", 0.0, 0.2), ("es", 0.22, 0.3), ("bueno", 0.32, 0.6), ("para", 0.62, 0.8), ("ti.", 0.82, 1.0))
    assert textos_marcados(muletillas.detectar(ps2), ps2) == []


def test_coletilla_si_al_final():
    ps = palabras(("es", 0.0, 0.1), ("muy", 0.12, 0.3), ("sencillo,", 0.32, 0.8), ("¿sí?", 0.85, 1.1))
    assert textos_marcados(muletillas.detectar(ps), ps) == ["¿sí?"]
    ps2 = palabras(("Sí,", 0.0, 0.2), ("claro.", 0.3, 0.6))
    assert textos_marcados(muletillas.detectar(ps2), ps2) == []


def test_control_negativo_texto_sin_muletillas():
    ps = palabras(("La", 0.0, 0.1), ("consulta", 0.12, 0.6), ("dura", 0.62, 0.9), ("treinta", 0.92, 1.3),
                  ("minutos.", 1.32, 1.8))
    assert muletillas.detectar(ps) == []


def test_candidatos_tienen_rango_confianza_y_estado_pendiente():
    ps = palabras(("eh,", 0.0, 0.3), ("hola", 0.5, 0.8))
    c = muletillas.detectar(ps)[0]
    assert c["rango"] == {"inicio_s": 0.0, "fin_s": 0.3}
    assert 0 < c["confianza"] <= 1 and c["estado"] == "pendiente"

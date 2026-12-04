import random

import pytest

from evp.graficos import subtitulos as st


def palabras_de(texto, inicio=0.0, dur=0.28, hueco=0.06, pausas=None):
    pausas = pausas or {}
    salida, t = [], inicio
    for i, x in enumerate(texto.split()):
        salida.append({"id": f"w{i:06d}", "texto": x, "inicio_s": round(t, 3), "fin_s": round(t + dur, 3)})
        t += dur + hueco + pausas.get(i, 0.0)
    return salida


LARGA = ("La consulta de valoración dura treinta minutos y en ella la doctora revisa tu piel con calma "
         "para proponerte el tratamiento que de verdad necesitas.")


def test_reglas_netflix_en_una_frase_larga():
    bloques = st.segmentar(palabras_de(LARGA), 30)
    assert len(bloques) >= 2
    for b in bloques:
        assert len(b.lineas) <= 2 and all(len(x) <= 42 for x in b.lineas)
        assert 5 / 6 - 1e-6 <= b.fin_s - b.inicio_s <= 7.0
        for linea in b.lineas:
            assert st.limpio(linea.split()[-1]) not in st.FUNCIONALES, linea
    for a, b in zip(bloques, bloques[1:], strict=False):
        assert b.inicio_s - a.fin_s >= 2 / 30 - 1e-9


def test_control_negativo_ninguna_linea_termina_en_palabra_funcional_con_textos_al_azar():
    rnd = random.Random(7)
    vocab = ["la", "doctora", "de", "tu", "piel", "revisa", "con", "calma", "y", "el", "tratamiento", "para",
             "valoración", "en", "consulta", "precio", "apartamento", "vista", "al", "mar", "que", "necesitas"]
    for _ in range(200):
        texto = " ".join(rnd.choice(vocab) for _ in range(rnd.randint(6, 40))) + "."
        for b in st.segmentar(palabras_de(texto), 30):
            for linea in b.lineas[:-1]:  # la última línea del bloque puede ser el final de la frase
                assert st.limpio(linea.split()[-1]) not in st.FUNCIONALES or len(linea.split()) == 1, linea


def test_piramide_preferida():
    lineas = st.partir_lineas("la consulta de valoración dura treinta minutos con la doctora".split())
    assert len(lineas) == 2 and len(lineas[0]) <= len(lineas[1]) + 6


def test_frase_corta_se_estira_al_minimo_de_0_83():
    ws = palabras_de("Hola.") + [{"id": "w000099", "texto": "Después.", "inicio_s": 5.0, "fin_s": 5.5}]
    b = st.segmentar(ws, 30)[0]                                   # no es la última: se estira justo al mínimo
    assert b.fin_s - b.inicio_s == pytest.approx(5 / 6, abs=1e-6)
    ultimo = st.segmentar(palabras_de("Hola."), 30)[0]            # la última puede quedarse un poco más
    assert ultimo.fin_s - ultimo.inicio_s >= 5 / 6


def test_habla_rapida_avisa():
    rapida = palabras_de("esto es muchísimo texto dicho rapidísimo sin respirar nunca jamás.", dur=0.08, hueco=0.0)
    assert any("SUBTITULO_RAPIDO" in b.avisos for b in st.segmentar(rapida, 30))


def test_estilo_palabra_clave_grupos_cortos_con_resaltado():
    bloques = st.segmentar(palabras_de(LARGA), 30, estilo="palabra_clave")
    for b in bloques:
        assert len(b.palabras) <= 4 and len(b.lineas) == 1 and b.clave is not None
        assert st.limpio(b.lineas[0].split()[b.clave]) not in st.FUNCIONALES


def test_pausa_marca_corte_de_bloque():
    ws = palabras_de("hoy vamos a hablar del tratamiento que usamos en la clínica desde hace años con éxito",
                     pausas={5: 0.8})
    bloques = st.segmentar(ws, 30)
    assert bloques[0].palabras[-1] == "w000005"


def test_srt():
    srt = st.a_srt(st.segmentar(palabras_de("Hola. ¿Cómo estás?", pausas={0: 1.0}), 30))
    assert srt.startswith("1\n00:00:00,000 --> 00:00:00,833\nHola.\n")
    assert "2\n" in srt and "¿Cómo estás?" in srt


@pytest.mark.parametrize("entrada,esperado", [
    ("$180,000.", "$180.000."), ("1,850,000", "1.850.000"), ("cuesta 2,5 veces", "cuesta 2,5 veces"),
    ("$180.000", "$180.000"), ("12,34", "12,34"), ("3,500,", "3.500,"),
])
def test_cifras_con_punto_de_miles_como_en_colombia(entrada, esperado):
    assert st.cifras_es_co(entrada) == esperado


def _aleatorias(rng, n, rapido):
    palabras, t = [], 0.3
    vocab = ["la", "piel", "tratamiento", "con", "de", "valoración", "médico", "un", "cuidado", "resultados",
             "clínica", "y", "hoy", "$180.000", "criterio", "natural"]
    for i in range(n):
        dur = rng.uniform(0.08, 0.2) if rapido else rng.uniform(0.15, 0.5)
        texto = rng.choice(vocab) + ("." if rng.random() < 0.12 else "")
        palabras.append({"id": f"w{i:06d}", "texto": texto, "inicio_s": round(t, 3), "fin_s": round(t + dur, 3)})
        t += dur + (rng.uniform(0.0, 0.03) if rapido else rng.uniform(0.02, 0.6))
    return palabras


@pytest.mark.parametrize("estilo", ["frase", "palabra_clave"])
@pytest.mark.parametrize("rapido", [False, True])
def test_propiedad_cada_palabra_una_vez_en_orden_y_sin_destellos(estilo, rapido):
    """Regresión: con 3+ grupos y el último de una palabra se perdía un grupo y otro salía duplicado."""
    rng = random.Random(13 + rapido)
    for _ in range(60):
        ws = _aleatorias(rng, rng.randint(3, 40), rapido)
        bloques = st.segmentar(ws, 30.0, estilo)
        ids = [i for b in bloques for i in b.palabras]
        assert ids == [w["id"] for w in ws]                              # todas, una vez, en orden
        for a, b in zip(bloques, bloques[1:], strict=False):
            assert a.fin_s <= b.inicio_s + 1e-9                           # sin solapes
        assert all(b.fin_s > b.inicio_s for b in bloques)                 # nunca duración negativa
        cortos = [b for b in bloques[:-1] if b.fin_s - b.inicio_s < st.MIN_S - 1e-6]
        assert not cortos                                                 # ningún destello ilegible


def test_regresion_voz_rapida_sin_huecos():
    ws = [(0.362, 0.48, "Tu"), (0.503, 0.71, "piel"), (0.725, 1.05, "merece"), (1.067, 1.15, "un"),
          (1.168, 1.56, "cuidado"), (1.571, 1.7, "con"), (1.712, 2.14, "criterio"), (2.156, 2.56, "médico.")]
    pal = [{"id": f"w{i:06d}", "texto": t, "inicio_s": a, "fin_s": b} for i, (a, b, t) in enumerate(ws)]
    bloques = st.segmentar(pal, 30.0, "palabra_clave")
    assert " ".join(x for b in bloques for x in b.lineas) == "Tu piel merece un cuidado con criterio médico."
    assert all(b.fin_s - b.inicio_s >= st.MIN_S - 1e-6 for b in bloques)


def test_huecos_cortos_se_cierran_y_el_ultimo_se_queda_un_poco_mas():
    ws = [(0.0, 0.4, "Hola"), (0.45, 0.9, "mundo."), (1.2, 1.6, "Otra"), (1.65, 2.2, "frase."),
          (4.0, 4.4, "Lejos"), (4.45, 5.0, "aquí.")]
    pal = [{"id": f"w{i:06d}", "texto": t, "inicio_s": a, "fin_s": b} for i, (a, b, t) in enumerate(ws)]
    b = st.segmentar(pal, 30.0, "frase", max_linea=12, max_lineas=1)
    assert [x.lineas for x in b] == [["Hola mundo."], ["Otra frase."], ["Lejos aquí."]]
    assert b[0].fin_s == pytest.approx(1.2 - 2 / 30)          # hueco de 0,3 s → se cierra
    assert b[1].fin_s == pytest.approx(2.2 + st.COLA_S)       # hueco de 1,6 s → no se cierra
    assert b[2].fin_s == pytest.approx(5.0 + st.COLA_FINAL_S)  # el último se queda un poco más


def test_en_vertical_dos_lineas_que_caben_y_nunca_ya_al_final_de_linea():
    """Revisor r0001: con el estándar de TV (42) el navegador partía cada línea y salían 3 («… ya / no es …»)."""
    from evp.graficos import composicion

    cap = composicion.capacidad_subtitulo(1080, 1920)
    texto = "La inteligencia artificial ya no es un lujo de grandes empresas."
    for b in st.segmentar(palabras_de(texto), 30, "frase", cap, 2):
        assert len(b.lineas) <= 2 and all(len(x) <= cap for x in b.lineas)
        for linea in b.lineas[:-1]:
            assert st.limpio(linea.split()[-1]) not in st.FUNCIONALES, b.lineas


def test_control_negativo_una_palabra_funcional_sola_no_es_una_linea():
    """Demo v3: «la / que más tiempo te quita.» dejaba una viuda de dos letras arriba."""
    lineas = st.partir_lineas("la que más tiempo te quita.".split(), 26)
    assert lineas and lineas[0] != "la" and st.limpio(lineas[0].split()[-1]) not in st.FUNCIONALES
    assert st.partir_lineas("y el tratamiento".split(), 12) is None            # sin corte digno: el bloque se rehace
    assert st.partir_lineas("y el tratamiento".split(), 12, estricto=False) == ["y el", "tratamiento"]


# --- Estilo «palabra» (Iteria, 2026-10-04: «que salgan de uno en uno, palabra por palabra o máximo dos») ---------
def test_palabra_por_palabra_maximo_dos_y_ninguna_se_pierde():
    rnd = random.Random(11)
    vocab = ["la", "automatización", "de", "tu", "empresa", "a", "cliente", "compra", "y", "sigue", "con", "nosotros"]
    for _ in range(100):
        texto = " ".join(rnd.choice(vocab) for _ in range(rnd.randint(5, 40))) + "."
        ws = palabras_de(texto, dur=rnd.choice([0.12, 0.2, 0.3, 0.45]), hueco=rnd.choice([0.02, 0.06, 0.2]))
        bloques = st.segmentar(ws, 30, "palabra")
        assert [w for b in bloques for w in b.palabras] == [w["id"] for w in ws]        # cada palabra una vez, en orden
        assert all(1 <= len(b.palabras) <= 2 and len(b.lineas) == 1 for b in bloques)
        for a, b in zip(bloques, bloques[1:], strict=False):
            assert a.fin_s <= b.inicio_s + 1e-9                                        # nunca dos a la vez


def test_palabra_junta_las_funcionales_y_no_cruza_un_punto():
    ws = palabras_de("importas a la timeline. Coges tus clips", dur=0.35, hueco=0.06)
    bloques = st.segmentar(ws, 30, "palabra")
    textos = [b.lineas[0] for b in bloques]
    assert "a la" in textos and "importas" in textos and "Coges" in textos
    assert not any("timeline. Coges" in t for t in textos)                              # control negativo: el punto
    assert all(b.estilo == "palabra" for b in bloques)


def test_palabra_sin_parpadeo_salvo_en_las_pausas():
    ws = palabras_de("mucho más premium", dur=0.3, hueco=0.05, pausas={1: 0.8})        # pausa larga tras «más»
    b = st.segmentar(ws, 30, "palabra")
    assert b[0].fin_s == pytest.approx(b[1].inicio_s)                                  # pegadas: sin parpadeo
    assert b[1].fin_s < b[2].inicio_s - 0.3                                            # en la pausa se va


def test_palabra_la_funcional_se_va_con_la_siguiente():
    """Video 01 de Iteria: salía «Hoy en / día nos / llena de» y debía ser «Hoy / en día / nos llena / de mucho»."""
    ws = palabras_de("Hoy en día nos llena de mucho orgullo", dur=0.12, hueco=0.05)        # se dice rápido
    textos = [b.lineas[0] for b in st.segmentar(ws, 30, "palabra")]
    assert textos == ["Hoy", "en día", "nos llena", "de mucho", "orgullo"], textos
    assert all(st.limpio(t.split()[-1]) not in st.FUNCIONALES for t in textos), textos   # ninguno termina colgando

"""Chequeos «¿se ve IA?»: los gráficos por defecto de cada personalidad pasan y cada regla falla en su control negativo."""

import copy

import pytest

from evp.graficos import anti_ia, composicion
from evp.graficos import especificacion as es
from evp.graficos import tokens as tk
from evp.graficos.subtitulos import Bloque

FPS = 30.0


def spec(personalidad="clinico_sereno", ancho=1920, alto=1080):
    p = tk.PERSONALIDADES[personalidad]
    plat = tk.factor_plataforma(ancho, alto)
    e = es.Especificacion(ancho, alto, FPS, 60.0, personalidad)
    for gid, fn, textos, t in [("g0001", es.rotulo, ["Dra. Laura Gómez", "Dermatóloga · RM 12345"], 1.0),
                               ("g0002", es.titulo, ["Tu piel,", "en manos expertas"], 12.0),
                               ("g0003", es.cifra, ["1850000", "Valoración completa"], 24.0)]:
        if fn is es.titulo:   # como en el render: una línea que no cabe se parte por sentido
            textos = composicion.lineas_de_titulo(textos, ancho, alto)
        el, tw = fn(gid, textos, t, p, FPS, plat, alto)
        e.elementos.append(el)
        e.tweens += tw
    b = Bloque(["w000001", "w000002"], ["Hola a todos."], 36.0, 37.2)
    el, tw = es.subtitulo("s0001", b, p, FPS)
    e.elementos.append(el)
    e.tweens += tw
    return e


def reglas(e):
    return {f["regla"] for f in anti_ia.revisar(e)}


@pytest.mark.parametrize("personalidad", list(tk.PERSONALIDADES))
def test_graficos_por_defecto_de_cada_personalidad_pasan(personalidad):
    assert anti_ia.revisar(spec(personalidad)) == []
    assert anti_ia.revisar(spec(personalidad, 1080, 1920)) == []


def test_receta_del_rotulo():
    e = spec()
    barra, nombre, cargo, salida = [t for t in e.tweens if t.elemento == "g0001"]
    assert nombre.inicio_s - barra.inicio_s == pytest.approx(3 / FPS, abs=1e-5)
    assert cargo.inicio_s - nombre.inicio_s == pytest.approx(2 / FPS, abs=1e-5)
    assert nombre.rol == "hero" and cargo.hasta["opacity"] == pytest.approx(0.72)
    assert 0.65 <= salida.duracion_s / nombre.duracion_s <= 0.85 + 1 / FPS
    el = e.elementos[0]
    assert el.hold[1] - el.hold[0] >= tk.hold_lectura(el.caracteres, tk.PERSONALIDADES["clinico_sereno"]) - 1e-9


def test_cifra_en_formato_colombiano():
    assert es.formato_cop(1850000) == "$1.850.000" and es.formato_cop(2350000000) == "$2.350.000.000"


def _mutar(e, cambio):
    e = copy.deepcopy(e)
    cambio(e)
    return e


@pytest.mark.parametrize("cambio,regla", [
    (lambda e: setattr(e.tweens[1], "curva", "linear"), "Q4"),
    (lambda e: setattr(e.tweens[1], "curva", "power2.out"), "Q2"),
    (lambda e: setattr(e.tweens[1], "curva", ""), "Q5"),
    (lambda e: setattr(e.tweens[1], "motivo", " "), "Q33"),
    (lambda e: setattr(e.tweens[1], "inicio_s", 1.0123), "Q29"),
    (lambda e: e.tweens[1].hasta.update(repeat=-1), "Q30"),
    (lambda e: [setattr(t, "curva", "in") or setattr(t, "duracion_s", 0.5) for t in e.tweens if t.rol != "texto"], "Q1"),
    (lambda e: setattr(e.elementos[0], "hold", (e.elementos[0].hold[0], e.elementos[0].hold[0] + 0.4)), "Q9"),
    (lambda e: setattr(e.elementos[3], "fin_s", e.elementos[3].inicio_s + 0.3), "Q11"),
])
def test_control_negativo_cada_regla(cambio, regla):
    assert regla in reglas(_mutar(spec(), cambio))


def test_control_negativo_dos_protagonistas_a_la_vez():
    e = spec()
    p = tk.PERSONALIDADES["clinico_sereno"]
    el, tw = es.rotulo("g0009", ["Otra persona", "Cargo"], 1.0, p, FPS, 1.0, 1080)
    e.elementos.append(el)
    e.tweens += tw
    assert "Q7" in reglas(e)


def test_control_negativo_demasiados_simultaneos():
    e = es.Especificacion(1920, 1080, FPS, 30, "clinico_sereno")
    p = tk.PERSONALIDADES["clinico_sereno"]
    for i in range(3):
        el, tw = es.cifra(f"g000{i}", ["100", "x"], 1.0 + i / FPS, p, FPS, 1.0, 1080)
        e.elementos.append(el)
        e.tweens += [t for t in tw if t.rol != "hero"]  # sin protagonistas: solo cuenta la concurrencia
    assert "Q8" in reglas(e)


def test_control_negativo_overshoot(monkeypatch):
    monkeypatch.setitem(tk.CURVAS, "rebote", "0.34,1.56,0.64,1")
    p = tk.PERSONALIDADES["clinico_sereno"]
    monkeypatch.setitem(tk.PERSONALIDADES, "clinico_sereno",
                        tk.Personalidad(**{**p.__dict__, "curvas": (*p.curvas, "rebote")}))
    e = spec()
    e.tweens[1].curva = "rebote"
    assert "Q13" in reglas(e)


def caja(id_, x0, y0, x1, y1, px=52):
    return {"id": id_, "x0": x0, "y0": y0, "x1": x1, "y1": y1, "fuente_px": px}


def test_auditoria_de_cuadros_pasa_y_falla():
    e = spec()
    ok = [{"t": 5, "capa": "graficos", "resultado": {"fuentes_ok": True, "cajas": [caja("g0001", 120, 700, 900, 860)]}}]
    assert anti_ia.auditar_cuadros(ok, e) == []
    malos = [{"t": 5, "capa": "graficos", "resultado": {"fuentes_ok": False, "fuentes_faltantes": ["EVP Texto"],
                                                         "cajas": [caja("g0001", 10, 700, 900, 860, px=24),
                                                                   caja("g0002", 100, 60, 1800, 1000)]}}]
    fallas = {f["regla"] for f in anti_ia.auditar_cuadros(malos, e)}
    assert {"FUENTE", "Q12", "ZONA", "Q19"} <= fallas


def test_control_negativo_elemento_invisible_en_su_hold():
    e = spec()
    vacio = [{"t": 5, "capa": "graficos", "elemento": "g0001", "resultado": {"fuentes_ok": True, "cajas": []}}]
    assert {f["regla"] for f in anti_ia.auditar_cuadros(vacio, e)} == {"NO_VISIBLE"}


def test_texto_legal_usa_su_propia_regla_de_lectura():
    p = tk.PERSONALIDADES["clinico_sereno"]
    e = es.Especificacion(1920, 1080, FPS, 30.0, p.nombre)
    el, tw = es.legal("g0001", ["Aplican condiciones. Válido hasta el 31/12/2026."], 1.0, p, FPS, 1.0, 1080)
    e.elementos.append(el)
    e.tweens += tw
    assert anti_ia.revisar(e) == []
    el.hold = (el.hold[0], el.hold[0] + 2.0)
    assert {f["regla"] for f in anti_ia.revisar(e)} == {"Q9"}


def test_control_negativo_dos_titulos_encimados():
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, 30.0, 20.0, p.nombre)
    for gid, textos, t in [("g0001", ["No es solo para", "grandes empresas"], 1.0),
                           ("g0002", ["Responde, organiza", "y ahorra horas"], 4.0)]:
        el, tw = es.titulo(gid, textos, t, p, 30.0, 1.0, 1920)
        e.elementos.append(el)
        e.tweens += tw
    assert any(f["regla"] == "ENCIMADOS" for f in anti_ia.revisar(e))
    # Control: el segundo entra cuando el primero ya salió → pasa
    e.elementos, e.tweens = [], []
    for gid, textos, t in [("g0001", ["IA", "para tu pyme"], 1.0), ("g0002", ["Responde.", "Organiza."], 6.0)]:
        el, tw = es.titulo(gid, textos, t, p, 30.0, 1.0, 1920)
        e.elementos.append(el)
        e.tweens += tw
    assert not any(f["regla"] == "ENCIMADOS" for f in anti_ia.revisar(e))


# --- Revisor r0001 (demo pymes): lo que el revisor vio, ahora lo atrapa la máquina ----------------------------
def _cierre(t=50.0, textos=("Agenda tu cita", "Clínica Aurora", "@clinicaaurora"), dur=None):
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 60.0, p.nombre)
    el, tw = es.cierre("g0009", list(textos), t, p, FPS, 0.8, 1920, 60.0 - t if dur is None else dur)
    e.elementos.append(el)
    e.tweens += tw
    return e, el, tw


def test_placa_de_cierre_se_queda_hasta_el_ultimo_cuadro_y_pasa():
    e, el, tw = _cierre()
    assert el.fin_s == pytest.approx(60.0) and not any(t.tipo == "salida" for t in tw)
    heroes = [t for t in tw if t.rol == "hero"]
    assert len(heroes) == 1 and heroes[0].selector.endswith(".accion")
    assert anti_ia.revisar(e) == []


def test_control_negativo_cierre_demasiado_corto_o_encima_de_un_titulo():
    assert "Q9" in reglas(_cierre(t=58.8)[0])
    e, _, _ = _cierre(t=50.0)
    el, tw = es.titulo("g0002", ["Hoy"], 49.0, tk.PERSONALIDADES["social_premium"], FPS, 0.8, 1920)
    e.elementos.append(el)
    e.tweens += tw
    assert "ENCIMADOS" in reglas(e)


def test_control_negativo_linea_que_no_cabe_en_vertical():
    e = spec("social_premium", 1080, 1920)
    titulo = next(x for x in e.elementos if x.tipo == "titulo")
    titulo.datos["lineas"] = ["Inconstitucionalidad"]
    assert "TITULO_ANCHO" in reglas(e)
    assert composicion.lineas_de_titulo(["Inconstitucionalidad"], 1080, 1920) == ["Inconstitucionalidad"]


def test_control_negativo_titulo_pegado_al_subtitulo():
    e = spec("social_premium", 1080, 1920)
    titulo = next(x for x in e.elementos if x.tipo == "titulo")
    sub = next(x for x in e.elementos if x.tipo == "subtitulo")
    sub.inicio_s, sub.fin_s = titulo.inicio_s, titulo.fin_s

    def auditoria(y1_titulo):
        return [{"t": 1.0, "capa": "graficos", "elemento": titulo.id, "resultado": {"fuentes_ok": True, "cajas": [
                    {"id": titulo.id, "x0": 72, "y0": 500, "x1": 700, "y1": y1_titulo, "fuente_px": 112}]}},
                {"t": 2.0, "capa": "subtitulos", "elemento": sub.id, "resultado": {"fuentes_ok": True, "cajas": [
                    {"id": sub.id, "x0": 200, "y0": 1094, "x1": 880, "y1": 1236, "fuente_px": 60}]}}]
    assert "JERARQUIA" in {f["regla"] for f in anti_ia.auditar_cuadros(auditoria(1040), e)}      # 2,8 % de aire
    assert not anti_ia.auditar_cuadros(auditoria(740), e)                                        # 18 %


def test_gancho_compuesto_se_ve_formado_en_el_cuadro_0():
    p = tk.PERSONALIDADES["social_premium"]
    el, tw = es.compuesto(*es.titulo("g0001", ["¿Todo", "a mano?"], 0.0, p, FPS, 0.8, 1920))
    assert el.hold[0] == 0.0 and [t.tipo for t in tw] == ["salida"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    e.elementos.append(el)
    e.tweens += tw
    assert anti_ia.revisar(e) == []
    assert anti_ia.avisos_gancho_y_cierre(e, None, lienzo=True) == []


def test_control_negativo_lienzo_con_el_cuadro_0_vacio_y_cola_sin_cierre():
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    el, tw = es.titulo("g0001", ["¿Todo", "a mano?"], 0.0, p, FPS, 0.8, 1920)   # animado: en el cuadro 0 no se ve
    e.elementos.append(el)
    e.tweens += tw
    assert {a["codigo"] for a in anti_ia.avisos_gancho_y_cierre(e, 11.7, True)} == {"PRIMER_CUADRO_VACIO",
                                                                                     "COLA_SIN_CIERRE"}
    assert {a["codigo"] for a in anti_ia.avisos_gancho_y_cierre(e, 11.7, False)} == {"COLA_SIN_CIERRE"}
    c, tc = es.cierre("g0002", ["Empieza hoy", "Demo Pymes"], 11.0, p, FPS, 0.8, 1920, 4.0)
    e.elementos.append(c)
    e.tweens += tc
    assert anti_ia.avisos_gancho_y_cierre(e, 11.7, False) == []


def test_control_negativo_titulo_que_invade_la_frase_siguiente_y_puntuacion_mezclada():
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    for gid, textos, t in [("g0001", ["Responde.", "Organiza.", "Ahorra."], 5.9), ("g0002", ["Empieza hoy"], 11.0)]:
        el, tw = es.titulo(gid, textos, t, p, FPS, 0.8, 1920)
        e.elementos.append(el)
        e.tweens += tw
    avisos = anti_ia.avisos_sincronia(e, [(0.3, 1.9), (2.5, 5.4), (5.9, 9.1), (9.6, 11.3)])
    assert [a["codigo"] for a in avisos] == ["TITULO_INVADE_FRASE"]
    assert anti_ia.avisos_sincronia(e, [(5.9, 11.0), (11.0, 13.0)]) == []
    assert [a["codigo"] for a in anti_ia.avisos_tipografia(e)] == ["PUNTUACION_TITULOS"]


def test_gancho_en_0_s_antes_de_la_voz_no_invade_su_propia_frase():
    """Demo v3: el gancho compuesto entra en 0 s y la voz en 0,36 s; su frase es la primera, no la segunda."""
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    el, tw = es.compuesto(*es.titulo("g0001", ["¿Todo", "a mano?"], 0.0, p, FPS, 0.8, 1920, 2.3))
    e.elementos.append(el)
    e.tweens += tw
    assert anti_ia.avisos_sincronia(e, [(0.36, 1.89), (2.63, 5.28)]) == []


def test_control_negativo_titulo_con_linea_que_termina_en_palabra_funcional():
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    for gid, textos in [("g0001", ["IA para", "tu pyme"]), ("g0002", ["IA", "para tu pyme"])]:
        el, tw = es.titulo(gid, textos, 1.0 if gid == "g0001" else 6.0, p, FPS, 0.8, 1920)
        e.elementos.append(el)
        e.tweens += tw
    avisos = anti_ia.avisos_tipografia(e)
    assert [(a["codigo"], a["mensaje_es"][:5]) for a in avisos] == [("CORTE_DE_LINEA", "g0001")]


def test_cierre_termina_justo_en_el_ultimo_cuadro():
    p = tk.PERSONALIDADES["social_premium"]
    el, _ = es.cierre("g0004", ["Empieza hoy", "Demo Pymes", "Escríbenos por WhatsApp"], 9.961, p, FPS, 0.8, 1920,
                      15.0 - 299 / FPS)
    assert el.fin_s == pytest.approx(15.0, abs=1e-6)


# --- Sincronía con la voz (2026-09-30: «la voz y lo que sale en pantalla no cuadran») --------------------------
def _con_subtitulos(bloques, palabras):
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    for i, b in enumerate(bloques, 1):
        el, tw = es.subtitulo(f"s{i:04d}", b, p, FPS)
        e.elementos.append(el)
        e.tweens += tw
    e.palabras = palabras
    return e


def test_subtitulos_en_pantalla_mientras_se_dicen_y_su_control_negativo():
    palabras = [{"id": "w1", "texto": "Empieza", "inicio_s": 10.0, "fin_s": 10.4},
                {"id": "w2", "texto": "hoy", "inicio_s": 10.45, "fin_s": 10.7}]
    bien = _con_subtitulos([Bloque(["w1", "w2"], ["Empieza hoy"], 10.0, 11.2)], palabras)
    assert "SUBTITULO_DESFASADO" not in reglas(bien)
    tarde = _con_subtitulos([Bloque(["w1", "w2"], ["Empieza hoy"], 10.3, 11.2)], palabras)      # llega 9 cuadros tarde
    assert "SUBTITULO_DESFASADO" in reglas(tarde)
    sin_bloque = _con_subtitulos([Bloque(["w1"], ["Empieza"], 10.0, 11.2)], palabras)           # «hoy» nunca sale
    assert "SUBTITULO_DESFASADO" in reglas(sin_bloque)


def test_control_negativo_grafico_que_entra_antes_de_su_palabra():
    p = tk.PERSONALIDADES["social_premium"]
    e = es.Especificacion(1080, 1920, FPS, 15.0, p.nombre)
    el, tw = es.titulo("g0001", ["Organizar"], 6.9, p, FPS, 0.8, 1920)
    el.datos.update({"ancla_s": 7.33, "entrada": "animada"})         # entra 0,43 s antes de «organizar»
    e.elementos.append(el)
    e.tweens += tw
    assert "GRAFICO_ADELANTADO" in reglas(e)
    el.datos["ancla_s"] = 7.0                                          # 0,1 s de anticipación: oficio, pasa
    assert "GRAFICO_ADELANTADO" not in reglas(e)
    el.datos.update({"ancla_s": 7.33, "entrada": "compuesta"})       # el gancho compuesto se ve desde el cuadro 0
    assert "GRAFICO_ADELANTADO" not in reglas(e)


def test_control_negativo_textos_encimados_medidos_en_el_cuadro():
    e = spec("social_premium", 1080, 1920)
    titulo = next(x for x in e.elementos if x.tipo == "titulo")
    sub = next(x for x in e.elementos if x.tipo == "subtitulo")

    def barrido(y0_sub, instantes):
        return [{"t": t, "capa": c, "denso": True, "resultado": {"fuentes_ok": True, "cajas": [caja]}}
                for t in instantes for c, caja in (
                    ("graficos", {"id": titulo.id, "x0": 90, "y0": 500, "x1": 800, "y1": 760, "fuente_px": 112}),
                    ("subtitulos", {"id": sub.id, "x0": 200, "y0": y0_sub, "x1": 880, "y1": y0_sub + 140,
                                    "fuente_px": 60}))]
    assert "ENCIMADOS_EN_CUADRO" in {f["regla"] for f in anti_ia.auditar_cuadros(barrido(700, [1.0, 1.25]), e)}
    assert not anti_ia.auditar_cuadros(barrido(700, [1.0]), e)          # un solo instante: es una transición
    assert not anti_ia.auditar_cuadros(barrido(1100, [1.0, 1.25]), e)   # con aire: pasa


def test_hueco_obligatorio_entre_subtitulos_no_es_desfase():
    """Fase 7: «cuesta» termina 13 ms antes de «$180.000»; el subtítulo se va 70 ms antes por el hueco de 2 cuadros."""
    palabras = [{"id": "w12", "texto": "cuesta", "inicio_s": 4.26, "fin_s": 4.57},
                {"id": "w13", "texto": "$180.000.", "inicio_s": 4.583, "fin_s": 5.85}]
    e = _con_subtitulos([Bloque(["w12"], ["cuesta"], 3.132, 4.516), Bloque(["w13"], ["$180.000."], 4.582, 6.65)],
                        palabras)
    assert "SUBTITULO_DESFASADO" not in reglas(e)
    corto = _con_subtitulos([Bloque(["w12"], ["cuesta"], 3.132, 4.30), Bloque(["w13"], ["$180.000."], 4.582, 6.65)],
                            palabras)
    assert "SUBTITULO_DESFASADO" in reglas(corto)                      # se va 0,27 s antes: eso sí se nota

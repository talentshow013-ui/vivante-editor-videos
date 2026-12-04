import random

import pytest

from evp.edicion import propuesta
from evp.edicion.estilos import ESTILOS


def w(i, a, b, texto="palabra"):
    return {"id": f"w{i:06d}", "texto": texto, "inicio_s": a, "fin_s": b}


def cand(i, tipo, ids, a, b, conf=0.9, conserva=None, motivo="motivo"):
    return {"id": f"cand{i:04d}", "tipo": tipo, "palabras": ids, "rango": {"inicio_s": a, "fin_s": b},
            "conserva": conserva, "confianza": conf, "motivo": motivo, "estado": "pendiente"}


def proponer(palabras, estilo="redes", candidatos=(), regiones=(), clip=None, bloqueados=(), aprobados=()):
    clip = clip or (palabras[0]["inicio_s"] - 0.1, palabras[-1]["fin_s"] + 0.1)
    return propuesta.proponer(palabras, list(regiones), list(candidatos), ESTILOS[estilo], clip, list(bloqueados),
                              list(aprobados))


@pytest.mark.parametrize("estilo,esperada", [("redes", 0.20), ("youtube", 0.36), ("premium", 0.65)])
def test_silencio_tras_fin_de_frase_deja_la_respiracion_del_estilo(estilo, esperada):
    r = proponer([w(1, 0.0, 0.5, "hola."), w(2, 2.0, 2.5, "mundo")], estilo)
    assert len(r) == 1 and r[0].categoria == "silencio"
    assert r[0].respiracion_s == pytest.approx(esperada)
    assert r[0].inicio_s == pytest.approx(0.5 + 0.55 * esperada)  # reparto 55 % cola / 45 % cabeza


def test_respiracion_base_y_tras_pausa_larga():
    base = proponer([w(1, 0.0, 0.5), w(2, 1.5, 2.0)])[0]
    larga = proponer([w(1, 0.0, 0.5), w(2, 3.0, 3.5)])[0]
    # El colchón de 80 ms tras la palabra puede alargar la respiración base unos ms (SC-202: ±1 cuadro).
    assert base.respiracion_s == pytest.approx(0.14, abs=1 / 30) and base.respiracion_s >= 0.14
    assert larga.respiracion_s == pytest.approx(0.24)


def test_hueco_menor_que_el_umbral_no_se_toca():
    assert proponer([w(1, 0.0, 0.5), w(2, 0.75, 1.0)]) == []
    assert proponer([w(1, 0.0, 0.5), w(2, 1.2, 1.6)], "premium") == []


def test_muletilla_se_quita_entera_y_deja_respiracion():
    pal = [w(1, 0.0, 0.4, "vamos"), w(2, 0.5, 0.8, "eh"), w(3, 1.1, 1.3, "a")]
    r = proponer(pal, candidatos=[cand(1, "muletilla", ["w000002"], 0.5, 0.8, motivo="«eh» (disfluencia)")])
    assert len(r) == 1 and r[0].categoria == "muletilla" and r[0].candidatos == ["cand0001"]
    assert r[0].inicio_s <= 0.5 and r[0].fin_s >= 0.8
    assert r[0].inicio_s >= 0.4 + 0.04 and r[0].fin_s <= 1.1 - 0.04
    assert "«eh» (disfluencia)" in r[0].motivo()


def test_control_negativo_muletilla_de_baja_confianza_no_se_corta():
    pal = [w(1, 0.0, 0.4, "vamos"), w(2, 0.45, 0.6, "pues"), w(3, 0.65, 0.9, "a")]
    assert proponer(pal, candidatos=[cand(1, "muletilla", ["w000002"], 0.45, 0.6, conf=0.5)]) == []


def test_control_negativo_este_demostrativo_sin_candidato_no_se_corta():
    pal = [w(1, 0.0, 0.3, "este"), w(2, 0.35, 0.9, "producto"), w(3, 0.95, 1.2, "funciona")]
    assert proponer(pal) == []


def test_retoma_quita_la_toma_mala_y_conserva_la_buena():
    mala = [w(1, 0.0, 0.3, "la"), w(2, 0.35, 0.8, "consulta"), w(3, 0.85, 1.2, "dura.")]
    buena = [w(4, 2.7, 3.0, "la"), w(5, 3.05, 3.5, "consulta"), w(6, 3.55, 3.9, "dura.")]
    c = cand(1, "retoma", ["w000001", "w000002", "w000003"], 0.0, 2.7, conserva={"inicio_s": 2.7, "fin_s": 3.9})
    antes = [w(0, -1.0, -0.6, "hola.")]
    pal = [{**x, "inicio_s": x["inicio_s"] + 2, "fin_s": x["fin_s"] + 2} for x in antes + mala + buena]
    c["rango"] = {"inicio_s": 2.0, "fin_s": 4.7}
    c["conserva"] = {"inicio_s": 4.7, "fin_s": 5.9}
    r = proponer(pal, candidatos=[c])
    corte = next(x for x in r if x.categoria == "retoma")
    assert corte.inicio_s <= 2.0 and corte.fin_s <= 4.7 - 0.04 and corte.fin_s >= 3.2
    for x in pal[4:]:  # la toma buena queda entera
        assert not (corte.inicio_s < x["fin_s"] and x["inicio_s"] < corte.fin_s)


def test_falso_arranque():
    pal = [w(1, 0.0, 0.3, "hoy"), w(2, 0.35, 0.6, "vamos"), w(3, 0.9, 1.1, "hoy"), w(4, 1.15, 1.4, "vamos"),
           w(5, 1.45, 1.6, "a")]
    c = cand(1, "falso_arranque", ["w000001", "w000002"], 0.0, 0.9, conserva={"inicio_s": 0.9, "fin_s": 1.6})
    r = proponer(pal, candidatos=[c], clip=(0.0, 2.0))
    assert any(x.categoria == "falso_arranque" and x.inicio_s <= 0.0 + 1e-9 and x.fin_s >= 0.6 for x in r)


def test_inhalacion_corta_queda_entera_y_larga_se_quita_entera():
    pal = [w(1, 0.0, 0.5, "hola."), w(2, 2.5, 3.0, "mundo")]
    corta = {"tipo": "respiracion", "inicio_s": 2.2, "fin_s": 2.45, "energia_db": -40}
    r = proponer(pal, regiones=[corta])[0]
    assert r.fin_s <= 2.2 + 1e-9  # la inhalación queda entera en lo conservado
    larga = {"tipo": "respiracion", "inicio_s": 1.9, "fin_s": 2.45, "energia_db": -40}
    r2 = proponer(pal, regiones=[larga])[0]
    assert r2.fin_s >= 2.45 - 1e-9  # en redes una inhalación de 0,55 s sale entera


def test_isla_corta_sin_palabras_se_absorbe():
    pal = [w(1, 0.0, 0.5), w(2, 0.6, 0.7, "eh"), w(3, 0.85, 0.95, "mmm"), w(4, 2.5, 3.0)]
    cs = [cand(1, "muletilla", ["w000002"], 0.6, 0.7), cand(2, "muletilla", ["w000003"], 0.85, 0.95)]
    r = proponer(pal, candidatos=cs)
    assert len(r) == 1 and set(r[0].candidatos) == {"cand0001", "cand0002"}


def test_rango_rechazado_no_se_vuelve_a_proponer():
    pal = [w(1, 0.0, 0.5, "hola."), w(2, 2.0, 2.5, "mundo")]
    assert proponer(pal, bloqueados=[(1.0, 1.2)]) == []


def test_aire_al_principio_y_al_final():
    pal = [w(1, 3.0, 3.5), w(2, 3.6, 4.0, "fin.")]
    r = proponer(pal, clip=(0.0, 8.0))
    assert r[0].inicio_s == 0.0 and r[0].fin_s == pytest.approx(3.0 - 0.15)
    assert r[-1].inicio_s == pytest.approx(4.0 + 0.30) and r[-1].fin_s == 8.0


def test_control_negativo_nunca_invade_el_colchon_de_una_palabra_conservada():
    rnd = random.Random(2026)
    for _ in range(300):
        t, pal = 0.0, []
        for i in range(rnd.randint(2, 30)):
            t += rnd.choice([0.05, 0.2, 0.35, 0.8, 1.5, 2.5])
            d = rnd.uniform(0.1, 0.6)
            pal.append(w(i, round(t, 3), round(t + d, 3), rnd.choice(["hola", "fin.", "sí?"])))
            t += d
        for estilo in ESTILOS:
            for r in proponer(pal, estilo, clip=(0.0, t + 1)):
                for x in pal:
                    assert not (r.inicio_s < x["fin_s"] + 0.08 - 1e-9 and x["inicio_s"] - 0.04 + 1e-9 < r.fin_s)


def test_resumen():
    pal = [w(1, 0.0, 0.5, "hola."), w(2, 2.0, 2.5, "mundo")]
    r = proponer(pal)
    s = propuesta.resumen(r, 10.0)
    assert s["por_categoria"] == {"silencio": 1} and 0 < s["porcentaje_quitado"] < 20


def test_muletilla_pegada_a_la_siguiente_da_la_respiracion_a_la_cola():
    pal = [w(1, 0.0, 0.5, "piel."), w(2, 1.3, 1.6, "este,"), w(3, 1.66, 1.9, "eh,"), w(4, 1.96, 2.2, "lo")]
    cs = [cand(1, "muletilla", ["w000002"], 1.3, 1.6), cand(2, "muletilla", ["w000003"], 1.66, 1.9)]
    r = proponer(pal, "premium", candidatos=cs)
    assert len(r) == 1 and r[0].respiracion_s == pytest.approx(0.65)
    assert r[0].inicio_s <= 1.3 and r[0].fin_s >= 1.9


def test_palabra_que_el_usuario_ya_quito_cuenta_como_quitada():
    # «piel.» [pausa] «Este,» (quitado por el usuario) [hueco] «eh,» (muletilla) [hueco] «lo»: una sola respiración.
    pal = [w(1, 2.6, 2.93, "piel."), w(2, 3.755, 4.19, "Este,"), w(3, 4.456, 4.62, "eh,"), w(4, 4.857, 4.95, "lo")]
    r = proponer(pal, "youtube", candidatos=[cand(1, "muletilla", ["w000003"], 4.456, 4.62)],
                 aprobados=[(3.755, 4.19)])
    assert len(r) == 1
    assert r[0].inicio_s < 3.755 and r[0].fin_s > 4.62          # cruza el corte del usuario (quien llama lo resta)
    assert r[0].respiracion_s == pytest.approx(0.36, abs=1e-6)   # la del estilo, tras fin de frase


def test_control_negativo_sin_el_corte_del_usuario_la_palabra_se_conserva():
    pal = [w(1, 2.6, 2.93, "piel."), w(2, 3.755, 4.19, "Este,"), w(3, 4.456, 4.62, "eh,"), w(4, 4.857, 4.95, "lo")]
    r = proponer(pal, "youtube", candidatos=[cand(1, "muletilla", ["w000003"], 4.456, 4.62)])
    assert all(not (x.inicio_s < 4.19 and 3.755 < x.fin_s) for x in r)  # «Este,» no se toca


def test_isla_corta_junto_a_un_corte_aprobado_se_pega():
    # El usuario quitó [0,52, 0,60] justo tras «hola.»: entre su corte y el rango de la pausa quedaría una isla de
    # 0,03 s sin palabras; el rango se estira hasta tocar su corte.
    pal = [w(1, 0.0, 0.5, "hola."), w(2, 2.5, 3.0, "mundo")]
    sin = proponer(pal)[0]
    assert sin.inicio_s > 0.60
    r = proponer(pal, aprobados=[(0.52, 0.60)])
    assert len(r) == 1 and r[0].inicio_s == pytest.approx(0.60) and r[0].fin_s == pytest.approx(sin.fin_s)


def test_control_negativo_isla_con_palabras_no_se_pega():
    pal = [w(1, 0.0, 0.5, "hola."), w(2, 0.62, 0.7, "sí"), w(3, 2.5, 3.0, "mundo")]
    r = proponer(pal, aprobados=[(0.52, 0.60)])
    assert all(x.inicio_s > 0.7 for x in r)  # «sí» se conserva: no hay pegado a través de una palabra


def test_voz_sin_transcribir_no_se_corta_como_silencio():
    # caso real (Iteria video 02): entre «tiempo» y «prácticamente» había «que se dan… que» sin escribir
    ws = [w(1, 70.0, 71.54, "tiempo"), w(2, 72.87, 73.61, "prácticamente")]
    voz = [{"tipo": "sonido_no_transcrito", "inicio_s": 71.6, "fin_s": 72.8, "energia_db": -20.0}]
    assert proponer(ws, regiones=voz, clip=(69.9, 73.7)) == []
    # control negativo: el mismo hueco SIN voz sí se propone como silencio
    assert len(proponer(ws, clip=(69.9, 73.7))) == 1
    assert propuesta.voz_sin_transcribir(voz) == voz

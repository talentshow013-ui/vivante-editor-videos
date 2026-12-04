"""Brief (US1): campos que faltan, lo inferido a la vista, avisos y huella."""

import copy

import pytest

from evp.direccion import brief
from evp.errores import ErrorValidacion


def c(valor, estado="confirmado", origen=None):
    d = {"valor": valor, "estado": estado}
    if origen:
        d["origen"] = origen
    return d


def datos(**cambios):
    campos = {
        "objetivo": c("Conseguir valoraciones para el tratamiento facial"),
        "nicho": c("clinica_estetica", "inferido"),
        "plataformas": c(["reels", "tiktok"]),
        "formatos": c(["9:16"]),
        "duracion_s": c(30),
        "publico": c("Mujeres de 30 a 50 años en Barranquilla"),
        "mensaje_clave": c("Piel sana con criterio médico"),
        "cta": c("Agenda tu valoración", "inferido"),
        "beats": c([{"inicio_s": 0, "fin_s": 3, "nombre": "gancho"},
                    {"inicio_s": 3, "fin_s": 25, "nombre": "prueba", "descripcion": "la doctora explica"},
                    {"inicio_s": 25, "fin_s": 30, "nombre": "cta"}]),
    }
    campos.update(cambios)
    return {"campos": {k: v for k, v in campos.items() if v is not None}}


def test_control_negativo_brief_sin_duracion_ni_plataformas_lista_lo_que_falta(proyecto_transcrito):
    with pytest.raises(ErrorValidacion) as e:
        brief.guardar(proyecto_transcrito, datos(duracion_s=None, plataformas=None))
    assert e.value.codigo == "BRIEF_INCOMPLETO"
    assert "duración objetivo" in e.value.mensaje_es and "plataformas" in e.value.mensaje_es


def test_inferidos_quedan_pendientes_y_son_decision_del_agente(proyecto_transcrito):
    r = brief.guardar(proyecto_transcrito, datos())
    assert set(r["pendientes"]) == {"nicho", "cta"}
    d = brief.decisiones(r["brief"])
    assert any(x.startswith("nicho:") and "pendiente de confirmar" in x for x in d["decidi_yo"])
    assert any(x.startswith("objetivo:") for x in d["pediste"])
    r = brief.confirmar(proyecto_transcrito, ["nicho", "cta"])
    assert r["pendientes"] == []
    # confirmado por el usuario, pero sigue siendo algo que decidió el agente
    assert brief.cargar(proyecto_transcrito)["campos"]["nicho"]["origen"] == "agente"


def test_volver_a_guardar_conserva_el_origen_del_agente(proyecto_transcrito):
    brief.guardar(proyecto_transcrito, datos())
    brief.guardar(proyecto_transcrito, datos(nicho=c("clinica_estetica")))  # ya confirmado, mismo valor
    assert brief.cargar(proyecto_transcrito)["campos"]["nicho"]["origen"] == "agente"


def test_huella_cambia_con_los_valores_y_no_con_la_confirmacion(proyecto_transcrito):
    h1 = brief.guardar(proyecto_transcrito, datos())["brief"]["huella"]
    brief.confirmar(proyecto_transcrito, ["nicho"])
    assert brief.huella(brief.cargar(proyecto_transcrito)) == h1
    h2 = brief.guardar(proyecto_transcrito, datos(duracion_s=c(28)))["brief"]["huella"]
    assert h2 != h1


@pytest.mark.parametrize("beats", [
    [{"inicio_s": 0, "fin_s": 5, "nombre": "a"}, {"inicio_s": 4, "fin_s": 8, "nombre": "b"}],   # solape
    [{"inicio_s": 0, "fin_s": 40, "nombre": "larguísimo"}],                                     # pasa la duración
    [{"inicio_s": 3, "fin_s": 2, "nombre": "al revés"}],
])
def test_control_negativo_beats_invalidos(proyecto_transcrito, beats):
    with pytest.raises(ErrorValidacion) as e:
        brief.guardar(proyecto_transcrito, datos(beats=c(beats)))
    assert e.value.codigo in ("BEATS_INVALIDOS", "BRIEF_INVALIDO")


def test_otra_moneda_o_pais_se_acepta_con_aviso(proyecto_transcrito):
    r = brief.guardar(proyecto_transcrito, datos(moneda=c("USD"), pais=c("MX")))
    assert any(a["codigo"] == "FUERA_DE_JURISDICCION" for a in r["avisos"])


def test_formato_que_no_sirve_a_la_plataforma_avisa(proyecto_transcrito):
    r = brief.guardar(proyecto_transcrito, datos(formatos=c(["16:9"])))
    assert any(a["codigo"] == "FORMATO_PLATAFORMA" for a in r["avisos"])


def test_control_negativo_campo_desconocido_o_inferido_del_usuario(proyecto_transcrito):
    d = datos()
    d["campos"]["presupuesto"] = c(100)
    with pytest.raises(ErrorValidacion):
        brief.guardar(proyecto_transcrito, d)
    d = datos(cta=c("Agenda", "inferido", "usuario"))
    with pytest.raises(ErrorValidacion):
        brief.guardar(proyecto_transcrito, d)


def test_control_negativo_texto_con_control_bidi(proyecto_transcrito):
    d = copy.deepcopy(datos())
    d["campos"]["objetivo"] = c("Valoración ‮gratis‬ ya")
    with pytest.raises(ErrorValidacion):
        brief.guardar(proyecto_transcrito, d)

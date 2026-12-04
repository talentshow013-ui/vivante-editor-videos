"""Plantillas por nicho (US1): catálogo válido, borrador del brief todo inferido y storyboard con sugerencias."""

import json
from pathlib import Path

import pytest
from test_brief import c
from test_chequeos import evaluar as evaluar_ctx

from evp.direccion import brief, puertas, storyboard
from evp.errores import ErrorValidacion
from evp.plantillas import aplicar, catalogo


def test_once_plantillas_de_los_cuatro_nichos_cubren_su_duracion():
    assert len(catalogo.PLANTILLAS) == 11                                            # SC-604
    assert {p.nicho for p in catalogo.PLANTILLAS.values()} == {"inmobiliario", "clinica_estetica",
                                                               "clinica_medica", "cine_marca"}
    for p in catalogo.PLANTILLAS.values():
        assert p.beats[0].inicio_s == 0 and p.beats[-1].fin_s == p.duracion_s
        assert all(b.grafico is None or len(b.grafico.motivo) >= 3 for b in p.beats)   # todo gráfico con motivo
        assert p.fuente.startswith("conocimiento/04")


def test_control_negativo_beats_con_hueco_no_valida():
    d = dict(catalogo.DATOS[0])
    d["beats"] = [dict(b) for b in d["beats"]]
    d["beats"][1]["inicio_s"] = 2.0   # hueco entre 1,5 y 2
    with pytest.raises(ValueError):
        catalogo.Plantilla.model_validate(d)


def test_aplicar_deja_todo_inferido_y_dice_lo_que_falta(proyecto_transcrito):
    r = aplicar.aplicar(proyecto_transcrito, "estetica.explicativo")
    campos = json.loads(Path(r["borrador"]).read_text(encoding="utf-8"))["campos"]
    assert all(x["estado"] == "inferido" and x["origen"] == "agente" for x in campos.values())
    assert campos["duracion_s"]["valor"] == 60 and campos["formatos"]["valor"] == ["9:16"]
    assert [b["nombre"] for b in campos["beats"]["valor"]][:2] == ["gancho", "credencial"]
    assert set(r["faltan_preguntar"]) == {"objetivo", "público", "mensaje clave"}
    assert not r["_advertencias"]                                   # mismo nicho que el cliente (clínica estética)


def test_otro_nicho_avisa(proyecto_transcrito):
    r = aplicar.aplicar(proyecto_transcrito, "inmobiliario.preventa")
    assert r["_advertencias"][0]["codigo"] == "PLANTILLA_DE_OTRO_NICHO"


def _completar_y_guardar(ref, borrador):
    d = json.loads(Path(borrador).read_text(encoding="utf-8"))
    d["campos"].update(objetivo=c("Valoraciones para el tratamiento"), publico=c("Adultos en Barranquilla"),
                       mensaje_clave=c("Piel sana con criterio médico"))
    return brief.guardar(ref, d)


def test_no_pisa_lo_confirmado_salvo_reemplazar(proyecto_transcrito):
    ref = proyecto_transcrito
    _completar_y_guardar(ref, aplicar.aplicar(ref, "estetica.explicativo")["borrador"])
    brief.confirmar(ref, ["cta"])
    b = brief.cargar(ref)
    b["campos"]["cta"]["valor"] = "Escríbenos por WhatsApp"
    brief.guardar(ref, {"campos": b["campos"]})
    r = aplicar.aplicar(ref, "estetica.testimonio")
    assert "cta" in r["respetados"]
    campos = json.loads(Path(r["borrador"]).read_text(encoding="utf-8"))["campos"]
    assert campos["cta"]["valor"] == "Escríbenos por WhatsApp" and campos["duracion_s"]["valor"] == 75
    r = aplicar.aplicar(ref, "estetica.testimonio", reemplazar=True)
    assert json.loads(Path(r["borrador"]).read_text(encoding="utf-8"))["campos"]["cta"]["estado"] == "inferido"


def test_control_negativo_plantilla_inexistente(proyecto_transcrito):
    with pytest.raises(ErrorValidacion) as e:
        aplicar.aplicar(proyecto_transcrito, "estetica.no_existe")
    assert e.value.codigo == "PLANTILLA_NO_EXISTE"
    d = {"campos": {**json.loads(Path(aplicar.aplicar(proyecto_transcrito, "estetica.explicativo")["borrador"])
                                 .read_text(encoding="utf-8"))["campos"]}}
    d["campos"]["plantilla"] = c("estetica.inventada")
    d["campos"].update(objetivo=c("Objetivo x"), publico=c("Público"), mensaje_clave=c("Mensaje"))
    with pytest.raises(ErrorValidacion):
        brief.guardar(proyecto_transcrito, d)


def test_storyboard_trae_las_sugerencias_de_la_plantilla(proyecto_transcrito):
    ref = proyecto_transcrito
    _completar_y_guardar(ref, aplicar.aplicar(ref, "estetica.explicativo")["borrador"])
    brief.confirmar(ref, list(brief.cargar(ref)["campos"]))
    puertas.aprobar(ref, "brief", "sí, dale con esa plantilla")
    sb = storyboard.esqueleto(ref)["storyboard"]
    credencial = next(b for b in sb["bloques"] if b["beat"] == "credencial")
    assert credencial["grafico"]["tipo"] == "rotulo" and "Ley 23" in credencial["grafico"]["motivo"]
    assert "B-roll" in next(b for b in sb["bloques"] if b["beat"] == "punto 1")["imagen"]
    assert any("Pueden variar" in n for n in sb["bloques"][-1]["legal"])            # nota del nicho sumada
    storyboard.guardar(ref, sb)


def test_ritmo_de_la_plantilla_informativo():
    ok = next(x for x in evaluar_ctx(ritmo={"plantilla": "x", "asl_s": 2.0, "rango": [1.5, 2.5]})["chequeos"]
              if x["id"] == "ritmo_plantilla")
    assert ok["resultado"] == "pasa" and not ok["obligatorio"]
    r = evaluar_ctx(ritmo={"plantilla": "x", "asl_s": 6.0, "rango": [1.5, 2.5]})
    assert next(x for x in r["chequeos"] if x["id"] == "ritmo_plantilla")["resultado"] == "falla"
    assert "ritmo_plantilla" not in r["motivos"]

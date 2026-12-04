"""Storyboard (US2): esqueleto desde los beats, validación y página local sin red."""

import copy
import re

import pytest
from test_puertas import _brief_confirmado

from evp.direccion import puertas, storyboard
from evp.errores import ErrorValidacion


@pytest.fixture
def con_brief(proyecto_transcrito):
    _brief_confirmado(proyecto_transcrito)
    puertas.aprobar(proyecto_transcrito, "brief", "sí, dale")
    return proyecto_transcrito


def test_esqueleto_sale_de_los_beats_y_lleva_las_notas_legales_del_nicho(con_brief):
    sb = storyboard.esqueleto(con_brief)["storyboard"]
    assert [b["beat"] for b in sb["bloques"]] == ["gancho", "prueba", "cta"]
    assert sb["bloques"][0]["inicio_s"] == 0 and sb["bloques"][-1]["fin_s"] == 30
    assert any("Pueden variar" in n for n in sb["bloques"][-1]["legal"])  # clínica estética
    assert storyboard.guardar(con_brief, sb)["huella"]


def _mal(sb, f):
    sb = copy.deepcopy(sb)
    f(sb["bloques"])
    return sb


@pytest.mark.parametrize("romper,codigo", [
    (lambda b: b[1].update(inicio_s=2.0), "BLOQUES_SOLAPADOS"),
    (lambda b: b[1].update(inicio_s=4.5), "HUECO_EN_STORYBOARD"),
    (lambda b: b[-1].update(fin_s=40.0), "DURACION_FUERA_DEL_BRIEF"),
    (lambda b: b[0].update(grafico={"tipo": "rotulo", "texto": "Dra. X"}), "GRAFICO_SIN_MOTIVO"),
    (lambda b: b[0].update(toma={"medio_id": "e" * 64, "tiempo_s": 1.0}), "TOMA_NO_EXISTE"),
])
def test_control_negativo_storyboard_invalido(con_brief, romper, codigo):
    sb = storyboard.esqueleto(con_brief)["storyboard"]
    with pytest.raises(ErrorValidacion) as e:
        storyboard.guardar(con_brief, _mal(sb, romper))
    assert e.value.codigo == codigo


def test_duracion_dentro_del_diez_por_ciento_se_acepta(con_brief):
    sb = storyboard.esqueleto(con_brief)["storyboard"]
    storyboard.guardar(con_brief, _mal(sb, lambda b: b[-1].update(fin_s=32.5)))


def test_control_negativo_storyboard_de_otro_brief(con_brief):
    sb = storyboard.esqueleto(con_brief)["storyboard"]
    sb["brief_huella"] = "f" * 64
    with pytest.raises(ErrorValidacion) as e:
        storyboard.guardar(con_brief, sb)
    assert e.value.codigo == "STORYBOARD_DE_OTRO_BRIEF"


def test_pagina_sin_red_sin_scripts_y_texto_escapado(con_brief):
    sb = storyboard.esqueleto(con_brief)["storyboard"]
    sb["bloques"][0]["imagen"] = '<img src=x onerror=alert(1)> plano medio'
    h = storyboard.construir_pagina(storyboard.validar(con_brief, sb), "Storyboard — prueba", {})
    assert "<script" not in h and "<img src=x" not in h
    assert not re.search(r"(src|href)\s*=\s*[\"']?https?:", h)
    csp = re.search(r'Content-Security-Policy" content="([^"]+)"', h).group(1)
    assert "default-src 'none'" in csp and "img-src data:" in csp and "script-src" not in csp

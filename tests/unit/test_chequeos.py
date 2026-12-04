"""Cada chequeo obligatorio (contracts/informes.md) en caso «pasa» y con su control negativo."""

import copy

import pytest

from evp.verificacion import chequeos

BASE = {
    "tecnico": {"ancho": 1080, "alto": 1920, "fps": "30000/1001", "codec": "h264", "pix_fmt": "yuv420p",
                "color": {"primarios": "bt709", "transferencia": "bt709", "matriz": "bt709", "rango": "tv"},
                "duracion_s": 58.4, "audio": {"codec": "aac", "canales": 2, "frecuencia_hz": 48000}},
    "loudness": {"integrado_lufs": -14.2, "true_peak_dbtp": -1.4, "lra": 6.1, "objetivo": {"I": -14.0, "TP": -1.0}},
    "sincronia": {"desfase_s": 0.004, "limite_s": 0.0334},
    "clics": {"revisados": 7, "fallidos": []},
    "cortes_fuera_de_palabras": True,
    "aislamiento_sin_red": True,
    "medios_huella_vigente": True,
    "consentimiento": "no_aplica",
}


def evaluar(**cambios):
    ctx = copy.deepcopy(BASE)
    for ruta, valor in cambios.items():
        d = ctx
        partes = ruta.split("__")
        for p in partes[:-1]:
            d = d[p]
        d[partes[-1]] = valor
    return chequeos.evaluar(ctx)


def resultado(res, id_):
    return next(c for c in res["chequeos"] if c["id"] == id_)["resultado"]


def test_todo_pasa_es_entregable():
    r = evaluar()
    assert r["veredicto"] == "entregable" and r["motivos"] == []
    assert resultado(r, "consentimiento_vigente") == "no_aplica"
    assert {c["id"] for c in r["chequeos"]} == set(chequeos.CATALOGO)


@pytest.mark.parametrize("cambio,id_", [
    ({"loudness__true_peak_dbtp": -0.5}, "true_peak"),
    ({"loudness__integrado_lufs": -16.5}, "loudness_integrado"),
    ({"tecnico__color__primarios": "bt470bg"}, "etiquetas_color_bt709"),
    ({"tecnico__color__rango": "pc"}, "etiquetas_color_bt709"),
    ({"tecnico__audio__frecuencia_hz": 44100}, "frecuencia_48k"),
    ({"sincronia__desfase_s": 0.0667}, "sincronia_av"),
    ({"clics__fallidos": [12.5]}, "sin_clics_en_cortes"),
    ({"cortes_fuera_de_palabras": False}, "cortes_fuera_de_palabras"),
    ({"aislamiento_sin_red": False}, "aislamiento_sin_red"),
    ({"medios_huella_vigente": False}, "medios_huella_vigente"),
    ({"consentimiento": "vencido"}, "consentimiento_vigente"),
])
def test_control_negativo_cada_chequeo_obligatorio(cambio, id_):
    r = evaluar(**cambio)
    assert resultado(r, id_) == "falla"
    assert r["veredicto"] == "no_entregable"
    assert id_ in r["motivos"]


def test_consentimiento_vigente_pasa():
    assert resultado(evaluar(consentimiento="vigente"), "consentimiento_vigente") == "pasa"


def test_fase2_no_aplica_sin_room_tone_ni_musica():
    r = evaluar()
    for id_ in ("sin_huecos_room_tone", "sin_bombeo", "licencia_musica", "final_musica", "porcentaje_split"):
        assert resultado(r, id_) == "no_aplica"


@pytest.mark.parametrize("extra,id_", [
    ({"huecos": {"aplica": True, "fallidos": [3.2], "piso_dbfs": -60}}, "sin_huecos_room_tone"),
    ({"bombeo": {"aplica": True, "bombeos": [12.4]}}, "sin_bombeo"),
    ({"licencia_musica": "sin_licencia"}, "licencia_musica"),
    ({"licencia_musica": "vencida"}, "licencia_musica"),
])
def test_control_negativo_chequeos_obligatorios_fase2(extra, id_):
    ctx = copy.deepcopy(BASE)
    ctx.update(extra)
    r = chequeos.evaluar(ctx)
    assert resultado(r, id_) == "falla" and r["veredicto"] == "no_entregable" and id_ in r["motivos"]


def test_informativos_fallan_sin_bloquear_la_entrega():
    ctx = copy.deepcopy(BASE)
    ctx["split"] = {"aplica": True, "porcentaje": 5}
    ctx["final_musica"] = {"aplica": True, "desfase_s": 0.5, "limite_s": 0.0334}
    r = chequeos.evaluar(ctx)
    assert resultado(r, "porcentaje_split") == "falla" and resultado(r, "final_musica") == "falla"
    assert r["veredicto"] == "entregable"


def test_duracion_lejos_del_brief_avisa_sin_bloquear():
    assert resultado(evaluar(), "duracion_brief") == "no_aplica"
    r = evaluar(brief={"objetivo_s": 30.0, "final_s": 31.5})
    assert resultado(r, "duracion_brief") == "pasa"
    r = evaluar(brief={"objetivo_s": 30.0, "final_s": 45.0})   # +50 %: avisa (informativo)
    assert resultado(r, "duracion_brief") == "falla" and r["veredicto"] == "entregable"

import pytest

from evp.errores import ErrorValidacion
from evp.proyecto.perfil import PerfilMarca, validar_perfil


def perfil_valido(**cambios):
    base = {
        "colores": [{"nombre": "Aurora rosa", "hex": "#E8B4B8"}, {"nombre": "Grafito", "hex": "#2B2B2B"}],
        "tipografias": [{"familia": "Inter", "rol": "texto", "licencia": "OFL"}],
        "personalidad_motion": "clinico_sereno",
        "formatos": ["9:16", "16:9"],
        "estilo_grabacion": {"camaras": ["iPhone 15 Pro"], "microfono": "solapa", "iluminacion": "ventana",
                             "tipos_toma": ["a cámara", "detalle"], "notas": "graban en consultorio"},
    }
    base.update(cambios)
    return base


def test_perfil_completo_valido():
    p = validar_perfil(perfil_valido())
    assert p.idioma == "es-CO" and p.moneda == "COP"
    assert p.destinos_loudness["redes"].I == -14


def test_sin_tipografias_usa_inter_por_defecto():
    p = validar_perfil(perfil_valido(tipografias=[]))
    assert p.tipografias[0].familia == "Inter" and p.tipografias[0].licencia == "OFL"


@pytest.mark.parametrize("familia", ["SF Pro Display", "sf pro text", "SF Compact Rounded",
                                     "New York Small", "system-ui", "-apple-system",
                                     "BlinkMacSystemFont", ".SF NS"])
def test_control_negativo_tipografias_prohibidas(familia):
    with pytest.raises(ErrorValidacion) as e:
        validar_perfil(perfil_valido(tipografias=[{"familia": familia, "rol": "titulos", "licencia": "otra",
                                                   "prueba_licencia": "x"}]))
    assert e.value.codigo == "TIPOGRAFIA_NO_PERMITIDA"
    assert "Inter" in e.value.mensaje_es


@pytest.mark.parametrize("licencia", ["comercial_video", "otra"])
def test_control_negativo_licencia_sin_prueba(licencia):
    with pytest.raises(ErrorValidacion) as e:
        validar_perfil(perfil_valido(tipografias=[{"familia": "Canela", "rol": "titulos", "licencia": licencia}]))
    assert e.value.codigo == "LICENCIA_SIN_PRUEBA"


def test_licencia_comercial_con_prueba_valida():
    p = validar_perfil(perfil_valido(tipografias=[{"familia": "Canela", "rol": "titulos",
                                                   "licencia": "comercial_video",
                                                   "prueba_licencia": "03-marca/licencias/canela.pdf"}]))
    assert p.tipografias[0].familia == "Canela"


@pytest.mark.parametrize("hexa", ["E8B4B8", "#E8B4B", "#GGGGGG", "rosa"])
def test_control_negativo_hex_invalido(hexa):
    with pytest.raises(ErrorValidacion):
        validar_perfil(perfil_valido(colores=[{"nombre": "x", "hex": hexa}]))


def test_control_negativo_formatos_vacio():
    with pytest.raises(ErrorValidacion):
        validar_perfil(perfil_valido(formatos=[]))


def test_control_negativo_personalidad_fuera_de_catalogo():
    with pytest.raises(ErrorValidacion):
        validar_perfil(perfil_valido(personalidad_motion="neon_futurista"))


def test_modelo_es_pydantic():
    assert PerfilMarca.model_json_schema()["properties"]["moneda"]["default"] == "COP"


def test_sf_solo_con_excepcion_escrita_adr_0007():
    """Iteria (2026-10-04): el usuario aceptó el riesgo de SF para sus videos propios. Sin los 3 campos sigue vetada."""
    base = {"personalidad_motion": "social_premium", "formatos": ["9:16"]}
    sf = {"familia": "SF Pro", "rol": "subtitulos", "licencia": "otra"}
    for falta in ({}, {"prueba_licencia": "ADR-0007"}, {"excepcion_adr": "ADR-0007"}):
        with pytest.raises(ErrorValidacion):
            validar_perfil({**base, "tipografias": [{**sf, **falta}]})
    ok = validar_perfil({**base, "tipografias": [{**sf, "prueba_licencia": "docs/adr/0007 — riesgo aceptado",
                                                    "excepcion_adr": "ADR-0007", "peso": 500,
                                                    "tracking_em": -0.02}]})
    assert ok.tipografias[0].peso == 500
    with pytest.raises(ErrorValidacion):                                    # la licencia tiene que ser «otra»
        validar_perfil({**base, "tipografias": [{**sf, "licencia": "OFL", "prueba_licencia": "x",
                                                 "excepcion_adr": "ADR-0007"}]})

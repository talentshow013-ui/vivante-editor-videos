"""Lecciones aprendidas (US5): por cliente y globales, nunca con datos personales."""

import pytest

from evp.direccion import lecciones
from evp.errores import ErrorValidacion
from evp.proyecto import clientes


@pytest.fixture
def cliente(evp_home_temporal, carpeta_drive_falsa):
    return clientes.crear_cliente("Clínica Lección", "clinica_medica", carpeta_drive_falsa).id


def test_registrar_y_listar_por_cliente_y_globales(cliente):
    lecciones.registrar(cliente, "Los subtítulos tapaban el rótulo", "Rótulo muy abajo en 9:16",
                        "Subir el rótulo sobre la zona de subtítulos", "motion")
    lecciones.registrar(None, "La música tapaba la voz", "Ducking corto", "Ducking de 14 dB", "audio")
    todas = lecciones.listar(cliente)
    assert [x["alcance"] for x in todas] == [cliente, "global"]
    assert [x["id"] for x in lecciones.listar(cliente, "motion")] == ["l0001"]
    assert lecciones.listar(None) == [x for x in todas if x["alcance"] == "global"]


@pytest.mark.parametrize("texto", [
    "El cliente escribió a ana.perez@clinica.co",
    "Llamar al 300 123 4567 antes de entregar",
    "Su WhatsApp +57 315 555 0101",
    "Paciente con CC 1.020.345.678",
    "cédula 52345678 en pantalla",
    "Ver https://drive.google.com/file?id=abc&token=xyz",
])
def test_control_negativo_datos_personales_se_rechazan(cliente, texto):
    with pytest.raises(ErrorValidacion) as e:
        lecciones.registrar(cliente, texto, "Causa cualquiera", "Solución cualquiera")
    assert e.value.codigo == "LECCION_CON_DATOS_PERSONALES"


@pytest.mark.parametrize("texto", ["Precio $1.850.000 se leía mal en 9:16", "Loudness a -14 LUFS y TP -1 dBTP",
                                   "Corte en el cuadro 1234 de 30 fps", "Hold de 2,5 s tras el reveal"])
def test_texto_de_oficio_no_es_dato_personal(cliente, texto):
    assert lecciones.datos_personales(texto) == []


def test_control_negativo_leccion_sin_causa(cliente):
    with pytest.raises(ErrorValidacion) as e:
        lecciones.registrar(cliente, "Algo pasó con el audio", "", "Arreglarlo")
    assert e.value.codigo == "LECCION_INCOMPLETA"

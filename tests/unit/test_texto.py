import unicodedata

import pytest

from evp.transcripcion import texto


def test_nfc_compone_la_enie():
    descompuesta = unicodedata.normalize("NFD", "piña")
    assert descompuesta != "piña"
    assert texto.nfc(descompuesta) == "piña"


def test_para_comparar_no_altera_el_original():
    original = "¿Qué PASÓ con la consulta?"
    comparable = texto.para_comparar(original)
    assert comparable == "que paso con la consulta"
    assert original == "¿Qué PASÓ con la consulta?"


@pytest.mark.parametrize("n,esperado", [
    (0, "cero"), (1, "uno"), (15, "quince"), (21, "veintiuno"), (30, "treinta"), (45, "cuarenta y cinco"),
    (100, "cien"), (101, "ciento uno"), (500, "quinientos"), (1000, "mil"), (2026, "dos mil veintiséis"),
    (1850000, "un millón ochocientos cincuenta mil"), (999999, "novecientos noventa y nueve mil novecientos noventa y nueve"),
])
def test_numeros_a_palabras(n, esperado):
    assert texto.numero_a_palabras(n) == esperado


def test_expandir_numeros_en_frase_y_decimales_con_coma():
    assert texto.expandir_numeros("dura 30 minutos") == "dura treinta minutos"
    assert texto.expandir_numeros("2,5 mililitros") == "dos coma cinco mililitros"
    assert texto.expandir_numeros("$1.850.000") == "un millón ochocientos cincuenta mil pesos"


def test_tokenizar_conserva_signos():
    assert texto.tokenizar("¿Sí?  ¡Claro!") == ["¿Sí?", "¡Claro!"]


def test_control_negativo_bidi_rechazado():
    with pytest.raises(ValueError):
        texto.nfc("texto‮gnilgnahc")

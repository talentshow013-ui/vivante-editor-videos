"""Guion → texto para leer en voz alta (FR-704)."""

import pytest

from evp.voz import texto as tx


@pytest.mark.parametrize("n,esperado", [
    (0, "cero"), (1, "uno"), (15, "quince"), (16, "dieciséis"), (21, "veintiuno"), (22, "veintidós"),
    (31, "treinta y uno"), (100, "cien"), (101, "ciento uno"), (115, "ciento quince"), (500, "quinientos"),
    (999, "novecientos noventa y nueve"), (1000, "mil"), (1001, "mil uno"), (2026, "dos mil veintiséis"),
    (21000, "veintiún mil"), (100000, "cien mil"), (1_000_000, "un millón"), (2_000_000, "dos millones"),
    (1_850_000, "un millón ochocientos cincuenta mil"), (21_000_000, "veintiún millones"),
    (1_000_000_000, "mil millones"), (2_500_000_000, "dos mil quinientos millones"),
])
def test_numeros(n, esperado):
    assert tx.numero_a_letras(n) == esperado


@pytest.mark.parametrize("entrada,esperado", [
    ("La valoración cuesta $1.850.000.", "La valoración cuesta un millón ochocientos cincuenta mil pesos."),
    ("Desde $2.000.000 COP", "Desde dos millones de pesos"),
    ("Cuota de $450 mil", "Cuota de cuatrocientos cincuenta mil pesos"),
    ("Desde $2,5 millones", "Desde dos coma cinco millones de pesos"),
    ("Precio: 21.000 pesos", "Precio: veintiún mil pesos"),
    ("Un 30 % de descuento", "Un treinta por ciento de descuento"),
    ("Mejora del 2,5%", "Mejora del dos coma cinco por ciento"),
    ("Abrimos a las 8:30 a. m.", "Abrimos a las ocho y treinta de la mañana"),
    ("Cita a las 7:00 p. m.", "Cita a las siete de la noche"),
    ("Apartamento de 85 m²", "Apartamento de ochenta y cinco metros cuadrados"),
    ("La Dra. Gómez, N.º 12345", "La doctora Gómez, número doce mil trescientos cuarenta y cinco"),
    ("Es el 1.º paso", "Es el primer paso"),
    ("Quedó de 3.º.", "Quedó de tercero."),
    ("Tu piel ✨ merece lo mejor 💆", "Tu piel merece lo mejor"),
])
def test_normalizar(entrada, esperado):
    assert tx.normalizar(entrada) == esperado


def test_frases_con_pausas_y_largas_partidas():
    guion = ("Hola. ¿Sabías que el ácido hialurónico ya existe en tu piel?\n\n"
             + "Es una frase muy larga, " * 20 + "fin.")
    fs = tx.frases(guion)
    assert fs[0].texto == "Hola." and fs[0].pausa == "frase"
    assert fs[1].pausa == "parrafo" and fs[-1].pausa == "parrafo"
    assert all(len(f.texto) <= tx.MAX_FRASE for f in fs)
    assert "".join(f.texto for f in fs[2:]).count("frase muy larga") == 20   # nada se pierde al partir

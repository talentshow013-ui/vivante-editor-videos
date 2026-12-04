"""Texto en español: NFC, comparación sin tildes (sin alterar el original) y números a palabras."""

from __future__ import annotations

import re
import unicodedata

from evp.modelo_base import nfc as _nfc

UNIDADES = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez",
            "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho",
            "diecinueve", "veinte", "veintiuno", "veintidós", "veintitrés", "veinticuatro",
            "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve"]
DECENAS = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta",
           9: "noventa"}
CENTENAS = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos",
            6: "seiscientos", 7: "setecientos", 8: "ochocientos", 9: "novecientos"}


def nfc(texto: str) -> str:
    return _nfc(texto)


def para_comparar(texto: str) -> str:
    """Solo para comparar: minúsculas, sin tildes ni puntuación. El texto guardado no se toca."""
    t = unicodedata.normalize("NFD", texto.casefold())
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def tokenizar(texto: str) -> list[str]:
    return texto.split()


def _menor_mil(n: int) -> str:
    if n < 30:
        return UNIDADES[n]
    if n < 100:
        d, u = divmod(n, 10)
        return DECENAS[d] + (f" y {UNIDADES[u]}" if u else "")
    if n == 100:
        return "cien"
    c, resto = divmod(n, 100)
    return CENTENAS[c] + (f" {_menor_mil(resto)}" if resto else "")


def _apocope(texto: str) -> str:
    """«uno» → «un» y «veintiuno» → «veintiún» delante de «mil»/«millón»."""
    if texto.endswith("veintiuno"):
        return texto[:-len("veintiuno")] + "veintiún"
    if texto.endswith("uno"):
        return texto[:-3] + "un"
    return texto


def numero_a_palabras(n: int) -> str:
    if n < 0:
        return "menos " + numero_a_palabras(-n)
    if n < 1000:
        return _menor_mil(n)
    if n < 1_000_000:
        miles, resto = divmod(n, 1000)
        pref = "mil" if miles == 1 else f"{_apocope(_menor_mil(miles))} mil"
        return pref + (f" {_menor_mil(resto)}" if resto else "")
    millones, resto = divmod(n, 1_000_000)
    pref = "un millón" if millones == 1 else f"{_apocope(numero_a_palabras(millones))} millones"
    return pref + (f" {numero_a_palabras(resto)}" if resto else "")


def expandir_numeros(frase: str) -> str:
    """Convierte cifras a palabras (formato colombiano: punto de miles, coma decimal)."""

    def entero(txt: str) -> int:
        return int(txt.replace(".", ""))

    frase = re.sub(r"\$\s?(\d{1,3}(?:\.\d{3})+|\d+)",
                   lambda m: f"{numero_a_palabras(entero(m.group(1)))} pesos", frase)
    frase = re.sub(r"(\d+)\s?%", lambda m: f"{numero_a_palabras(int(m.group(1)))} por ciento", frase)
    frase = re.sub(r"\b\d{1,3}(?:\.\d{3})+\b", lambda m: numero_a_palabras(entero(m.group(0))), frase)
    frase = re.sub(r"\b(\d+),(\d+)\b",
                   lambda m: f"{numero_a_palabras(int(m.group(1)))} coma {numero_a_palabras(int(m.group(2)))}",
                   frase)
    return re.sub(r"\b\d+\b", lambda m: numero_a_palabras(int(m.group(0))), frase)

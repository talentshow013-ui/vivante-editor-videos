"""Guion → texto que se lee bien en voz alta (FR-704). Español de Colombia. Función pura.

- Números en letras con apócope («veintiún mil», «un millón»), pesos COP («$1.850.000» → «un millón ochocientos
  cincuenta mil pesos»; «$2.000.000» → «dos millones de pesos»), porcentajes, decimales con coma, horas y unidades.
- Abreviaturas comunes (Dr., Dra., N.º, Cra., Av., p. ej.) y ordinales 1.º–10.º.
- Se quitan emojis y símbolos que una voz leería mal.
- Partición en frases (≤ MAX_FRASE caracteres) con el tipo de pausa que sigue: «frase» o «parrafo».
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

MAX_FRASE = 280

UNIDADES = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce",
            "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno",
            "veintidós", "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho",
            "veintinueve"]
DECENAS = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
CENTENAS = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos", 6: "seiscientos",
            7: "setecientos", 8: "ochocientos", 9: "novecientos"}
ORDINALES = {1: "primero", 2: "segundo", 3: "tercero", 4: "cuarto", 5: "quinto", 6: "sexto", 7: "séptimo",
             8: "octavo", 9: "noveno", 10: "décimo"}
ABREVIATURAS = [
    (r"\bDra\.", "doctora"), (r"\bDr\.", "doctor"), (r"\bSra\.", "señora"), (r"\bSr\.", "señor"),
    (r"\bN\.?\s?º\s?", "número "), (r"\bNo\.\s?(?=\d)", "número "), (r"\bp\.\s?ej\.", "por ejemplo"),
    (r"\betc\.", "etcétera"), (r"\bAv\.", "avenida"), (r"\bCra\.", "carrera"), (r"\bCll?\.", "calle"),
    (r"\bDpto\.", "departamento"), (r"\bUd\.", "usted"), (r"\bUds\.", "ustedes"),
]
UNIDADES_MEDIDA = [(r"(?<=\d)\s?m²|(?<=\d)\s?m2\b", " metros cuadrados"), (r"(?<=\d)\s?km\b", " kilómetros"),
                   (r"(?<=\d)\s?cm\b", " centímetros"), (r"(?<=\d)\s?mm\b", " milímetros"),
                   (r"(?<=\d)\s?kg\b", " kilos"), (r"(?<=\d)\s?mg\b", " miligramos"),
                   (r"(?<=\d)\s?ml\b", " mililitros")]


def _menor_mil(n: int, apocope: bool) -> str:
    c, r = divmod(n, 100)
    partes = []
    if c:
        partes.append("cien" if c == 1 and r == 0 else CENTENAS[c])
    if r:
        if r < 30:
            partes.append(UNIDADES[r])
        else:
            d, u = divmod(r, 10)
            partes.append(DECENAS[d] + (f" y {UNIDADES[u]}" if u else ""))
    texto = " ".join(partes)
    if apocope:
        if texto.endswith("veintiuno"):
            texto = texto[:-len("veintiuno")] + "veintiún"
        elif texto.endswith("uno"):
            texto = texto[:-3] + "un"
    return texto


def _miles(n: int, apocope: bool) -> str:
    m, r = divmod(n, 1000)
    partes = []
    if m:
        partes.append("mil" if m == 1 else _menor_mil(m, True) + " mil")
    if r:
        partes.append(_menor_mil(r, apocope))
    return " ".join(partes)


def numero_a_letras(n: int, apocope: bool = False) -> str:
    """0 ≤ |n| < 10¹⁵. `apocope`: «un»/«veintiún» delante de un sustantivo («veintiún pesos»)."""
    if n < 0:
        return "menos " + numero_a_letras(-n, apocope)
    if n == 0:
        return "cero"
    millones, resto = divmod(n, 1_000_000)
    partes = []
    if millones:
        partes.append("un millón" if millones == 1 else _miles(millones, True) + " millones")
    if resto:
        partes.append(_miles(resto, apocope))
    return " ".join(partes)


def _entero(texto: str) -> int:
    return int(texto.replace(".", "").replace(" ", ""))


def _decimal(texto: str) -> str:
    entero, _, dec = texto.partition(",")
    dec_txt = " ".join(UNIDADES[int(d)] for d in dec) if len(dec) > 2 or dec.startswith("0") \
        else numero_a_letras(int(dec))
    return f"{numero_a_letras(_entero(entero))} coma {dec_txt}"


def pesos(n: int) -> str:
    if n == 1:
        return "un peso"
    if n >= 1_000_000 and n % 1_000_000 == 0:
        return numero_a_letras(n, True) + " de pesos"
    return numero_a_letras(n, True) + " pesos"


NUM = r"\d{1,3}(?:\.\d{3})+|\d+"


def _hora(m: re.Match) -> str:
    h, mi = int(m.group(1)), int(m.group(2))
    sufijo = (m.group(3) or "").replace(" ", "").replace(".", "").lower()
    base = numero_a_letras(h if h <= 12 else h - 12) if sufijo else numero_a_letras(h)
    if h == 1 and not sufijo:
        base = "una"
    elif h in (1, 13) and sufijo:
        base = "una"
    texto = base + ("" if mi == 0 else f" y {numero_a_letras(mi)}")
    if sufijo == "am":
        texto += " de la mañana"
    elif sufijo == "pm":
        texto += " de la noche" if (h % 12) >= 7 else " de la tarde"
    return texto


def _dinero_decimal(m: re.Match) -> str:
    return f"{_decimal(m.group(1))} {m.group(2)} " + ("de pesos" if m.group(2) == "millones" else "pesos")


def _ordinal(m: re.Match) -> str:
    """«1.º paso» → «primer paso» (apócope delante de un sustantivo); «el 1.º» → «el primero»."""
    palabra = ORDINALES[int(m.group(1))]
    if m.group(2) and palabra in ("primero", "tercero"):
        palabra = palabra[:-1]
    return palabra + (m.group(2) or "")


def normalizar(texto: str) -> str:
    t = unicodedata.normalize("NFC", texto)
    t = "".join(ch for ch in t if unicodedata.category(ch)[0] != "S" or ch in "$%°º²")  # emojis y símbolos fuera
    for patron, rep in ABREVIATURAS:
        t = re.sub(patron, rep, t)
    # Dinero: $1.850.000 COP · COP 1.850.000 · $450 mil · $2,5 millones
    t = re.sub(r"\$\s?(\d+,\d+)\s?(millones|mil)\b(\s?(?:COP|pesos))?", _dinero_decimal, t)
    t = re.sub(rf"\$\s?({NUM})\s?(millones|mil)\b(\s?(?:COP|pesos))?",
               lambda m: pesos(_entero(m.group(1)) * (1_000_000 if m.group(2) == "millones" else 1000)), t)
    t = re.sub(rf"(?:\$\s?|\bCOP\s?)({NUM})(?:\s?(?:COP|pesos)\b)?", lambda m: pesos(_entero(m.group(1))), t)
    t = re.sub(rf"\b({NUM})\s?(?:COP|pesos)\b", lambda m: pesos(_entero(m.group(1))), t)
    # Horas, porcentajes, ordinales, unidades
    t = re.sub(r"\b([01]?\d|2[0-3]):([0-5]\d)(\s?[ap]\.?\s?m\.?)?", _hora, t)
    t = re.sub(r"(\d+,\d+)\s?%", lambda m: f"{_decimal(m.group(1))} por ciento", t)
    t = re.sub(rf"({NUM})\s?%", lambda m: f"{numero_a_letras(_entero(m.group(1)))} por ciento", t)
    t = re.sub(r"\b(10|[1-9])\.?\s?[ºo°](\s(?=[a-záéíóúñ]))?(?=\S|$|[,.;:])", _ordinal, t)
    t = re.sub(r"\b(10|[1-9])\.?\s?ª", lambda m: ORDINALES[int(m.group(1))][:-1] + "a", t)
    for patron, rep in UNIDADES_MEDIDA:
        t = re.sub(patron, rep, t)
    # Números restantes
    t = re.sub(r"\b\d+,\d+\b", lambda m: _decimal(m.group(0)), t)
    t = re.sub(rf"\b(?:{NUM})\b", lambda m: numero_a_letras(_entero(m.group(0))), t)
    t = t.replace("&", " y ").replace("%", " por ciento")
    return re.sub(r"[ \t]+", " ", t).strip()


@dataclass
class Frase:
    texto: str
    pausa: str    # frase | parrafo


def _partir_larga(frase: str) -> list[str]:
    if len(frase) <= MAX_FRASE:
        return [frase]
    medio = len(frase) // 2
    cortes = [m.end() for m in re.finditer(r",\s", frase)] or [m.end() for m in re.finditer(r"\s", frase)]
    corte = min(cortes, key=lambda i: abs(i - medio))
    return _partir_larga(frase[:corte].strip()) + _partir_larga(frase[corte:].strip())


def frases(guion: str) -> list[Frase]:
    """Guion normalizado → frases de ≤ MAX_FRASE caracteres; la última de cada párrafo lleva pausa larga."""
    salida: list[Frase] = []
    parrafos = [p.strip() for p in re.split(r"\n\s*\n|\n", guion) if p.strip()]
    for p in parrafos:
        partes = [x.strip() for x in re.split(r"(?<=[.!?…])\s+", normalizar(p)) if x.strip()]
        trozos = [t for x in partes for t in _partir_larga(x)]
        for i, t in enumerate(trozos):
            salida.append(Frase(t, "parrafo" if i == len(trozos) - 1 else "frase"))
    return salida

"""Subtítulos en español con estándar profesional (research R305, FR-301 a FR-305). Funciones puras.

Netflix (español): ≤ 42 caracteres por línea, ≤ 2 líneas, ≤ 17 cps, 0,83–7 s. Cortes después de la puntuación
y antes de conjunciones o preposiciones; nunca separar artículo y sustantivo ni terminar una línea en palabra
funcional. Pirámide preferida (línea de arriba ≤ línea de abajo).
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

MAX_LINEA = 42
MAX_LINEAS = 2
MAX_CPS = 17.0
MIN_S, MAX_S = 5 / 6, 7.0
COLA_S = 0.2
COLA_FINAL_S = 0.8          # el último subtítulo puede quedarse un poco más (no hay nada después)
CERRAR_HUECO_S = 0.5        # huecos menores se cierran (norma Netflix: 12 cuadros)
PAUSA_FRASE_S = 0.7
PAUSA_CORTE_S = 0.4
FUNCIONALES = frozenset(
    "el la los las lo un una unos unas de del a al en con por para sin sobre entre hacia hasta desde que y e o u "
    "ni pero si mi tu su sus mis tus se me te le les nos no muy más tan cuyo cuya ya".split())
ANTES_DE_CORTE = frozenset(
    "y e o u pero que porque cuando donde como si aunque mientras de en con por para sin sobre entre hacia hasta "
    "desde a".split())
_PUNTUACION_FINAL = re.compile(r"[.?!…]+[»\"')]*$")
_PUNTUACION = re.compile(r"[,;:.?!…]+[»\"')]*$")


_MILES_COMA = re.compile(r"(?<![\d.,])(\d{1,3})((?:,\d{3})+)(?!\d|,\d|\.\d)")


def cifras_es_co(texto: str) -> str:
    """Miles con punto, como se escribe en Colombia: «$180,000» (formato de EE. UU. que a veces da Whisper) →
    «$180.000». Solo grupos exactos de 3 cifras: «2,5» (decimal) no se toca."""
    return _MILES_COMA.sub(lambda m: m.group(1) + m.group(2).replace(",", "."), texto)


def limpio(texto: str) -> str:
    t = unicodedata.normalize("NFC", texto).lower()
    return t.strip("¿?¡!.,;:…«»\"'()[]- ")


@dataclass
class Bloque:
    palabras: list[str]
    lineas: list[str]
    inicio_s: float
    fin_s: float
    clave: int | None = None           # índice de la palabra resaltada (estilo palabra_clave)
    avisos: list[str] = field(default_factory=list)
    estilo: str = "frase"

    @property
    def caracteres(self) -> int:
        return sum(len(x) for x in self.lineas) + max(0, len(self.lineas) - 1)

    @property
    def cps(self) -> float:
        return self.caracteres / max(1e-6, self.fin_s - self.inicio_s)


def _texto(ws: list[dict]) -> str:
    return " ".join(w["texto"] for w in ws)


def frases(palabras: list[dict]) -> list[list[dict]]:
    salida, actual = [], []
    for i, w in enumerate(palabras):
        actual.append(w)
        pausa = palabras[i + 1]["inicio_s"] - w["fin_s"] if i + 1 < len(palabras) else 0.0
        if _PUNTUACION_FINAL.search(w["texto"]) or pausa >= PAUSA_FRASE_S:
            salida.append(actual)
            actual = []
    if actual:
        salida.append(actual)
    return salida


def _puntaje_corte(ws: list[dict], k: int, i: int, j: int) -> float:
    """Puntaje de cortar ANTES de ws[k] (el bloque sería ws[i:k])."""
    prev, sig = ws[k - 1], ws[k]
    p = 0.0
    if _PUNTUACION.search(prev["texto"]):
        p += 3
    if sig["inicio_s"] - prev["fin_s"] >= PAUSA_CORTE_S:
        p += 2
    if limpio(sig["texto"]) in ANTES_DE_CORTE:
        p += 1
    if limpio(prev["texto"]) in FUNCIONALES:
        p -= 5
    if prev["fin_s"] - ws[i]["inicio_s"] < MIN_S:
        p -= 2
    return p + 0.8 * (k - i) / max(1, j - i)   # a igualdad, bloques más largos (menos parpadeo)


def partir_lineas(palabras: list[str], max_linea: int = MAX_LINEA, estricto: bool = True) -> list[str] | None:
    """Dos líneas por sentido. `estricto`: la de arriba nunca termina en palabra funcional (tampoco si es UNA sola
    palabra: «la / que más tiempo te quita» dejaba una viuda arriba, revisión de la demo v3)."""
    texto = " ".join(palabras)
    if len(texto) <= max_linea:
        return [texto]
    mejor, mejor_pen = None, None
    for k in range(1, len(palabras)):
        a, b = " ".join(palabras[:k]), " ".join(palabras[k:])
        if len(a) > max_linea or len(b) > max_linea:
            continue
        if estricto and limpio(palabras[k - 1]) in FUNCIONALES:
            continue            # regla dura: la línea de arriba nunca termina en palabra funcional
        pen = abs(len(a) - len(b)) * 0.1
        if len(a) > len(b):
            pen += 1.5          # pirámide: arriba ≤ abajo
        if _PUNTUACION.search(palabras[k - 1]):
            pen -= 2
        if limpio(palabras[k]) in ANTES_DE_CORTE:
            pen -= 0.5
        if mejor_pen is None or pen < mejor_pen:
            mejor, mejor_pen = [a, b], pen
    return mejor


def _cabe(ws: list[dict], max_linea: int, max_lineas: int) -> bool:
    if ws[-1]["fin_s"] - ws[0]["inicio_s"] > MAX_S:
        return False
    textos = [w["texto"] for w in ws]
    if max_lineas == 1:
        return len(" ".join(textos)) <= max_linea
    return partir_lineas(textos, max_linea) is not None


def _bloques_de_frase(ws: list[dict], max_linea: int, max_lineas: int, max_palabras: int | None) -> list[list[dict]]:
    salida, i, n = [], 0, len(ws)
    while i < n:
        j = i + 1
        while (j < n and _cabe(ws[i:j + 1], max_linea, max_lineas)
               and (max_palabras is None or j + 1 - i <= max_palabras)):
            j += 1
        if j >= n:
            salida.append(ws[i:n])
            break
        candidatos = range(i + 1, j + 1)
        k = max(candidatos, key=lambda x: (_puntaje_corte(ws, x, i, j), x))
        salida.append(ws[i:k])
        i = k
    # un grupo final de una sola palabra se une al anterior si cabe. OJO: sacar el último ANTES de indexar; con
    # `salida[-2] = salida[-2] + salida.pop()` el pop acorta la lista y la asignación cae en otro grupo (se perdía
    # un grupo entero y otro salía duplicado).
    if len(salida) >= 2 and len(salida[-1]) == 1 and _cabe(salida[-2] + salida[-1], max_linea, max_lineas):
        ultimo = salida.pop()
        salida[-1] = salida[-1] + ultimo
    return salida


def _unir_cortos(grupos: list[list[dict]], hueco: float, max_linea: int, max_lineas: int) -> list[list[dict]]:
    """Un bloque que no alcanza MIN_S en pantalla (la siguiente palabra llega enseguida) se une a su vecino: mejor una
    línea un poco más larga que un destello ilegible. Primero con el siguiente, si no con el anterior."""
    g = [list(x) for x in grupos]
    cambio = True
    while cambio and len(g) > 1:
        cambio = False
        for i in range(len(g)):
            fin_posible = g[i + 1][0]["inicio_s"] - hueco if i + 1 < len(g) else float("inf")
            if fin_posible - g[i][0]["inicio_s"] >= MIN_S - 1e-6:
                continue
            if i + 1 < len(g) and _cabe(g[i] + g[i + 1], max_linea, max_lineas):
                g[i] = g[i] + g.pop(i + 1)
            elif i > 0 and _cabe(g[i - 1] + g[i], max_linea, max_lineas):
                g[i - 1] = g[i - 1] + g.pop(i)
            elif i + 1 < len(g):
                g[i] = g[i] + g.pop(i + 1)
            else:
                continue
            cambio = True
            break
    return g


def _clave(ws: list[dict]) -> int:
    contenido = [(len(limpio(w["texto"])), -i, i) for i, w in enumerate(ws) if limpio(w["texto"]) not in FUNCIONALES]
    return max(contenido)[2] if contenido else 0


PALABRA_MAX = 2              # estilo «palabra»: nunca más de 2 palabras en pantalla
PALABRA_MIN_S = 0.28         # una palabra que se ve menos que esto no se alcanza a leer: se junta con la siguiente
PALABRA_MAX_CARACTERES = 18
PALABRA_PAUSA_S = 0.45       # en una pausa la palabra no se queda colgada: se va 0,3 s después de decirse
PALABRA_COLA_S = 0.3


def _segmentar_palabras(ws: list[dict], fps: float) -> list[Bloque]:
    """Estilo «palabra» (reels): 1 palabra por vez, máximo 2. Se juntan dos cuando la primera es funcional («a la»,
    «de tu») o se dice tan rápido que no se leería; jamás dos que crucen un punto. Cada palabra se queda hasta que
    entra la siguiente (sin parpadeo) salvo que haya una pausa."""
    grupos: list[list[dict]] = []
    i = 0
    while i < len(ws):
        g = [ws[i]]
        if i + 1 < len(ws):
            a, b = ws[i], ws[i + 1]
            corta = (b["inicio_s"] - a["inicio_s"]) < PALABRA_MIN_S
            funcional = limpio(a["texto"]) in FUNCIONALES
            junta = len(a["texto"]) + 1 + len(b["texto"]) <= PALABRA_MAX_CARACTERES
            seguidas = b["inicio_s"] - a["fin_s"] < PALABRA_PAUSA_S and not _PUNTUACION_FINAL.search(a["texto"])
            # la palabra funcional va con la SIGUIENTE: «Hoy / en día», nunca «Hoy en / día» (video 01 de Iteria)
            b_suelta = limpio(b["texto"]) in FUNCIONALES and not funcional
            if (corta or funcional) and junta and seguidas and not b_suelta and PALABRA_MAX >= 2:
                g.append(b)
        grupos.append(g)
        i += len(g)
    bloques = []
    for n, g in enumerate(grupos):
        inicio = g[0]["inicio_s"]
        siguiente = grupos[n + 1][0]["inicio_s"] if n + 1 < len(grupos) else float("inf")
        fin_voz = g[-1]["fin_s"]
        fin = siguiente if siguiente - fin_voz < PALABRA_PAUSA_S else fin_voz + PALABRA_COLA_S
        if n + 1 == len(grupos):
            fin = fin_voz + COLA_FINAL_S
        fin = max(fin, inicio + 2 / fps)
        bloques.append(Bloque([w["id"] for w in g], [" ".join(w["texto"] for w in g)], round(inicio, 6), round(fin, 6),
                              estilo="palabra"))
    return bloques


def segmentar(palabras: list[dict], fps: float, estilo: str = "frase", max_linea: int = MAX_LINEA,
              max_lineas: int = MAX_LINEAS) -> list[Bloque]:
    """`palabras`: [{id, texto, inicio_s, fin_s}] en TIEMPO DE PROGRAMA, en orden."""
    ws = sorted((w for w in palabras if w["texto"].strip()), key=lambda w: w["inicio_s"])
    if estilo == "palabra":
        return _segmentar_palabras(ws, fps)
    hueco = 2 / fps
    if estilo == "palabra_clave":
        grupos = [g for f in frases(ws) for g in _bloques_de_frase(f, min(max_linea, 32), 1, 4)]
        grupos = _unir_cortos(grupos, hueco, max_linea, 1)
    else:
        grupos = [g for f in frases(ws) for g in _bloques_de_frase(f, max_linea, max_lineas, None)]
        grupos = _unir_cortos(grupos, hueco, max_linea, max_lineas)
    bloques: list[Bloque] = []
    for n, g in enumerate(grupos):
        textos = [w["texto"] for w in g]
        if estilo == "palabra_clave":
            lineas = [" ".join(textos)]
        else:   # un bloque unido para no parpadear puede no tener corte ideal: mejor uno flojo que salirse del cuadro
            lineas = (partir_lineas(textos, max_linea) or partir_lineas(textos, max_linea, estricto=False)
                      or [" ".join(textos)])
        inicio = g[0]["inicio_s"]
        siguiente = grupos[n + 1][0]["inicio_s"] - hueco if n + 1 < len(grupos) else float("inf")
        fin = g[-1]["fin_s"] + (COLA_S if n + 1 < len(grupos) else max(COLA_S, COLA_FINAL_S))
        if siguiente - fin < CERRAR_HUECO_S:   # Netflix: un hueco de menos de 0,5 s se cierra (más tiempo de lectura)
            fin = siguiente
        fin = min(fin, siguiente)
        if fin - inicio < MIN_S:
            fin = min(max(fin, inicio + MIN_S), siguiente)
        fin = min(fin, inicio + MAX_S)
        b = Bloque([w["id"] for w in g], lineas, round(inicio, 6), round(fin, 6),
                   _clave(g) if estilo == "palabra_clave" else None)
        if b.cps > MAX_CPS + 1e-6:
            b.avisos.append("SUBTITULO_RAPIDO")
        if fin - inicio < MIN_S - 1e-6:
            b.avisos.append("SUBTITULO_CORTO")
        bloques.append(b)
    return bloques


def _srt_tiempo(t: float) -> str:
    ms = round(t * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def a_srt(bloques: list[Bloque]) -> str:
    partes = []
    for i, b in enumerate(bloques, 1):
        partes.append(f"{i}\n{_srt_tiempo(b.inicio_s)} --> {_srt_tiempo(b.fin_s)}\n" + "\n".join(b.lineas) + "\n")
    return "\n".join(partes)

"""Candidatos de retomas y falsos arranques en español (FR-022, research R8). Nunca crea cortes."""

from __future__ import annotations

from pathlib import Path

from evp import config
from evp.transcripcion.texto import para_comparar

STOPLIST = set((Path(__file__).with_name("stoplist_es.txt")).read_text(encoding="utf-8").split())


def frases(palabras: list[dict]) -> list[list[dict]]:
    u = config.CONFIG.umbrales
    salida: list[list[dict]] = []
    actual: list[dict] = []
    for i, p in enumerate(palabras):
        actual.append(p)
        fin = p["texto"].rstrip().endswith((".", "?", "!"))
        pausa = (palabras[i + 1]["inicio_s"] - p["fin_s"]) if i + 1 < len(palabras) else 0
        if fin or pausa >= u.pausa_frase_s:
            salida.append(actual)
            actual = []
    if actual:
        salida.append(actual)
    return salida


def _tokens(frase: list[dict]) -> list[str]:
    return [t for p in frase for t in para_comparar(p["texto"]).split()]


def _texto(frase: list[dict]) -> str:
    return " ".join(p["texto"] for p in frase)


def detectar(palabras: list[dict]) -> list[dict]:
    u = config.CONFIG.umbrales
    fs = frases(palabras)
    candidatos: list[dict] = []
    marcadas: set[int] = set()
    for i, fi in enumerate(fs):
        if i in marcadas:
            continue
        ti = _tokens(fi)
        ci = {t for t in ti if t not in STOPLIST}
        dur_i = fi[-1]["fin_s"] - fi[0]["inicio_s"]
        for j in range(i + 1, min(len(fs), i + 1 + u.retoma_ventana_frases)):
            fj = fs[j]
            if fj[0]["inicio_s"] - fi[-1]["fin_s"] > u.retoma_ventana_s:
                break
            tj = _tokens(fj)
            if dur_i < u.falso_arranque_max_s and 0 < len(ti) < len(tj) and tj[:len(ti)] == ti:
                candidatos.append(_candidato("falso_arranque", fi, fj, 0.8,
                                             f"Falso arranque: «{_texto(fi)}» se retoma completo después."))
                marcadas.add(i)
                break
            cj = {t for t in tj if t not in STOPLIST}
            union = ci | cj
            inter = ci & cj
            jaccard = len(inter) / len(union) if union else 0.0
            if (jaccard >= u.retoma_jaccard and len(inter) >= 2) or (len(ti) >= 3 and ti[:3] == tj[:3]):
                candidatos.append(_candidato(
                    "retoma", fi, fj, min(0.95, 0.5 + jaccard / 2),
                    f"Retoma: «{_texto(fi)}» se repite; se conserva la última toma."))
                marcadas.add(i)
                break
    return candidatos + _repeticiones_dentro_de_frase(palabras, candidatos)


REPETICION_MAX_PALABRAS = 6
REPETICION_HUECO_S = 1.5


ESTIRADA_MIN_S = 0.9          # una palabra que dura más que esto…
ESTIRADA_S_POR_LETRA = 0.12   # …y más de 0,12 s por letra casi siempre esconde palabras que whisper no escribió


def palabras_estiradas(palabras: list[dict]) -> list[dict]:
    """Falso arranque invisible (Iteria video 01, segundo 24): whisper se comió «siempre es muy… porque para nosotros
    como empresa» y el alineador estiró «importante» a 1,33 s. Una palabra así de larga es una alarma: hay que volver a
    escuchar ese tramo antes de cortar o subtitular. Devuelve los tramos sospechosos."""
    malas = []
    for w in palabras:
        dur, letras = w["fin_s"] - w["inicio_s"], max(1, len(para_comparar(w["texto"]).replace(" ", "")))
        if dur > ESTIRADA_MIN_S and dur / letras > ESTIRADA_S_POR_LETRA:
            malas.append({"texto": w["texto"], "inicio_s": round(w["inicio_s"], 3), "fin_s": round(w["fin_s"], 3)})
    return malas


def _repeticiones_dentro_de_frase(palabras: list[dict], previos: list[dict]) -> list[dict]:
    """Una misma secuencia dicha dos veces seguidas DENTRO de una frase («si quiere mejoras, si quiere mejoras»): el
    detector por frases no la ve porque todo cuelga de comas (Iteria, video 01, 2026-10-04). Se conserva la segunda.
    Hace falta al menos una palabra con contenido: «muy muy» o «que que» son muletillas, no retomas."""
    norm = [para_comparar(p["texto"]) for p in palabras]
    ocupados = [(c["rango"]["inicio_s"], c["rango"]["fin_s"]) for c in previos]
    salida, k = [], 0
    while k < len(palabras):
        hallado = 0
        for n in range(min(REPETICION_MAX_PALABRAS, (len(palabras) - k) // 2), 1, -1):
            a, b = palabras[k:k + n], palabras[k + n:k + 2 * n]
            if norm[k:k + n] != norm[k + n:k + 2 * n] or not any(t and t not in STOPLIST for t in norm[k:k + n]):
                continue
            if b[0]["inicio_s"] - a[-1]["fin_s"] > REPETICION_HUECO_S:
                continue
            ini, fin = a[0]["inicio_s"], b[0]["inicio_s"]
            if any(x < fin and ini < y for x, y in ocupados):
                continue
            salida.append(_candidato("retoma", a, b, 0.85, f"Retoma: «{_texto(a)}» se dice dos veces seguidas; "
                                                           "se conserva la segunda."))
            hallado = n
            break
        k += hallado or 1
    return salida


def _candidato(tipo: str, descartable: list[dict], buena: list[dict], confianza: float, motivo: str) -> dict:
    return {
        "tipo": tipo,
        "rango": {"inicio_s": descartable[0]["inicio_s"], "fin_s": buena[0]["inicio_s"]},
        "conserva": {"inicio_s": buena[0]["inicio_s"], "fin_s": buena[-1]["fin_s"]},
        "palabras": [p["id"] for p in descartable],
        "confianza": round(confianza, 2), "motivo": motivo, "estado": "pendiente",
    }

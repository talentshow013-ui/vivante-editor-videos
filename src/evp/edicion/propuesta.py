"""Propuesta de corte: candidatos de la fase 1 → rangos de corte con motivo (research R201). Función pura.

No lee archivos ni toca la línea de tiempo. Trabaja hueco por hueco entre palabras CONSERVADAS:
- sin palabras quitadas en medio, un hueco largo se reduce a la respiración del estilo;
- con palabras quitadas (muletillas, toma mala, falso arranque), se quitan enteras y queda la respiración;
- las inhalaciones pegadas a la frase siguiente quedan enteras dentro o enteras fuera (FR-204);
- nunca se invade el colchón de una palabra conservada (FR-203);
- las palabras que el usuario YA quitó (cortes aprobados) cuentan como quitadas, y los rangos nuevos se pegan a esos
  cortes cuando quedaría una isla corta sin palabras (nada de «flashes» de imagen de 3 cuadros).
"""

from __future__ import annotations

from dataclasses import dataclass, field

from evp.edicion.estilos import Estilo

FIN_DE_FRASE = (".", "?", "!", "…")
CATEGORIA = {"muletilla": "muletilla", "retoma": "retoma", "falso_arranque": "falso_arranque"}
PRIORIDAD = {"retoma": 3, "falso_arranque": 2, "muletilla": 1, "silencio": 0}


@dataclass
class Rango:
    inicio_s: float
    fin_s: float
    categoria: str
    motivos: list[str]
    confianza: float
    candidatos: list[str] = field(default_factory=list)
    fin_de_frase_antes: bool = False
    respiracion_s: float | None = None

    @property
    def duracion_s(self) -> float:
        return self.fin_s - self.inicio_s

    def motivo(self) -> str:
        texto = " · ".join(dict.fromkeys(self.motivos))
        return texto[:500]


def _fmt(x: float) -> str:
    return f"{x:.2f}".replace(".", ",")


def fin_de_frase(texto: str) -> bool:
    return texto.rstrip().rstrip("»\"')").endswith(FIN_DE_FRASE)


def _quitadas(palabras: list[dict], candidatos: list[dict], e: Estilo) -> dict[str, dict]:
    """palabra_id → candidato que la quita (solo muletillas, retomas y falsos arranques con confianza)."""
    salida: dict[str, dict] = {}
    for c in sorted(candidatos, key=lambda c: -PRIORIDAD.get(CATEGORIA.get(c["tipo"], "silencio"), 0)):
        if c.get("estado", "pendiente") != "pendiente" or c["tipo"] not in CATEGORIA:
            continue
        if c["confianza"] < e.confianza_min:
            continue
        ids = list(c.get("palabras") or [])
        if c["tipo"] in ("retoma", "falso_arranque"):
            a, b = c["rango"]["inicio_s"], (c.get("conserva") or c["rango"])["inicio_s"]
            ids += [w["id"] for w in palabras if a - 1e-6 <= w["inicio_s"] and w["fin_s"] <= b + 1e-6]
        for i in ids:
            salida.setdefault(i, c)
    return salida


def _ajustar_inhalacion(ini: float, fin: float, siguiente: dict, regiones: list[dict], e: Estilo
                        ) -> tuple[float, float]:
    for r in regiones:
        if r["tipo"] != "respiracion":
            continue
        pegada = r["fin_s"] >= siguiente["inicio_s"] - 0.15
        if pegada and r["inicio_s"] < fin < r["fin_s"]:
            dur = r["fin_s"] - r["inicio_s"]
            fin = (r["inicio_s"] if dur <= e.inhalacion_max_s
                   else min(r["fin_s"], siguiente["inicio_s"] - e.colchon_antes_s))
        if r["inicio_s"] < ini < r["fin_s"]:
            ini = r["fin_s"] if r["fin_s"] <= fin - e.min_quitar_s else r["inicio_s"]
    return ini, fin


VOZ_SOLAPE_MAX_S = 0.08   # un «silencio» no puede pisar más que esto de voz que whisper no escribió
VOZ_AVISO_MIN_S = 0.5     # voz sin palabras desde este largo = volver a escuchar (tropiezo, retoma, palabra perdida)


def _cae_sobre_voz(ini: float, fin: float, regiones: list[dict]) -> bool:
    """Iteria video 02: whisper no escribió «que se dan», «van a» ni «que estamos comenzando a», y el hueco entre
    palabras parecía una pausa. El corte de «silencio» se comía el «que» bueno y dejaba «que estamos que estamos».
    Si el hueco tiene voz (región `sonido_no_transcrito`), NO es silencio: no se propone."""
    return any(r["tipo"] == "sonido_no_transcrito" and min(fin, r["fin_s"]) - max(ini, r["inicio_s"]) > VOZ_SOLAPE_MAX_S
               for r in regiones)


def voz_sin_transcribir(regiones: list[dict]) -> list[dict]:
    return [r for r in regiones if r["tipo"] == "sonido_no_transcrito" and r["fin_s"] - r["inicio_s"] >= VOZ_AVISO_MIN_S]


def proponer(palabras: list[dict], regiones: list[dict], candidatos: list[dict], e: Estilo,
             rango_clip: tuple[float, float], bloqueados: list[tuple[float, float]] = (),
             aprobados: list[tuple[float, float]] = ()) -> list[Rango]:
    """`bloqueados`: rangos que no se tocan (rechazados o propuestos por el usuario). `aprobados`: rangos de AUDIO
    ya quitados; los rangos devueltos pueden solaparlos o tocarlos (quien llama resta el corte aprobado)."""
    palabras = sorted(palabras, key=lambda w: w["inicio_s"])
    quitadas = _quitadas(palabras, candidatos, e)
    entrada, salida = rango_clip
    dentro = [w for w in palabras if w["fin_s"] > entrada and w["inicio_s"] < salida]
    del_usuario = {w["id"] for w in dentro
                   if any(a - 1e-6 <= w["inicio_s"] and w["fin_s"] <= b + 1e-6 for a, b in aprobados)}
    conservadas = [w for w in dentro if w["id"] not in quitadas and w["id"] not in del_usuario]
    rangos: list[Rango] = []
    if not conservadas:
        return []

    # Aire al principio y al final del clip.
    primera, ultima = conservadas[0], conservadas[-1]
    quitadas_inicio = [w for w in dentro if w["fin_s"] <= primera["inicio_s"] and w["id"] in quitadas]
    fin_ini = primera["inicio_s"] - max(e.pre_inicio_s, e.colchon_antes_s)
    if fin_ini - entrada >= e.min_quitar_s:
        cands = [quitadas[w["id"]] for w in quitadas_inicio]
        rangos.append(Rango(entrada, fin_ini, _categoria(cands), [*(c["motivo"] for c in cands),
                            f"Aire antes de la primera palabra reducido a {_fmt(e.pre_inicio_s)} s"],
                            _confianza(cands, 0.9), [c["id"] for c in cands if "id" in c]))
    ini_fin = ultima["fin_s"] + max(e.post_final_s, e.colchon_despues_s)
    if salida - ini_fin >= e.min_quitar_s:
        cands = [quitadas[w["id"]] for w in dentro if w["inicio_s"] >= ultima["fin_s"] and w["id"] in quitadas]
        rangos.append(Rango(ini_fin, salida, _categoria(cands), [*(c["motivo"] for c in cands),
                            f"Aire después de la última palabra reducido a {_fmt(e.post_final_s)} s"],
                            _confianza(cands, 0.9), [c["id"] for c in cands if "id" in c],
                            fin_de_frase_antes=fin_de_frase(ultima["texto"])))

    # Hueco por hueco entre palabras conservadas.
    for p, q in zip(conservadas, conservadas[1:], strict=False):
        entre = [w for w in dentro if p["fin_s"] <= w["inicio_s"] and w["fin_s"] <= q["inicio_s"]
                 and (w["id"] in quitadas or w["id"] in del_usuario)]
        hueco = q["inicio_s"] - p["fin_s"]
        frase = fin_de_frase(p["texto"])
        r = e.respiracion_para(hueco, frase)
        if not entre and (hueco < e.umbral_silencio_s or hueco - r < e.min_quitar_s):
            continue
        ini = max(p["fin_s"] + e.reparto_cola * r, p["fin_s"] + e.colchon_despues_s)
        fin = min(q["inicio_s"] - (1 - e.reparto_cola) * r, q["inicio_s"] - e.colchon_antes_s)
        if entre:
            ini = min(ini, entre[0]["inicio_s"])
            fin = max(fin, entre[-1]["fin_s"])
        ini, fin = _ajustar_inhalacion(ini, fin, q, regiones, e)
        if entre:  # lo quitado siempre sale entero
            ini, fin = min(ini, entre[0]["inicio_s"]), max(fin, entre[-1]["fin_s"])
            # Si lo quitado está pegado a una palabra conservada, la respiración que falta se da al otro lado.
            falta = r - ((ini - p["fin_s"]) + (q["inicio_s"] - fin))
            if falta > 1e-6:
                mover = max(0.0, min(falta, entre[0]["inicio_s"] - ini))
                ini, falta = ini + mover, falta - mover
                fin -= max(0.0, min(falta, fin - entre[-1]["fin_s"]))
        if fin - ini < e.min_quitar_s and not entre:
            continue
        if not entre and _cae_sobre_voz(ini, fin, regiones):
            continue
        cands = list({id(quitadas[w["id"]]): quitadas[w["id"]] for w in entre if w["id"] in quitadas}.values())
        motivos = [c["motivo"] for c in cands]
        motivos.append(f"Pausa de {_fmt(hueco)} s → respiración de {_fmt(hueco - (fin - ini))} s"
                       + (" tras fin de frase" if frase else ""))
        rangos.append(Rango(round(ini, 6), round(fin, 6), _categoria(cands), motivos, _confianza(cands, 0.9),
                            [c["id"] for c in cands if "id" in c], fin_de_frase_antes=frase,
                            respiracion_s=round(hueco - (fin - ini), 6)))

    rangos = _pegar(_fusionar(sorted(rangos, key=lambda x: x.inicio_s), conservadas, e), aprobados, conservadas, e)
    return [x for x in rangos if not any(x.inicio_s < b and a < x.fin_s for a, b in bloqueados)]


def _pegar(rangos: list[Rango], aprobados: list[tuple[float, float]], conservadas: list[dict], e: Estilo
           ) -> list[Rango]:
    """Si entre un rango y un corte ya aprobado queda una isla corta SIN palabras, el rango se estira hasta tocarlo."""
    def sin_palabras(a: float, b: float) -> bool:
        return not any(w["fin_s"] > a + 1e-6 and w["inicio_s"] < b - 1e-6 for w in conservadas)

    for r in rangos:
        for a, b in aprobados:
            if 1e-6 < a - r.fin_s < e.min_isla_s and sin_palabras(r.fin_s, a):
                r.fin_s = a
            if 1e-6 < r.inicio_s - b < e.min_isla_s and sin_palabras(b, r.inicio_s):
                r.inicio_s = b
    return rangos


def _categoria(cands: list[dict]) -> str:
    if not cands:
        return "silencio"
    return max((CATEGORIA[c["tipo"]] for c in cands), key=lambda k: PRIORIDAD[k])


def _confianza(cands: list[dict], silencio: float) -> float:
    return round(min([c["confianza"] for c in cands] or [silencio]), 2)


def _fusionar(rangos: list[Rango], conservadas: list[dict], e: Estilo) -> list[Rango]:
    salida: list[Rango] = []
    for r in rangos:
        if salida:
            previo = salida[-1]
            isla = r.inicio_s - previo.fin_s
            con_palabras = any(previo.fin_s <= w["inicio_s"] and w["fin_s"] <= r.inicio_s for w in conservadas)
            if isla <= 1e-6 or (isla < e.min_isla_s and not con_palabras):
                previo.fin_s = max(previo.fin_s, r.fin_s)
                previo.motivos += r.motivos
                previo.candidatos += [c for c in r.candidatos if c not in previo.candidatos]
                previo.categoria = max((previo.categoria, r.categoria), key=lambda k: PRIORIDAD[k])
                previo.confianza = min(previo.confianza, r.confianza)
                continue
        salida.append(r)
    return salida


def resumen(rangos: list[Rango], duracion_s: float) -> dict:
    quitado = sum(r.duracion_s for r in rangos)
    por_categoria: dict[str, int] = {}
    for r in rangos:
        por_categoria[r.categoria] = por_categoria.get(r.categoria, 0) + 1
    return {"duracion_antes_s": round(duracion_s, 3), "duracion_despues_s": round(duracion_s - quitado, 3),
            "porcentaje_quitado": round(100 * quitado / duracion_s, 1) if duracion_s else 0.0,
            "por_categoria": por_categoria, "cortes": len(rangos)}

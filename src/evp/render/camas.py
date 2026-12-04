"""Camas de audio del programa, generadas en el orquestador por bloques (research R203, R205, R206, R214).

- `room.wav`: parches de room tone en cada valle del diálogo (se suma ANTES de la cadena de voz).
- `camas.wav`: música editada a la imagen con su curva de ducking + ambiente de los B-roll.

Solo se leen WAV PCM producidos por `evp-media` en el aislamiento (audio de trabajo de la ingesta).
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import numpy as np

from evp.audio import room_tone, wav
from evp.render.montaje import SR, Montaje, muestra_de_cuadro

BLOQUE = SR * 10
FUNDIDO_AMBIENTE_S = 0.05


def _medio_en(m: Montaje, muestra: int) -> str:
    for p in m.audio:
        if p.programa_muestra <= muestra < p.programa_muestra + p.muestras:
            return p.medio_id
    return m.audio[-1].medio_id


def generar_room(destino: Path, m: Montaje, fuentes: dict[str, tuple[Path, float, float]]) -> dict:
    """Escribe room.wav (s24, duración del programa). `fuentes`: medio → (audio_48k, inicio_s, fin_s)."""
    muestras_fuente: dict[str, np.ndarray] = {}
    for medio, (ruta, a, b) in fuentes.items():
        with wav.LectorWav(ruta) as lector:
            x = lector.leer(round(a * SR), round(b * SR))
        muestras_fuente[medio] = x if x.shape[1] == 2 else np.repeat(x[:, :1], 2, axis=1)
    parches, usados = [], []
    for inicio, fin in m.valles:
        medio = _medio_en(m, max(0, inicio))
        fuente = muestras_fuente.get(medio)
        if fuente is None or fin <= inicio or len(fuente) == 0:
            continue
        rampa = next((p.fundido for p in m.audio if p.medio_id == medio), 480)
        parches.append((inicio, room_tone.parche(fuente, fin - inicio, rampa, SR)))
        usados.append({"medio_id": medio, "desde_s": round(inicio / SR, 6), "hasta_s": round(fin / SR, 6)})
    _escribir_programa(destino, m.muestras_totales, lambda a, b: _mezclar_parches(parches, a, b), "s24")
    return {"parches": len(usados), "fuentes": {k: {"inicio_s": v[1], "fin_s": v[2]} for k, v in fuentes.items()}}


def _mezclar_parches(parches: list[tuple[int, np.ndarray]], a: int, b: int) -> np.ndarray:
    salida = np.zeros((b - a, 2), dtype=np.float32)
    for inicio, x in parches:
        fin = inicio + len(x)
        if fin <= a or inicio >= b:
            continue
        i0, i1 = max(a, inicio), min(b, fin)
        salida[i0 - a:i1 - a] += x[i0 - inicio:i1 - inicio]
    return salida


def _escribir_programa(destino: Path, total: int, bloque: Callable[[int, int], np.ndarray], formato: str) -> None:
    with wav.EscritorWav(destino, SR, 2, formato) as w:
        for a in range(0, total, BLOQUE):
            w.escribir(bloque(a, min(total, a + BLOQUE)))


def generar_camas(destino: Path, m: Montaje, musica: dict | None, ambientes: dict[str, Path]) -> dict:
    """Escribe camas.wav (float32): música (plan de `audio.musica`) + ambiente de los B-roll vigentes."""
    lectores: dict[str, wav.LectorWav] = {}
    b_rolls = []
    for r in m.inserciones:
        if r["estado"] != "vigente" or r["audio"] != "ambiente" or r["medio_id"] not in ambientes:
            continue
        a = muestra_de_cuadro(r["cuadro_ini"], m.fps)
        b = muestra_de_cuadro(r["cuadro_fin"], m.fps)
        b_rolls.append((a, b, r))
        lectores.setdefault(r["medio_id"], wav.LectorWav(ambientes[r["medio_id"]]))
    lector_musica = wav.LectorWav(musica["audio"]) if musica else None
    fundido = int(FUNDIDO_AMBIENTE_S * SR)

    def bloque(a: int, b: int) -> np.ndarray:
        salida = np.zeros((b - a, 2), dtype=np.float32)
        for x0, x1, r in b_rolls:
            i0, i1 = max(a, x0), min(b, x1)
            if i1 <= i0:
                continue
            desde = round(r["desde_s"] * SR) + (i0 - x0)
            x = _estereo(lectores[r["medio_id"]].leer(desde, desde + (i1 - i0)))
            x = np.pad(x, ((0, (i1 - i0) - len(x)), (0, 0)))
            pos = np.arange(i0, i1)
            env = np.minimum(1.0, np.minimum((pos - x0) / fundido, (x1 - pos) / fundido)).astype(np.float32)
            salida[i0 - a:i1 - a] += x * (env * 10 ** (r["nivel_db"] / 20))[:, None]
        if lector_musica is not None:
            from evp.audio import musica as mod_musica

            salida += mod_musica.renderizar_bloque(lector_musica, musica, a, b)
        return salida

    try:
        _escribir_programa(destino, m.muestras_totales, bloque, "f32")
    finally:
        for lector in lectores.values():
            lector.cerrar()
        if lector_musica is not None:
            lector_musica.cerrar()
    return {"ambientes": len(b_rolls), "musica": musica is not None}


def _estereo(x: np.ndarray) -> np.ndarray:
    if x.shape[1] == 2:
        return x
    if x.shape[1] == 1:
        return np.repeat(x, 2, axis=1)
    return x[:, :2]

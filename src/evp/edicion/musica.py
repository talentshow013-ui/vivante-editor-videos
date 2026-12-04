"""Música de la línea de tiempo (US4): licencia obligatoria, análisis en caché y plan para el render.

El análisis y la edición son funciones puras (`audio.ritmo`, `audio.musica`); aquí solo se orquesta.
Solo se leen WAV propios: el `audio_trabajo.wav` que la ingesta produjo en el aislamiento.
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from evp import linea_tiempo as lt_ops
from evp.audio import lufs, ritmo, wav
from evp.audio import musica as am
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.linea_tiempo.modelo import LineaTiempo, Musica
from evp.proyecto import cache, licencias
from evp.proyecto import proyecto as proy

MAX_VOZ_MEDIDA_S = 180.0
BANDAS = np.geomspace(60, 12000, 25)


def _audio_de(ref: str, medio_id: str) -> tuple[object, Path]:
    p = proy.cargar(ref)
    m = proy.medio(p, medio_id)
    nombre = m.derivados.get("audio_trabajo")
    ruta = proy.carpeta(ref) / "ingesta" / m.id / nombre if nombre else None
    if ruta is None or not ruta.exists():
        raise ErrorValidacion("MEDIO_SIN_AUDIO", "Ese medio no tiene audio de trabajo (¿se importó bien?).")
    return m, ruta


def analizar(ref: str, medio_id: str) -> dict:
    m, ruta = _audio_de(ref, medio_id)
    return cache.obtener(ref, "ritmo", m.id, ritmo.VERSION, lambda: ritmo.analizar(ruta))


def _estado_licencia(ref: str, medio_id: str, uso: str = "redes") -> str:
    return licencias.estado(proy.cargar(ref).cliente_id, medio_id, uso)


def poner(ref: str, medio_id: str, inicio_s: float = 0.0, ducking_db: float = 14.0, nivel_lu: float = -4.0,
          final: str = "natural", origen: str = "agente") -> dict:
    m, _ = _audio_de(ref, medio_id)
    estado = _estado_licencia(ref, m.id)
    if estado in ("sin_licencia", "vencida"):
        raise ErrorValidacion("MUSICA_SIN_LICENCIA",
                              "Esta pista no tiene licencia vigente registrada (constitución VI). Regístrala con "
                              "`evp licencia registrar` (texto, usos y prueba) antes de usarla.", {"estado": estado})
    a = analizar(ref, m.id)
    avisos = [] if a["pulso_claro"] else [{"codigo": "PULSO_NO_CLARO",
                                           "mensaje_es": "La pista no tiene pulso claro: entrará con fundido y sin "
                                                         "empalmes en compases."}]
    if estado == "uso_no_permitido":
        avisos.append({"codigo": "LICENCIA_USO", "mensaje_es": "La licencia no incluye «redes»: revisa el destino."})

    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        if lt.musica is not None:
            versiones.verificar_permiso(lt.musica, origen)
        try:
            lt.musica = Musica(medio_id=m.id, inicio_programa_s=inicio_s, ducking_db=ducking_db,
                               nivel_relativo_lu=nivel_lu, final=final, origen=origen, bloqueado=origen == "usuario")
        except ValueError as e:
            raise ErrorValidacion("MUSICA_FUERA_DE_RANGO", f"Ajuste de música fuera del rango de oficio: {e}") from e
        return f"Música: {m.nombre_original} (ducking {ducking_db:g} dB, final {final})"

    _, info = lt_ops._operar(ref, origen, cambio)
    return {"version": info["version"], "analisis": {k: a[k] for k in ("bpm", "pulso_claro", "compas_s",
                                                                          "golpe_final_s", "fin_natural_s")},
            "_advertencias": avisos,
            "resumen_es": f"🎵 Música puesta: {a['bpm']:.1f} BPM, final natural a {a['fin_natural_s']:.2f} s. "
                          "Se edita a la imagen al renderizar."}


def quitar(ref: str, origen: str = "agente") -> dict:
    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        if lt.musica is None:
            raise ErrorValidacion("SIN_MUSICA", "La línea de tiempo no tiene música.")
        versiones.verificar_permiso(lt.musica, origen)
        lt.musica = None
        return "Música quitada"

    _, info = lt_ops._operar(ref, origen, cambio)
    return {"version": info["version"], "resumen_es": "Música quitada."}


def _rasgos(ruta: Path):
    lector = wav.LectorWav(ruta)
    sr = lector.info.frecuencia
    frecuencias = np.fft.rfftfreq(int(0.25 * sr), 1 / sr)
    indices = np.digitize(frecuencias, BANDAS)

    def ventana(t0: float) -> np.ndarray:
        x = lector.leer(round(t0 * sr), round(t0 * sr) + int(0.25 * sr)).mean(axis=1)
        if len(x) < int(0.25 * sr):
            x = np.pad(x, (0, int(0.25 * sr) - len(x)))
        e = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
        return np.log10(np.bincount(indices, weights=e, minlength=len(BANDAS) + 1)[1:len(BANDAS)] + 1e-9)

    return lambda t: np.concatenate([ventana(t - 0.25), ventana(t)])


def _voz_lufs(ref: str, m) -> float:
    p = proy.cargar(ref)
    medios = {x.id: x for x in p.medios}
    partes, total = [], 0
    for pieza in m.audio:
        nombre = medios[pieza.medio_id].derivados.get("audio_trabajo")
        if not nombre:
            continue
        ruta = proy.carpeta(ref) / "ingesta" / pieza.medio_id / nombre
        n = min(pieza.muestras, int(MAX_VOZ_MEDIDA_S * 48000) - total)
        if n <= 0 or not ruta.exists():
            break
        with wav.LectorWav(ruta) as lector:
            partes.append(lector.leer(pieza.desde_muestra, pieza.desde_muestra + n))
        total += n
    if not partes:
        return float("-inf")
    return lufs.integrado(np.concatenate(partes), 48000)


def plan_para_render(ref: str, lt: LineaTiempo, m, palabras: dict[str, list[dict]]) -> dict:
    mus = lt.musica
    medio, ruta = _audio_de(ref, mus.medio_id)
    a = analizar(ref, medio.id)
    duracion = m.duracion_s
    plan = am.completar(am.planificar_edicion(a, duracion, mus.inicio_programa_s, mus.final, _rasgos(ruta)),
                        a, duracion)
    en_programa = []
    for tr in {t.medio_id for t in m.tramos}:
        for w in palabras.get(tr, []):
            ini, fin = m.programa_de(tr, w["inicio_s"]), m.programa_de(tr, max(w["inicio_s"], w["fin_s"] - 1e-3))
            if ini is not None and fin is not None:
                en_programa.append((ini, fin + 1e-3))
    bloques = am.bloques_voz(en_programa)
    voz = _voz_lufs(ref, m)
    with wav.LectorWav(ruta) as lector:
        x = lector.leer(round(a["inicio_s"] * 48000), round(a["fin_natural_s"] * 48000))
    nivel_musica = lufs.integrado(x, 48000)
    ganancia = 0.0
    if math.isfinite(voz) and math.isfinite(nivel_musica):
        ganancia = float(np.clip(voz + mus.nivel_relativo_lu - nivel_musica, -40.0, 12.0))
    return {**plan, "audio": ruta, "medio_id": medio.id, "ganancia_db": round(ganancia, 2),
            "ducking_db": mus.ducking_db, "bloques_voz": bloques, "final": mus.final,
            "bombeos": am.bombeos(en_programa, bloques, mus.ducking_db),
            "nivel_voz_lufs": round(voz, 2) if math.isfinite(voz) else None,
            "nivel_musica_lufs": round(nivel_musica, 2) if math.isfinite(nivel_musica) else None,
            "bpm": a["bpm"], "pulso_claro": a["pulso_claro"]}


# --- CLI ---------------------------------------------------------------------------------------
def cli_analizar(args) -> dict:
    a = analizar(args.proyecto, args.medio)
    claro = "pulso claro" if a["pulso_claro"] else "SIN pulso claro"
    return {"analisis": a,
            "resumen_es": f"🎵 {a['bpm']:.1f} BPM ({claro}), compás {a['compas_s']:.2f} s, golpe final "
                          f"{a['golpe_final_s']:.2f} s, fin natural {a['fin_natural_s']:.2f} s."}


def cli_poner(args) -> dict:
    return poner(args.proyecto, args.medio, args.inicio_s, args.ducking_db, args.nivel_lu, args.final, args.origen)


def cli_quitar(args) -> dict:
    return quitar(args.proyecto, args.origen)

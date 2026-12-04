"""Reglas de validación de la línea de tiempo (FR-030, data-model.md §Reglas de validación)."""

from __future__ import annotations

from collections import defaultdict

from evp.errores import ErrorValidacion
from evp.linea_tiempo.modelo import LineaTiempo


def validar(lt: LineaTiempo, duraciones: dict[str, float], palabras_por_medio: dict[str, list[dict]]
            ) -> list[ErrorValidacion]:
    errores: list[ErrorValidacion] = []
    margen = lt.fps.den / lt.fps.num  # tolerancia de un cuadro
    clips = {c.id: c for p in lt.pistas for c in p.clips}
    for c in clips.values():
        if c.medio_id not in duraciones:
            errores.append(ErrorValidacion("MEDIO_NO_EXISTE",
                                           f"El clip {c.id} usa un medio que no está en el proyecto."))
            continue
        if not (0 <= c.entrada_s < c.salida_s <= duraciones[c.medio_id] + 1e-3):
            errores.append(ErrorValidacion("CLIP_INVALIDO",
                                           f"El clip {c.id} tiene entrada/salida fuera de la duración del medio."))
    aprobados = defaultdict(list)
    for k in lt.cortes:
        clip = clips.get(k.clip_id)
        if clip is None:
            errores.append(ErrorValidacion("CORTE_SIN_CLIP", f"El corte {k.id} apunta a un clip que no existe."))
            continue
        pares = ((k.inicio_s, k.fin_s, False), (k.inicio_audio_s, k.fin_audio_s, False),
                 (k.inicio_ajustado_s, k.fin_ajustado_s, True))  # video: puede ser un punto de empalme
        for a, b, puede_ser_cero in pares:
            ordenado = a <= b if puede_ser_cero else a < b
            if not (clip.entrada_s - 1e-6 <= a and ordenado and b <= clip.salida_s + 1e-6):
                errores.append(ErrorValidacion("CORTE_FUERA_DE_RANGO",
                                               f"El corte {k.id} está fuera del rango de su clip."))
                break
        if k.estado == "aprobado":
            aprobados[k.clip_id].append(k)
        bordes = [(k.inicio_ajustado_s, margen), (k.fin_ajustado_s, margen),
                  (k.inicio_audio_s, 1e-3), (k.fin_audio_s, 1e-3)]
        for t, tolerancia in bordes:
            for w in palabras_por_medio.get(clip.medio_id, []):
                if w["inicio_s"] + tolerancia < t < w["fin_s"] - tolerancia:
                    errores.append(ErrorValidacion(
                        "CORTE_DENTRO_DE_PALABRA",
                        f"El corte {k.id} cae dentro de la palabra «{w['texto']}»; se ajusta al límite más cercano."))
                    break
    for ks in aprobados.values():
        ks = sorted(ks, key=lambda x: x.inicio_ajustado_s)
        for x, y in zip(ks, ks[1:], strict=False):
            if y.inicio_ajustado_s < x.fin_ajustado_s - 1e-9:
                errores.append(ErrorValidacion(
                    "CORTES_SOLAPADOS",
                    f"Los cortes aprobados {x.id} y {y.id} se solapan; fusiónalos en uno solo."))
    video = lt.pista_video()
    if video is not None and video.clips:
        total = 0.0
        for c in video.clips:
            quitado = sum(max(0.0, min(k.fin_ajustado_s, c.salida_s) - max(k.inicio_ajustado_s, c.entrada_s))
                          for k in aprobados.get(c.id, []) if k.fin_ajustado_s > k.inicio_ajustado_s)
            total += (c.salida_s - c.entrada_s) - quitado
        if total <= 1e-6:
            errores.append(ErrorValidacion("SIN_CONTENIDO", "Con estos cortes el video quedaría vacío."))
    return errores

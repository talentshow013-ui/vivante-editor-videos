# Implementation Plan: Entrega multiplataforma y exportación a editores

**Branch**: `008-entrega-multiplataforma` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

1. **`entrega/plataformas.py`:** perfiles de reels, tiktok, shorts, youtube y whatsapp, más un plan puro por plataforma:
   - **copia exacta** si el máster ya cumple (sin recomprimir y con el mismo loudness);
   - **recodificado** si hay que reducir resolución o fps;
   - **dos pasadas** con la tasa calculada para WhatsApp (≤ 16 MB por construcción).
   Cada versión se verifica (códec, tamaño, fps, duración, bt709, peso y loudness ±1 LU) y queda con su SHA-256 en `exportes.json`. Exige el máster verificado y las cuatro puertas.
2. **`entrega/nle.py`:** a partir del MISMO montaje del máster se genera una representación intermedia:
   - V1: tramos;
   - V2: B-roll;
   - A1: voz al sample (J/L);
   - A2: música editada;
   - marcadores con los gráficos.
   Se escribe en tres formatos: **OTIO** (`Timeline.1`, `Clip.2`), **FCPXML 1.10** (`gap` con carriles y tiempos racionales exactos) y **EDL CMX3600** (programa aplanado y voz en AA). Se copia el `.srt`.
3. **`entregar --plataformas`:** sube a Drive las versiones ya verificadas (con `--confirmo`, puertas y legal), revisando su SHA-256.

## Technical Context

- **Sin dependencias nuevas:** `json`, `xml.etree` y `fractions` de la biblioteca estándar. Todo se transcodifica en evp-media, sin red.
- **Sin la librería OpenTimelineIO** (ASWF, menos de 5.000★: excepción pendiente del usuario). El JSON sigue el esquema público `Timeline.1`/`Track.1`/`Clip.2`/`Gap.1`/`Marker.2`.

## Constitution Check

| Principio | Cumplimiento |
|---|---|
| I | La copia exacta evita una generación de pérdida; WhatsApp se recodifica en dos pasadas y no en «calidad de chat» |
| II | Todo local; nada sale a Drive sin `--confirmo`; las versiones se verifican y llevan SHA-256 |
| III | La exportación NLE sale del mismo montaje del render (misma versión de la línea de tiempo) |
| IV | Estructura de editor: V2 para B-roll, A2 para música, J/L al sample, marcadores con texto |
| VII | Exportar exige las cuatro puertas: el agente no decide qué se publica |

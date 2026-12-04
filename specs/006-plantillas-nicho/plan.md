# Implementation Plan: Plantillas por nicho y reencuadre vertical

**Branch**: `006-plantillas-nicho` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

1. **Catálogo** (`plantillas/catalogo.py`): 11 plantillas con beats al segundo, validadas con pydantic (los beats cubren la duración sin solapes).
2. **Aplicar** (`plantillas/aplicar.py`): genera un **borrador de brief** con todo `inferido` y la lista de lo que falta preguntar (objetivo, público, mensaje). No pisa campos confirmados sin `--reemplazar`. El esqueleto del storyboard lee la plantilla del brief.
3. **Reencuadre** (`render/reencuadre.py`): un «camarógrafo virtual» por medio que sigue a la cara titular.
   - Con **zona muerta**, la cámara se queda quieta mientras la persona esté dentro de la zona central.
   - Cuando sale, hace un **movimiento suavizado** (smoothstep) con velocidad máxima y un poco de anticipación.
   - El recorrido son keyframes en tiempo de ORIGEN y va a FFmpeg como expresión de `crop` (sin `sendcmd`). Así vale igual para el render, la silueta de «detrás de la persona», la medida del velo y la privacidad.
4. **Chequeo informativo** `ritmo_plantilla`: el ASL del programa frente al de la plantilla ±25 %.

## Technical Context

- **Sin dependencias nuevas.**
- La línea de tiempo pasa a 1.5.0 con `reencuadre` (`activo`, `pista`, `zona_muerta`, `velocidad_max`, `anticipacion_s`).
- `PiezaVideo.encuadre` es el recorte fijo o por expresión. `_cadena_video` recorta ANTES de `setpts`: así `t` es el tiempo de origen y las subpiezas de `reconstruir` heredan el mismo recorrido.
- Las caras salen de `privacidad/<medio>.json`. Si faltan, el render las detecta (evp-vision, sin red) y avisa.

## Constitution Check

| Principio | Cumplimiento |
|---|---|
| I | Nada de franjas negras en vertical, cámara virtual quieta o con movimientos suaves, ritmo por nicho |
| II | Todo local; la detección de caras en evp-vision sin red |
| III | Plantilla en el brief y reencuadre en la línea de tiempo (1.5.0); el recorrido se recalcula en cada render |
| IV | Beat sheets de `conocimiento/04` con ASL, música y look por nicho |
| VI | Cada plantilla lleva sus notas legales al storyboard |
| VII | Todo lo que sale de una plantilla es `inferido`: el usuario confirma |

## Complexity Tracking

| Decisión | Por qué |
|---|---|
| Recorrido como expresión de `crop` en tiempo de origen (no `sendcmd`) | `sendcmd` apunta a filtros por nombre: varias piezas o subpiezas del mismo medio chocarían. La expresión va dentro de cada cadena y no depende del orden |
| Camarógrafo con zona muerta y smoothstep | Un paso bajo que sigue la cara todo el tiempo «flota» y se ve IA; un operador humano deja la cámara quieta y reencuadra con decisión |
| Borrador de brief (no brief guardado) | La plantilla no sabe el objetivo, el público ni el mensaje: el agente los pregunta en la entrevista |

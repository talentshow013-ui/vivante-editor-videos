# Implementation Plan: QA automático — legal, imagen, privacidad y revisor independiente

**Branch**: `004-qa-automatico` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

Cuatro puertas antes de entregar, todas locales:

1. **Checklist legal por nicho** (`qa/legal.py`), sobre la voz vigente y los gráficos, con confirmaciones humanas atadas a la huella del contenido.
2. **QA de imagen del archivo final** (`verificacion/imagen.py`): destellos, cuadros negros, cuadros fantasma, tramos muy cortos y contraste WCAG.
3. **Privacidad** (`qa/privacidad.py` + imagen `evp-vision`): caras con YuNet, pistas por persona y difuminado ovalado en el render.
4. **Revisor independiente** (`qa/revisor.py` + subagente `.claude/agents/revisor-video.md`).

Además: **texto detrás de la persona** (`graficos/detras.py`, MODNet).

## Technical Context

- **Nuevo contenedor `evp-vision`**: base `python:3.12-slim-trixie` (digest) con numpy 2.5.3, opencv-contrib-python-headless 4.14.0.94 y onnxruntime 1.30.0 (+ flatbuffers, packaging y protobuf). Instalación con `--require-hashes`, 13 hashes. OSV: 0 avisos (2026-09-28).
- **Modelos** (`MODELOS.lock`):
  - YuNet `opencv/face_detection_yunet@3cc26e7f` (MIT, sha256 `8f2383e4…`);
  - MODNet `Xenova/modnet@fa2fa546` (Apache-2.0, sha256 `07c308cf…`).
- **Reglas de seguridad nuevas**:
  - OpenCV **nunca** decodifica video: su wheel trae un FFmpeg antiguo con CVE. Recibe cuadros crudos de nuestro FFmpeg 9.0.2.
  - onnxruntime con `ORT_DISABLE_TELEMETRY=1`: la variable está en su binario, que no contiene ninguna URL de telemetría. Hay además `disable_telemetry_events()`, y todo corre con `--network none`.
- **Sin dependencias nuevas en el host.**

## Constitution Check

| Principio | Cumplimiento |
|---|---|
| I | Contraste WCAG medido sobre el metraje; cuadros negros o fantasma bloquean; difuminado ovalado con borde suave (un rectángulo duro delata el parche) |
| II | Visión 100 % local en una mini VM sin red; modelos con licencia comercial y SHA-256; telemetría de onnxruntime apagada; el paquete del revisor no lleva texto de la transcripción |
| III | Privacidad y texto detrás de la persona viven en la línea de tiempo (esquema 1.3.0) y se recalculan con los cortes |
| VI | Checklist de `conocimiento/04` §5.10; `entregar` se niega con riesgos o confirmaciones pendientes; un riesgo aceptado queda marcado «PENDIENTE REVISIÓN LEGAL» |
| VII | Revisor independiente obligatorio para entregar un máster; veredicto con número de cuadro; confirmaciones legales solo del usuario |

## Complexity Tracking

| Decisión | Por qué |
|---|---|
| Difuminado con `sendcmd` + `crop` + `boxblur` + `overlay` | Sigue la cara cuadro a cuadro sin volcar máscaras de todo el programa: 10 min en 1080p serían ~15 GB |
| Silueta sobre cuadros reconstruidos del programa | Mismas piezas, escala y punch-in que el render: la silueta calza exacto |
| Contraste en un anillo alrededor del texto | No necesita separar texto y fondo por color: blanco sobre cielo blanco fallaba con ese método |

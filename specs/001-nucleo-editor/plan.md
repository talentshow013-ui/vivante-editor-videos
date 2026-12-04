# Implementation Plan: Núcleo del editor — proyecto, ingesta, transcripción y línea de tiempo

**Branch**: `001-nucleo-editor` | **Date**: 2026-09-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/001-nucleo-editor/spec.md`

## Summary

Construir la base del Editor de Videos Pro:

- clientes y proyectos reanudables en disco, con perfil de marca;
- ingesta segura de medios: huella, datos técnicos, frame rate constante, HDR a SDR y proxies, sin tocar los originales;
- transcripción local en español con tiempos exactos por palabra, más silencios, muletillas y retomas como candidatos;
- una línea de tiempo JSON propia como fuente de verdad, con recálculo automático e historial;
- render determinista del corte con micro-fundidos;
- un informe de verificación con evidencia.

**Enfoque técnico** (ver [research.md](research.md)):
- Un orquestador en Python 3.12 (uv, pydantic) que corre en el host con una guardia de red irrevocable en proceso.
- Todo el procesamiento de medios va en mini máquinas virtuales de **apple/container** con `--network none`, disco de solo lectura y usuario sin privilegios.
  - Imagen `evp-media`: FFmpeg 9.0.2 compilado **sin soporte de red** y whisper.cpp 1.9.4.
  - Imagen `evp-alineador`: alineación forzada CTC propia con wav2vec2 en español (Apache).

## Technical Context

**Language/Version**: Python 3.12 (orquestador, en el host). Dentro de los contenedores, C/C++ compilado (FFmpeg 9.0.2, whisper.cpp v1.9.4) y Python 3.12 (alineador).

**Primary Dependencies**:
- **Host**: pydantic 2.x (validación y JSON Schema) y numpy (análisis de clics y audio).
- **Contenedores**:
  - FFmpeg n9.0.2 con libx264, libzimg, libass, libfreetype, libharfbuzz, libfribidi, libvidstab y libsoxr;
  - whisper.cpp v1.9.4 (`927cfce`);
  - torch (CPU) y transformers para el alineador.
- **Modelos**: `ggml-large-v3-turbo`, el VAD silero en ggml y `jonatasgrosman/wav2vec2-large-xlsr-53-spanish`, todos con revisión y SHA-256 fijados.

Las versiones exactas se fijan en `uv.lock`, `contenedores/IMAGENES.lock` y `modelos/MODELOS.lock`.

**Storage**: archivos JSON en disco, con escritura atómica y bloqueo.
- **Espacio de trabajo**: `~/EditorVideosPro/` (volumen con FileVault).
- **Medios originales**: en la carpeta del cliente sincronizada con Google Drive, siempre de solo lectura.

**Testing**: pytest, con cuatro grupos: `unit`, `contract`, `integration` (contenedores) y `acceptance` (escenarios de la spec y SC). El material de prueba es sintético y local (lavfi y la voz `say` de macOS).

**Target Platform**: macOS 26+ en Apple Silicon (arm64), con apple/container ≥1.4. Los contenedores son Linux arm64.

**Project Type**: librería y CLI local (`evp`) que invocan los skills de Claude Code.

**Performance Goals**:
- Una grabación de 10 min queda lista (proxy, copia de trabajo y transcripción) en **<20 min** (SC-006).
- El recálculo tras cambiar un corte en un proyecto de 30 min tarda **<2 s** (SC-007).

**Constraints**:
- Cero tráfico de red durante la ingesta, la transcripción y el render (SC-009).
- Determinismo: huellas decodificadas idénticas entre renders (SC-008).
- Loudness de −14 LUFS ±1 LU y ≤−1 dBTP (SC-011).
- Desfase audio–video de un cuadro como máximo (SC-003).
- Originales intactos (SC-002).
- Logs sin datos personales.

**Scale/Scope**:
- Un usuario.
- Decenas de clientes, cada uno con varios proyectos.
- Grabaciones de hasta unas 2 horas.
- Proyectos de hasta unos 30 min editados y alrededor de 10.000 palabras.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principio | Cómo lo cumple este plan | Estado |
|---|---|---|
| **I. Calidad humana, nunca "IA"** | En la fase 1 no hay gráficos. Los micro-fundidos, el no cortar dentro de palabras y el perfil con "personalidad de motion" dejan la base lista para la fase 3 | ✅ PASA |
| **II. Seguridad y privacidad** | Todo local. Contenedores con `--network none`, `--read-only` y usuario sin privilegios. FFmpeg compilado sin red. Guardia de red en el orquestador. Dependencias directas ≥5k★ con licencias permisivas. Modelos con licencia comercial y SHA-256. Locks con hashes. Sin autoactualizaciones ni telemetría. Logs sin datos personales. FileVault verificado. Excepciones registradas en ADR-0001…0004 | ✅ PASA (con ADRs) |
| **III. La línea de tiempo es la fuente de verdad** | Un `linea-de-tiempo.json` propio, validado, independiente del motor, con cortes con motivo, tiempos de origen y editados, recálculo, historial y proyectos reanudables. Render determinista | ✅ PASA |
| **IV. Oficio profesional** | CFR en la ingesta, HDR→SDR bt709 etiquetado, audio a 48 kHz, micro-fundidos, bordes en límite de palabra, loudness en dos pasadas medido en el archivo final y verificación con ffprobe | ✅ PASA |
| **V. Español y Colombia primero** | Transcripción `es` con prompt de muletillas, detector de muletillas y retomas en español, texto NFC con tildes, ñ y ¿¡ intactos | ✅ PASA |
| **VI. Cumplimiento legal y ética** | El perfil rechaza SF Pro y la fuente del sistema. Registro de consentimiento para datos de salud. Los chequeos legales completos son de la fase 4 | ✅ PASA (parcial por alcance) |
| **VII. El humano manda** | Ningún corte automático. Candidatos pendientes de decisión. Ediciones manuales protegidas. Copia a Drive (nube) solo con aprobación. Informe de verificación obligatorio | ✅ PASA |

**Re-evaluación tras el diseño (Phase 1)**: ✅ sin violaciones nuevas. El diseño de [data-model.md](data-model.md) y [contracts/](contracts/) mantiene la fuente de verdad única, los estados de corte `candidato/aprobado/rechazado` y el campo `origen` con bloqueo de las ediciones manuales. La única interpretación que hay que justificar (dependencias transitivas) está en Complexity Tracking.

## Project Structure

### Documentation (this feature)

```text
specs/001-nucleo-editor/
├── plan.md              # Este archivo
├── research.md          # Phase 0: 21 decisiones técnicas
├── data-model.md        # Phase 1: entidades, validaciones, estados
├── quickstart.md        # Phase 1: guía de validación de punta a punta
├── contracts/
│   ├── cli.md                        # Contrato de la CLI `evp`
│   ├── linea-de-tiempo.schema.json   # JSON Schema de la fuente de verdad
│   └── informes.md                   # Formato de los informes de ingesta y verificación
├── checklists/requirements.md
└── tasks.md             # Phase 2 (/speckit-tasks)
```

### Source Code (repository root)

```text
pyproject.toml                 # Proyecto uv (Python 3.12), dependencias exactas
uv.lock                        # Lock con hashes
src/evp/
├── __init__.py
├── cli.py                     # Punto de entrada `evp` (argparse, --json)
├── config.py                  # Rutas (~/EditorVideosPro), objetivos de loudness, umbrales
├── seguridad/
│   ├── guardia_red.py         # Audit hook irrevocable: sin conexiones IP ni DNS en el orquestador
│   ├── contenedor.py          # Único punto que invoca `container run` (flags endurecidos)
│   └── registro.py            # Logs JSON sin datos personales
├── proyecto/
│   ├── clientes.py            # Alta de clientes y estructura de carpetas
│   ├── perfil.py              # Perfil de marca y política de tipografías
│   ├── proyecto.py            # Estado, apertura, cierre, borrado de derivados, consentimiento
│   └── almacen.py             # Escritura atómica y bloqueo
├── ingesta/
│   ├── drive.py               # Detección de archivos "solo en línea" y estabilidad
│   ├── huella.py              # SHA-256 y duplicados
│   ├── sonda.py               # ffprobe → datos técnicos, VFR, HDR, rotación
│   ├── normalizar.py          # CFR, HDR→SDR, copia de trabajo, proxy, audio de trabajo
│   └── informe.py             # Informe de ingesta y cuadros de muestra
├── transcripcion/
│   ├── whisper.py             # whisper.cpp en contenedor → palabras
│   ├── alineador.py           # Alineación CTC en contenedor → tiempos exactos
│   ├── silencios.py           # Silencios y respiraciones
│   ├── muletillas.py          # Candidatos de muletillas en español
│   ├── retomas.py             # Candidatos de retomas y falsos arranques
│   └── texto.py               # NFC, normalización para comparar y números a palabras
├── linea_tiempo/
│   ├── modelo.py              # Modelos pydantic (fuente de verdad)
│   ├── recalculo.py           # Tiempo de origen → tiempo editado, anclas eliminadas
│   ├── ajuste.py              # Ajuste de bordes a palabra o silencio y rejilla de cuadros
│   ├── versiones.py           # Instantáneas, índice, volver a una versión, ediciones manuales
│   └── validacion.py          # Estados inválidos
├── render/
│   ├── plan_render.py         # Línea de tiempo → segmentos → filter_complex
│   ├── ejecutar.py            # Render en contenedor, reanudable
│   └── loudness.py            # loudnorm en dos pasadas
└── verificacion/
    ├── informe.py             # Informe de verificación (ES + JSON)
    ├── huellas.py             # SHA-256 del archivo + streamhash decodificado
    ├── clics.py               # Detección de clics en los cortes (numpy)
    └── chequeos.py            # Chequeos obligatorios → entregable / no entregable

contenedores/
├── evp-media/Containerfile        # Debian trixie-slim (digest) + FFmpeg 9.0.2 sin red + whisper.cpp 1.9.4
├── evp-alineador/Containerfile    # python:3.12-slim-trixie (digest) + torch CPU + transformers (hashes)
└── IMAGENES.lock                  # Digests de las imágenes base y construidas

modelos/
├── MODELOS.lock                   # Repo, revisión, archivo, SHA-256, licencia
└── descargar.py                   # Único script con red: descarga y verifica, deja todo en solo lectura

deps/INVENTARIO.md                 # Dependencias directas y transitivas, fuente, hash, licencia, fecha de auditoría
docs/adr/                          # 0001-gsap, 0002-whisperx, 0003-apple-container-sandbox, 0004-ffmpeg-gpl
.claude/skills/editor-video/SKILL.md   # Cómo usa el agente la fase 1

tests/
├── unit/
├── contract/
├── integration/
├── acceptance/
└── fixtures/generar.py            # Material sintético (lavfi, say es_*, VFR y HDR simulados)
```

**Structure Decision**: un solo proyecto (librería y CLI) en `src/evp/`, organizado por dominio (seguridad, proyecto, ingesta, transcripción, línea de tiempo, render, verificación). Los procesos de medios viven aislados en `contenedores/`. Todo acceso a red queda en `modelos/descargar.py` y en la construcción de imágenes, que son pasos de instalación explícitos y nunca ocurren en tiempo de trabajo.

## Complexity Tracking

| Violación / interpretación | Por qué hace falta | Alternativa más simple descartada porque |
|---|---|---|
| Dos imágenes de contenedor (`evp-media` y `evp-alineador`) | torch y transformers pesan mucho y solo los usa la alineación. Separarlos reduce la superficie de la imagen que procesa todos los medios | Una sola imagen: más grande, más CVE posibles y reconstrucciones más lentas |
| Guardia de red en proceso (`sys.addaudithook`), en lugar de Seatbelt | Da garantía **aplicada** de 0 tráfico IP del orquestador. Seatbelt resultó incompatible con apple/container (research R17, actualización) | Confiar solo en el diseño: la constitución exige verificación. Seatbelt, que era el plan original, rompe el acceso al servicio de contenedores |
| Regla de ≥5k★ aplicada solo a dependencias **directas** | Ningún árbol de Python cumple ≥5k★ en todas sus transitivas. Exigirlo impediría usar pydantic o torch | Sin regla para las transitivas: se cubren con lock, hashes, auditoría OSV en cada actualización e inventario (R20) |
| FFmpeg compilado desde el código fuente | Permite desactivar la red al compilar, usar la versión 9.0.2 y fijar el conjunto de librerías | Paquete de la distribución: versión más antigua, con soporte de red y sin garantía de tener zscale |

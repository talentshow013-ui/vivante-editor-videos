# Implementation Plan: Edición de metraje real

**Branch**: `002-edicion-metraje-real` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

El editor pasa de "marcar candidatos" a **proponer el primer corte completo** y a **sonar como una persona**:

- propuesta de corte por estilo (redes, YouTube, premium) con respiraciones de oficio, colchones de palabra, muletillas, retomas y falsos arranques;
- página de revisión **local y estática** (sin servidor, sin red) con reproductor virtual y exportación de decisiones;
- sonido de diálogo: room tone en cada corte, cortes J/L automáticos (30–60 %), cadena de voz;
- música con licencia editada a la imagen (backtiming, compases enteros, ducking por automatización);
- B-roll atado a palabras y punch-in alterno sin zoom digital.

**Enfoque técnico** (ver [research.md](research.md)): todo el criterio vive en funciones puras de Python (propuesta, J/L, montaje, música, ducking) probadas con controles negativos. El render se reescribe sobre un **montaje** exacto en cuadros y muestras. Las camas de audio (room tone, música, ambiente) se generan en el orquestador con numpy **solo a partir de WAV PCM producidos por el propio sistema en el aislamiento**; toda decodificación de archivos de clientes sigue ocurriendo dentro de `evp-media` sin red.

## Technical Context

**Language/Version**: Python 3.12 (host). Sin dependencias nuevas: pydantic y numpy (ya admitidos).

**Primary Dependencies**: las mismas de la fase 1. **No se adopta librosa** (research R204): su árbol trae numba, llvmlite, scipy, soundfile, pooch (descargas) y otros; el análisis de ritmo que necesitamos cabe en ~200 líneas de numpy auditables.

**Storage**: JSON en disco. Nuevos: `propuestas/eNNNN.json`, `revision/eNNNN/index.html`, `cache/<espacio>/<clave>.json` por proyecto y `licencias.json` por cliente.

**Testing**: pytest. Unitarias para propuesta, J/L, montaje, room tone, ritmo, música, ducking, WAV, LUFS, huecos y página. Integración con contenedores para el render completo con música, room tone y B-roll. Fixtures sintéticos nuevos: voz con ruido de sala, pista de música de tempo conocido y B-roll.

**Target Platform**: igual que la fase 1 (macOS 26, Apple Silicon, apple/container 1.4).

**Performance Goals**: propuesta de 30 min en <5 s; máster de 10 min con música y room tone en <10 min.

**Constraints**: determinismo (mismas huellas), 0 bytes de red, sin silencio digital introducido, sincronía ≤1 cuadro, loudness −14 LUFS ±1 y ≤−1 dBTP.

**Scale/Scope**: grabaciones de hasta 2 h, proyectos editados de hasta 30 min, hasta ~300 cortes y ~50 B-roll por proyecto.

## Constitution Check

| Principio | Cómo lo cumple | Estado |
|---|---|---|
| **I. Calidad humana** | Respiraciones por estilo, J/L 30–60 %, room tone, sin bombeo, música con backtiming, punch-in sin zoom digital. Cada regla con prueba y control negativo | ✅ |
| **II. Seguridad y privacidad** | Sin dependencias nuevas. Página de revisión estática (sin servidor: la guardia de red prohíbe `bind`), con CSP `default-src 'none'`. El orquestador solo parsea WAV PCM propios; los archivos del cliente se decodifican solo en el contenedor. Caché por proyecto (nunca global), borrada al cerrar. Las decisiones exportadas no llevan texto de la transcripción | ✅ |
| **III. Línea de tiempo** | Esquema 1.1.0 (migración automática desde 1.0.0): J/L, música, B-roll y ajustes viven en el JSON; empalmes y ducking se recalculan de forma determinista | ✅ |
| **IV. Oficio** | Reglas de `conocimiento/01` §1.4, §1.10, §5 y §10 (3, 4, 5, 6, 8, 17) aplicadas y medidas | ✅ |
| **V. Español** | Fines de frase por puntuación española (¿?¡!), muletillas de la fase 1 | ✅ |
| **VI. Legal** | Música y stock solo con licencia registrada; se verifica en el informe | ✅ |
| **VII. El humano manda** | Todo corte nace `candidato`; se aprueba solo con decisiones del usuario (página o instrucción explícita). Resumen "lo que pediste / lo que decidí yo" | ✅ |

**Re-evaluación tras el diseño**: ✅ sin violaciones. La única complejidad nueva (camas de audio en el host) se justifica abajo.

## Project Structure

```text
specs/002-edicion-metraje-real/
├── spec.md · plan.md · research.md · data-model.md · quickstart.md · tasks.md
├── contracts/
│   ├── cli.md                        # comandos nuevos
│   ├── linea-de-tiempo.schema.json   # esquema 1.1.0
│   └── decisiones.schema.json        # archivo que exporta la página de revisión
└── checklists/requirements.md

src/evp/
├── audio/
│   ├── wav.py          # lectura/escritura WAV PCM y float (solo archivos propios), por bloques
│   ├── lufs.py         # medidor BS.1770 (K-weighting + gating) para niveles relativos
│   ├── ritmo.py        # tempo, tiempos, tiempos fuertes y final natural
│   ├── musica.py       # edición a la imagen (backtiming, compases) y curva de ducking
│   └── room_tone.py    # tramos limpios y relleno en los cortes
├── edicion/
│   ├── estilos.py      # parámetros de oficio por estilo
│   ├── propuesta.py    # candidatos → rangos de corte (función pura)
│   ├── split.py        # selección de J/L (función pura)
│   ├── broll.py        # inserciones y punch-in
│   ├── revision.py     # página de revisión y aplicación de decisiones
│   └── __init__.py     # orquestación y CLI (editar, revision, musica, broll, lt ajustes)
├── proyecto/
│   ├── cache.py        # caché por proyecto direccionada por contenido
│   └── licencias.py    # registro de licencias del cliente
├── render/
│   ├── montaje.py      # línea de tiempo resuelta → piezas de video y audio exactas
│   ├── camas.py        # WAV de room tone y de música + ambiente
│   └── plan_render.py  # montaje → filter_complex (reescrito)
└── verificacion/
    └── huecos.py       # huecos de room tone en los cortes y bombeo
```

**Structure Decision**: dos paquetes nuevos (`audio/` sin dependencias del proyecto y `edicion/` con el criterio editorial) más ampliaciones de `render/`, `proyecto/` y `verificacion/`. La CLI crece con los grupos `editar`, `revision`, `musica`, `broll` y `lt ajustes`.

## Complexity Tracking

| Decisión | Por qué | Alternativa descartada |
|---|---|---|
| Camas de audio generadas en el host con numpy | Lógica de oficio (empalmes, ducking, relleno) testeable con precisión de muestra y sin filtros de ffmpeg con expresiones gigantes | Todo en ffmpeg: `volume` con expresiones de miles de caracteres y `amix` de cientos de entradas, difícil de probar |
| Análisis de ritmo propio | Evita ~12 dependencias transitivas (numba, llvmlite, scipy, pooch con descargas) | librosa (ISC, ≥5k★): admisible, pero amplía mucho la superficie para lo poco que usamos |
| Página de revisión estática con exportación de decisiones | Cero servidores y cero red; la guardia de red sigue irrevocable | Servidor en 127.0.0.1: exigiría abrir una excepción en la guardia de red |

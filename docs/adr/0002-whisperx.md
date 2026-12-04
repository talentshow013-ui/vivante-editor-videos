# ADR-0002 — WhisperX (aprobado, luego reemplazado)

- **Estado**: Reemplazado (superseded) por la alineación propia descrita en `specs/001-nucleo-editor/research.md` R5
- **Fecha**: 2026-09-27
- **Aprobación del usuario**: 2026-09-27 («entiendo, entonces dale»). El uso de WhisperX quedó aprobado con condiciones.

## Contexto

Para tener tiempos exactos por palabra hace falta una alineación forzada. WhisperX (BSD-2) la hace, pero la auditoría (investigacion/06) encontró tres problemas:

1. Su modelo de alineación en español por defecto tiene licencia **no comercial** (CC BY-NC).
2. Fija una versión de torch vulnerable.
3. Su dependencia pyannote envía **telemetría activada por defecto**.

Además, la versión 2.6.2 y 2.6.3 de su dependencia `lightning` fueron versiones comprometidas en PyPI.

## Decisión

**No se usa WhisperX.** Se reimplementa su técnica (alineación forzada CTC) con:

- `jonatasgrosman/wav2vec2-large-xlsr-53-spanish` (Apache-2.0), con revisión y SHA-256 fijados;
- transformers (167k★, Apache) y torch (103k★, BSD) en versiones actuales sin vulnerabilidades conocidas, dentro del contenedor `evp-alineador` sin red;
- un algoritmo de Viterbi propio.

## Consecuencias

- Se eliminan los tres riesgos: la licencia no comercial, el torch vulnerable y la telemetría.
- Hay más código propio que mantener: el alineador y la normalización de texto para el vocabulario del modelo.
- La aprobación del usuario sobre WhisperX sigue vigente como respaldo, pero no se usa.

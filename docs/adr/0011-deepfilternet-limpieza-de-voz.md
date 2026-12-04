# ADR-0011 · DeepFilterNet para limpiar la voz (local)

- **Fecha:** 2026-11-07 · **Estado:** aceptado por el usuario

## Contexto

El usuario pidió quitar el ruido del micrófono. El filtro espectral de ffmpeg (`afftdn`) casi no limpia su ruido de
sala, y con compresión lo empeoraba. Para igualar el «Mejorar voz» de CapCut hace falta un modelo neuronal.

## Decisión

- Se usa **DeepFilterNet3** (`deepfilternet==0.5.6`, licencia MIT/Apache-2.0) con `torch==2.2.2`,
  `torchaudio==2.2.2` y `numpy<2`.
- Corre en un entorno aislado de `uv run --no-project` (no entra al `uv.lock` del proyecto), en CPU y sin enviar audio a
  ningún servicio.
- El modelo se descarga una sola vez de GitHub y queda en `~/Library/Caches/DeepFilterNet/DeepFilterNet3`.
- El script es `~/EditorVideosPro/herramientas/dfn/limpiar.py`, con `atten_lim` de 28 dB por defecto para que la voz
  suene natural.
- **Excepción a la regla de hashes y contenedor:** corre en el host, no en `evp-media`, porque el contenedor no tiene
  PyTorch.

## Consecuencias

- En el video 05 de Iteria el piso de ruido bajó de −33,5 a −39,5 dB y la voz quedó igual.
- Pendiente: fijar los hashes (wheels) y pasarlo a una imagen de contenedor propia.

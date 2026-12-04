# ADR-0006 — Voz local en CPU dentro de la mini VM (no MLX en el Mac) y código de Chatterbox incorporado

- **Estado**: Aceptado técnicamente (2026-09-28). Informativo para el usuario: no cambia la constitución.
- **Fecha**: 2026-09-28
- **Reauditoría**: 2026-12-27, o con cada aviso de seguridad de torch, transformers, diffusers o librosa.

## Contexto

La investigación (`investigacion/05` §4 y `06` §2.13–2.15) eligió **Chatterbox Multilingual** (Resemble AI, MIT, 26,6k★) con el ajuste fino **es-mx-latam** (MIT) como voz local. Recomendaba correrlo «vía mlx-audio» porque el paquete PyTorch `chatterbox-tts` 0.1.7 fija versiones con avisos: torch 2.6, transformers 5.2, diffusers 0.29 y gradio 6.8.

Al implementarlo aparecieron dos límites:

1. **MLX necesita Metal (macOS)** y no corre dentro de las mini VM Linux de apple/container. Correr la voz en el host rompería el principio II: todo el procesamiento de medios va aislado, sin red y con salidas acotadas.
2. `chatterbox-tts` 0.1.7 de PyPI (2026-03) es anterior al código que soporta los pesos v3 que usa el modelo latino.

## Decisión

- **Imagen `evp-voz`:** PyTorch 2.14 en CPU (la misma versión auditada de `evp-alineador`), `--network none --read-only`, usuario 1000 y pesos montados en solo lectura.
- **Código de Chatterbox incorporado** (`contenedores/evp-voz/terceros/`), del commit auditado `5de7a54`:
  - los 51 archivos coinciden con el hash git del árbol;
  - se borraron `tts.py`, `vc.py` y `tts_turbo.py`, y `__init__.py` se redujo;
  - todo está documentado en `ORIGEN.md`;
  - **no** se instala `chatterbox-tts` de PyPI.
- **Pesos solo desde rutas locales y en safetensors**, verificados por SHA-256 en `MODELOS.lock`: `ve.safetensors`, `t3_es_mx_latam.safetensors` y `s3gen_v3.safetensors`.
  - La única excepción es la voz base `conds.pt` (107 KB, tensores), que se carga con `weights_only=True` y `TORCH_FORCE_WEIGHTS_ONLY_LOAD=1`.
  - Nunca se llama a `from_pretrained` ni a `snapshot_download`.
- **Sustitutos mínimos propios** (`sustitutos/`) en vez de tres dependencias:
  - `torchaudio`: su última versión (2.11) exige torch 2.11, que tiene CVE-2025-3000. Se sustituye por `Resample`, `Spectrogram`, `InverseSpectrogram` y `TimeStretch` sobre `torch.stft`/`istft`, con la misma semántica. La marca de agua Perth carga su checkpoint **estricto** con ellos.
  - `omegaconf`: exige antlr4 4.9.3, que no tiene rueda binaria. Solo se usaba un `DictConfig` como valor por defecto.
  - `pkg_resources`: ya no viene en setuptools; la versión que lo trae tiene GHSA-h35f-9h28-mq5c. Perth 1.0.1 lo usaba para ubicar sus pesos.
- **Excluidos del requirements** (con `--no-deps`): las herramientas de desarrollo que `s3tokenizer` declara por error (`pre-commit` y su cadena).
- **Resultado:** OSV (2026-09-28) da **0 avisos en los 67 paquetes**.
- **Marca de agua Perth siempre**, y **verificada** frase por frase con su detector (1,0 = presente). Una frase sin marca verificada se regenera; si nunca la tiene, no se entrega (`MARCA_DE_AGUA_FALLIDA`).
- **Clonación de voz bloqueada** (`CLONACION_NO_DISPONIBLE`): necesita el banco de filtros Kaldi de torchaudio. Cuando haya un camino seguro, exigirá además un consentimiento registrado de la persona (FR-703, Ley 1581: dato biométrico).

## Consecuencias

- **Rendimiento:** unos 15 s de cómputo por segundo de voz en 8 núcleos (un explicativo de 60 s tarda unos 15 min). Es lento, pero todo queda en el equipo y sin pagar APIs.
- **Reproducible:** la misma semilla y el mismo guion dan el mismo audio (hash igual, probado en `test_fase7`).
- **Riesgo aceptado:** mantenemos 4 archivos propios que imitan APIs de terceros. Si esas APIs cambian, las pruebas de `test_fase7` y la carga estricta de Perth lo detectan.

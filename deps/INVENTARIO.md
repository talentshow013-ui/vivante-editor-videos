# Inventario de dependencias — Editor de Videos Pro

Regla (constitución, Principio II, y `specs/001-nucleo-editor/research.md` R20):

- **Dependencias directas**: ≥5.000★, licencia permisiva y auditoría limpia.
- **Dependencias transitivas**: se cubren con lock y hashes, más una auditoría OSV en cada actualización.
- **Caducidad**: una auditoría caduca a los 90 días o con cada versión mayor.

Última auditoría OSV: **2026-09-28** (se repite en cada cambio). Resultado: **0 avisos** en todo lo fijado:
host 13, evp-alineador 34, evp-vision 6 y evp-voz 67 paquetes (directos y transitivos).

## Host (orquestador) — `pyproject.toml` / `uv.lock` (70 hashes)

| Nombre | Versión | Fuente | ★ | Licencia | Tipo | Auditoría |
|---|---|---|---|---|---|---|
| pydantic | 2.13.5 | PyPI | 28,9k | MIT | directa | 2026-09-27 · OSV 0 |
| numpy | 2.5.3 | PyPI | 32,9k | BSD-3 | directa | 2026-09-27 · OSV 0 |
| pytest | 9.1.1 | PyPI | 14,5k | MIT | directa (dev) | 2026-09-27 · OSV 0 |
| ruff | 0.16.9 | PyPI | 40k+ | MIT | directa (dev) | 2026-09-27 · OSV 0 |
| pydantic-core, annotated-types, typing-extensions, typing-inspection | ver uv.lock | PyPI | — | MIT | transitiva (pydantic) | 2026-09-27 · hash |
| iniconfig, packaging, pluggy, pygments, colorama | ver uv.lock | PyPI | — | MIT/BSD/Apache | transitiva (pytest) | 2026-09-27 · hash |

## Contenedor `evp-media` — `contenedores/evp-media/Containerfile`

| Nombre | Versión | Fuente y verificación | ★ | Licencia | Tipo |
|---|---|---|---|---|---|
| Debian trixie-slim | digest `a99cfc51…1b20a` | Docker Official Images | — | varias (DFSG) | base (ADR-0003) |
| FFmpeg | 9.0.2 | ffmpeg.org · SHA-256 `8c385028…e002e` + GPG `FCF9 86EA 15E6 E293 A564 4F10 B432 2F04 D676 58D8` | 64,6k | GPL (con x264) | directa (ADR-0004) |
| whisper.cpp | v1.9.4 (`927cfce3…c3a`) | GitHub · commit verificado | 54,0k | MIT | directa |
| libx264, libzimg, libass, libfreetype, libharfbuzz, libfribidi, libvidstab, libsoxr, zlib | paquetes de trixie | apt firmado de Debian | — | GPL/LGPL/BSD/MIT | transitiva de FFmpeg |

## Contenedor `evp-alineador` — `contenedores/evp-alineador/uv.lock` → `requirements.txt` (74 hashes)

| Nombre | Versión | Fuente | ★ | Licencia | Tipo |
|---|---|---|---|---|---|
| python:3.12-slim-trixie | digest `f77ac9e4…4e51f` | Docker Official Images | — | PSF + DFSG | base (ADR-0003) |
| torch | 2.14.0+cpu | download.pytorch.org/whl/cpu (índice explícito, solo torch) | 103k | BSD-3 | directa |
| transformers | 5.17.0 | PyPI | 167k | Apache-2.0 | directa |
| safetensors | 0.8.0 | PyPI | 3k+ (org Hugging Face) | Apache-2.0 | directa* |
| tokenizers | 0.23.2 | PyPI | 10k+ | Apache-2.0 | directa |
| numpy | 2.5.3 | PyPI | 32,9k | BSD-3 | directa |
| 29 transitivas (huggingface-hub, filelock, fsspec, sympy, networkx, jinja2, regex, pyyaml, tqdm, httpx…) | ver `requirements.txt` | PyPI | — | permisivas | transitiva |

\* safetensors es el formato seguro que exige la constitución. La mantiene la organización Hugging Face, la misma de transformers (167k★), y se trata como parte de ese ecosistema.

## Runtime de sandbox

| Nombre | Versión | Verificación | ★ | Licencia |
|---|---|---|---|---|
| apple/container | 1.4.1 | pkg firmado "Apple Inc. - Containerization", notarizado, SHA-256 `c0d2716a…a6a4` | 50,3k | Apache-2.0 |
| Kernel de kata-containers (el que usa apple/container) | 3.32.0 | digest `8736c054…b5c8` (config de apple/container) | — | Apache-2.0 |

## Modelos — `modelos/MODELOS.lock`

| Modelo | Revisión | Huella | Licencia |
|---|---|---|---|
| ggml-large-v3-turbo.bin | ggerganov/whisper.cpp@5359861c | sha256 `1fc70f77…bc69` | MIT |
| ggml-silero-v5.1.2.bin | ggml-org/whisper-vad@9ffd54a1 | sha256 `29940d98…a2cf` | MIT |
| wav2vec2-large-xlsr-53-spanish (safetensors) | refs/pr/3@80106547 (SFconvertbot) | sha256 `89a23a74…9f69` + equivalencia con main@96d7e9b4 | Apache-2.0 |

## Contenedor `evp-motion` — `contenedores/evp-motion/Containerfile` (fase 3)

| Nombre | Versión | Fuente y verificación | ★ | Licencia | Tipo |
|---|---|---|---|---|---|
| Debian trixie-slim | digest `a99cfc51…1b20a` | Docker Official Images | — | varias (DFSG) | base (ADR-0003) |
| chromium-headless-shell + chromium-common | 154.0.8037.57-1~deb13u1 (versión fijada) | apt firmado de Debian (trixie-security) | Chromium: proyecto de Google (>20k★ en espejos) | BSD-3 y otras | directa (ADR-0005) |
| python3 | 3.13.5 (Debian) | apt firmado de Debian | — | PSF | directa (renderizador con biblioteca estándar) |

Digest de la imagen construida: `sha256:b7dc6c25…3aea` (2026-09-28). El sandbox propio de Chromium funciona dentro de la mini VM (`chromium_sandbox: true` en `IMAGENES.lock`).

## Recursos gráficos — `modelos/RECURSOS.lock` (fase 3)

Se bajan SOLO de `registry.npmjs.org` como tarballs. **No se ejecuta npm** ni ningún script de instalación. Doble huella: integridad sha512 de npm + sha256 propia. Se extraen únicamente los miembros listados, cada uno con su sha256.

| Recurso | Versión | ★ | Licencia | Auditoría |
|---|---|---|---|---|
| gsap (gsap.min.js, CustomEase.min.js) | 3.15.0 | 24k+ | GSAP Standard "no charge" (ADR-0001) | 2026-09-28: sin `fetch`, `XMLHttpRequest`, `eval` ni `Function(` |
| @fontsource-variable/inter | 5.3.0 | Inter 19k+ | OFL-1.1 | 2026-09-28 · woff2 (latin, latin-ext) |
| @fontsource-variable/geist | 5.3.0 | Geist (Vercel) | OFL-1.1 | 2026-09-28 · woff2 |
| @fontsource-variable/source-serif-4 | 5.3.0 | Adobe Fonts | OFL-1.1 | 2026-09-28 · woff2 |
| Bebas Neue (Dharma Type) | 2.000 | archivo local `~/Library/Fonts/BebasNeue-Regular.otf` · sha256 a4ff0520…49c060f | OFL-1.1 (en el propio archivo) | 2026-11-18 · nombres de ciudades del abogado (C1050) |

Las fuentes son datos (no código) y pasan por el OpenType Sanitizer de Chromium al cargarse.

## Contenedor `evp-vision` — `contenedores/evp-vision/` (fase 4)

| Nombre | Versión | Fuente y verificación | ★ | Licencia | Tipo |
|---|---|---|---|---|---|
| python:3.12-slim-trixie | digest `f77ac9e4…4e51f` | Docker Official Images | — | PSF + DFSG | base |
| opencv-contrib-python-headless | 4.14.0.94 | PyPI · hash | OpenCV 91k · wheels 5,4k | Apache-2.0 / MIT | directa (**nunca decodifica video**: su FFmpeg interno tiene CVE) |
| onnxruntime | 1.30.0 | PyPI · hash | 15k+ (Microsoft) | MIT | directa (`ORT_DISABLE_TELEMETRY=1` y `disable_telemetry_events()`; binario sin URLs de telemetría) |
| numpy | 2.5.3 | PyPI · hash | 32,9k | BSD-3 | directa |
| flatbuffers, packaging, protobuf | 25.12.19 · 26.3 · 7.36.2 | PyPI · hash | — | Apache / BSD | transitivas de onnxruntime |

OSV (2026-09-28): **0 avisos** en los 6 paquetes.

| Modelo | Revisión | Huella | Licencia |
|---|---|---|---|
| YuNet `face_detection_yunet_2023mar.onnx` | opencv/face_detection_yunet@3cc26e7f | sha256 `8f2383e4…2fa4` | MIT |
| MODNet `onnx/model.onnx` | Xenova/modnet@fa2fa546 | sha256 `07c308cf…84df9` | Apache-2.0 |

## Contenedor `evp-voz` — `contenedores/evp-voz/` (fase 7, ADR-0006)

| Nombre | Versión | Fuente y verificación | ★ | Licencia | Tipo |
|---|---|---|---|---|---|
| python:3.12-slim-trixie | digest `f77ac9e4…4e51f` | Docker Official Images | — | PSF + DFSG | base |
| Chatterbox (código) | commit `5de7a54` | **incorporado** (`terceros/`), hash git por archivo (51/51) | 26,6k | MIT | directa (NO el paquete de PyPI) |
| torch | 2.14.0+cpu | índice CPU de PyTorch · hash | 95k+ | BSD-3 | directa (igual que evp-alineador) |
| transformers · tokenizers · safetensors | 5.17.0 · 0.23.2 · 0.8.0 | PyPI · hash | 150k+ · 10k+ · 3k+ | Apache-2.0 | directas |
| diffusers | 0.40.0 | PyPI · hash | 30k+ | Apache-2.0 | directa (bloques del decodificador; sin pipelines del Hub) |
| librosa | 0.11.0 | PyPI · hash | 7,6k | ISC | directa |
| numpy · scipy | 2.5.3 · 1.18.1 | PyPI · hash | 32,9k · 14k | BSD-3 | directas |
| s3tokenizer | 0.3.0 | PyPI · hash | 535 | Apache-2.0 | transitiva de Chatterbox (lock + hash + OSV) |
| resemble-perth | 1.0.1 | PyPI · hash | 536 | MIT | transitiva de Chatterbox (marca de agua, siempre activa y verificada) |
| conformer · einops | 0.3.2 · 0.8.2 | PyPI · hash | lucidrains · 9k+ | MIT | transitivas |
| sustitutos propios | — | `sustitutos/` (torchaudio, omegaconf, pkg_resources) | — | propio | ver ADR-0006 |
| resto (67 en total) | ver `requirements.txt` | PyPI · hash | — | permisivas | transitivas |

- **Excluidos a propósito:**
  - `torchaudio`: exige torch 2.11 (CVE-2025-3000);
  - `omegaconf`: exige antlr4 sin rueda;
  - `pre-commit` y su cadena: `s3tokenizer` los declara por error.
- **OSV (2026-09-28): 0 avisos en los 67 paquetes.** Todos se instalan como rueda binaria (`--only-binary`).

| Modelo | Revisión | Huella | Licencia |
|---|---|---|---|
| Chatterbox `ve.safetensors` · `conds.pt` (voz base) | ResembleAI/chatterbox@5bb1f6ee | sha256 `f0921cab…1f63c` · `6552d705…87f4e` | MIT |
| es-mx-latam `t3_es_mx_latam.safetensors` · `s3gen_v3.safetensors` | ResembleAI/Chatterbox-Multilingual-es-mx-latam@27e595bf | sha256 `c66c4517…063f8` · `4a46190f…6c2cb` | MIT |

## Contenedor `evp-sonido` — `contenedores/evp-sonido/` (ADR-0012)

| Nombre | Versión | Fuente y verificación | ★ | Licencia | Tipo |
|---|---|---|---|---|---|
| python | 3.12-slim-trixie | digest `f77ac9e4…e51f` | — | PSF | base |
| FFmpeg | 9.0.2 | ffmpeg.org · SHA-256 + GPG (igual que evp-media); sin protocolos de red; con drawtext y rubberband | 64,6k | GPL | directa |
| earshot | 0.4.0 · commit `4ac3d2ac…0013` | GitHub · `git rev-parse` verificado | 4,5k | MIT | directa · **excepción ★ (ADR-0012)** · auditoría manual 2026-11-11 |
| real-sfx (Clipwing/skills) | commit `edbefcbc…ab7e` | GitHub · `git rev-parse` verificado | 0,1k | MIT (sonidos uisfx: CC0) | directa · **excepción ★ (ADR-0012)** · auditoría manual 2026-11-11 |
| torch | 2.15.0+cpu | download.pytorch.org/whl/cpu · hash | 90k+ | BSD-3 | transitiva (earshot) |
| transformers, huggingface-hub, librosa, scipy, numpy, scikit-learn, soundfile, soxr, pyloudnorm, matplotlib, pillow, numba… | ver `requirements.txt` | PyPI · **1.706 hashes** (`--require-hashes --only-binary`) | — | permisivas | transitivas |

Modelos (en `modelos/MODELOS.lock`, safetensors, solo lectura): CLAP `laion/larger_clap_general@16c8cc31` (Apache-2.0) y AST `MIT/ast-finetuned-audioset-10-10-0.4593@f826b80d` (BSD-3).

## Openverse (servicio, no dependencia)

`~/EditorVideosPro/herramientas/openverse/openverse.py`, solo con la librería estándar: API pública de WordPress, HTTPS verificado y sin claves. Licencias permitidas: CC0 y PDM, y CC BY con crédito. Registro con sha256 en `MATERIAL/5_RECURSOS/efectos_sonido/openverse/registro.json`.

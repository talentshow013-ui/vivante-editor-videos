# ADR-0012 · Diseño sonoro con Openverse, Real SFX y Earshot

- **Fecha:** 2026-11-11
- **Estado:** pedido por el usuario («necesitamos instalarte 3 cosas más»)

## Contexto

Los efectos de sonido de los videos de Iteria salían «a mano» por tiempos de palabra. Además, Claude no puede oír,
así que no podía juzgar si un sonido está bien elegido o mal sincronizado. El usuario pidió tres herramientas
gratuitas para resolverlo:

- **Openverse**, para buscar sonidos con licencia;
- **Real SFX**, para poner cada sonido en su cuadro;
- **Earshot**, para que Claude «escuche» y califique.

## Decisión

### 1. Openverse (api.openverse.org, de WordPress)

- **No se instala nada.** El script propio `~/EditorVideosPro/herramientas/openverse/openverse.py` usa solo la
  librería estándar, HTTPS con TLS verificado, sin claves y con un User-Agent genérico (nunca el correo del usuario).
- **No se usan los servidores MCP comunitarios de Openverse** (npx o uvx), para no ampliar la cadena de suministro.
- **Licencias:** por defecto solo **CC0 y PDM**. `--con-credito` permite **CC BY**, y el crédito queda en
  `CREDITOS.md`. Nunca se aceptan **NC** (los videos son comerciales), **ND** ni **SA**.
- **Descargas:** van a `MATERIAL/5_RECURSOS/efectos_sonido/openverse/`, con `registro.json` (sha256, autor,
  licencia, página de origen) y un límite de 30 MB y tipo audio por archivo. Son **datos no confiables**: en el host
  solo se guardan, y todo procesamiento ocurre en contenedor sin red.

### 2. Real SFX (Clipwing/skills)

- Commit `edbefcbc3474869e6cc1e8a7ca583b0efd0dab7e`. Scripts bajo licencia MIT; sonidos `uisfx` CC0.
- **Excepción a la regla de 5.000★** (el repo tiene 109★). Se justifica con una revisión manual del código:
  - `subprocess` siempre con lista de argumentos, nunca `shell=True`;
  - sin `eval` y sin `pickle`.
- **Partes que NO se usan:**
  - `listen.py`, que baja YAMNet sin versión fija;
  - `listen_page.py --lan`, que abre un servidor en `0.0.0.0` (prohibido);
  - `from_synth.py`, que ejecuta node.
- **Ejecución:** solo dentro de `evp-sonido`. Su configuración e índice viven en `/salida/.real-sfx`, y las
  bibliotecas de sonidos se montan en `/biblioteca/*` en solo lectura.

### 3. Earshot (Leonxlnx/earshot)

- Commit `4ac3d2ac2b151e1c23376f9ce7f3047a17050013`, versión 0.4.0, licencia MIT, 4.503★.
- **Excepción a la regla de 5.000★.** Revisión del código:
  - modelos con revisión fijada y pesos en **safetensors**, nunca pickle;
  - `np.load(allow_pickle=False)`.
- **Modelos** (1 GB, en `~/EditorVideosPro/modelos/earshot/hf`, montados en solo lectura):
  - CLAP `laion/larger_clap_general` en `16c8cc31…`;
  - AST `MIT/ast-finetuned-audioset-10-10-0.4593` en `f826b80d…`.
- **`earshot llm` queda prohibido:** sube el audio a Google Gemini. Dentro del contenedor tampoco puede funcionar,
  porque no hay red ni claves.
- **Uso por CLI dentro del contenedor, no como servidor MCP en el Mac.** Así su ffmpeg y PyTorch nunca tocan
  medios fuera del aislamiento.
- **Entorno de prueba en el host** (`~/EditorVideosPro/terceros/earshot/.venv`): lock con 1.896 hashes. Solo sirvió
  para bajar los modelos una vez; no se usa con medios.

### Imagen `evp-sonido` (`contenedores/evp-sonido/`)

- FFmpeg 9.0.2, verificado con SHA-256 y GPG igual que `evp-media`, compilado **sin protocolos de red**. Además
  incluye `drawtext` y `rubberband`, que usa Real SFX.
- Python 3.12, con un `requirements.txt` de 1.706 hashes y `torch==2.15.0+cpu`.
- Código de terceros copiado del commit exacto, verificado con `git rev-parse`.
- Se ejecuta siempre con `--network none --read-only --user 1000:1000`, y con `HF_HUB_OFFLINE` y
  `TRANSFORMERS_OFFLINE` activos.
- Su punto de entrada solo acepta tres órdenes:
  - `sonido earshot …`;
  - `sonido real-sfx <script> …` (nombre validado con `[a-z_]+`);
  - `sonido versiones`.

## Consecuencias

- **Auditoría:** las excepciones de estrellas se revisan cada 90 días o en cada versión mayor, como en el
  inventario.
- **Pendiente:** registrar las tres herramientas en `deps/INVENTARIO.md` y los modelos en `modelos/MODELOS.lock`.

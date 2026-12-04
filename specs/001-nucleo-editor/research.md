# Research — Fase 1: Núcleo del editor

**Fecha**: 2026-09-27 · **Spec**: [spec.md](spec.md) · **Plan**: [plan.md](plan.md)

Las decisiones se basan en la investigación del proyecto (`investigacion/`) y en verificaciones hechas
hoy en el equipo del usuario y en la API de GitHub.

## Verificaciones hechas en el equipo (2026-09-27)

| Qué | Resultado |
|---|---|
| Hardware / SO | Mac arm64, macOS 26.7 (25G229), 16 GB RAM, 10 CPU, 264 GB libres |
| FileVault | **Activado** → el volumen de trabajo ya está cifrado (constitución II) |
| apple/container 1.4.1 | Instalado desde el pkg firmado y notarizado por Apple (sha256 `c0d2716a…a6a4`); servicio activo |
| `--network none` | Un contenedor con esta opción da "Network unreachable" incluso por IP directa → **sin red real** |
| `--read-only`, `--user 1000:1000`, `--cpus`, `--memory` | Probados: disco raíz de solo lectura y usuario sin privilegios |
| Google Drive para escritorio | Instalado (`/Applications/Google Drive.app`, `~/Library/CloudStorage/GoogleDrive-…`) |
| Herramientas en el host | Node, Python 3.12, uv, gh. **No** hay Homebrew, ffmpeg ni whisper.cpp |

## Estrellas y licencias de las dependencias directas (API de GitHub, 2026-09-27)

| Proyecto | ★ | Licencia | Uso |
|---|---|---|---|
| FFmpeg/FFmpeg | 64,6k | LGPL/GPL | Procesamiento de medios, dentro del contenedor |
| ggml-org/whisper.cpp | 54,0k | MIT | Transcripción, dentro del contenedor |
| apple/container | 50,3k | Apache-2.0 | Sandbox de procesamiento |
| pytorch/pytorch | 103k | BSD-3 | Alineación forzada, dentro del contenedor |
| huggingface/transformers | 167k | Apache-2.0 | Carga de wav2vec2, dentro del contenedor |
| pydantic/pydantic | 28,9k | MIT | Modelo de datos y validación, en el host |
| numpy/numpy | 32,9k | BSD-3 | Análisis de audio, en el host |
| pytest-dev/pytest | 14,5k | MIT | Pruebas (solo desarrollo) |
| astral-sh/uv | 90,2k | Apache/MIT | Entorno Python y lock con hashes |

---

## R1 — Lenguaje del núcleo

- **Decisión**: Python 3.12, gestionado con **uv**.
  - El proyecto se declara en `pyproject.toml`, con `uv.lock` y hashes.
  - En el host solo se instalan **pydantic** y **numpy**, más **pytest** para desarrollo.
- **Razón**:
  - Todo el ecosistema de transcripción, alineación y análisis de audio y visión de las fases 1–7 es Python.
  - Mantener las dependencias del host al mínimo reduce la superficie de ataque (constitución II).
  - pydantic valida la línea de tiempo y genera su JSON Schema.
- **Alternativas**:
  - TypeScript/Node, nativo para HyperFrames: descartado para el núcleo. HyperFrames se invocará como proceso aparte en la fase 3.
  - Typer/Click para la CLI: descartado; basta `argparse` de la biblioteca estándar.

## R2 — Dónde corre cada proceso (aislamiento)

- **Decisión**: todo procesamiento de medios (ffprobe, ffmpeg, whisper.cpp y alineador) corre en **contenedores de apple/container** con estas opciones:

  ```
  --network none --no-dns --read-only --user 1000:1000 --cpus 8 --memory 8G --rm
  ```

  - **Montajes**:
    - originales y modelos, **solo lectura**;
    - salida, solo la carpeta de trabajo del proyecto concreto;
    - `/tmp` como tmpfs.
  - **Orquestador en el host** *(reemplazado; ver R17)*: el plan original era correr el orquestador Python bajo un perfil **Seatbelt** (`sandbox-exec`) que niega el tráfico IP (`deny network* (remote ip)`) en los subcomandos de ingesta, transcripción y render. Permite los sockets locales y XPC que usa `container`.
- **Razón**:
  - ffmpeg y los decodificadores procesan archivos de terceros, que son la superficie de ataque clásica.
  - Cada contenedor de apple/container es una mini máquina virtual. El aislamiento es más fuerte que el de un contenedor compartido.
  - Así no hace falta instalar Homebrew ni herramientas de medios en el host.
- **Alternativas**:
  - Herramientas en el host vía Homebrew: más superficie, e instalar requiere un `.pkg` o `curl | sh`.
  - Docker Desktop: propietario y con telemetría activada por defecto.
  - OrbStack: licencia comercial de pago (US$8/mes, verificado en orbstack.dev/pricing).
- **Riesgo**: la CPU dentro de la máquina virtual no tiene Metal ni VideoToolbox, así que el rendimiento se mide con SC-006 (ver R4 y R11).

## R3 — FFmpeg

- **Decisión**: compilar **FFmpeg n9.0.2** desde el tarball oficial, verificado con SHA-256 y firma GPG de ffmpeg.org, en una etapa de build de la imagen `evp-media`.
  - **Configuración**: `--disable-network --disable-protocols --enable-protocol=file,pipe --disable-autodetect --disable-doc --enable-gpl`.
  - **Librerías explícitas**: libx264, libzimg (zscale), libass, libfreetype, libharfbuzz, libfribidi, libvidstab y libsoxr, tomadas de los paquetes firmados de Debian.
- **Razón**:
  - Versión actual. Los CVE de julio afectan a 8.1.2.
  - Sin soporte de red **compilado**, que es defensa en profundidad además de `--network none`.
  - Incluye zscale, necesario para HDR→SDR, y libass para las fases siguientes.
- **Licencia**: con x264 el binario es GPL. Se usa como **programa aparte** invocado por proceso, así que no se mezcla con nuestro código ([ADR-0004](../../docs/adr/0004-ffmpeg-gpl-proceso-aparte.md)). No se distribuyen binarios, solo la receta (Containerfile).
- **Alternativas**:
  - ffmpeg del paquete de Debian trixie (7.1): más antiguo y con soporte de red.
  - `ffmpeg-full` de Homebrew: queda en el host.

## R4 — Transcripción

- **Decisión**: **whisper.cpp v1.9.4** (tag del commit `927cfce`, publicado el 2026-09-11), compilado en la imagen `evp-media` (CPU con NEON y OpenMP).
  - **Modelo**: `ggml-large-v3-turbo` del repo de modelos `ggerganov/whisper.cpp` en Hugging Face, con revisión fijada y SHA-256 en `modelos/MODELOS.lock`.
  - **VAD**: el propio VAD de whisper.cpp (modelo silero en ggml, revisión fijada).
  - **Opciones**:
    - `-l es`;
    - salida JSON completa con tiempos por token (`-ojf`);
    - timestamps DTW para `large.v3.turbo`;
    - `--prompt` inicial con muletillas del español ("Eh, este, o sea, mmm, pues, bueno…") para que el modelo **no las borre**. Whisper tiende a "limpiar" las disfluencias.
- **Razón**: la licencia MIT y el modelo MIT pasan la regla de admisión. Todo corre local y sin Python en el contenedor de transcripción.
- **Alternativas**:
  - whisper.cpp en el host con Metal, más rápido: queda como plan B si no se cumple SC-006, con la guardia de red de R17.
  - faster-whisper (CTranslate2): más dependencias.
  - Parakeet: menos de 5.000★.

## R5 — Tiempos exactos por palabra (alineación forzada)

- **Decisión**: segunda etapa de **alineación forzada CTC** con `jonatasgrosman/wav2vec2-large-xlsr-53-spanish` (Apache-2.0, revisión fijada y SHA-256).
  - **Dónde**: corre en la imagen `evp-alineador` (torch CPU + transformers, versiones exactas con hashes).
  - **Algoritmo**: el Viterbi de alineación está **implementado por nosotros**.
  - **Texto**: se normaliza para el vocabulario del modelo (minúsculas, tildes y ñ, números a palabras). Los tokens que no se pueden alinear se interpolan y se marcan con baja confianza.
- **Razón**:
  - Los tiempos DTW de Whisper no garantizan ±100 ms en el 90 % de las palabras (SC-004).
  - La alineación CTC es la técnica que usa WhisperX. Reimplementarla evita sus tres problemas (investigacion/06 §0): el modelo de español no comercial por defecto, un torch vulnerable fijado y la telemetría de pyannote.
- **Alternativas**:
  - WhisperX: aprobado por el usuario, pero **no hace falta** ([ADR-0002](../../docs/adr/0002-whisperx.md), superseded).
  - Solo DTW: se mide primero. Si cumple SC-004, el alineador queda opcional.
  - Montreal Forced Aligner: menos de 5.000★.

## R6 — Silencios y respiraciones

- **Decisión**:
  - **Silencios**: los huecos entre palabras de al menos 0,3 s (configurable), confirmados con el análisis de energía de `silencedetect`. El umbral es relativo al piso de ruido medido del clip, no un −40 dB fijo.
  - **Respiraciones y sonidos no transcritos**: huecos sin palabra con energía entre el piso de ruido + 6 dB y el nivel de voz, de 0,15 a 0,8 s de duración.
  - Todo se guarda como **regiones candidatas**, nunca como cortes.
- **Razón**: no requiere dependencias nuevas y se ajusta al ruido de cada grabación (celular frente a micrófono de solapa).

## R7 — Muletillas del español

- **Decisión**: catálogo editable más reglas de contexto:
  - pausa antes o después (≥150 ms);
  - alargamiento ("esteee", ≥350 ms);
  - posición (inicio de frase);
  - clase de la palabra siguiente, con un léxico cerrado de determinantes, preposiciones y verbos frecuentes.

  Así se distingue "este producto" (demostrativo) de "este…" (muletilla). También se proponen como candidatos los **sonidos vocalizados sin palabra** (R6), que es donde suelen esconderse los "eh" que Whisper borra.
- **Medición**: SC-005 (85 % de exhaustividad y 80 % de precisión) se mide sobre un conjunto de referencia etiquetado. Primero se usan grabaciones sintéticas con la voz en español del Mac (`say`); luego, las grabaciones reales que aporte el usuario.
- **Alternativas**: spaCy con `es_core_news_md`. La licencia del modelo está sin verificar (investigacion/07) y añade dependencias.

## R8 — Retomas

- **Decisión**:
  1. Se segmenta en frases por pausas de al menos 0,7 s o por puntuación.
  2. Se normaliza solo para comparar: casefold y NFD sin tildes, con una stoplist en español. El texto guardado conserva tildes y ñ.
  3. Hay **retoma** cuando el Jaccard de palabras de contenido es ≥0,34, o cuando coinciden 2 de los 3 primeros tokens, frente a las 4 frases siguientes dentro de 45 s.
  4. Hay **falso arranque** cuando una frase de menos de 4 s empieza igual que la siguiente.
  5. Por defecto se conserva la **última** toma completa. El resultado es un candidato con la toma descartable, la que se conserva y una confianza.
- **Razón**: son ideas del student-kit (investigacion/02 §2.3) reimplementadas y corregidas para el español. El kit original tiene la stoplist en inglés y su normalización `[^a-z0-9]` rompe las tildes.

## R9 — Frame rate variable → constante

- **Decisión**:
  - **Detección**: el clip es variable si la desviación de las duraciones de cuadro es >1 % de la media, o si `r_frame_rate` ≠ `avg_frame_rate`. Se analizan las marcas de tiempo de los paquetes con ffprobe.
  - **Cadencia de destino**: la estándar más cercana (23,976 / 24 / 25 / 29,97 / 30 / 50 / 59,94 / 60).
  - **Conversión**: `fps=<destino>` y `-fps_mode cfr` en el video, `aresample=async=1:first_pts=0` en el audio.
  - **Verificación**: el desfase entre el último cuadro y la duración del audio debe ser ≤1 cuadro (SC-003).
- **Razón**: práctica estándar para el material de celular (investigacion/conocimiento/01 §7).

## R10 — HDR y log → SDR Rec.709

- **Decisión**:
  - **Detección**:
    - `color_transfer` = `arib-std-b67` → HLG;
    - `smpte2084` → PQ;
    - side data con registro DOVI → Dolby Vision, que se trata por su capa base HLG o PQ y se marca en el informe.
  - **Conversión**: `zscale=t=linear:npl=100` → `format=gbrpf32le` → `zscale=p=bt709` → `tonemap=hable:desat=0` → `zscale=t=bt709:m=bt709:r=tv` → `yuv420p10le`, con etiquetas bt709 explícitas.
  - **Evidencia**: el informe incluye cuadros de muestra antes y después.
  - **Log**: los perfiles log (Apple Log, S-Log3, C-Log) se **marcan para revisión**. La conversión de Apple Log con una LUT generada desde su curva publicada queda como tarea posterior.
- **Razón**: el FR-012 pide convertir lo reconocido y **marcar** lo no reconocido. Una curva equivocada es peor que no convertir.
- **Alternativas**: libplacebo, de mayor calidad pero requiere GPU o Vulkan, que no hay en la máquina virtual.

> **Lección de implementación (2026-09-27):** en FFmpeg 9 las opciones de salida `-color_primaries`, `-color_trc` y `-colorspace` **no bastan** si los fotogramas llegan sin propiedades de color, porque el codificador usa las propiedades del fotograma. Toda cadena de video de entrega DEBE terminar en `setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv`, además de las opciones de salida, y verificarse con ffprobe. Es la causa típica del video "lavado".

## R11 — Copias de trabajo, proxies y rendimiento

- **Decisión**:
  - **Copia de trabajo**: solo se crea **cuando hace falta normalizar** (VFR, HDR o log). Si no, se referencia el original, montado como solo lectura.
    - H.264 High 10 (`yuv420p10le`), CRF 14, preset `veryfast`, GOP de 1 s y la misma resolución.
  - **Proxy**: lado corto de 720 px, H.264 8 bits, CRF 23, GOP de 0,5 s y el mismo frame rate que la copia de trabajo.
  - **Audio de trabajo**: WAV PCM de 24 bits a 48 kHz.
- **Paralelismo**: el proxy se genera primero. La transcripción, que solo usa el audio, corre **en paralelo** con la copia de trabajo.
- **Riesgo SC-006**: con 4K HDR y CPU sin aceleración, la copia completa puede acercarse al límite de 20 minutos. Se mide en las pruebas. Si no se cumple, se propone enmendar SC-006 con evidencia, sin bajar la calidad en silencio.

## R12 — Render determinista y huellas

- **Decisión**:
  - **Configuración de salida**:
    - x264 en su modo determinista por defecto, sin `--non-deterministic`, con `-threads 8` fijo;
    - `-fflags +bitexact -flags:v +bitexact -flags:a +bitexact -map_metadata -1`;
    - sin metadatos de fecha ni de handler;
    - AAC nativo de ffmpeg a 48 kHz.
  - **Huellas**:
    - SHA-256 del archivo;
    - `-f streamhash -hash sha256` de los flujos **decodificados**, que se comparan en SC-008.
  - **Versiones registradas en el informe**: digest de la imagen, `ffmpeg -version`, commit de whisper.cpp y hash de cada modelo.
- **Razón**: FR-034 y SC-008. La huella del contenido decodificado sigue siendo válida aunque cambie un detalle del contenedor MP4.

## R13 — Loudness

- **Decisión**:
  - `loudnorm` en dos pasadas:
    - la 1.ª mide en JSON;
    - la 2.ª aplica `linear=true` con `I=-14`, `TP=-1.5` y `LRA=11`. El margen de 0,5 dB es para los picos que añade la codificación AAC.
  - **Verificación sobre el archivo final**, con `ebur128=peak=true`. Pasa si |I − objetivo| ≤ 1 LU **y** TP ≤ −1,0 dBTP (SC-011).
  - Los objetivos por destino se pueden configurar en el perfil.
- **Razón**: investigacion/conocimiento/01 §5. La medición siempre se hace sobre el archivo final.

## R14 — Cortes, micro-fundidos y detección de clics

- **Decisión**:
  - **Bordes de corte**:
    1. Se ajustan primero a la palabra o el silencio más cercano (FR-028).
    2. Luego se cuantizan a la rejilla de cuadros del video.
  - **Render**: un `filter_complex` por segmento (`trim`/`setpts` en video; `atrim`/`asetpts` + `afade` de entrada y salida de 10 ms en audio, configurable entre 5 y 30 ms) y `concat`.
  - **Clics**: se extraen ventanas PCM de ±20 ms alrededor de cada corte **del archivo final**. En el host, numpy compara el pico de la primera diferencia con el RMS local. Si supera el umbral, el chequeo falla (SC-012).
- **Razón**: son las reglas de video-use (investigacion/03 §4) y del oficio (conocimiento/01 §5), reimplementadas.

## R15 — Almacenamiento de la línea de tiempo e historial

- **Decisión**:
  - **Fuente de verdad**: `linea-de-tiempo.json`, validado con pydantic y con JSON Schema exportado a `contracts/`.
  - **Transcripciones**: un archivo por medio (`transcripciones/<hash>.json`).
  - **Vista derivada**: `linea-de-tiempo.resuelta.json`, con los tiempos editados de palabras y anclas. Se regenera en cada cambio y nunca se edita a mano.
  - **Historial**: instantáneas completas comprimidas (`versiones/NNNN.json.gz`) más un `versiones/indice.json` con autor, fecha, descripción y hash.
  - **Robustez**:
    - escritura atómica (temporal, fsync y rename) con bloqueo `fcntl`;
    - si alguien edita `linea-de-tiempo.json` a mano, su hash ya no coincide con la última versión y se registra como **versión del usuario**. Nunca se sobrescribe (FR-031).
- **Razón**: la simplicidad le gana a los diffs. Unas 200 versiones de un proyecto de 30 minutos ocupan menos de 50 MB comprimidas, y el formato es fácil de auditar.
- **Alternativas**: JSON Patch (RFC 6902). Más complejo y más frágil ante ediciones manuales.

## R16 — Google Drive para escritorio

- **Decisión**: antes de importar, el host comprueba tres cosas:
  1. `st_flags & SF_DATALESS (0x40000000)`: el archivo es un marcador "solo en línea" del File Provider.
  2. El tamaño y la fecha de modificación son estables durante 5 s.
  3. No es un nombre temporal de sincronización.

  Si el archivo no está disponible, **no se fuerza la descarga**: se avisa en español que hay que marcarlo como "Disponible sin conexión".

  Las entregas se copian a `04-entregas` en Drive **solo con aprobación explícita**, porque eso significa subir a la nube (constitución VII).
- **Razón**: FR-007. Leer un archivo *dataless* dispara una descarga implícita y puede entregar un archivo parcial si falla.

## R17 — Cero tráfico de red (verificación)

> **Actualización 2026-09-27 (implementación):** se probó Seatbelt en el equipo del usuario. Bloquea la IP correctamente (`PermissionError`), pero **cualquier** proceso bajo `sandbox-exec`, incluso con `(allow default)`, hace que el CLI `container` deje de ver su servicio de launchd ("apiserver is not running"). Por eso Seatbelt se sustituye en el host por:
>
> 1. una **guardia de red en proceso**: `sys.addaudithook`, irrevocable, que bloquea connect, DNS, sendto y bind a IP, además de urllib;
> 2. un **test estático** que prohíbe importar librerías de red en `src/evp`;
> 3. la **verificación de que la imagen existe localmente** antes de cada `container run`, para evitar descargas implícitas;
> 4. la **medición con `nettop`** en las pruebas de aceptación (SC-009).
>
> Los contenedores siguen con `--network none` y FFmpeg sin soporte de red compilado.

- **Decisión**:
  - **Aplicación**:
    - contenedores con `--network none` y ffmpeg compilado sin red;
    - orquestador con la guardia de red en proceso (ver la actualización de arriba);
    - la ingesta, la transcripción y el render no importan librerías de red.
  - **Verificación en las pruebas de aceptación**:
    - una prueba intenta abrir un socket IP desde el orquestador y dentro del contenedor, y debe fallar;
    - durante una ejecución completa, `nettop` muestrea el tráfico por proceso y debe dar 0 bytes (SC-009).
- **Razón**: FR-041 y el principio II ("verificado con un monitor de salida", no solo leyendo la documentación).

## R18 — Espacio de trabajo en disco

- **Decisión**:
  - Los medios de los clientes **se quedan** en su carpeta de Drive. El proyecto los referencia por ruta y por huella.
  - El trabajo (derivados, transcripciones, línea de tiempo, renders e informes) vive en `~/EditorVideosPro/clientes/<cliente>/proyectos/<proyecto>/`, **fuera de Drive**, para que nada sensible se sincronice solo, dentro del volumen con FileVault.
  - Los modelos van en `~/EditorVideosPro/modelos/`, de solo lectura, con `modelos/MODELOS.lock` en el repo.
- **Razón**: aislamiento por cliente (FR-005), privacidad y ahorro de ancho de banda.

## R19 — Interfaz para el agente

- **Decisión**:
  - **CLI `evp`**: en español, con `--json` en todos los subcomandos para que el agente lea resultados estructurados.
  - **Skill `.claude/skills/editor-video/SKILL.md`**: documenta el flujo de la fase 1 y las reglas (nunca decidir cortes, preservar ediciones manuales, verificar antes de declarar terminado).
  - **Logs**: JSON lines **sin** texto de transcripciones ni datos personales (FR-043).
- **Razón**: la constitución (III, VII) y el uso como skills de Claude Code.

## R20 — Dependencias transitivas e imágenes base

- **Decisión**:
  - **Regla de ≥5.000★**: se aplica a las **dependencias directas**. Las transitivas se cubren con el lock y sus hashes, más una auditoría OSV en cada actualización, y todas se listan en `deps/INVENTARIO.md`.
  - **Imágenes base**: `debian:trixie-slim` y `python:3.12-slim-trixie` oficiales, **fijadas por digest**, con repositorios apt firmados. Esto queda registrado en [ADR-0003](../../docs/adr/0003-apple-container-sandbox.md).
- **Razón**: ninguna dependencia de Python tiene un árbol donde todo supere 5.000★. Exigirlo haría imposible usar torch o pydantic. Esta es una interpretación explícita de la constitución y se documenta en el plan (Complexity Tracking).

## R21 — Pruebas y material de prueba

- **Decisión**: pytest con cuatro grupos:
  - `unit` (modelo, recálculo, ajuste de bordes, muletillas y retomas sobre transcripciones sintéticas);
  - `contract` (esquemas y CLI);
  - `integration` (con contenedores);
  - `acceptance` (escenarios de la spec y medición de SC).

  El material de prueba se genera en local:
  - video con `testsrc2`, tonos y VFR simulado variando `setpts`;
  - HDR simulado codificando en PQ o HLG con zscale;
  - voz en español con `say` de macOS e inserción de silencios conocidos con `[[slnc N]]`, que dan referencias exactas de pausas.

  Cada validador tiene **controles negativos** (constitución, "Calidad del código").
- **Razón**: son pruebas reproducibles, sin descargar material de terceros ni usar datos de clientes.

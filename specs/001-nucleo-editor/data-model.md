# Data Model — Fase 1: Núcleo del editor

**Fecha**: 2026-09-27 · **Spec**: [spec.md](spec.md) · **Research**: [research.md](research.md)

## Convenciones

- **Tiempos**: en segundos, como decimal con resolución de microsegundos. Se redondean a 6 decimales al serializar.
  - Los tiempos de **origen** son relativos al inicio del medio.
  - Los tiempos **editados** son relativos al inicio de la línea de tiempo.
- **IDs**:
  - Medios: su SHA-256 en hexadecimal (64 caracteres).
  - Resto de entidades: prefijo + contador con ceros a la izquierda, estables dentro del proyecto (`w000123` palabra, `c0007` corte, `k0003` clip, `a0012` ancla, `cand0042` candidato).
- **Texto**: Unicode NFC. Los nombres de archivo originales se guardan tal cual, con tildes, ñ y espacios.
- **Archivos**: JSON UTF-8 con escritura atómica. El JSON Schema se genera desde los modelos (ver [contracts/linea-de-tiempo.schema.json](contracts/linea-de-tiempo.schema.json)).
- **Rutas en disco**: `~/EditorVideosPro/clientes/<cliente>/proyectos/<proyecto>/`.

## Entidades

### Cliente

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | slug | Único. Se deriva del nombre: minúsculas, sin tildes, con guiones |
| `nombre` | texto | Obligatorio. Se conservan tildes y ñ |
| `nicho` | enum | `inmobiliario` · `clinica_estetica` · `clinica_medica` · `cine_marca` · `otro` |
| `carpeta_medios` | ruta | Carpeta del cliente en Drive (brutos, referencias, marca, entregas). Debe existir |
| `creado` | fecha y hora | — |

**Carpetas** (FR-001):
- En Drive: `<carpeta_medios>/{01-brutos,02-referencias,03-marca,04-entregas}`.
- En el espacio de trabajo: `clientes/<id>/{perfil.json, proyectos/}`.

### PerfilMarca (FR-002, FR-003)

| Campo | Tipo | Reglas |
|---|---|---|
| `colores[]` | `{nombre, hex}` | Hex `#RRGGBB` válido |
| `tipografias[]` | `{familia, rol, licencia, prueba_licencia, archivo}` | `rol` ∈ `titulos`, `texto`, `subtitulos`, `cifras`. `licencia` ∈ `OFL`, `Apache-2.0`, `comercial_video`, `otra`. Si es `comercial_video` u `otra`, **`prueba_licencia` es obligatoria** (ruta o URL) |
| `personalidad_motion` | enum | `clinico_sereno` · `lujo_editorial` · `cine_epico` · `social_premium` · `arquitectonico` |
| `formatos[]` | enum | `9:16` · `16:9` · `4:5` · `1:1` (al menos uno) |
| `destinos_loudness` | mapa | Por defecto `redes: {I:-14, TP:-1}` y `youtube: {I:-14, TP:-1}`. Se puede sobrescribir |
| `estilo_grabacion` | `{camaras[], microfono, iluminacion, tipos_toma[], notas}` | Texto libre. Lo alimentan los ejemplos del usuario |
| `idioma` | código | `es-CO` por defecto |
| `moneda` | código | `COP` por defecto |

**Validación de tipografías** (FR-003):
- Se rechaza cualquier `familia` que coincida sin distinguir mayúsculas con esta lista: `SF Pro*`, `SF Compact*`, `New York*`, `system-ui`, `-apple-system`, `BlinkMacSystemFont`, `.SF NS*`.
- El error lleva un mensaje en español y sugiere Inter, Geist o Source Serif 4.
- Si no hay tipografías, el perfil usa Inter (OFL) por defecto.

### Proyecto (FR-004, FR-006, FR-044)

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | slug | Único dentro del cliente |
| `cliente_id` | ref | Debe existir |
| `nombre` | texto | — |
| `estado` | enum | `activo` · `cerrado` |
| `contiene_datos_salud` | bool | Obligatorio si el nicho es clínica (es `true` por defecto) |
| `consentimiento` | Consentimiento o null | **Obligatorio** si `contiene_datos_salud` |
| `medios[]` | ref Medio | — |
| `version_actual` | int | Apunta a la versión vigente de la línea de tiempo |
| `renders[]` | ref Render | — |
| `actualizado` | fecha y hora | Se actualiza en cada cambio |

**Transiciones**: `activo → cerrado` (opción de borrar derivados) → `activo` (reabrir). Al reabrir se valida que las huellas de los medios siguen iguales.

### Consentimiento (FR-006)

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | texto | Referencia al documento firmado, que vive fuera del sistema |
| `titular` | texto | Seudónimo o código, **nunca** el nombre del paciente |
| `alcance` | texto | Qué material y para qué uso |
| `permite_nube` | bool | `false` por defecto. En la fase 1 no hay envíos a la nube |
| `vence` | fecha | Si ya venció, se bloquea el render y se avisa |

### MedioOriginal (FR-007 a FR-010, FR-016)

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | sha256 | Huella del archivo completo. Si ya existe, es duplicado (FR-008) |
| `ruta_origen` | ruta | Dentro de `carpeta_medios`. Nunca se escribe en ella |
| `nombre_original` | texto | Tal cual, con tildes, ñ, espacios y emojis |
| `tamano_bytes`, `mtime` | int, fecha y hora | Sirven para detectar cambios posteriores |
| `tipo` | enum | `video` · `audio` |
| `datos_tecnicos` | DatosTecnicos | — |
| `estado` | enum | Ver transiciones |
| `sin_voz` | bool | `true` si no hay voz detectable. En ese caso se omite la transcripción |

**Transiciones**:
- **No disponible todavía**: `pendiente → no_disponible` (archivo *dataless* o inestable). Pasa a `pendiente` cuando se vuelve disponible.
- **Importación**: `pendiente → importando`, y de ahí a uno de estos estados:
  - `listo`;
  - `revision` (HDR o log no reconocido): se puede usar, con advertencia;
  - `rechazado` (corrupto o no soportado).

  Un error a mitad de la importación vuelve a `pendiente` sin dejar derivados parciales (escritura atómica).

### DatosTecnicos (FR-009)

```text
duracion_s, contenedor,
video?: { codec, perfil, ancho, alto, rotacion_grados, fps_nominal, fps_promedio, vfr: bool,
          bits, pix_fmt,
          color: { primarios, transferencia, matriz, rango },
          hdr: ninguno|hlg|pq|dolby_vision, log: ninguno|apple_log|slog3|clog|desconocido },
audio[]: { codec, canales, frecuencia_hz, duracion_s }
```

### Derivado (FR-011 a FR-014)

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | texto | `<medio_id>:<tipo>` |
| `medio_id` | ref | — |
| `tipo` | enum | `copia_trabajo` · `proxy` · `audio_trabajo` · `muestra` |
| `ruta` | ruta | Dentro del proyecto |
| `sha256` | hex | Huella del derivado |
| `parametros` | objeto | Frame rate de destino, conversión de color, códec, CRF |
| `herramientas` | objeto | Digest de la imagen y versión de ffmpeg |

**Regla**: `copia_trabajo` solo existe si hizo falta normalizar (VFR, HDR o log). Si no, las operaciones usan el original en modo de solo lectura (R11).

### InformeIngesta (FR-015)

- **Contenido**: `medio_id`, `conversiones[]`, `advertencias[]`, `muestras[]` (rutas de cuadros antes y después), `desfase_av_final_s`, `veredicto` (`listo`/`revision`/`rechazado`) y `mensaje_es`.
- **Formato**: ver [contracts/informes.md](contracts/informes.md).

### Transcripcion (FR-017 a FR-023)

| Campo | Tipo | Reglas |
|---|---|---|
| `medio_id` | ref | Una transcripción por medio con voz |
| `idioma` | código | `es` |
| `modelo` | `{nombre, sha256}` | Modelo de transcripción usado |
| `alineador` | `{nombre, sha256}` o null | null si solo se usó DTW |
| `palabras[]` | Palabra | Ordenadas por `inicio_s` y sin solaparse |
| `frases[]` | `{id, desde_palabra, hasta_palabra, inicio_s, fin_s, texto}` | — |
| `regiones[]` | `{tipo, inicio_s, fin_s, energia_db}` | `tipo` ∈ `silencio`, `respiracion`, `sonido_no_transcrito` |
| `candidatos[]` | Candidato | — |
| `advertencias[]` | texto | Por ejemplo, `multiples_voces` |

**Palabra**: `{id, texto (NFC), inicio_s, fin_s, confianza 0..1, alineada: bool}`. Se cumple `inicio_s < fin_s`.

**Candidato**:

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | texto | — |
| `tipo` | enum | `muletilla` · `retoma` · `falso_arranque` · `silencio_largo` · `sonido_no_transcrito` |
| `rango` | `{inicio_s, fin_s}` | Lo que se propone quitar, en tiempo de origen |
| `conserva` | `{inicio_s, fin_s}` o null | Para retomas: la toma que se conserva |
| `palabras[]` | ids | Palabras implicadas |
| `confianza` | 0..1 | — |
| `motivo` | texto (es) | Por ejemplo: "«este» alargado (0,52 s) seguido de pausa" |
| `estado` | enum | `pendiente` · `convertido_en_corte` · `descartado` |

**Regla FR-023**: la transcripción **nunca** crea cortes. Un candidato solo se vuelve `Corte` por una operación explícita sobre la línea de tiempo.

### LineaTiempo (FR-024 a FR-031) — fuente de verdad

| Campo | Tipo | Reglas |
|---|---|---|
| `esquema_version` | semver | `1.0.0` |
| `proyecto_id` | ref | — |
| `version` | int | Crece en cada cambio |
| `fps` | racional `{num, den}` | Por ejemplo `{30000, 1001}` |
| `resolucion` | `{ancho, alto}` | La del primer clip, salvo que se indique otra |
| `frecuencia_audio_hz` | int | `48000` |
| `pistas[]` | Pista | Una pista `video` principal es obligatoria si hay video |
| `cortes[]` | Corte | — |
| `anclas[]` | Ancla | — |

**Pista**: `{id, tipo: video|audio|musica|graficos|subtitulos, clips[]}`. En la fase 1 solo se renderizan las pistas `video` y `audio` principales. Las demás se guardan y se recalculan.

**Clip**: `{id, medio_id, entrada_s, salida_s, orden, origen: usuario|agente, bloqueado: bool}`. En la pista principal, los clips se encadenan por `orden`.

**Corte**:

| Campo | Tipo | Reglas |
|---|---|---|
| `id` | texto | — |
| `clip_id` | ref | Debe existir |
| `inicio_s`, `fin_s` | tiempo de origen | Pedidos por quien propone. Están dentro de `[entrada_s, salida_s]` del clip |
| `inicio_ajustado_s`, `fin_ajustado_s` | tiempo de origen | Bordes de **video**: tras el ajuste a palabra o silencio y a la rejilla de cuadros (FR-028) |
| `inicio_audio_s`, `fin_audio_s` | tiempo de origen | Bordes de **audio**, exactos en el hueco entre palabras. Si el hueco mide menos de un cuadro, el tramo entre el borde de video y el de audio se silencia con el micro-fundido. Así el video queda en cuadros exactos, sin desfase acumulado, y nunca se oye media palabra |
| `ajuste` | `{motivo, delta_inicio_s, delta_fin_s}` | Se registra siempre, aunque el delta sea 0 |
| `motivo` | `{categoria, texto}` | `categoria` ∈ `silencio`, `muletilla`, `retoma`, `falso_arranque`, `contenido`, `duracion`, `otro` |
| `confianza` | 0..1 | — |
| `origen` | enum | `usuario` · `agente` |
| `estado` | enum | `candidato` · `aprobado` · `rechazado` |
| `candidato_id` | ref o null | Candidato de transcripción del que salió |
| `bloqueado` | bool | `true` en todo corte creado o modificado por el usuario |

**Ancla**: `{id, tipo_elemento: subtitulo|grafico|efecto|marcador, elemento_ref, objetivo: {palabra_id} | {medio_id, tiempo_origen_s}, desplazamiento_s}`.

### LineaTiempoResuelta (vista derivada, nunca se edita a mano)

- **Contenido**: `version`, `duracion_total_s`, `segmentos[]` (`{clip_id, medio_id, desde_origen_s, hasta_origen_s, inicio_edit_s}`), `palabras[]` (`{id, medio_id, inicio_origen_s, fin_origen_s, inicio_edit_s|null, fin_edit_s|null, eliminada}`) y `anclas[]` (`{id, inicio_edit_s|null, estado: vigente|eliminada}`).
- **Cálculo**: el tiempo editado de un instante *t* del clip *k* es `inicio_edit(k) + (t − entrada(k)) − Σ duración de los cortes aprobados de k que terminan ≤ t`. Si *t* cae dentro de un corte aprobado, el elemento queda `eliminada` (FR-027). La operación es lineal en palabras + cortes.

### Version (FR-029)

- **Contenido**: `{numero, autor: usuario|agente, fecha, descripcion, sha256, archivo: versiones/NNNN.json.gz}`.
- **Índice**: vive en `versiones/indice.json`.
- **Volver a una versión**: crea una **nueva** versión con el contenido de la antigua y no borra ninguna.
- **Edición manual**: si el hash de `linea-de-tiempo.json` no coincide con la última versión, se registra una versión con `autor: usuario` antes de cualquier operación del agente.

### Render (FR-032 a FR-038)

- **Contenido**: `{id, version_linea_tiempo, modo: previsualizacion|master, destino, ruta, estado, inicio, fin, herramientas}`.
- **Transiciones**: `en_curso` → `completo` · `fallido` · `interrumpido`, y de `interrumpido` o `fallido` se vuelve a `en_curso` al relanzar.
- **Salida temporal**: el render escribe en `renders/.tmp-<id>/` y se mueve al terminar, así que un render interrumpido nunca deja un archivo final inválido.

### InformeVerificacion (FR-039, FR-040)

- **Contenido**:
  - `render_id`;
  - `archivo {sha256, tamano}`;
  - `huellas_decodificadas {video_sha256, audio_sha256}`;
  - `tecnico` (resolución, fps, códec, perfil, pix_fmt, etiquetas de color, duración y audio);
  - `loudness {integrado_lufs, true_peak_dbtp, lra, objetivo}`;
  - `sincronia {desfase_s}`;
  - `clics {revisados, fallidos[]}`;
  - `chequeos[]` (`{id, nombre, obligatorio, resultado: pasa|falla|no_aplica, valor, esperado, evidencia}`);
  - `veredicto: entregable|no_entregable`;
  - `motivos[]`;
  - `versiones` (imagen, ffmpeg, whisper.cpp, modelos y línea de tiempo).
- **Regla**: si falla cualquier chequeo con `obligatorio: true`, el veredicto es `no_entregable`.

## Reglas de validación de la línea de tiempo (FR-030)

1. Todo `medio_id` existe en el proyecto y su huella actual coincide con la registrada.
2. `entrada_s < salida_s` dentro de la duración del medio. En los cortes, `inicio < fin` dentro del rango del clip.
3. Los cortes **aprobados** de un mismo clip no se solapan. Si lo hacen, la operación se rechaza y sugiere fusionarlos. Los candidatos sí pueden solaparse.
4. La duración total resultante es mayor que 0.
5. Ningún borde ajustado cae dentro de una palabra.
6. Una operación del agente sobre un elemento con `origen: usuario` o `bloqueado: true` se rechaza (FR-031).
7. Si el consentimiento del proyecto está vencido, el render se bloquea.

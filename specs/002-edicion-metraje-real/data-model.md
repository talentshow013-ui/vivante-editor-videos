# Data model — Fase 2

Amplía el modelo de la fase 1 (`specs/001-nucleo-editor/data-model.md`). Convenciones iguales: tiempos en segundos (float, 6 decimales), IDs estables por proyecto y texto NFC.

## Línea de tiempo 1.1.0 (cambios)

| Entidad | Campo nuevo | Tipo | Regla |
|---|---|---|---|
| `LineaTiempo` | `esquema_version` | "1.0.0" \| "1.1.0" | Se guarda siempre como 1.1.0 |
| | `audio` | `AjustesAudio` | Por defecto: `cadena_voz=natural`, `room_tone=true`, `fundido_ms=10` |
| | `punch_in` | `PunchIn` | Por defecto: `activo=false`, `escala=1.12` (1,10–1,20) |
| | `musica` | `Musica` \| null | Una pista como máximo |
| | `inserciones` | `Insercion[]` | Sin solapes en tiempo de programa |
| `Corte` | `split_s` | float en [−0,5, 0,5] | <0 J, >0 L. 0 = corte recto |
| | `propuesta_id` | `eNNNN` \| null | Propuesta que lo creó |
| `Clip` | `split_s` | float en [−0,5, 0,5] | Desfase de la transición de audio al **entrar** en este clip |

### AjustesAudio

- `cadena_voz`: `ninguna` | `natural` | `limpieza`.
- `room_tone`: bool.
- `fundido_ms`: 5–30.

### PunchIn

- `activo`: bool.
- `escala`: 1,10–1,20.

### Musica

| Campo | Tipo | Regla |
|---|---|---|
| `medio_id` | sha256 | Medio de audio del proyecto con licencia registrada en el cliente |
| `inicio_programa_s` | ≥ 0 | Dónde entra la música en el programa |
| `ducking_db` | 12–18 | Profundidad bajo la voz (14 por defecto) |
| `nivel_relativo_lu` | −12–0 | Música sola respecto al diálogo (−4 por defecto) |
| `final` | `natural` \| `fundido` | `natural` = backtiming |
| `origen`, `bloqueado` | | Como en `Corte` |

### Insercion (B-roll)

| Campo | Tipo | Regla |
|---|---|---|
| `id` | `bNNNN` | |
| `medio_id` | sha256 | Medio de video del proyecto |
| `entrada_s` | ≥ 0 | Tiempo de origen del B-roll donde empieza |
| `ancla` | `{palabra_id}` \| `{medio_id, tiempo_origen_s}` | Sobre el plano principal |
| `desplazamiento_s` | float | Respecto al ancla |
| `duracion_s` | 1,2–8 | Tiempo de programa |
| `audio` | `ambiente` \| `silencio` | |
| `nivel_ambiente_db` | −40–0 | −20 por defecto |
| `ajustar_a_tiempo` | bool | Ajusta los bordes al tiempo musical más cercano (±0,25 s) |
| `origen`, `bloqueado` | | |

Estado resuelto (en la vista resuelta, no en el JSON): `vigente` | `ancla_eliminada` | `fuera_de_programa`.

## Propuesta de edición (`propuestas/eNNNN.json`)

```json
{
  "id": "e0001",
  "estilo": "redes",
  "creado": "…",
  "parametros": {"respiracion": [0.14, 0.20, 0.24], "umbral_silencio_s": 0.3,
                 "colchon_antes_s": 0.04, "colchon_despues_s": 0.08},
  "cortes": ["c0007", "c0008"],
  "resumen": {"duracion_antes_s": 0, "duracion_despues_s": 0, "porcentaje_quitado": 0,
              "por_categoria": {}, "split": {"j": 0, "l": 0, "factibles": 0, "total": 0},
              "saltos": {"total": 0, "cubiertos_broll": 0, "punch_in": 0, "sin_cubrir": 0}},
  "decisiones_implicitas": ["…"],
  "huella": "<sha256 del JSON canónico sin este campo>"
}
```

Estados: una propuesta es **vigente** mientras sus cortes candidatos existan. Al regenerar, la anterior queda **reemplazada**.

## Decisiones de revisión (archivo exportado por la página)

Ver `contracts/decisiones.schema.json`. Campos: `tipo`, `version`, `proyecto`, `propuesta_id`, `huella_propuesta` y `decisiones[]` (`corte`, `estado`). Máximo 5.000 decisiones y 1 MB. No lleva texto.

## Licencia (`clientes/<id>/licencias.json`)

| Campo | Tipo | Regla |
|---|---|---|
| `medio_id` | sha256 | |
| `titulo` | texto NFC | 1–200 |
| `tipo` | `musica` \| `stock_video` \| `efecto` | |
| `licencia` | texto NFC | 1–2000. Nombre o texto de la licencia |
| `usos` | lista de `redes` \| `publicidad` \| `youtube` \| `tv` | Al menos uno |
| `prueba` | texto | Ruta local o URL del comprobante (**no se descarga**) |
| `vence` | fecha \| null | |
| `registrado` | fecha y hora | |

## Caché (`<proyecto>/cache/<espacio>/<clave>.json`)

- `{espacio, version_algoritmo, medio_id, parametros, creado, datos}`.
- **Espacios**: `ritmo` (tempo, tiempos, tiempos fuertes, final, claridad) y `room_tone` (tramos, nivel_dbfs).

## Registro de render (añadidos)

- `montaje`: número de piezas de video y de audio, splits aplicados y recortados, inserciones vigentes y omitidas.
- `musica`: empalmes (origen → programa), final alineado (s), curva de ducking resumida (bloques) y licencia.
- `room_tone`: fuente (medio, rango) y parches.
- `transiciones_audio_s`: lista (sirve para los chequeos de clics y huecos).

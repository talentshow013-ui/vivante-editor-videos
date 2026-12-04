# Data model — Fase 3

Línea de tiempo **1.2.0** (acepta 1.0.0 y 1.1.0 y guarda 1.2.0). Contrato: [contracts/linea-de-tiempo.schema.json](contracts/linea-de-tiempo.schema.json).

| Entidad | Campo | Tipo | Regla |
|---|---|---|---|
| `LineaTiempo` | `subtitulos` | `Subtitulos` | Por defecto desactivados |
| | `graficos` | `Grafico[]` | |
| | `motion` | `Motion` | Personalidad: la del perfil, o la del nicho si no hay |
| `Subtitulos` | `activo` | bool | |
| | `estilo` | `frase` \| `palabra_clave` \| null | null: el de la personalidad |
| | `max_caracteres_linea` | 20–42 | 42 por defecto (Netflix) |
| | `max_lineas` | 1–2 | |
| `Grafico` | `id` | `gNNNN` | |
| | `tipo` | `rotulo` \| `titulo` \| `cifra` | |
| | `textos` | 1–3 textos NFC | rótulo: nombre y cargo o credencial · título: líneas · cifra: número y etiqueta |
| | `ancla` | `{palabra_id}` \| `{medio_id, tiempo_origen_s}` | Se recalcula con los cortes |
| | `desplazamiento_s` | float | |
| | `duracion_s` | 1–30 \| null | null: automática por hold de lectura |
| | `motivo` | 3–300 caracteres | Obligatorio (Q33) |
| | `origen`, `bloqueado` | | |
| `Motion` | `personalidad` | una de las 5 \| null | |
| | `grano` | 0–12 \| null | null: el de la personalidad |
| | `motion_blur` | bool | Solo actúa en las personalidades que lo usan |

## Especificación de animación (no se guarda: se calcula en cada render)

- **Elemento**: `id`, `capa` (`subtitulos` o `graficos`), `tipo`, `inicio_s`, `fin_s`, `hold` (tramo quieto y completo), `caracteres` y `datos` (textos).
- **Tween**: `elemento`, `selector`, `desde`, `hasta`, `inicio_s`, `duracion_s`, `curva` (token), `rol` (`hero`, `apoyo` o `texto`), `motivo` y `tipo` (`entrada`, `salida` o `contador`).

## Registro de render (añadido)

`graficos`: `personalidad`, `elementos`, `subtitulos`, `capas`, `renderizados` (cuadros dibujados frente a reutilizados), `navegador`, `segundos`, `fallos_auditoria`, `avisos` y `grano`.

Además se guardan `subtitulos.srt` y `graficos_comp/composicion.html` en la carpeta del render. Los PNG se borran.

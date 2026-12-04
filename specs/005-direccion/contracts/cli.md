# Contrato CLI — Fase 5

Todos los comandos aceptan `--json` y devuelven el sobre `{ok, comando, datos, advertencias, errores}`. **Ninguno usa red.**

## Brief

| Comando | Qué hace | Errores |
|---|---|---|
| `evp brief guardar -p REF --archivo brief.json` | Valida y guarda el brief. Devuelve los pendientes de confirmar y los avisos (jurisdicción) | `BRIEF_INCOMPLETO` (lista los campos que faltan), `BRIEF_INVALIDO`, `BEATS_INVALIDOS` |
| `evp brief mostrar -p REF` | Brief, pendientes y estado de la puerta 1 | `SIN_BRIEF` |
| `evp brief confirmar -p REF --campo C [--campo C2 …]` | **Solo por instrucción del usuario**: marca inferidos como confirmados | `CAMPO_NO_EXISTE`, `SIN_BRIEF` |

## Storyboard

| Comando | Qué hace | Errores |
|---|---|---|
| `evp storyboard esqueleto -p REF` | Crea el esqueleto desde los beats del brief aprobado | `PUERTA_ANTERIOR_NO_VIGENTE` |
| `evp storyboard guardar -p REF --archivo sb.json` | Valida y guarda | `STORYBOARD_INVALIDO`, `BLOQUES_SOLAPADOS`, `HUECO_EN_STORYBOARD`, `DURACION_FUERA_DEL_BRIEF`, `GRAFICO_SIN_MOTIVO`, `TOMA_NO_EXISTE` |
| `evp storyboard mostrar -p REF` | Storyboard y estado de la puerta 2 | `SIN_STORYBOARD` |
| `evp storyboard pagina -p REF [--abrir]` | Página local con miniaturas (sin red, sin scripts) | — |

## Puertas

| Comando | Qué hace | Errores |
|---|---|---|
| `evp puerta estado -p REF [--render rNNNN]` | Las cuatro puertas: pendiente, vigente o caducada | — |
| `evp puerta aprobar -p REF --puerta brief\|storyboard\|primer_corte\|master [--render rNNNN] --nota "…"` | **Solo por instrucción explícita del usuario.** Devuelve «lo que pediste / lo que decidí yo» | `BRIEF_CON_INFERIDOS`, `PUERTA_ANTERIOR_NO_VIGENTE`, `FALTA_RENDER`, `RENDER_NO_EXISTE`, `RENDER_NO_ES_MASTER`, `RENDER_NO_VERIFICADO`, `RENDER_DE_OTRO_CORTE`, `FALTA_NOTA` |

## Entrega

`evp entregar` suma la puerta `PUERTAS_PENDIENTES` (dice cuál falta o cuál caducó). El orden es: verificación → revisor → legal → puertas.

## Referencias

| Comando | Qué hace | Errores |
|---|---|---|
| `evp referencias analizar -c CLIENTE [--archivo RUTA …]` | Analiza los videos de `02-referencias` (o los dados, que deben estar dentro de la carpeta del cliente) | `REFERENCIA_FUERA_DE_LA_CARPETA`, `ARCHIVO_SOLO_EN_LINEA`, `MEDIO_CORRUPTO`, `SIN_REFERENCIAS` |
| `evp referencias mostrar -c CLIENTE` | Resumen y estilo sugerido | — |

`evp editar proponer` acepta ahora `--estilo` opcional: sin él, usa el estilo sugerido por las referencias. Si no hay referencias, usa `youtube`. La decisión aparece en «lo que decidí yo».

## Lecciones

| Comando | Qué hace | Errores |
|---|---|---|
| `evp leccion registrar (-c CLIENTE \| --global) --sintoma … --causa … --solucion … [--ambito …]` | Guarda una lección | `LECCION_CON_DATOS_PERSONALES`, `LECCION_INCOMPLETA` |
| `evp leccion listar [-c CLIENTE \| -p REF] [--ambito …]` | Lecciones del cliente y globales | — |

## Motion

`evp motion --velo si|no` enciende o apaga el velo de contraste automático.

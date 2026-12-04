# Contrato de la CLI `evp` — Fase 2 (añadidos)

Mismas convenciones que la fase 1 (`specs/001-nucleo-editor/contracts/cli.md`): sobre `--json`, códigos de salida 0/1/2/3/4/10, mensajes en español y guardia de red activa.

## Propuesta de corte

| Comando | Qué hace | `datos` |
|---|---|---|
| `evp editar proponer -p <ref> --estilo redes\|youtube\|premium [--sin-split]` | Genera la propuesta completa. Reemplaza solo los cortes `candidato` del agente. **No aprueba nada** | `{propuesta: {...}, resumen_es}` |
| `evp editar mostrar -p <ref> [--propuesta eNNNN]` | Muestra la propuesta vigente (o la indicada) con sus cortes y contexto | `{propuesta, cortes: [...]}` |
| `evp editar aprobar -p <ref> --propuesta eNNNN --todos [--excepto c0003,c0010] [--rechazar-excepto]` | **Solo con instrucción explícita del usuario.** Aprueba en bloque los candidatos de la propuesta con origen usuario. Con `--rechazar-excepto`, los exceptuados se rechazan | `{aprobados, rechazados, version}` |

## Revisión

| Comando | Qué hace | `datos` |
|---|---|---|
| `evp revision crear -p <ref> [--sin-render]` | Renderiza una previsualización con la propuesta aplicada (salvo `--sin-render`) y escribe `revision/eNNNN/index.html` | `{pagina, render_id}` |
| `evp revision abrir -p <ref>` | Abre la página en el navegador predeterminado (`open`, archivo local) | `{pagina}` |
| `evp revision aplicar -p <ref> --archivo <decisiones.json>` | Valida y aplica las decisiones de la página, todas o ninguna, con origen usuario | `{aprobados, rechazados, version}` |

**Errores**: `DECISIONES_INVALIDAS`, `PROPUESTA_NO_VIGENTE`, `HUELLA_NO_COINCIDE`, `CORTE_NO_PENDIENTE` (código 1).

## Audio y ajustes

| Comando | Qué hace |
|---|---|
| `evp lt ajustes -p <ref> [--cadena-voz ninguna\|natural\|limpieza] [--room-tone si\|no] [--fundido-ms N] [--punch-in si\|no] [--escala 1.12] [--resolucion 1920x1080]` | Cambia los ajustes de la línea de tiempo (nueva versión) |
| `evp lt corte split -p <ref> --corte cNNNN --desfase-s -0.066` | Fija el J/L de un corte. Con `--origen usuario`, el corte queda bloqueado. Valida la factibilidad |

## Música y licencias

| Comando | Qué hace |
|---|---|
| `evp licencia registrar -c <cliente> --medio <sha> --titulo "…" --tipo musica\|stock_video\|efecto --licencia "…" --usos redes,publicidad --prueba <ruta-o-url> [--vence AAAA-MM-DD]` | Registra la licencia. **No descarga nada** de la URL |
| `evp licencia listar -c <cliente>` | Lista las licencias |
| `evp musica analizar -p <ref> --medio <sha>` | Tempo, tiempos fuertes, final y claridad del pulso (se guarda en caché) |
| `evp musica poner -p <ref> --medio <sha> [--inicio-s 0] [--ducking-db 14] [--nivel-lu -4] [--final natural\|fundido]` | Pone la música en la línea de tiempo. Sin licencia: código 1 `MUSICA_SIN_LICENCIA` |
| `evp musica quitar -p <ref>` | Quita la música |

## B-roll

| Comando | Qué hace |
|---|---|
| `evp broll agregar -p <ref> --medio <sha> (--palabra wNNNNNN \| --tiempo-origen T) [--desplazamiento-s 0] --duracion-s D [--entrada-s 0] [--audio ambiente\|silencio] [--nivel-db -20] [--sin-ajuste-tiempo]` | Inserta un B-roll atado a una palabra o a un tiempo del plano principal |
| `evp broll quitar -p <ref> --insercion bNNNN` | Lo quita (el agente no puede quitar uno del usuario) |
| `evp broll listar -p <ref>` | Lista las inserciones con su tiempo de programa y estado |

## Caché

| Comando | Qué hace |
|---|---|
| `evp cache limpiar -p <ref>` | Borra la caché de análisis del proyecto (se recalcula cuando haga falta) |

## Cambios en comandos existentes

- `evp render` usa el montaje nuevo (J/L, room tone, música, B-roll, punch-in). Su registro añade `montaje`, `musica`, `room_tone` y `transiciones_audio_s`.
- `evp verificar` añade los chequeos `sin_huecos_room_tone`, `sin_bombeo` y `licencia_musica` (obligatorios cuando aplican) y `final_musica` y `porcentaje_split` (informativos).
- `evp proyecto cerrar --borrar-derivados` también borra `cache/`, `revision/` y `propuestas/`.

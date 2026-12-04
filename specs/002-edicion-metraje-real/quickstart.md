# Quickstart — Validar la Fase 2 de punta a punta

Comandos en [contracts/cli.md](contracts/cli.md) y entidades en [data-model.md](data-model.md). Requisitos e instalación: los mismos de la fase 1 (`specs/001-nucleo-editor/quickstart.md`). **La fase 2 no añade dependencias ni pasos con red.**

## Material de prueba (sintético y local)

```sh
uv run python tests/fixtures/generar.py --solo fase2
```

Genera en `tests/fixtures/salida/`:

| Archivo | Qué es |
|---|---|
| `voz_sala.mp4` | Voz en español con muletillas, una retoma y un falso arranque, más ruido de sala rosa (para medir huecos de room tone) |
| `musica_120.wav` | Batería 4/4 a 120 BPM: 32 compases, golpe final y cola de 3 s |
| `musica_ambiental.wav` | Colchón sin pulso (control negativo del análisis de ritmo) |
| `broll_1080p.mp4` | B-roll de 1920×1080 a 30 fps, 12 s, con ambiente |

## Escenarios

| # | Historia / SC | Pasos | Resultado esperado |
|---|---|---|---|
| 1 | US1, SC-201/202 | `evp editar proponer -p … --estilo redes`, y después `youtube` y `premium` | Todos los cortes quedan `candidato` (ninguno aprobado). "Este producto" no se corta. Se quita una toma de la retoma y el falso arranque. Respiraciones dentro del rango del estilo (±1 cuadro) |
| 2 | US1 (FR-209) | Aprobar un corte y rechazar otro; regenerar en otro estilo | Esos dos no cambian. Nada nuevo se solapa con ellos. Los candidatos viejos del agente se retiran |
| 3 | US2, SC-204 | `evp revision crear -p …` → abrir el HTML | Archivo local sin `http(s)://`, con CSP `default-src 'none'`. Original y editado. Clic salta 0,5 s antes del corte |
| 4 | US2, SC-203 | Exportar decisiones → `evp revision aplicar` | Cortes aprobados o rechazados con origen usuario y bloqueados |
| 5 | US2 (FR-214) | Aplicar decisiones alteradas: huella, otra propuesta, corte inexistente o ya decidido, campo extra, archivo gigante o enlace | Se rechazan todas **sin cambiar nada** |
| 6 | US3, SC-205/206 | Aprobar la propuesta premium de `voz_sala.mp4` → `evp render --modo master` | `sin_huecos_room_tone` pasa. Hay J/L con margen. Sincronía ≤ 1 cuadro. Sin clics |
| 7 | US4 (FR-221) | `evp musica poner` sin licencia | Código 1, `MUSICA_SIN_LICENCIA` |
| 8 | US4, SC-207/208/209 | `evp licencia registrar …` → `evp musica poner` → render máster | 120 BPM ±1. Final alineado ≤ 1 cuadro. Empalmes en tiempo fuerte, o entrada a mitad de la pista si el video es corto. 0 bombeos. Entregable a −14 LUFS ±1 |
| 9 | US4 (FR-225) | `evp musica analizar` con `musica_ambiental.wav` | `pulso_claro: false`: no se fuerza la rejilla |
| 10 | US5 | `evp broll agregar --palabra …` → el usuario rechaza un corte anterior → `evp broll listar` | El B-roll se corre con su palabra. En el render llena el cuadro (sin barras) |
| 11 | US5 (FR-229) | `evp lt ajustes --punch-in si` con material 720p → salida 720p | No hay zoom digital. Avisa `PUNCH_IN_SIN_RESOLUCION` |
| 12 | SC-211 | Suite completa | Las pruebas de la fase 1 siguen verdes. Huellas idénticas entre dos renders |
| 13 | SC-009 | `tests/acceptance/test_flujo_seguro.py` (ahora incluye propuesta, revisión y aprobación) | 0 bytes de red en el árbol de procesos del flujo y en las mini VMs, con control positivo |

## Pruebas automáticas

```sh
uv run pytest tests/unit tests/contract                          # rápidas
uv run pytest tests/integration/test_fase2.py -m contenedor      # fase 2 con contenedores
uv run pytest tests -m "not muy_lento"                           # todo
```

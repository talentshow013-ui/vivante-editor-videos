# Quickstart — Validar la Fase 1 de punta a punta

Guía para comprobar que la fase 1 funciona. Los comandos están en [contracts/cli.md](contracts/cli.md), las entidades en [data-model.md](data-model.md) y los formatos de informe en [contracts/informes.md](contracts/informes.md).

## Requisitos previos

- Mac con Apple Silicon y macOS 26 o superior, con FileVault activado (`fdesetup status` → "On").
- apple/container ≥1.4 con el servicio activo (`container system status` → `running`).
- Python 3.12 y uv.
- Google Drive para escritorio, con la carpeta del cliente marcada como "Disponible sin conexión".

## Instalación (los únicos pasos que usan red)

```sh
uv sync --frozen                              # dependencias del host verificadas por hash
uv run evp entorno construir-imagenes --confirmo
uv run evp modelos descargar --confirmo
uv run evp entorno verificar                  # todo en "pasa"; listo: true
```

**Resultado esperado de `entorno verificar`**:
- `container_activo`: pasa.
- `imagenes_digest`: pasa.
- `contenedor_sin_red`: pasa. El intento de red dentro del contenedor **falla**, como debe.
- `modelos_sha256`: pasa.
- `modelos_solo_lectura`: pasa.
- `filevault`: pasa.
- `guardia_red`: pasa.
- `constructor_apagado`: pasa. El constructor de imágenes, que usa la red, no queda encendido.

## Material de prueba (sintético y local)

```sh
uv run python tests/fixtures/generar.py
```

Genera en `tests/fixtures/salida/`:
- `vfr_10min.mp4`: celular simulado con frame rate variable y un tono de sincronía cada 60 s.
- `hdr_hlg.mov` y `hdr_pq.mov`.
- `log_desconocido.mp4`.
- `voz_es.wav` y `voz_es.mp4`: voz en español generada con `say`, con muletillas, una retoma y silencios de duración conocida.
- `solo_musica.wav`, `corrupto.mp4` y `nombre con tildes y ñ ✨.mp4`.

## Escenarios de validación

| # | Historia / SC | Pasos | Resultado esperado |
|---|---|---|---|
| 1 | US1, SC-001 | `evp cliente crear …` → `evp perfil guardar` con un perfil válido → `evp proyecto crear …` → registrar un corte → guardar una instantánea de `proyecto estado --json` → cerrar la terminal → abrir una nueva → `evp proyecto estado --json` | El estado es idéntico a la instantánea. Las carpetas `01-brutos … 04-entregas` existen |
| 2 | US1 (FR-003) | `evp perfil guardar` con `"familia": "SF Pro Display"` | Código 1, `TIPOGRAFIA_NO_PERMITIDA`, con sugerencia de Inter o Geist |
| 3 | US2, SC-002, SC-003 | Anotar la huella → `evp ingesta importar -p … vfr_10min.mp4` → volver a sacar la huella | La huella del original no cambia. El informe dice `vfr: true` y `desfase_av_final_s ≤ 0,0333` |
| 4 | US2 (FR-012) | Importar `hdr_hlg.mov`, `hdr_pq.mov` y `log_desconocido.mp4` | Los HDR quedan `listo` con conversión `hdr_a_sdr`, etiquetas bt709/tv y muestras antes y después. El log queda `revision` con `LOG_NO_RECONOCIDO` |
| 5 | US2 (FR-007) | Marcar un archivo de Drive como "solo en línea" e importarlo | Código 2, `MEDIO_NO_DISPONIBLE`, con instrucciones en español. No se crea ningún derivado |
| 6 | US2 (FR-008, FR-016) | Importar dos veces el mismo archivo; importar `corrupto.mp4` y `nombre con tildes y ñ ✨.mp4` | Duplicado detectado. El corrupto es rechazado con un mensaje claro. El nombre con tildes, ñ y emoji se conserva tal cual |
| 7 | US3, SC-004, SC-005 | `evp transcribir -p … --medio <voz_es>` → comparar con la referencia de `tests/fixtures/salida/voz_es.referencia.json` | ≥90 % de los límites de palabra a <100 ms. Las muletillas marcadas cumplen la exhaustividad y precisión de SC-005. El "este" demostrativo no se marca. La retoma aparece como candidato. **0 cortes creados** |
| 8 | US3 (FR-017), SC-009 | Repetir el escenario 7 con el Wi-Fi apagado y con `nettop` midiendo | Se completa igual. 0 bytes de red |
| 9 | US4, SC-007 | `evp lt crear` → proponer 3 cortes desde candidatos → aprobarlos → editar uno como usuario → `lt volver --version N` | Los tiempos editados coinciden con el cálculo esperado. Un ancla dentro de un corte queda `eliminada`. Volver a la versión N reproduce su contenido y crea una versión nueva. El recálculo tarda <2 s en el proyecto de 30 min |
| 10 | US4 (FR-031) | Editar a mano `linea-de-tiempo.json` y después hacer una operación con `--origen agente` sobre ese corte | Se registra primero una versión `autor: usuario`. La operación del agente sobre el corte bloqueado termina con código 1, `ELEMENTO_DEL_USUARIO` |
| 11 | US5, SC-008, SC-012 | `evp render --modo master` dos veces sobre la misma versión | Mismas `huellas_decodificadas`. 0 clics en los cortes |
| 12 | US5 (FR-035) | Detener el servicio de contenedores (`container system stop`) y lanzar un render | Código 3. El render se niega a correr sin aislamiento |
| 13 | US5 (FR-038) | Interrumpir un render (Ctrl+C) y relanzarlo | El proyecto queda válido y el segundo intento se completa |
| 14 | US6, SC-010, SC-011 | Render normal → `verificacion.json`; provocar un true peak > −1 dBTP con un ajuste de prueba | El primero es `entregable` (I dentro de −14 ±1 y TP ≤ −1). El segundo es `no_entregable` con el motivo `true_peak` |
| 15 | FR-043 | `grep` de palabras de la transcripción en los logs del proyecto | 0 coincidencias |

## Pruebas automáticas

```sh
uv run pytest tests/unit tests/contract                # rápidas, sin contenedores
uv run pytest tests/integration tests/acceptance -m contenedor   # requieren imágenes y modelos
```

Cada validador tiene controles negativos: casos preparados para fallar, que **deben** fallar.

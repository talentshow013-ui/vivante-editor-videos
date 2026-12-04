# Tasks: Edición de metraje real

**Input**: [spec.md](spec.md), [plan.md](plan.md), [research.md](research.md), [data-model.md](data-model.md), [contracts/](contracts/)

**Tests**: obligatorios (constitución: validadores con controles negativos). Cada historia empieza por sus pruebas. Todas las tareas quedaron hechas el 2026-09-28.

## Phase 1: Setup

- [X] T201 Fixtures sintéticos nuevos en `tests/fixtures/generar.py`: `voz_sala.mp4` (voz `say` + ruido de sala rosa a −52 dBFS e inhalaciones sintéticas), `musica_120.wav` (120 BPM, 4/4, acento en tiempos fuertes, 70 s con golpe final y cola), `musica_ambiental.wav` (sin pulso) y `broll_1080p.mp4` (1920×1080, 30 fps, 12 s, con ambiente)
- [X] T202 [P] `specs/002-edicion-metraje-real/checklists/requirements.md`

## Phase 2: Foundational (bloquea todas las historias)

- [X] T203 [P] Pruebas de `audio/wav.py` en `tests/unit/test_wav.py`: ida y vuelta 16/24/32/float, lectura por bloques y controles negativos (no RIFF, formato comprimido, más de 8 canales, tamaño falso)
- [X] T204 [P] `src/evp/audio/wav.py`: lector con memmap y escritor por bloques (PCM y float32)
- [X] T205 [P] Pruebas de `proyecto/cache.py` (clave por contenido, entrada corrupta descartada, aislamiento entre proyectos) en `tests/unit/test_cache.py`
- [X] T206 [P] `src/evp/proyecto/cache.py` + `evp cache limpiar` + borrado en `proyecto cerrar --borrar-derivados`
- [X] T207 Línea de tiempo 1.1.0 en `src/evp/linea_tiempo/modelo.py` (AjustesAudio, PunchIn, Musica, Insercion, `Corte.split_s`, `Corte.propuesta_id`, `Clip.split_s`), migración desde 1.0.0 y contrato `contracts/linea-de-tiempo.schema.json`. Actualizar `tests/contract/test_esquema_lt.py` al contrato vigente y añadir la prueba de migración
- [X] T208 [P] Pruebas del montaje en `tests/unit/test_montaje.py`: cuadros y muestras exactos, sin deriva con 300 cortes a 29,97, silenciado δ de la fase 1, J/L que mantienen la sincronía, controles negativos
- [X] T209 `src/evp/render/montaje.py`: resuelta + cortes + clips → piezas de video (cuadros) y de audio (muestras), transiciones y valles
- [X] T210 Reescribir `src/evp/render/plan_render.py` sobre el montaje (trim/tpad/end_frame, aresample+atrim por muestras, concat por separado, entradas de camas, cadena de voz, limitador) y actualizar `tests/unit/test_plan_render.py`
- [X] T211 `src/evp/render/ejecutar.py` con el montaje nuevo, las camas y el registro ampliado. Las pruebas de integración de la fase 1 siguen verdes

## Phase 3: US1 — Propuesta de corte (P1) 🎯

- [X] T212 [P] [US1] Pruebas de `edicion/propuesta.py` en `tests/unit/test_propuesta.py`: respiraciones por estilo y contexto, colchones, inhalación entera, muletillas, retomas, falsos arranques, fusión, tramos cortos absorbidos y controles negativos ("este producto" y ningún corte dentro de palabra)
- [X] T213 [P] [US1] `src/evp/edicion/estilos.py` y `src/evp/edicion/propuesta.py`
- [X] T214 [US1] `src/evp/edicion/__init__.py`: `proponer` (reemplaza solo candidatos del agente, respeta rechazados y del usuario), propuesta en `propuestas/eNNNN.json` con huella y resumen "lo que pediste / lo que decidí yo", `mostrar`, `aprobar` en bloque y CLI `editar`
- [X] T215 [US1] Prueba de integración `tests/integration/test_propuesta.py` con `voz_es.mp4`: 3 estilos, regeneración que respeta decisiones y 0 cortes aprobados solos

## Phase 4: US2 — Revisión local (P1)

- [X] T216 [P] [US2] Pruebas de `edicion/revision.py` en `tests/unit/test_revision.py`: página sin `http(s)://`, CSP con hashes correctos, datos escapados (`</script>`), decisiones válidas aplicadas con origen usuario y controles negativos (otra propuesta, huella alterada, corte inexistente o ya decidido, campo extra, archivo gigante) sin cambios parciales
- [X] T217 [US2] `src/evp/edicion/revision.py` (página, reproductor virtual, exportación y aplicación todo o nada) y CLI `revision crear|abrir|aplicar`
- [X] T218 [US2] `recalculo.resolver(..., estados=…)` para renderizar la propuesta con los candidatos aplicados

## Phase 5: US3 — Sonido de diálogo (P2)

- [X] T219 [P] [US3] Pruebas de `audio/room_tone.py` (elige el tramo más estable; parches con rampas; loop con fundido) en `tests/unit/test_room_tone.py`
- [X] T220 [P] [US3] Pruebas de `edicion/split.py` (factibilidad por zonas de voz, J con inhalación, L tras fin de frase, objetivo 30–60 %, nunca suena una palabra quitada) en `tests/unit/test_split.py`
- [X] T221 [US3] `src/evp/audio/room_tone.py`, `src/evp/edicion/split.py` y `src/evp/render/camas.py` (room.wav)
- [X] T222 [P] [US3] Pruebas de `verificacion/huecos.py` con control negativo (hueco de silencio digital provocado) en `tests/unit/test_huecos.py`
- [X] T223 [US3] `src/evp/verificacion/huecos.py`, chequeo `sin_huecos_room_tone` e informativo `porcentaje_split`, y comando `lt corte split`
- [X] T224 [US3] Prueba de integración `tests/integration/test_sonido.py`: render de `voz_sala.mp4` con propuesta aprobada, sin huecos, J/L en rango y sincronía ≤ 1 cuadro

## Phase 6: US4 — Música (P2)

- [X] T225 [P] [US4] Pruebas de `audio/lufs.py` contra tonos de referencia (1 kHz a −20 dBFS ≈ −23 LUFS en estéreo) en `tests/unit/test_lufs.py`
- [X] T226 [P] [US4] Pruebas de `audio/ritmo.py` con clics sintéticos (100, 120 y 128 BPM, tiempos fuertes, final y cola, pulso no claro) en `tests/unit/test_ritmo.py`
- [X] T227 [P] [US4] Pruebas de `audio/musica.py` (quitar y repetir compases, final alineado, empalmes en tiempo fuerte, residuo, ducking sin bombeo, profundidad) en `tests/unit/test_musica.py`
- [X] T228 [US4] `src/evp/audio/lufs.py`, `src/evp/audio/ritmo.py` y `src/evp/audio/musica.py`
- [X] T229 [US4] `src/evp/proyecto/licencias.py` + CLI `licencia registrar|listar` con controles negativos (sin prueba, sin usos, medio inexistente)
- [X] T230 [US4] CLI `musica analizar|poner|quitar`, camas.wav con música y ambiente, chequeos `licencia_musica`, `sin_bombeo` y `final_musica`
- [X] T231 [US4] Prueba de integración `tests/integration/test_musica.py`: pieza más corta y más larga que la pista, final alineado ≤ 1 cuadro, loudness y true peak en rango

## Phase 7: US5 — B-roll y punch-in (P3)

- [X] T232 [P] [US5] Pruebas de `edicion/broll.py` (resolución por palabra, ancla eliminada, solapes, duración, ajuste a tiempo musical, saltos cubiertos, punch-in con y sin resolución de sobra) en `tests/unit/test_broll.py`
- [X] T233 [US5] `src/evp/edicion/broll.py` + CLI `broll agregar|quitar|listar` y `lt ajustes`
- [X] T234 [US5] Prueba de integración `tests/integration/test_broll.py`: B-roll 1080p sobre voz, sigue a su palabra tras un corte y render sin letterbox

## Phase 8: Polish

- [X] T235 Skill `editor-video` actualizado (flujo de la fase 2 y reglas duras nuevas)
- [X] T236 `quickstart.md` y `checklists/validacion.md` con la evidencia de la ejecución completa
- [X] T237 ruff limpio, suite completa (`-m "not muy_lento"`), determinismo del render nuevo y red 0 bytes
- [X] T238 `memoria.md` e inventario (sin dependencias nuevas) al día

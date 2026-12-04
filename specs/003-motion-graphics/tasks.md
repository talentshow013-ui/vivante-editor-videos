# Tasks: Motion graphics y subtítulos que no se ven "IA"

**Tests**: obligatorios, con controles negativos. Todas las tareas quedaron hechas el 2026-09-28.

## Phase 1: Setup

- [X] T301 `modelos/RECURSOS.lock` (GSAP 3.15.0 y fuentes OFL con sha512 de npm y sha256) y descarga en el módulo con red (`descargar.py --recursos`), sin ejecutar npm
- [X] T302 `contenedores/evp-motion/` (Containerfile con Chromium 154 fijado y `renderizar.py` CDP por tubería) y construcción `--solo evp-motion` con prueba de sandbox registrada en `IMAGENES.lock`

## Phase 2: Foundational

- [X] T303 Línea de tiempo 1.2.0 (`Subtitulos`, `Grafico`, `Motion`), contrato y pruebas de migración y control negativo
- [X] T304 [P] `graficos/tokens.py` (curvas, 5 personalidades y escalado) y `graficos/zonas.py`

## Phase 3: US1 — Subtítulos (P1)

- [X] T305 [P] Pruebas de segmentación (Netflix, palabra funcional en 200 textos al azar, pirámide, pausas, palabra clave y SRT) en `tests/unit/test_subtitulos.py`
- [X] T306 `graficos/subtitulos.py`

## Phase 4: US2 — Rótulos, títulos y cifras (P1)

- [X] T307 `graficos/especificacion.py` (recetas de oficio, holds redondeados hacia arriba a la rejilla y formato COP)
- [X] T308 `graficos/composicion.py` (HTML autocontenido, CSP por hash y runtime sin estado) y `tests/unit/test_composicion.py`

## Phase 5: US3 — Anti-IA (P1)

- [X] T309 `graficos/anti_ia.py` (Q1, Q2, Q4, Q5, Q7, Q8, Q9, Q10, Q11, Q13, Q29, Q30 y Q33 sobre la especificación; Q12, Q19, ZONA, FUENTE y NO_VISIBLE sobre los cuadros) y `tests/unit/test_anti_ia.py` (5 personalidades × 2 formatos pasan; cada regla falla en su control)

## Phase 6: US4 — Render aislado (P2)

- [X] T310 `graficos/render.py` (plan de cuadros con reutilización, ejecución en evp-motion y auditoría)
- [X] T311 Composición sobre el metraje en `render/plan_render.py` (4:4:4, BT.709 tv, motion blur por subcuadros y grano) y en `render/ejecutar.py` (revisión anti-IA antes del render, SRT y limpieza de PNG)
- [X] T312 Chequeo obligatorio `graficos_anti_ia` en la verificación
- [X] T313 `tests/integration/test_graficos.py` (alfa, reutilización, determinismo, subcuadros, excepción JS y zona) y `tests/integration/test_fase3.py` (punta a punta, color exacto con control negativo, rechazo anti-IA, motion blur + grano)

## Phase 7: Polish

- [X] T314 CLI (`subtitulos`, `grafico`, `motion`, `recursos`) y skill `editor-video`
- [X] T315 ADR-0005, inventario de dependencias, data-model, contratos y quickstart

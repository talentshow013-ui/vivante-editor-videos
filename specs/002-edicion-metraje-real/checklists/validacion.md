# Validación de la Fase 2 — quickstart y criterios de éxito

**Fecha**: 2026-09-28 · **Equipo**: Mac arm64, macOS 26.7, 16 GB, apple/container 1.4.1

| # | Escenario | Prueba automática | Resultado |
|---|---|---|---|
| 1 | US1: propuesta en 3 estilos, respiraciones, muletillas, retomas, falsos arranques; "este producto" intacto | `tests/unit/test_propuesta.py`, `test_edicion.py`, `tests/integration/test_fase2.py` | ✅ |
| 2 | US1: regenerar respeta aprobados, rechazados y del usuario | `tests/unit/test_edicion.py::test_regenerar_respeta_decisiones_del_usuario` | ✅ |
| 3 | US2: página local sin red (CSP por hash) y texto hostil escapado | `tests/unit/test_revision.py` | ✅ |
| 4 | US2: decisiones aplicadas todo o nada; 8 manipulaciones rechazadas sin cambios | `tests/unit/test_revision.py` | ✅ |
| 5 | US3: room tone sin huecos (control negativo: micro-fundido sin relleno = hueco) | `tests/unit/test_huecos.py`, `tests/integration/test_fase2.py` | ✅ |
| 6 | US3: J/L con sincronía exacta; nunca suena una palabra quitada | `tests/unit/test_montaje.py`, `test_split.py` | ✅ |
| 7 | US4: licencia obligatoria; tempo ±1 BPM, tiempos fuertes < 30 ms, final y cola | `tests/unit/test_ritmo.py`, `test_musica.py`, `tests/integration/test_fase2.py` | ✅ |
| 8 | US4: pista corta o larga editada por compases; ducking sin bombeo (control negativo) | `tests/unit/test_musica.py` | ✅ |
| 9 | US4: música ambiental sin pulso claro no fuerza la rejilla | `tests/unit/test_ritmo.py`, `tests/integration/test_fase2.py` | ✅ |
| 10 | US5: B-roll sigue a su palabra y llena el cuadro; punch-in solo con resolución de sobra | `tests/unit/test_montaje.py`, `tests/integration/test_fase2.py` | ✅ |
| 11 | SC-211: sin regresiones de la fase 1 y render determinista | suite completa (`tests/integration/test_render.py`) | ✅ |
| 12 | SC-009: 0 bytes de red con propuesta, revisión y aprobación | `tests/acceptance/test_flujo_seguro.py` | ✅ (con control positivo) |

## Ejecución completa

```
uv run pytest tests -m "not muy_lento" -k "not sc006"
345 passed, 1 xfailed in 594s   ← el xfail es la medición de red cuando el control positivo no logra conectarse
                                  a internet (no concluyente); ejecutada sola: 1 passed
uv run ruff check src tests modelos contenedores/evp-alineador/alinear.py → All checks passed!
```

## Hallazgos que cambiaron el diseño (documentados en research.md)

1. **Claridad del pulso**: la relación pico/mediana daba "pulso claro" en ruido. Se cambió por el valor del pico de la autocorrelación, más la **fuerza de ataques**.
2. **Programa corto con pista larga**: si el video no tiene 8 compases útiles, se hace backtiming puro: la música entra a mitad de la pista, en un tiempo, y no termina con fundido.
3. **Medición de red**: el monitor vigilaba todos los procesos Python del Mac y confundía programas de otros proyectos con los nuestros. Ahora mide solo el árbol de procesos del flujo y las mini VMs.

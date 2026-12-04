# Validación de la Fase 1 — quickstart y criterios de éxito

**Fecha**: 2026-09-27 · **Equipo**: Mac arm64, macOS 26.7, 16 GB, apple/container 1.4.1
**Guía**: [quickstart.md](../quickstart.md) · **Tareas**: [tasks.md](../tasks.md)

Cada escenario del quickstart está automatizado. La evidencia es la prueba que lo cubre y su resultado en la ejecución completa del final de este documento.

| # | Escenario | Prueba automática | Resultado |
|---|---|---|---|
| 0 | Entorno aislado (8 chequeos) | `tests/integration/test_entorno.py` | ✅ |
| 1 | US1: proyecto reanudable (SC-001) y aislamiento entre clientes | `tests/acceptance/test_us1_reanudar.py` | ✅ |
| 2 | US1: SF Pro y fuente del sistema rechazadas | `tests/unit/test_perfil.py` | ✅ |
| 3 | US2: VFR a CFR, original intacto (SC-002, SC-003) | `tests/integration/test_ingesta.py::test_vfr_se_normaliza_y_original_intacto` | ✅ |
| 4 | US2: HDR (HLG y PQ) a SDR bt709 con muestras; log en revisión | `tests/integration/test_ingesta.py` (hdr, log) | ✅ |
| 5 | US2: archivo solo en línea de Drive (FR-007) | `tests/unit/test_drive.py` | ✅ |
| 6 | US2: duplicado, archivo corrupto, nombre con tildes, ñ y emoji | `tests/integration/test_ingesta.py` | ✅ |
| 7 | US3: transcripción, bordes a menos de 100 ms (SC-004), muletillas y retomas sin cortes | `tests/integration/test_transcripcion.py` | ✅ |
| 8 | US3 + SC-009: 0 bytes de red, con control positivo | `tests/acceptance/test_flujo_seguro.py` | ✅ |
| 9 | US4: recálculo, anclas eliminadas, volver a una versión (SC-007) | `tests/unit/test_recalculo.py`, `test_versiones.py`, `tests/acceptance/test_us4_rendimiento.py` | ✅ |
| 10 | US4: edición manual como versión del usuario; el agente no la pisa | `tests/unit/test_versiones.py` | ✅ |
| 11 | US5: determinismo (SC-008) y previsualización | `tests/integration/test_render.py` | ✅ |
| 12 | US5: sin aislamiento no hay render; consentimiento vencido | `tests/integration/test_render.py` | ✅ |
| 13 | US5: interrupción y relanzamiento (sin VMs huérfanas) | `tests/integration/test_render.py::test_interrupcion_y_relanzamiento` | ✅ |
| 14 | US6: informe entregable (SC-010, SC-011), true peak provocado, entrega con confirmación | `tests/integration/test_verificacion.py` | ✅ |
| 15 | Logs sin datos personales (FR-043) | `tests/acceptance/test_flujo_seguro.py` | ✅ |
| — | SC-006: 10 min en menos de 20 min (1080p) | `tests/acceptance/test_sc006_rendimiento.py[1080p]` | ✅ 10,3 min en total (ingesta 1,2 min) |
| — | SC-012: sin clics en los cortes | `tests/unit/test_clics.py` + `test_verificacion.py` | ✅ |
| — | SC-005: exhaustividad y precisión de muletillas en grabaciones reales | Pendiente: requiere grabaciones reales etiquetadas del usuario | ⏳ Pendiente de grabaciones reales (el conjunto sintético pasa) |

## Ejecución completa

```
uv run pytest tests -m "not muy_lento" -k "not sc006"
209 passed, 2 deselected in 744.28s (0:12:24)

uv run pytest "tests/acceptance/test_sc006_rendimiento.py::test_diez_minutos_listos_en_menos_de_20[1080p]" -s
SC-006 [1080p] ingesta 1.2 min · total 10.3 min · 1043 palabras — 1 passed in 649.24s

uv run ruff check src tests modelos contenedores/evp-alineador/alinear.py   → All checks passed!
Auditoría OSV (43 paquetes únicos del host y del alineador)                 → 0 avisos
```

## Pendientes conocidos (no bloquean la fase 1)

- **SC-005 con material real:** exhaustividad y precisión de las muletillas. Se mide cuando el usuario comparta sus grabaciones por Drive; basta con etiquetar a mano 2 o 3 videos.
- **SC-006 en 4K HDR:** la prueba existe (`-m muy_lento`) pero no se ha medido. Si supera los 20 min, se enmienda SC-006 con esa evidencia (research R11).

## Cambios de diseño que salieron de la implementación (documentados)

1. **Seatbelt → guardia de red en proceso.** Seatbelt es incompatible con apple/container (research R17).
2. **Imágenes con nombre `evp.invalid/…` y sin `@digest`.** Con `@digest`, `container run` intentaba descargar la imagen del registro. Ahora la verificación del digest se hace antes de ejecutar y el dominio reservado impide cualquier suplantación.
3. **Doble borde de corte.** El video se corta en la rejilla de cuadros y el audio en el punto exacto del hueco. Si el hueco entre palabras mide menos de un cuadro, el tramo sobrante se silencia. Así no se acumula desfase y nunca se oye media palabra.
4. **Etiquetas de color con `setparams`.** En FFmpeg 9 las opciones `-color_*` no bastan (research R10).
5. **Finales de palabra refinados por energía.** La alineación CTC corta las palabras entre 60 y 140 ms antes de tiempo.
6. **Nada queda corriendo.** Si se interrumpe un proceso, su mini VM se detiene, y el constructor de imágenes (que usa la red) se apaga después de construir.

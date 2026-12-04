# Checklist de requisitos — Fase 6

| Requisito | Dónde | Prueba |
|---|---|---|
| FR-601 · 11 plantillas de los 4 nichos | `plantillas/catalogo.py` | `test_plantillas` (SC-604) |
| FR-602 · borrador todo inferido; no pisa lo confirmado | `plantillas/aplicar.py` | `test_plantillas` |
| FR-603 · storyboard con sugerencias por beat | `storyboard._sugerencias` | `test_plantillas` |
| FR-604/605 · camarógrafo virtual sin franjas | `render/reencuadre.py`, `plan_render._cadena_video` | `test_reencuadre`, `test_fase6` (SC-601/602/603) |
| FR-606 · privacidad y silueta con el mismo recorte | `reencuadre.mapear`, `detras.reconstruir` | `test_fase6` (difuminado sobre la persona) |
| FR-607 · avisos de franjas y de poca resolución | `ejecutar._aviso_franjas`, `reencuadre.aplicar` | `test_fase6` |
| FR-608 · ritmo de la plantilla (informativo) | chequeo `ritmo_plantilla` | `test_plantillas` |

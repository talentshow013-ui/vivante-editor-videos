# Tasks: Plantillas por nicho y reencuadre

Pruebas primero, con controles negativos. Todas hechas el 2026-09-28.

- [X] T601 `plantillas/catalogo.py`: 11 plantillas de `conocimiento/04`, validadas (beats contiguos que cubren la duración)
- [X] T602 `plantillas/aplicar.py` + campo `plantilla` en el brief + esqueleto del storyboard con las sugerencias de la plantilla + `tests/unit/test_plantillas.py`
- [X] T603 `render/reencuadre.py`: camarógrafo virtual (quieto / sigue), recorrido y expresión de `crop` exactos + `tests/unit/test_reencuadre.py`
- [X] T604 Línea de tiempo 1.5.0 (`reencuadre`), contrato y CLI `evp reencuadre`
- [X] T605 `PiezaVideo.encuadre` + `_cadena_video` (recorte antes de `setpts`) + render (trayectorias por medio, caras detectadas si faltan, avisos) + registro
- [X] T606 Privacidad y «detrás de la persona» con el mismo recorte
- [X] T607 Chequeo informativo `ritmo_plantilla`
- [X] T608 Fixture `--solo fase6` (cara que camina) + `tests/integration/test_fase6.py` (SC-601, SC-602 y SC-603)
- [X] T609 CLI `plantilla`, skill, quickstart y memoria

# Tasks: QA automático

Todas hechas el 2026-09-28, con pruebas y controles negativos.

- [X] T401 Línea de tiempo 1.3.0 (`legal`, `fuente`, `detras_de_persona`, `privacidad`) y contrato
- [X] T402 Gráfico `legal` (hold de caracteres/12 + 1 s, mínimo 3 s y 30 px) en especificación, anti-IA y composición
- [X] T403 `qa/legal.py` (checklist §5.10 por nicho, confirmaciones atadas a la huella, riesgo aceptado) y `tests/unit/test_legal.py`
- [X] T404 Chequeo `checklist_legal` (falla o pendiente) y puertas de `entregar` (`NO_ENTREGABLE_LEGAL`, `CHECKLIST_LEGAL_PENDIENTE`)
- [X] T405 `verificacion/imagen.py` (destellos, negros, fantasma y contraste en anillo) y `tests/unit/test_imagen.py`
- [X] T406 QA de imagen del archivo final en la verificación, más `sin_tramos_muy_cortos`
- [X] T407 `contenedores/evp-vision/` (Containerfile con hashes y `vision.py` que solo lee cuadros crudos), OSV 0, telemetría de onnxruntime apagada
- [X] T408 YuNet y MODNet en `MODELOS.lock` (sha256 + blob git) y descarga con subrutas
- [X] T409 `qa/privacidad.py` (detección, pistas, titular, decisiones y plan de difuminado en programa, incluido B-roll)
- [X] T410 Difuminado ovalado en `plan_render` (`sendcmd` + `crop` + `boxblur` + máscara `geq` + `overlay`) y chequeo `privacidad_caras`
- [X] T411 `graficos/detras.py` (cuadros del programa → MODNet → alphamerge encima del título y debajo de los subtítulos)
- [X] T412 `tests/fixtures/generar.py --solo fase4` (caras dibujadas) y `tests/integration/test_fase4.py`
- [X] T413 `qa/revisor.py` (paquete e instrucciones), subagente `.claude/agents/revisor-video.md`, chequeo `revision_independiente` y puerta de entrega del máster, más `tests/integration/test_revisor.py`
- [X] T414 CLI (`legal`, `privacidad`, `revisor`), skill y documentación

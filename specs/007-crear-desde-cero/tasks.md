# Tasks: Crear desde cero

Todas hechas el 2026-09-28, con pruebas y controles negativos.

- [X] T701 Auditoría de Chatterbox (commit `5de7a54`), s3tokenizer y Perth; código incorporado con hash git por archivo
- [X] T702 `contenedores/evp-voz/`: Containerfile, `voz.py` (solo safetensors y verificación de la marca de agua) y sustitutos de torchaudio, omegaconf y pkg_resources; OSV 0 en 67 paquetes
- [X] T703 Modelos en `MODELOS.lock` (hashes sacados de la API de HF y cruzados) y descarga verificada
- [X] T704 `voz/texto.py` (normalización es-CO y frases) + `tests/unit/test_voz_texto.py`
- [X] T705 `voz/generar.py` (calidad, reintentos, pausas, piso de ruido y 48 kHz) + `tests/unit/test_voz.py`
- [X] T706 `ingesta.importar_generado` y `MedioOriginal.sintetico`
- [X] T707 `voz/lienzo.py` + `voz/explicativo.py` + CLI `voz generar` y `crear explicativo`
- [X] T708 Legal: `contenido_sintetico_declarado`; ética: `VOZ_SINTETICA_NO_PERMITIDA` en testimonios
- [X] T709 `tests/integration/test_fase7.py` (SC-702, SC-703 y SC-704)
- [X] T710 Hallazgos: miles es-CO en subtítulos; segmentador que perdía y duplicaba grupos (prueba de propiedad)
- [X] T711 ADR-0006, inventario, skill y memoria

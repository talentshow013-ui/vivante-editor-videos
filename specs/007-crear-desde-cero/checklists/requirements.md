# Checklist de requisitos — Fase 7

| Requisito | Dónde | Prueba |
|---|---|---|
| FR-701 · voz local sin red, pesos safetensors con hash | `evp-voz/voz.py`, `MODELOS.lock` | `test_fase7` |
| FR-702 · marca de agua siempre y verificada, medio `sintetico` | `voz.py` (`get_watermark`), `generar.py` (`MARCA_MINIMA`) | `test_fase7` |
| FR-703 · clonación solo con consentimiento | bloqueada por ahora (`CLONACION_NO_DISPONIBLE`, ADR-0006) | — |
| FR-704 · normalización para el habla | `voz/texto.py` | `test_voz_texto` (38 casos) |
| FR-705 · pausas por estilo | `generar.pausa_s` | `test_voz` |
| FR-706 · lienzo + ingesta + transcripción + línea de tiempo | `voz/lienzo.py`, `voz/explicativo.py` | `test_fase7` |
| FR-707 · lo sintético se declara | `qa/legal.py` | `test_voz`, `test_fase7` |
| FR-708 · calidad por frase con reintentos | `generar.calidad` | `test_voz` (5 controles negativos) |
| SC-702 · reproducible | semilla por frase | `test_fase7` (hash igual) |
| SC-703 · el explicativo pasa la verificación | — | `test_fase7` |
| SC-704 · WER ≤ 15 % | `voz/inteligibilidad.py` | `test_fase7` (WER 0) |

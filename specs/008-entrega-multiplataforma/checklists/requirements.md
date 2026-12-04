# Checklist de requisitos — Fase 8

| Requisito | Dónde | Prueba |
|---|---|---|
| FR-801 · perfiles de plataforma | `plataformas.PERFILES` | `test_entrega` |
| FR-802 · desde el máster verificado con puertas; sin remezclar | `plataformas.exportar` | `test_fase8` |
| FR-803 · WhatsApp ≤ 16 MB | `plan()` + dos pasadas | `test_entrega`, `test_fase8` (SC-801) |
| FR-804 · cada versión verificada y con huella | `verificar_exporte` | `test_fase8` |
| FR-805 · entregar versiones con `--confirmo` | `informe.entregar` | `test_fase8` |
| FR-806 · OTIO, FCPXML y EDL exactos | `entrega/nle.py` | `test_entrega` (SC-802, SC-803) |
| FR-807 · gráficos como marcadores, SRT, V2 y A2 | `nle.linea` | `test_entrega`, `test_fase8` |

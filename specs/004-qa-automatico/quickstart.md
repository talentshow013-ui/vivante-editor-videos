# Quickstart — Validar la Fase 4

```sh
uv run evp modelos descargar --confirmo                               # YuNet y MODNet (con red, una vez)
uv run evp entorno construir-imagenes --solo evp-vision --confirmo    # con red, una vez
uv run python tests/fixtures/generar.py --solo fase4                  # caras dibujadas (ninguna persona real)
```

| # | Historia | Pasos | Resultado esperado |
|---|---|---|---|
| 1 | US1 | Gráfico «Sin dolor, resultados garantizados» en una clínica → `evp legal revisar` | `palabras_vetadas` falla; `entregar` → `NO_ENTREGABLE_LEGAL` |
| 2 | US1 | Rótulo «Dermatóloga» sin universidad ni registro | `credencial_ley23_art56` falla (faltan universidad y registro) |
| 3 | US1 | Cifra sin `--fuente` o sin texto legal de condiciones | `datos_con_fuente` / `promo_terms_ley1480_art33` fallan |
| 4 | US1 | Pieza correcta → confirmaciones del usuario → `entregar` | Entrega. Con `--acepto-riesgo`, sale «PENDIENTE-REVISION-LEGAL» |
| 5 | US2 | Señales sintéticas | Destellos > 3/s, cuadro negro suelto, cuadro fantasma y texto blanco sobre cielo blanco: fallan; el clip limpio pasa |
| 6 | US3 | `evp privacidad detectar` sobre `caras_sinteticas.mp4` | 2 pistas (≥ 95 % de los cuadros) y titular = la cara grande. Sin decidir, `privacidad_caras` falla |
| 7 | US3 | `evp privacidad difuminar --todas-menos-principal` → render | El detalle de la cara del tercero cae más del 80 %; la del titular queda intacta; óvalo con borde suave |
| 8 | US4 | `evp grafico agregar --tipo titulo --detras-de-persona …` → render | ≤ 2 % de píxeles del título sobre la persona; el título sí se ve fuera |
| 9 | US5 | `evp revisor paquete` → subagente `revisor-video` → `evp revisor registrar` | Sin veredicto no se entrega el máster; «corregir» sin cuadros se rechaza |

```sh
uv run pytest tests/unit/test_legal.py tests/unit/test_imagen.py
uv run pytest tests/integration/test_fase4.py tests/integration/test_revisor.py -m contenedor
```

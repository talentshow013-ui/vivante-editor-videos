# Quickstart — Validar la Fase 3

```sh
uv run evp recursos descargar --confirmo                              # una vez (con red)
uv run evp entorno construir-imagenes --solo evp-motion --confirmo    # una vez (con red)
uv run evp entorno verificar                                          # recursos_sha256 en «pasa»
```

| # | Historia / SC | Pasos | Resultado esperado |
|---|---|---|---|
| 1 | US1, SC-301 | `evp subtitulos -p … ` → render | Bloques ≤ 2 líneas × 42 caracteres, 0,83–7 s. Ninguna línea termina en «de», «la» o «y». `.srt` en la carpeta del render |
| 2 | US1, SC-302 | Aprobar o rechazar un corte → render | Los subtítulos siguen a sus palabras |
| 3 | US2 | `evp grafico agregar --tipo rotulo --texto "Dra. …" --texto "Dermatóloga · RM …" --palabra … --motivo "Credencial médica visible"` | Barra, nombre con 3 cuadros de retraso y cargo con 2 más. Hold ≥ lectura |
| 4 | US2 | `--tipo cifra --texto 1850000 --texto "Valoración"` | Se lee «$1.850.000» con cifras tabulares |
| 5 | US2, SC-305 | Perfil con color #1F6FEB → render máster | La barra se decodifica a ±3 niveles de #1F6FEB (con BT.601 no coincide: control negativo) |
| 6 | US3, SC-303 | `evp grafico revisar` | Por defecto pasa. Una curva lineal falla Q4 y el render se niega (`GRAFICOS_SE_VEN_IA`) |
| 7 | US4, SC-304 | Dos renders de la misma composición | Cuadros PNG con huellas idénticas |
| 8 | US4, SC-306 | Revisar `composicion.html` | Sin `src` ni `href` de red, CSP `default-src 'none'`, `--network none` y sandbox de Chromium activo |
| 9 | US4 | Excepción de JavaScript en la composición | `GRAFICOS_FALLIDOS`. No se entrega nada |
| 10 | FR-318 | `evp motion --personalidad cine_epico` → render | Grafo con `tmix` (motion blur 180°) y `noise` (grano). Entregable |

```sh
uv run pytest tests/unit/test_subtitulos.py tests/unit/test_anti_ia.py tests/unit/test_composicion.py
uv run pytest tests/integration/test_graficos.py tests/integration/test_fase3.py -m contenedor
```

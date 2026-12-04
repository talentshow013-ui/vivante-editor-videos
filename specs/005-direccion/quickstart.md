# Quickstart — Fase 5 (Dirección)

```sh
# 0. Estilo de la marca a partir de sus referencias (local, sin red, sin tocar el original)
uv run evp referencias analizar -c clinica-sol
#    → 🎞️ reel.mp4: 34 planos · ASL 1,76 s · 33 cortes/min · 9:16 → redes

# 1. Brief: el agente entrevista y escribe el JSON; lo deducido va "inferido"
uv run evp brief guardar -p clinica-sol/promo-octubre --archivo brief.json
#    → ⏳ Pendiente de confirmar: nicho, llamada a la acción (CTA).
uv run evp brief confirmar -p clinica-sol/promo-octubre --campo nicho --campo cta   # SOLO si el usuario confirma
uv run evp puerta aprobar -p clinica-sol/promo-octubre --puerta brief --nota "Sí, así está bien"

# 2. Storyboard
uv run evp storyboard esqueleto -p clinica-sol/promo-octubre     # borrador desde los beats + notas legales
uv run evp storyboard guardar -p clinica-sol/promo-octubre --archivo storyboard.json
uv run evp storyboard pagina -p clinica-sol/promo-octubre --abrir
uv run evp puerta aprobar -p clinica-sol/promo-octubre --puerta storyboard --nota "Aprobado"

# 3. Primer corte (sin --estilo: el de las referencias)
uv run evp editar proponer -p clinica-sol/promo-octubre
uv run evp render -p clinica-sol/promo-octubre --modo previsualizacion
uv run evp puerta aprobar -p clinica-sol/promo-octubre --puerta primer_corte --render r0003 --nota "Me gusta"

# 4. Máster
uv run evp render -p clinica-sol/promo-octubre --modo master
uv run evp puerta aprobar -p clinica-sol/promo-octubre --puerta master --render r0004 --nota "Listo, entrégalo"
uv run evp entregar -p clinica-sol/promo-octubre --render r0004 --confirmo

# Estado de las puertas y lecciones
uv run evp puerta estado -p clinica-sol/promo-octubre
uv run evp leccion registrar -c clinica-sol --sintoma "El rótulo tapaba el subtítulo" \
  --causa "Rótulo bajo en 9:16" --solucion "Rótulo sobre la zona de subtítulos" --ambito motion
```

**Pruebas:**

- Unitarias: `test_brief`, `test_storyboard`, `test_puertas`, `test_referencias`, `test_lecciones` y `test_velo`, más las regresiones de `test_propuesta` y `test_edicion`.
- Integración: `test_fase5` (SC-502 con `referencia_cortes.mp4`) y `test_verificacion`/`test_revisor` (SC-501: `PUERTAS_PENDIENTES`).

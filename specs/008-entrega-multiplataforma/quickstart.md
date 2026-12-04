# Quickstart — Fase 8

```sh
uv run evp exportar plataformas -p clinica-sol/promo --render r0005 --plataformas reels,tiktok,shorts,whatsapp
uv run evp exportar nle -p clinica-sol/promo --render r0005        # OTIO + FCPXML + EDL + SRT
uv run evp entregar -p clinica-sol/promo --render r0005 --plataformas reels,whatsapp --confirmo   # sube a Drive
```

**Pruebas:**

- Unitarias: `test_entrega` (plan por plataforma; OTIO, FCPXML y EDL exactos; J/L al sample; rutas con tildes).
- Integración: `test_fase8` (copia exacta, WhatsApp ≤ 16 MB, formato equivocado, NLE sobre un render real y entrega con plataformas).

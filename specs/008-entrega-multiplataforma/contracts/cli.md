# Contrato CLI — Fase 8

| Comando | Qué hace | Errores y avisos |
|---|---|---|
| `evp exportar plataformas -p REF --render rNNNN --plataformas reels,tiktok,shorts,youtube,whatsapp` | Versiones verificadas en el equipo (no sube nada) | `SIN_VERIFICACION`, `NO_ENTREGABLE`, `PUERTAS_PENDIENTES`, `PLATAFORMA_DESCONOCIDA`, `RENDER_DE_OTRO_FORMATO`, `EXPORTE_NO_CUMPLE`; avisos `DURACION_PLATAFORMA` y `NO_CABE_EN_PLATAFORMA` |
| `evp exportar nle -p REF --render rNNNN [--formatos otio,fcpxml,edl]` | Línea de tiempo para Premiere, DaVinci y Final Cut | `RENDER_NO_EXISTE`, `RENDER_INCOMPLETO`, `FORMATO_NLE_INVALIDO` |
| `evp entregar -p REF --render rNNNN [--plataformas reels,whatsapp] --confirmo` | Sube el máster y las versiones pedidas a Drive (04-entregas) | además de los de fases anteriores: `EXPORTE_FALTANTE`, `EXPORTE_CAMBIO` |

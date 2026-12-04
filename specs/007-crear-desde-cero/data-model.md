# Data model — Fase 7

- **`MedioOriginal.sintetico`** (opcional): `{tipo: "voz+lienzo" | "voz", voz: {modelo, revisiones, marca_de_agua, semilla, estilo, huella}, imagen, declarar}`.
- **`<proyecto>/generados/voz-<huella12>/`**: `narracion.wav` (48 kHz, s24, mono) y `voz.json`, con `{tipo, version, estilo, semilla, modelo, revisiones, marca_de_agua, frases: [{texto, pausa_despues_s, duracion_s, marca_agua, aviso?}], duracion_s, huella, creado}`.
- **`<proyecto>/generados/lienzo-<huella12>/`**: `lienzo.mov` (H.264 bt709 tv más PCM 24 bits) y `lienzo.json`, con `{formato, ancho, alto, color_base, duracion_s}`.
- **Checklist legal:** el ítem humano `contenido_sintetico_declarado` (confirmación atada a la huella del contenido).

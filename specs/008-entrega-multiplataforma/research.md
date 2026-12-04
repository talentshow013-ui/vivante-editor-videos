# Research — Fase 8

## R801 · Límites de plataforma (REPORTADO, 2026; se tratan como avisos)

- **Reels, Shorts y TikTok:** 9:16, hasta 1080×1920 y 60 fps.
  - Duración: Reels ≤ 3 min, Shorts ≤ 3 min y TikTok ≤ 10 min (subida desde la app).
- **YouTube:** 16:9, hasta 3840×2160.
- **WhatsApp:** los videos que se comparten como medio se comprimen si pasan de unos 16 MB. Por eso se entregan ≤ 16 MB, en 720p y a 30 fps, con AAC a 128 kbps.
- Las plataformas vuelven a codificar todo lo que reciben: entregar la mejor fuente (copia exacta del máster) da el mejor resultado.

## R802 · Tasa de WhatsApp

- **Presupuesto:** video en kbps = (16 MiB × 8 × 0,95 / duración) − audio − 1 % de contenedor.
- **Codificación:** dos pasadas con `-b:v` y `maxrate` de 1,3×.
- **Mínimo:** 350 kbps; por debajo se avisa `NO_CABE_EN_PLATAFORMA` (mejor enviar un enlace).

## R803 · Formatos de intercambio

- **OTIO:** esquema JSON público (`OTIO_SCHEMA`). `RationalTime.1` va con la tasa del programa en video y 48000 en audio.
- **FCPXML 1.10:**
  - tiempos racionales («1001/30000s»);
  - un `gap` de programa con clips conectados por `lane` (positivos: video; negativos: audio) y `srcEnable` para separar video y audio: así el J/L es exacto;
  - `media-rep` con URL `file://` codificada.
- **EDL CMX3600:**
  - una sola pista de video, así que el programa va aplanado y el B-roll entra en la secuencia;
  - audio en AA a cuadro;
  - timecode non-drop con la tasa nominal y una nota si es 29,97;
  - `* FROM CLIP NAME` y `* SOURCE FILE` para volver a enlazar.
- **Medios:** la copia de trabajo si existe (VFR/HDR normalizados, que es donde están los tiempos) o el original.

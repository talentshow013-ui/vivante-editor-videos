# Research — Fase 7

## R701 · Motor de voz

- **Elegido:** Chatterbox Multilingual V3 con el ajuste fino es-mx-latam (MIT, pesos incluidos, 26,6k★), `investigacion/05` §4.
- **Descartados:**
  - por pesos no comerciales: F5-TTS, XTTS y ChatTTS;
  - por idioma: GPT-SoVITS, Spark y Dia;
  - Piper: GPL y suena robótico;
  - Kokoro: sin actividad desde 2025-08; G2P GPL.
- **Colombia:** no hay un modelo colombiano; el latino neutro es el más cercano.

## R702 · Seguridad de la cadena (ADR-0006)

- Se incorpora el código del commit auditado, porque el paquete de PyPI fija dependencias con avisos.
- **Tres sustitutos propios** (torchaudio, omegaconf y pkg_resources) evitan un torch vulnerable y dependencias sin rueda.
- **Pesos:** carga estricta de Perth; en S3Gen solo faltan 2 buffers derivados (filtros mel y ventana).

## R703 · Calidad por frase

- **Criterios:**
  - hay voz (energía por marcos de 10 ms);
  - RMS ≥ 0,005;
  - recorte < 0,1 % de las muestras;
  - duración entre letras/25 y letras/5 + 1,5 s (detecta frases truncadas y repeticiones);
  - marca de agua ≥ 0,9.
- **Reintentos:** hasta 3 semillas por frase.

## R704 · Pausas

- **Por estilo:** sereno de 0,45 a 0,70 s, natural de 0,30 a 0,45 s y enérgico de 0,18 a 0,30 s.
- **Final de párrafo:** +0,25 s.
- **Variación:** determinista por semilla, como una persona que no repite exactamente la misma pausa.

## R705 · Lienzo

- **Fondo:** FFmpeg `gradients` en dos colores, del 30 % al 10 % de la marca sobre un casi negro `#0E0F12`, con rotación muy lenta y `noise=alls=4` temporal.
- **Por qué oscuro:** los textos claros siempre se leen.
- **Color:** el tinte sale solo de la marca, sin morados-azules genéricos.

## R706 · Inteligibilidad

- **Método:** WER de la transcripción local (Whisper) frente al guion, con los dos textos pasados por el mismo normalizador («$180,000» = «ciento ochenta mil pesos»).
- **Aviso:** si pasa del 15 %.
- **Prueba:** WER de 0 en la prueba de integración.

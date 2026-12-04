# Contrato de informes — Fase 1

Cada informe existe en dos formas: un JSON legible por máquina (`*.json`) y un resumen en español (`*.md`). El JSON es la fuente; el resumen se genera a partir de él.

Los informes **nunca** incluyen texto de transcripciones ni datos personales. Referencian medios por su huella y por su nombre de archivo.

## Informe de ingesta

**Ruta**: `<proyecto>/ingesta/<sha256>/informe.json`

```json
{
  "tipo": "informe_ingesta",
  "esquema_version": "1.0.0",
  "medio_id": "<sha256>",
  "nombre_original": "Grabación consultorio 2.MOV",
  "veredicto": "listo | revision | rechazado",
  "datos_tecnicos": { "…": "ver data-model.md §DatosTecnicos" },
  "conversiones": [
    { "tipo": "vfr_a_cfr", "de_fps": 29.43, "a_fps": "30000/1001" },
    { "tipo": "hdr_a_sdr", "de": "hlg/bt2020", "a": "bt709/tv", "curva": "hable" }
  ],
  "derivados": [ { "tipo": "proxy", "ruta": "…", "sha256": "…" } ],
  "verificaciones": {
    "original_intacto": true,
    "desfase_av_final_s": 0.012,
    "limite_desfase_s": 0.0333
  },
  "muestras": [ { "t_s": 12.0, "antes": "muestras/0012_antes.jpg", "despues": "muestras/0012_despues.jpg" } ],
  "advertencias": [ { "codigo": "LOG_NO_RECONOCIDO", "mensaje_es": "…" } ],
  "herramientas": { "imagen": "evp-media@sha256:…", "ffmpeg": "9.0.2" },
  "creado": "2026-09-27T12:00:00-05:00"
}
```

## Informe de verificación de render

**Ruta**: `<proyecto>/renders/<render_id>/verificacion.json`

```json
{
  "tipo": "informe_verificacion",
  "esquema_version": "1.0.0",
  "render_id": "r0003",
  "version_linea_tiempo": 12,
  "modo": "master",
  "destino": "redes",
  "archivo": { "ruta": "…/r0003.mp4", "sha256": "…", "tamano_bytes": 123456789 },
  "huellas_decodificadas": { "video_sha256": "…", "audio_sha256": "…" },
  "tecnico": {
    "ancho": 1080, "alto": 1920, "fps": "30000/1001", "codec": "h264", "perfil": "High",
    "pix_fmt": "yuv420p",
    "color": { "primarios": "bt709", "transferencia": "bt709", "matriz": "bt709", "rango": "tv" },
    "duracion_s": 58.392,
    "audio": { "codec": "aac", "canales": 2, "frecuencia_hz": 48000 }
  },
  "loudness": { "integrado_lufs": -14.2, "true_peak_dbtp": -1.4, "lra": 6.1, "objetivo": { "I": -14, "TP": -1 } },
  "sincronia": { "desfase_s": 0.004, "limite_s": 0.0333 },
  "clics": { "revisados": 7, "fallidos": [] },
  "chequeos": [
    { "id": "etiquetas_color_bt709", "obligatorio": true, "resultado": "pasa", "valor": "bt709/bt709/bt709/tv", "esperado": "bt709/tv" },
    { "id": "loudness_integrado", "obligatorio": true, "resultado": "pasa", "valor": -14.2, "esperado": "-14 ±1" },
    { "id": "true_peak", "obligatorio": true, "resultado": "pasa", "valor": -1.4, "esperado": "≤ -1.0" },
    { "id": "frecuencia_48k", "obligatorio": true, "resultado": "pasa" },
    { "id": "sincronia_av", "obligatorio": true, "resultado": "pasa" },
    { "id": "sin_clics_en_cortes", "obligatorio": true, "resultado": "pasa" },
    { "id": "cortes_fuera_de_palabras", "obligatorio": true, "resultado": "pasa" },
    { "id": "aislamiento_sin_red", "obligatorio": true, "resultado": "pasa", "evidencia": "--network none; ffmpeg --disable-network" },
    { "id": "medios_huella_vigente", "obligatorio": true, "resultado": "pasa" },
    { "id": "consentimiento_vigente", "obligatorio": true, "resultado": "no_aplica" }
  ],
  "veredicto": "entregable",
  "motivos": [],
  "versiones": {
    "imagen_media": "evp-media@sha256:…",
    "ffmpeg": "9.0.2",
    "whisper_cpp": "v1.9.4 (927cfce)",
    "modelos": { "ggml-large-v3-turbo.bin": "sha256:…" },
    "evp": "0.1.0"
  },
  "creado": "2026-09-27T12:30:00-05:00"
}
```

**Regla**: si algún chequeo con `obligatorio: true` falla, el veredicto es `no_entregable` y `motivos` lista los identificadores fallidos con su valor. `evp entregar` se niega a entregar un render `no_entregable`.

## Resumen en español (`verificacion.md`)

Tiene cinco partes:
1. Veredicto en la primera línea, con ✅ o ⛔.
2. Tabla de chequeos.
3. Loudness y sincronía.
4. Huellas.
5. Versiones.

Tiene que caber en una pantalla.

# ADR-0004 — FFmpeg compilado con x264 (GPL) como programa aparte

- **Estado**: Aceptado
- **Fecha**: 2026-09-27
- **Aprobación del usuario**: queda incluida en la aprobación general del plan del 2026-09-27. Se informa al usuario en el resumen de la fase.

## Contexto

FFmpeg (64,6k★) es LGPL, pero al compilarlo con libx264, el mejor codificador H.264 para entregar en redes, el binario pasa a ser **GPL**. La constitución solo admite GPL como **programa aparte invocado por proceso**, con un ADR.

## Decisión

1. FFmpeg **n9.0.2** se compila desde el tarball oficial, verificado con SHA-256 y firma GPG de ffmpeg.org, dentro de la imagen `evp-media`, con:

   ```
   --enable-gpl --disable-network --disable-protocols --enable-protocol=file,pipe --disable-autodetect
   ```

   Además, cada librería se activa de forma explícita.
2. Nuestro código (Python, MIT o propietario) **solo invoca** `ffmpeg` y `ffprobe` como procesos, con listas de argumentos y nunca con `shell=True`. No se enlaza ni se copia código de FFmpeg.
3. **No se distribuyen binarios.** Si el editor se vende algún día, se entrega la receta (Containerfile) y el binario lo construye cada instalación. Si hiciera falta distribuir binarios, se cumplirían las obligaciones de la GPL (código fuente y licencia) para ese componente.

## Consecuencias

- **Seguridad**: sin soporte de red *compilado*, un archivo malicioso no puede provocar conexiones aunque explote un fallo de parsing. Esto se suma a `--network none`.
- **Legal**: la GPL no se contagia a nuestro código, porque son programas separados.

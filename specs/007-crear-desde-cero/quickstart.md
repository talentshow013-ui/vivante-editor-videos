# Quickstart — Fase 7

```sh
# Una vez (con internet): imagen de voz y modelos (MIT, verificados por SHA-256)
uv run evp entorno construir-imagenes --confirmo --solo evp-voz
uv run evp modelos descargar --confirmo

# Explicativo desde cero (sin grabación), todo en el equipo
uv run evp proyecto crear -c clinica-sol --nombre "3 mitos del ácido hialurónico"
uv run evp crear explicativo -p clinica-sol/3-mitos-del-acido-hialuronico --guion guion.txt --estilo sereno --formato 9:16
uv run evp subtitulos -p clinica-sol/3-mitos-del-acido-hialuronico
uv run evp grafico agregar -p … --tipo titulo --texto "3 mitos" --tiempo-origen 0.5 --motivo "Gancho"
uv run evp render -p … --modo master
uv run evp legal revisar -p …    # pide confirmar que la voz sintética se declarará al publicar
```

**Pruebas:**

- Unitarias: `test_voz_texto` (38), `test_voz` (14) y `test_subtitulos` (propiedad: cada palabra una vez y en orden).
- Integración: `test_fase7` (voz real, WER, reproducible y render verificado).

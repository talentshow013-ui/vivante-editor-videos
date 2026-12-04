# Contrato CLI — Fase 7

Todos los comandos aceptan `--json`. La voz corre en la mini VM `evp-voz`, **sin red**.

| Comando | Qué hace | Errores y avisos |
|---|---|---|
| `evp voz generar -p REF (--guion F \| --texto T) [--estilo sereno\|natural\|energico] [--semilla N]` | Narración local con marca de agua. Si se repite, la reutiliza | `GUION_VACIO`, `GUION_MUY_LARGO`, `ESTILO_DE_VOZ_INVALIDO`, `VOZ_SINTETICA_NO_PERMITIDA`, `VOZ_FALLIDA`, `MARCA_DE_AGUA_FALLIDA`; aviso `FRASE_CON_AVISO` |
| `evp crear explicativo -p REF (--guion F \| --texto T) [--estilo …] [--formato 16:9\|9:16\|4:5\|1:1] [--semilla N]` | Voz → lienzo → ingesta → transcripción → línea de tiempo | `LT_EXISTE`, `FORMATO_INVALIDO`, `GENERADO_FUERA_DEL_PROYECTO`, `SINTETICO_SIN_DECLARAR`; aviso `VOZ_POCO_INTELIGIBLE` |

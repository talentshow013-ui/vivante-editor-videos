# ADR-0008 · Fuentes y efectos de sonido entregados por el usuario (Iteria)

- **Fecha:** 2026-10-05 · **Estado:** aceptado

## Contexto

El usuario entregó en la raíz del repo cinco zip:

- `sf-pro-display.zip`;
- `SFX50+.zip`;
- `drive-download-…zip` (13 efectos);
- `Fontes Titulos Virais.zip`;
- `TITULOS VIRAIS CAP - WINDOWS…zip` (una plantilla de CapCut).

Pidió usarlos en los videos de su empresa. Varias fuentes son comerciales o de sistema (SF Pro, Awesome Serif, Tusker, Monument, Times, Avenir), y los efectos no traen archivo de licencia.

## Decisión

1. Se desempacan con verificación de rutas: nada fuera de su carpeta, solo extensiones de datos (otf, ttf, wav, json, jpg, png). Se omiten `.ttc`, zip anidados y `.DS_Store`, y no se ejecuta nada. Quedan en `~/EditorVideosPro/clientes/iteria/marca/`, con su sha256 en `INVENTARIO_ACTIVOS_USUARIO.json`.
2. La licencia la **declara el usuario**. Solo se usan en **videos propios de Iteria**, con la misma regla que el ADR-0007. Nunca en videos de clientes de Iteria (constructora, clínica, etc.) mientras no haya una licencia verificada.
3. La plantilla de CapCut se trata como **datos**: se leyeron sus textos, fuentes y nombres de animación como referencia de estilo. No se importa ni se ejecuta nada de ella.
4. Uso actual:
   - SF Pro Display Medium para los subtítulos;
   - Awesome Serif Italic Bold como segunda voz de los títulos;
   - los efectos de SFX50+ y del paquete 2 los mezcla `cache/motion-iteria/sonido.py`.

## Consecuencias

- El editor debe advertir si se intenta usar estas fuentes o efectos en un cliente que no sea `iteria`. Pendiente: aplicarlo en `perfil.py`, igual que con la excepción del ADR-0007.

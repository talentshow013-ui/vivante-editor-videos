# ADR-0009 · Sonidos de la biblioteca de CapCut elegidos por el usuario

- **Fecha:** 2026-10-05 · **Estado:** aceptado

## Contexto

El usuario eligió 74 efectos de sus Favoritos de CapCut. Se tomaron de la caché local `~/Movies/CapCut/User Data/Cache/music`, y dijo que los del #100 en adelante son los que más usa. Al preguntarle por la licencia (la biblioteca de CapCut está pensada para usarse dentro de CapCut), respondió que «son de uso normal para todo» y pidió usarlos.

## Decisión

1. Se copian a `~/EditorVideosPro/clientes/iteria/marca/sfx/capcut_favoritos/`, con su número, nombre y sha256 en `sonidos_favoritos_capcut.json` y en `INVENTARIO_ACTIVOS_USUARIO.json`. La caché de CapCut se trata como datos y no se ejecuta nada.
2. La licencia la **declara el usuario**, según el principio VII («el humano manda»). El riesgo queda registrado. Solo se usan en **videos propios de Iteria**, nunca en piezas de clientes.
3. Si una plataforma reclama un sonido, se reemplaza por otro de la misma categoría de la lista.

## Consecuencias

- `sonido.py` tiene que preferir estos sonidos, y entre ellos los del #100 en adelante, antes que SFX50+.
- Pendiente: el editor debe avisar si se intenta usar estos sonidos en un cliente que no sea `iteria`.

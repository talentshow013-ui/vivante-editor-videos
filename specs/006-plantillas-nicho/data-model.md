# Data model — Fase 6

## Plantilla (`src/evp/plantillas/catalogo.py`, en código y validada al importar)

- **Campos:**
  - `id` (`nicho.formato`), `nicho`, `nombre`, `formato` (9:16 | 16:9), `plataformas` y `duracion_s`;
  - `estilo_corte` (redes | youtube | premium), `asl_s` [min, max] y `personalidad`;
  - `musica`, `look`, `cta`, `legal[]` y `fuente` (sección de `conocimiento/04`);
  - `beats[]`: `{inicio_s, fin_s, nombre, imagen, sonido, grafico?: {tipo, texto, motivo}, legal[]}`.
- **Reglas:** los beats son contiguos desde 0 y terminan justo en la duración.

## Brief

- **Campo nuevo `plantilla`** (opcional): el id de la plantilla de la que salió el brief. El esqueleto del storyboard lo usa para traer la imagen, el sonido, el gráfico y el legal de cada beat (se buscan por nombre).
- **`brief.borrador.json`:** `{campos}` con lo inferido de la plantilla. No se valida hasta `evp brief guardar`.

## Línea de tiempo 1.5.0

```json
"reencuadre": {"activo": false, "pista": null, "zona_muerta": 0.10, "velocidad_max": 0.6, "anticipacion_s": 0.25}
```

- **`pista`:** `tNN` de `privacidad/<medio>.json`. Si es `null`, se usa la titular.
- **`PiezaVideo.encuadre`** (en memoria, no en la línea de tiempo): `{w, h, y, x_expr}` en px del origen. Lo usan `_cadena_video`, `detras.reconstruir`, `velo.medir` y `privacidad.plan_difuminado`.

## Registro de render

```json
"reencuadre": {"formato": "9:16", "recorte": [608, 1080], "escala": 1.78,
               "medios": {"<sha12>": {"pista": "t01", "keyframes": 7, "movimiento_px": 812.0}}}
```

## Verificación

- **Chequeo informativo `ritmo_plantilla`:** el ASL del programa (planos = piezas de video; un salto dentro del mismo medio también cuenta como plano) frente al `asl_s` de la plantilla ±25 %.

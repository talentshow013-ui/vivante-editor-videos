# Data model — Fase 5

## Brief (`<proyecto>/direccion/brief.json`)

```json
{"tipo": "evp_brief", "version": 1,
 "campos": {
   "objetivo":      {"valor": "…", "estado": "confirmado", "origen": "usuario"},
   "nicho":         {"valor": "clinica_estetica", "estado": "inferido", "origen": "agente"},
   "plataformas":   {"valor": ["reels", "tiktok"], …},
   "formatos":      {"valor": ["9:16"], …},
   "duracion_s":    {"valor": 45, …},
   "publico":       {"valor": "…", …},
   "mensaje_clave": {"valor": "…", …},
   "cta":           {"valor": "…", …},
   "beats":         {"valor": [{"inicio_s": 0, "fin_s": 3, "nombre": "gancho", "descripcion": "…"}], …},
   "personalidad":  {"valor": "clinico_sereno", …},   // opcional
   "material":      {"valor": "…", …},                  // opcional
   "restricciones": {"valor": ["…"], …},                // opcional
   "moneda":        {"valor": "COP", …},                // opcional (por defecto COP)
   "pais":          {"valor": "CO", …}},                // opcional (por defecto CO)
 "huella": "<sha256>", "actualizado": "…"}
```

- `estado = inferido` exige `origen = agente`.
- Al volver a guardar, un campo que ya era del agente y conserva su valor sigue con `origen = agente`, aunque ya esté confirmado.
- **Beats:** ordenados y sin solapes, dentro de `[0, duracion_s × 1,1]`.
- **Plataformas:** `reels`, `tiktok`, `shorts`, `youtube`, `whatsapp`, `web` o `tv`.

## Storyboard (`<proyecto>/direccion/storyboard.json`)

```json
{"tipo": "evp_storyboard", "version": 1, "brief_huella": "<sha256>",
 "bloques": [{"id": "b01", "inicio_s": 0, "fin_s": 3, "beat": "gancho",
              "imagen": "Plano medio de la doctora…", "toma": {"medio_id": "<sha>", "tiempo_s": 12.4} | null,
              "audio": "Voz: «…» · música entra en el tiempo fuerte",
              "grafico": {"tipo": "rotulo", "texto": "…", "motivo": "…"} | null,
              "legal": ["Ley 23: credencial visible"]}],
 "huella": "<sha256>"}
```

- Los bloques van ordenados y sin solapes.
- El primero empieza en 0 (±0,5 s) y no hay huecos de más de 0,5 s.
- El final cae en la duración del brief ±10 %.
- Todo gráfico lleva su motivo.

## Puertas (`<proyecto>/direccion/puertas.json`)

```json
{"brief":        {"huella": "…", "fecha": "…", "por": "usuario", "nota": "…", "resumen": {…}},
 "storyboard":   {"huella": "…", …},
 "primer_corte": {"huella": "…", "render_id": "r0003", "version_linea_tiempo": 7, …},
 "master":       {"huella": "…", "render_id": "r0005", "sha256": "…", …}}
```

- **Estado de cada puerta:**
  - `pendiente`: nunca se aprobó;
  - `vigente`: la huella coincide y la anterior está vigente;
  - `caducada`: la huella cambió o la anterior no vale.
- `resumen`: `{pediste: [...], decidi_yo: [...]}` en el momento de aprobar.

## Estilo de referencias (`<cliente>/estilo_referencias.json`)

```json
{"videos": {"<sha256>": {"nombre": "…", "duracion_s": 60.0, "ancho": 1080, "alto": 1920, "formato": "9:16",
                         "fps": 30.0, "cortes_s": [...], "planos": 34, "asl_s": 1.76, "cv": 0.42,
                         "cortes_por_minuto": 33.0, "loudness_lufs": -13.8, "color_medio": "#8a7f74",
                         "brillo": 0.48, "saturacion": 0.21, "estilo_sugerido": "redes", "version": "ref1"}},
 "resumen": {"videos": 3, "asl_mediana_s": 1.8, "estilo_sugerido": "redes", "formatos": ["9:16"]}}
```

## Lecciones (`<cliente>/lecciones.json` y `EVP_HOME/lecciones.json`)

```json
{"lecciones": [{"id": "l0001", "sintoma": "…", "causa": "…", "solucion": "…",
                "ambito": "edicion|motion|audio|legal|entrega|general", "fecha": "…"}]}
```

## Línea de tiempo 1.4.0

- `Motion.velo_contraste` (bool, por defecto `true`).
- El registro de render suma `graficos.velo_contraste = {medidos, velos: [{id, elementos, alfa}], sin_velo_bajo_minimo}`.

## Verificación

- Chequeo informativo `duracion_brief`: la duración final no se aleja más de un 10 % de la del brief. Si no hay brief, `no_aplica`.

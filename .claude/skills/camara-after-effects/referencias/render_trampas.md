# Render, exportación y trampas

Los scripts están en la carpeta de cada proyecto (se copian de `~/EditorVideosPro/herramientas/motion_kit/plantilla/`). Todo corre en contenedor sin red.

## 1. El orden que no falla

1. **Prueba de cuadros:** `uv run python renderizar.py prueba t1,t2,…`. Escribe en `salida_prueba/` (nunca toca los cuadros del render final) y arma la hoja `tmp/hoja.png`. Se prueban los momentos de riesgo: cada corte ±3 c, cada apertura de escena, el cuadro del destello, cada patada con texto grande en pantalla y los inicios y finales de escena.
2. **Render completo:** `uv run python renderizar.py todo60`. Son 60 muestras por segundo mezcladas de a 2 (`tmix`) y bajadas a 30 cps: desenfoque de movimiento real.
3. **Arreglo:** `uv run python parcial.py a b [a b …]`. Rehace SOLO esos segundos sobre los cuadros que ya existen y vuelve a codificar el MP4 con el mismo códec. Detecta solo si el render fue a 60 o a 30.
4. **Solo codificar:** `uv run python codificar.py`, cuando cambió el audio (`comp/mezcla.wav`) o cuando falló un control que no cambia la imagen.

### Por qué existe `parcial.py`

- 21-nov, VIDEO 8 v3: el render completo (~27 min) terminó, falló el control de zona segura (la transformación de la cámara también movía los subtítulos) y se relanzó ENTERO. Juan: «¿otra vez 27 minutos? ¿no podemos solucionar solo ese problema?».
- 30-nov, Torre 3 V8: pidió el destello y las letras saltarinas, unos segundos, y se lanzó un render completo que borró los cuadros de la V7. Juan: «¿por qué tanto tiempo? si solo es algo breve».
- Regla: para un cambio después de entregar, se listan los segundos afectados, se revisan con `prueba` y se corre `parcial.py`. Un render completo solo cuando cambió la mayor parte del video.

### Las guardias de `renderizar.py`

| Situación | Qué hace | Cómo se salta |
|---|---|---|
| `salida/` tiene un render completo cuyo control falló (`salida/FALLO_CONTROL.txt`) | se niega a borrarlo y apunta a `parcial.py` | `--forzar` |
| `salida/cuadros` ya tiene un render COMPLETO | se niega a borrarlo | `--de-nuevo` |

`parcial.py` y `codificar.py` quitan `FALLO_CONTROL.txt` cuando terminan bien.

### Cuando no hay disco

`todo60` guarda unos 60 PNG por segundo, a ~1,3 MB cada uno: 83 s son ~7 GB.

- Antes de un render o de extraer cuadros 4K: `df -h ~`.
- Si no cabe: `render_trozos.py` (en `biblioteca/iteria-v19/`) renderiza trozos de 20 s, codifica cada uno, borra sus PNG y al final une sin recodificar. Se retoma con `--desde k`.
- Los cuadros regenerables de proyectos cerrados se borran solo con el OK de Juan.

## 2. Códec y calidad

- libx264, `-preset slower -crf 14`, perfil high, nivel 4.2, yuv420p con etiquetas BT.709, `+faststart`.
- AAC 320k a 48 kHz.
- 1080×1920 a 30 cps. Sale en 12–16 Mbps o más.
- **Sin grano ni ruido.** Las redes gastan bits en el grano y salen bloques y manchas. Se quitó el 12-nov.
- La fuente limita la calidad: si lo que hay en Drive es una copia de 720×1280, se le pide el ORIGINAL (AirDrop o la app de Drive desde Fotos).

### Por qué «perdió calidad» casi nunca es el render

12-nov, Juan: «acabé de subir los videos y están perdiendo demasiada calidad… me dicen que se ve súper feo». Las entregas medían 1080×1920, 30 cps, H.264 High, 13–16 Mbps. La pérdida pasa después:

1. se manda al celular por WhatsApp, que lo recomprime;
2. Instagram tiene apagado «Subir con la máxima calidad»;
3. se reexporta en CapCut a baja resolución o bitrate.

Qué decirle: AirDrop, Drive o cable (nunca WhatsApp); en CapCut, 1080p a 30 cps con bitrate alto; en Instagram, subir en máxima calidad.

### Entrega

- No se toca el MP4 antes del aviso de fin: con el `moov` sin escribir sale «no es compatible».
- Lo que se pega después del render (tarjeta de cierre) y los controles de audio son de la skill `sonido`.

## 3. Trampas de `todo60`

- **Todo lo que cambia entre las 2 muestras de un cuadro sale doble:** saltos de zoom, cortes, contadores, subtítulos. Se calculan con el tiempo cuantizado al cuadro.
- **Qué fórmula usar depende de cuáles muestras mezcla el `renderizar.py` del proyecto:**

| Render | Mezcla | Fórmula | Proyectos |
|---|---|---|---|
| Actual (`-start_number 1` a 60 cps) | la muestra n con n+½ | `Math.floor(t * 30 + 1e-6) / 30` | plantilla del kit, Torre 3 V8, segundo video |
| Viejo (`-start_number 0`) | la muestra n−½ con n | `Math.floor(t * 30 + 0.5 + 1e-6) / 30` | Iteria v19, abogado C1060 |

  Con la fórmula vieja en el render actual, la muestra de 60 cps antes del corte cambia de escena y deja una doble exposición. Al clonar un proyecto viejo se revisa cuál `renderizar.py` trae y no se mezclan.
- **Halo fantasma:** un golpe de zoom rápido sin cuantizar deja un contorno claro alrededor de la persona (abogado C1051).
- **`CORTES` se mide** en cuadros de `comp/vivo`. El redondeo a cuadros del concat corre 1–2 c lo calculado.

## 4. Trampas del lienzo

- **`getImageData` revienta en el render:** las imágenes locales «contaminan» el lienzo. Lo que necesite leer píxeles se precalcula con ffmpeg o se resuelve dibujando.
- **La capa de efectos es transparente:** `multiply` o `screen` ahí pintan un velo opaco. Para luz real se copia primero `#cv` en `fctx`.
- **`eb(0)` devuelve ~2e-16, no 0.** Un `if (q > 0)` dibuja antes de tiempo. Se condiciona con `t >= t0` o con `q > 0.001`.
- **Toda función que toca `globalAlpha` multiplica, nunca reemplaza.** Si reemplaza, la pieza se ve entera mientras quien la llama la hace entrar con fundido.
- **`sacudidaGlow` mueve `document.body`.** `pintar.js` empieza cada cuadro con `document.body.style.transform = ""` y limpia `filter`, `transform` y `opacity` de `#cv` y `#pers`. Una sacudida hecha a mano con `translate` muestra bordes negros si no suma escala.
- **Un `//` a mitad de línea se traga el código.** Pasó varias veces: se tragó el `fill()` de una píldora y tapó el destello de silueta de la V8. `ensamblar.py` falla si un comentario `//` contiene código. El comentario va al FINAL de la línea, o con `/* */`.

## 5. Trampas de cámara y mate

- **El zoom mueve lo que va pegado a la toma.** El texto grande se encaja al zoom que va a tener (acercamiento × vida) para quedar dentro de x 108–972. Zona segura del cuadro: x 108–972, y 192–1728.
- **La cámara no debe mover los subtítulos.** Fue lo que hizo fallar el control del VIDEO 8 v3. El subtítulo se pinta fuera de `enPlano`.
- **La cabeza tapa el título con el punch-in** (Iteria, VIDEO 10): `ZOOM_P` vuelve a 1,0 mientras hay un título detrás de la cabeza.
- **Toma cerrada:** con más de 1,07 se le corta la cara (la joyería).
- **El mate se lleva cosas del fondo** y **el motor borra el mate sobre la cabeza:** `referencias/luz_composicion.md`, sección 2.
- **`mates.py` necesita tramos explícitos** (`mates.py 0-2.4 7.4-9.6 …`). Al cambiar de cámara se corre `caras.py` de nuevo.
- **Durante un B-roll real se apaga la capa de la persona** (`#pers` con opacidad 0): si no, asoman sus piernas en el latigazo.
- **El zoom hecho en ffmpeg con `scale` tiembla:** `referencias/camara.md`, sección 9.

## 6. Trampas de ffmpeg y del contenedor

- `anlmdn` revienta ffmpeg 9.0.2.
- `color=` es una fuente infinita: siempre lleva `-frames:v`.
- `-v error` oculta `showinfo`: para detectar cortes se usa `-v info`.

## 7. De otras skills

Las trampas de subtítulos (el `YC` de la primera palabra, las frases ocultas, `SUBS_PROPIOS`) son de `subtitulos`. Las de audio y whisper, de `sonido`. Las de DOM y CSS 3D (`mask-image` bajo `file://`, `preserve-3d`, reusar un `<img>`), de `motion-graficos`.

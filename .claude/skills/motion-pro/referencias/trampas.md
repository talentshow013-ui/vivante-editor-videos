# Trampas técnicas del motor (ya nos pasaron)

## todo60 (60 muestras → tmix → 30 cps)

- Todo lo que cambia entre las 2 muestras de un cuadro sale doble: contadores, texto tecleado, saltos de zoom y cortes.
  - Solución: calcular con `TQ(t) = Math.floor(t*30 + 0.5 + 1e-6)/30`.
  - `ZOOM_P` y los cortes de escena usan `TQ`; el `t` real queda solo para el movimiento dentro de la toma.
- Un golpe de zoom rápido deja un halo fantasma alrededor de la persona (C1051).

## Canvas

- `getImageData` revienta en el render: las imágenes locales «contaminan» el lienzo.
  - Lo que necesite leer píxeles se precalcula con ffmpeg o se resuelve dibujando (C1060: columna estirada).
- La capa fx es transparente: `multiply` o `screen` ahí pintan un velo opaco.
  - Para luz real, copia primero `#cv` en `fctx`.
- `eb(0)` devuelve ~2e-16 > 0, así que nunca se condiciona solo con `> 0`; usa `> 0.001`.
- `beginPath` dentro de un ayudante anula el `evenodd` del que llama (`octagono(…, nuevo=false)`).
- `sacude` con translate muestra bordes negros: súmale `scale(1.05)`.

## DOM / CSS

- Bajo `file://` falla `mask-image`: hornea el alfa en un PNG.
- Un hijo con `visibility:visible` se ve a través de un padre oculto: oculta con `display`.
- Los envoltorios 3D necesitan `transform-style:preserve-3d`.
- Reusar un `<img>` cambiando su `src` da EncodingError: usa un `Image()` nuevo.
- Un `//` a mitad de línea se tragó el código 3 veces. `ensamblar.py` falla si un comentario `//` contiene código; usa `/* */`.

## Subtítulos

- Una frase toma el `YC` de la escena donde cae su PRIMERA palabra: el límite de escena va antes de esa palabra.
- Las frases ocultas (`-`) no cuentan como «siguiente frase» y el subtítulo anterior se queda hasta 2,4 s; usa `sale`.
- Las frases salen 0,14 s antes de la siguiente por diseño del motor; no es un hueco.

## Mates y caras

- `mates.py` necesita tramos explícitos (`mates.py 0-2.4 7.4-9.6 …`): sin ellos no hay silueta.
- Al cambiar de cámara hay que volver a correr `caras.py`.

## Audio

- Whisper bota palabras cortas al azar («el», «y»). Antes de culpar a los SFX, mide la voz contra el resto en esa ventana.
- Los tiempos por palabra tienen ±0,3–0,7 s de error, así que no sirven para cortar retomas.
  - Para cortar: `whisper-cli -ml 1 -sow -dtw` + energía cada 5 ms, en un silencio que exista en las dos tomas.

## Contenedor y disco

- `anlmdn` revienta ffmpeg 9.0.2.
- `color=` es una fuente infinita: siempre lleva `-frames:v`.
- Antes de extraer cuadros 4K, revisa `df -h ~`.
- En los proyectos cerrados se pueden borrar los cuadros regenerables, pero solo con el OK de Juan.
- `-v error` oculta `showinfo`: para detectar cortes usa `-v info`.

## Entrega

- Nunca tocar un MP4 antes del aviso de fin: un `moov` sin escribir da «no es compatible».
- `renderizar.py` no borra un render fallido sin `--forzar`; usa `parcial.py`.

## Entradas propias de subtítulos (27-nov)
- El motor llama `pintarSubs(t)` al FINAL de cada cuadro, después de `pintar.js`, y pisa el `transform`, la `opacity` y el `filter` de cada palabra que `pintar.js` haya cambiado. En el C1060 solo sobrevivieron los estilos del padre: `clip-path`, `letterSpacing` y el brillo.
- Arreglo: `const SUBS_PROPIOS = 1;` en `esc.js` + el reemplazo en `ensamblar.py` (iteria-v19). Así la llamada final se salta y `pintar.js` llama `pintarSubs(t)` antes de sus propias entradas.

## Poco disco para el render final (27-nov)
- `todo60` guarda unos 60 PNG por segundo, a ~1,3 MB cada uno: 83 s son ~7 GB. Con el disco al 99 % no cabe.
- **Arreglo sin borrar nada de Juan:** `cache/iteria-v19/render_trozos.py` renderiza trozos de 20 s. Cada trozo se codifica (mismo códec) y se borran sus PNG antes del siguiente. Al final se une sin recodificar y se le pone la mezcla. Se retoma con `--desde k`.

## VIDEO 12 v3 (28-nov)
- **Vidrio que ignora la transparencia:** `vidrioLiquido` ponía `globalAlpha = 1` y el vidrio se veía entero mientras quien lo llamaba lo hacía entrar con fundido. Ahora multiplica (`(o.al ?? 1) * g.globalAlpha`). Pasa igual con cualquier función que cambie `globalAlpha` adentro: que multiplique, nunca que reemplace.
- **`eb(0)` no es 0** (da 2e-16). Un `if (q > 0)` con `q = eb(…)` dibuja antes de tiempo: aparecía una burbuja fantasma de vidrio. Condiciona por tiempo (`t >= t0`) o con `q > 0.001`.
- **El vidrio transparente deja ver lo que tapa:** al hacerlo transparente se notó que las cápsulas le cruzaban la boca. Cada vez que cambies la transparencia, revisa de nuevo la cara.
- **El vidrio se tiñe con lo de atrás** (piel → durazno, monitor → magenta). La refracción va con `saturate(.35)`.
- **Ancla de cámara del `caminoPunteado`:** centraba cada tarjeta en y 960, encima de su cara. Usa `anclaY: 1240` y pon el subtítulo arriba (`YC camino: 330`).
- **El mate de la persona se lleva cosas del fondo** (lámparas del techo, reflejo de la mesa, la cama en primer plano). Pasó en el SL segundo video v2:
  - `personaEncima` pintaba la lámpara encima del texto: recórtalo por debajo de la cabeza con `persona(yc)`;
  - `destelloDoble` (flash de silueta) dejaba manchas: recórtalo, o quítalo donde el mate incluye primer plano.
  - Revisa el cuadro del flash a tamaño completo.
- **Comentario `//` que se traga código, otra vez** (30-nov): un parche puso el comentario en medio de la línea y se tragó el `fill()` de la píldora. El guardia de `ensamblar.py` lo atajó. Los parches con `replace` deben dejar el comentario AL FINAL.
- **La letra ultrafina (SLUI) no se lee sobre paredes claras.** Las líneas finas van en SLLI o SLSI, en índigo con halo blanco (`_glPalabra` estilo «finoI»).
- **Carrusel de etiquetas sobre cortes:** si la etiqueta entra DESPUÉS del corte, la anterior queda sobre la toma nueva («Neiva» encima de la torre). Arranca el cambio unos 0,16 s ANTES del corte.
- **En un celular no va una flecha de Mac:** usa `cursorClic({dedo: 1})`, el toque.
- **El logo blanco sobre una pared blanca no se lee, y el fundido entre los dos logos se ve doble:** usa `finCierre({soloColor: 1})`.
- **Tiempos de palabra estimados = todo sale tarde** (30-nov, hasta 0,68 s). Si falta el alineador, se mide con whisper por palabra, UNA pasada por frase: una sola pasada sobre todo el audio amontona las palabras después de un tramo largo sin voz.
- **Texto «detrás de la cabeza» con un recorte que falla** termina tapándole la cara en algunos cuadros (30-nov, el «2026» en la alcoba). Mira varios cuadros de la escena; si falla, el texto va por encima de la cabeza.
- **Dos funciones con el mismo nombre en el kit:** la última gana y rompe videos viejos (30-nov: un `stickerPop` nuevo pisaba el de la V8). Antes de crear una función, busca el nombre con grep.
- **No ensamblar mientras un render largo corre:** el render lee `comp/motion.html`; reensamblar a mitad puede mezclar versiones.
- **Parches encadenados con `replace`:** si un cambio altera el texto que busca el siguiente, se cae a mitad y no escribe nada. Verifica todos los patrones antes de reemplazar.
- **Blanco sobre blanco:** el subtítulo blanco no se lee sobre una mesa o una cama blanca; esa frase pasa al sistema grande, arriba, con el cielo oscurecido. Y letras de piedra blanca se pierden contra nubes blancas: la piedra va gris clara con canto oscuro.
- **Otra vez un nombre repetido** (1-dic): `tarjetaVideo` ya existía en el `extra.js` del proyecto y la nueva se rompió con un error de JS. Ahora se llama `tomaEnTarjeta`. Antes de crear una función: `grep -rn "function NOMBRE"` en `componentes/` Y en `piezas/` del proyecto.
- **Una foto en tarjeta con `display:none`:** usa `naturalWidth`/`naturalHeight`, no `width`.


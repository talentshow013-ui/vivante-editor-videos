# Luz y composición tipo After Effects

Rutas desde `~/EditorVideosPro/herramientas/motion_kit/`. `c` = cuadros a 30 cps.

Aquí va lo que le pasa al CUADRO: capas, mate, luz y desenfoques. La física de objetos, los contadores, las partículas y la interfaz que nace son de `motion-graficos`. El brillo, el vidrio y el color de la letra son de `efectos-texto`.

## 1. Capas: la persona delante

Lo que separa «pegado» de «filmado» es el orden de las capas:

fondo → palabra o imagen grande → **persona (mate)** → objeto o pantalla → primer plano desenfocado.

- **Lo grande va DETRÁS de la persona, de cuerpo entero,** no solo de la cabeza. Juan, 27-nov: «no se ve DETRÁS mío». Lo chico va delante, nunca sobre la cara.
- **Cómo se hace:** se pinta lo de atrás en `fctx` y después se vuelve a pintar a la persona encima.
  - `personaEncima(g, al = 1)` dibuja la capa `#pers` (en `biblioteca/sl-torre3/piezas/extra.js` y en `biblioteca/iteria-v19`);
  - `_encima113(g, src, mate, k)` hace lo mismo desde una toma y su mate (`componentes/recetas_113.js`).
- **Una pared lisa no tiene profundidad propia.** Se la da el mate: algo detrás de él y algo delante.
- **Desenfoque por distancia** (estudio): 0 px en el foco, 2–8 px lo lejano, 10–15 px el primer plano y 15–40 px lo pegado al lente.
- **Qué va pegado a la toma y qué no:** lo que debe moverse con la cámara se pinta dentro de `enPlano`; lo que debe quedarse quieto en pantalla (el subtítulo), fuera.

## 2. El mate (la silueta)

- `mates.py a-b …` saca la silueta SOLO en los tramos que se le pasan. Sin tramos no hay silueta, y sin silueta no hay «detrás» ni destello.
- **El motor borra el mate por encima de la cabeza.** `motor_base.html` limpia todo lo que queda sobre `0.72 ×` el alto de la cara, y eso corta el pelo plano. La V8 usa `1.6 ×`; la joyería usó `1.35 ×`.
- **El mate se lleva cosas del fondo:** lámparas del techo, el reflejo de la mesa, la cama en primer plano (segundo video de la constructora, v2). Dos arreglos:
  - recortar la capa de la persona por debajo de la cabeza. En `pintar.js` del segundo video: `persona(yc)` hace `clip` de `y = yc` hacia abajo antes de llamar a `personaEncima` (se usó con 520, 700 y 720);
  - recortar o quitar el destello donde el mate incluye primer plano: el destello del arranque se recortó a `y < 1480` para dejar fuera lo de abajo (la mesa).
- **Revisa el cuadro del destello a tamaño completo:** la silueta tiene que cubrir la cabeza entera, el pelo y las dos piernas. Es la corrección que más se repite en la skill comprada («la cabeza no entera, la pierna no destella», «el mate se comió el pelo»).
- Al cambiar de cámara se corre `caras.py` de nuevo.

## 3. Piezas de luz que existen

| Pieza | Función y números | Dónde | Uso aprobado |
|---|---|---|---|
| Destello doble de silueta | `destelloDoble(g, t, c)`: silueta blanca con resplandor de 24 px, dos destellos en 0,42 s | `componentes/recetas_camara.js` | V8: cada apertura de escena |
| Rayos detrás | `rayosRevela(g, t, {cx, cy, t0, t1, n, largo})`: 14 rayos blanco cálido en modo pantalla, dos pulsos separados 6 c, luego se sostienen al 34 % respirando; polvo a −45°; +2 EV en el primer cuadro | glow | V8: «zona exclusiva». Segundo video: «últimas 10» |
| Fuga de luz cálida | `fugaLuzSL(g, t, tc, al)`: #FFD38A, 0,35 s montada sobre el corte | glow | V8 y segundo video |
| Destello de pantalla | `destelloNov(g, t, t0, {calido})` | `componentes/recetas_nov29.js` | golpe de luz en una palabra |
| Apagón B/N | `modoApagado(g, t, {fondo, persona, mate, t0, t1, rampa, brillo, tinte, soloPared, vineta})`; devuelve `p` para que lo de encima entre con él | `componentes/recetas_140.js` | Iteria |
| La luz tiñe a la persona | `luzTine(g, {mate, col, fuerza, lado, al})`: el color del gráfico al 20–40 %, más fuerte del lado del objeto | `componentes/recetas_140.js` | Iteria |
| Día ↔ noche | `parpadeoDiaNoche(g, t, o)` | `componentes/recetas_constructora.js` | inmobiliario |
| Barrido de luz y rayos dorados | `barridoLuz(t, t0, d, a)` y `rayos(t, al, cx, cy)` | `biblioteca/abogado-c1060/piezas/extra.js` | abogado |
| Cielo oscurecido | degradado `rgba(10,16,30,.34–.42)` arriba que baja a 0 en y ≈ 1000 (`cielo` en `pintar.js`) | V8 | la letra blanca se lee sobre paredes y techos claros |
| Aclarar una toma | filtro `brightness(1.32–1.45) contrast(1.02–1.04) saturate(1.05)` sobre `#cv`, sobre `#pers` y al repintar a la persona | `pintar.js` del segundo video | toma oscura (el balcón) |

### Apagón: cuánto dura

- Números del estudio: saturación 1 → 0 y brillo a 0,15–0,30 en 2 c (golpe) o en 8–10 c; viñeta del 60–70 %; vuelve a color con CORTE SECO; arranca en el mismo cuadro en que nace el gráfico.
- **Dura ≤ 1,5 s y vuelve.** En la joyería se apagó la pared los 15 s del video y Juan lo rechazó: «¿por qué ese fondo negro si somos una joyería?… ¿en los videos que yo te envié sale eso?». En las refs el fondo se apaga solo 1–2 s antes de una palabra grande.
- Lección general: antes de aplicar una «ley» sacada de las refs, mira CUÁNTO TIEMPO la sostienen.
- La V8 de la constructora no usa apagón.

### La luz que tiñe: ojo con el color

Con el color de marca de Iteria, la opacidad no pasa de 0,5: más arriba se ve como un tono que no es de la marca. Los colores de cada cliente están en la ficha de `motion-pro`; aquí no se inventa ninguno.

## 4. Desenfoques

| Cuál | Cómo |
|---|---|
| De movimiento, real | `renderizar.py todo60`: 60 muestras por segundo mezcladas de a 2. Va en todo render final |
| De la toma | filtro CSS `blur()` sobre `#cv` y `#pers`, o `fctx.filter = "blur(Npx)"` al copiar la toma |
| De zoom (radial) | copias escaladas desde el centro con alfa baja: `zoomBlurGlow` usa 3; para un golpe más fuerte, 6–8 con paso de 1,5 % |
| Direccional | canvas no lo trae: 5–8 copias corridas sobre el vector, con alfa decreciente |

Con `todo60`, un golpe de zoom rápido deja un halo fantasma alrededor de la persona si el zoom no está cuantizado al cuadro (pasó en el C1051 del abogado). Ver `referencias/render_trampas.md`.

## 5. Sacudida

- La del kit es `sacudidaGlow`: 0,38 s, amortiguada, 11 Hz en x y 13 Hz en y, giro de 0,6°, amplitud 8–18. Mueve la página entera y ya suma la escala que tapa los bordes.
- Va justo DESPUÉS de la palabra, no encima.
- Medida en el estudio (no usada): cuadro 1,06 → 1,04 → 1,01 → 1,0 con 10 → 6 → 2 px y una réplica a los +10 c.

## 6. La capa de efectos es transparente

`fctx` no tiene la toma debajo. Un `screen` o un `multiply` pintado ahí no ilumina ni oscurece la toma: deja un velo opaco. Para luz real se copia primero `#cv` en `fctx` y se trabaja sobre esa copia. Y toda función que toque `globalAlpha` debe multiplicarlo, nunca reemplazarlo: si lo reemplaza, la pieza ignora el fundido de quien la llama.

## 7. Pendiente (no existe en el kit)

Recetas medidas a 30 cps. Las cuatro primeras necesitan el mate.

| Pieza | Receta |
|---|---|
| `siluetaBlanca(g, t, {mates, modo})` | `estrobo`: foto con 14 px → mate blanco → foto con 10 px → mate blanco → nítida. También `turnos`, `15hz` y `flash` de 2 c. Como puntuación va una vez por video |
| `teletransporte(g, t, {mateA, mateB, tc})` | c0–c2: SOLO la persona con 60 px de desenfoque direccional en el ángulo del salto y +2 EV; el fondo sigue nítido · corte en c3 · c3–c5: 20 → 10 → 0 px |
| `escaner` | línea de 2 px con 6–8 px de resplandor que baja a 16 % del alto por cuadro · la pasada 1 tiñe a la persona al 45 % · la pasada 2 cambia el fondo EXACTO en el borde de la línea |
| Contraluz de marca | contorno de 3 px SOLO del lado de la luz + halo del mate de 15 px al 40 % |
| Interruptor de mundos | el grade vira 3 c ANTES de la palabra · el interruptor cambia en 1 c · disolución lineal de 7 c que empieza 3 c DESPUÉS · lo que no cambia no se mueve ni 1 px |
| Disolución de píxeles | 7 c de llenado por bloques de 20–40 px → 1 c en negativo → 5 c de «enfoque por resolución» → salto a pantalla completa en 3 c. Sin `getImageData`: se dibuja en un lienzo chico sin suavizado y se escala |
| Conos de luz que revelan | 3 c de parpadeo → cuña de 10 → 35° en 10 c, con degradado blanco desde el vértice |

Reglas de estos efectos de puntuación (estudio): la silueta de estrobo, el glitch y el negativo van como mucho una vez por video. El destello doble de apertura de la constructora es otra cosa: es su estándar aprobado y va en cada escena.

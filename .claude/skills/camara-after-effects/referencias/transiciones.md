# Transiciones: recetas con sus cuadros (30 cps)

Rutas desde `~/EditorVideosPro/herramientas/motion_kit/`. `c` = cuadros a 30 cps · `tc` = instante del corte · `A` = toma que sale · `B` = toma que entra.

## 1. Reglas

1. **El corte seco es la base.** El efecto sirve para ESCONDER el corte en su pico (desenfoque, blanco, velo, algo pegado al lente), no para adornar.
2. **El corte cae en el cuadro de máxima cobertura:** más desenfoque, más blanco o el objeto que tapa. La ida es corta y la vuelta un poco más larga.
3. **Sin el fundido del motor.** `motor_base.html` funde escenas en 0,32 s (`TR`). Ese fundido genérico es justo lo que las refs no hacen y lo que Juan llama «no se te ve editor de Premiere». En `esc.js` va `TR = 0.001`.
4. **Solape, nunca vacío:** lo nuevo entra 2–10 c antes de que lo viejo se vaya. Los gráficos se van DENTRO del desenfoque del corte, no en un cuadro nítido.
5. **Mismo sentido:** lo que sale por la izquierda entra desde la derecha.
6. **Sistema de firma:** 1 tipo + 1 variante por video, 2–3 usos, y cada una significa algo. Excepción aprobada: en la constructora la apertura con zoom out y destello va en TODAS las escenas de la persona (V8).
7. **Una vez por video:** glitch, negativo, apagado CRT, péndulo-cortina, interludio.
8. **Nunca:** fundido + deslizamiento genérico, cubos o páginas de plantilla, giros sobre la cara.
9. **Color de la luz:** el del cliente. la constructora: blanco, y cálida #FFD38A en la fuga de luz. Iteria: blanco de su paleta; nunca crema, dorado ni un tono inventado. Abogado: sus piezas doradas.
10. **Con `todo60`,** el cuadro del corte se calcula con el tiempo cuantizado (`referencias/render_trampas.md`).
11. El sonido de cada transición es de la skill `sonido`.

## 2. Hechas y aprobadas (V8 de Torre 3)

Código: `biblioteca/sl-torre3/piezas/pintar.js`, con funciones de `componentes/recetas_camara.js`.

### Apertura de cada escena de la persona

Tres piezas a la vez, en el mismo instante `c` (el corte que abre la escena):

| Pieza | Cuadros |
|---|---|
| `zoomGlow(t, c, 1.9, 0.55)` en `ZOOM_P` | 1,9 → 1 en 0,55 s, ease-out cúbico |
| `destelloDoble(fctx, t, c)` | la silueta en blanco con resplandor de 24 px; opacidad `max(0, sin(d / 0.42 * 4π)) * 0.8` durante 0,42 s: destella DOS veces |
| `zoomBlurGlow(fctx, t, c)` | 3 copias del cuadro entero escaladas hasta +6 %, al 25 % cada una; se apaga en 0,44 s. Es la pasada FINAL, sobre video, persona y texto |

- En la V8 va en `[0, CORTES[0], CORTES[1], CORTES[2], tV, CORTES[3]]`: el arranque, cada toma nueva de ella y la vuelta desde el B-roll.
- La silueta sale de la capa `#pers`, así que hace falta el mate en esos cuadros (`mates.py`).
- La versión anterior (`blinkSilueta` + zoom de 1,35) tenía un solo destello y Juan no la reconoció como la skill que compró. No usarla.

### Desenfoque de la toma nueva

- V8: `#cv` y `#pers` con `blur([12, 8, 5, 3, 1.5, 0][n] px)` en los 6 c que siguen al corte. El corte queda limpio, sin fundido de un cuadro.
- Segundo video: `[9, 5, 2, 0.5]` px en 4 c, en TODOS los cortes, también entre tomas de B-roll.

### Corte blanco

- V8, `corteBlanco(c)`: blanco a pantalla completa con opacidad `[1, 0.8, 0.35, 0.1]` en 4 c. Va al cortar al parque real.
- Se pinta ENCIMA de todo, también de ella. Antes la persona quedaba recortada sobre el blanco un cuadro.
- Segundo video, `destelloBlanco(tc, a)`: `[a, a * 0.45, a * 0.15]` en 3 c, con `a` de 0,45 a 0,8.

### Fuga de luz cálida

`fugaLuzSL(g, t, tc, al = 1)`: luz #FFD38A en modo pantalla que entra 0,19 s antes del corte y sale 0,16 s después (0,35 s en total), con el pico en el corte. Encima de todo.

- V8: del parque real de vuelta a ella.
- Segundo video: al entrar y al salir de la sesión de B-roll (`al` 1 y 0,8) y al pasar al cierre (0,7).

### Latigazo vertical al video real

`latigazoV(n, tW, t, o)` (en `biblioteca/sl-torre3/piezas/extra.js`): el B-roll entra desde arriba, corrido `−1920 * [0.85, 0.40, 0.12, 0.03, 0]` px, con desenfoque de `[40, 26, 12, 4, 0] / 3` px, en 4 c.

- El video real va FUERA de `luego`: debajo del texto y del subtítulo.
- El texto de la toma nueva entra 10 c DESPUÉS de que aterriza el latigazo.
- Mientras tanto, la capa de la persona se apaga.

### Zoom a través de la letra (V7, aprobado en la V8)

1. Los últimos 0,24 s antes del corte, la última letra del título (la roja) vuela hacia la cámara: escala `exp(u² * ln 60)`, o sea ×60, con el ancla SOBRE el trazo de la letra.
2. Desenfoque de hasta 14 px desde `u > 0.15`. El resto del título se apaga (`1 − u * 2.5`).
3. Desde `u > 0.7` la pantalla se llena del color de la letra.
4. La toma nueva sale del color en 5 c: opacidad `[1, 0.7, 0.4, 0.15, 0.04]`.

No es una función: es un bloque de `pintar.js` (busca «ZOOM A TRAVÉS»). Se copia y se cambian la palabra y los tiempos.

### Cierre

`finCierre(g, t)` (en `extra.js` de la V8): el logo y los rótulos entran sobre la toma viva y el blanco borra SOLO el fondo en 13 c. Tiene los tiempos escritos adentro. En el segundo video se le agregó `soloColor`, porque el logo blanco sobre una pared blanca no se leía. Pariente en el kit: `finalLavado` (nov29).

## 3. Hechas, sin veredicto todavía (segundo video de la constructora)

| Pieza | Cuadros | Función |
|---|---|---|
| Palabra-ventana | la palabra entra en 0,3 s (0,82 → 1, desenfoque 12 → 0) y sus letras muestran la toma siguiente; en `zT` la cámara entra por la letra pivote con escala `1 + 70 * u³` en 0,37 s | `palabraVentana(g, t, {txt, fam, fs, x, y, img, imgEsc, imgDy, desdeY, t0, zT, zDur, letraPivote, brillo})` · glow |
| Foto que traga | la foto llega de 3,4 a 1 con giro de −24° a 0 en 0,27 s (ease-out cúbico), 7 copias de estela y un velo blanco del 55 % que se va en el primer 35 % | `fotoTraga(g, t, {im, t0, dur, cx, cy, empuje})` · glow. Devuelve la transformación; con `enFoto(g, T, fn)` se pinta algo pegado a la foto |

## 4. Hechas en el kit (Iteria y abogado)

| Pieza | Cómo se usa | Dónde |
|---|---|---|
| Silueta pegada al lente | `corteLente(g, t, {mate, t0, dur, dir})`: su silueta oscura, × 3,2 y con 30 px de desenfoque, cruza la pantalla. El corte va en `t0 + dur / 2` | `componentes/recetas_140.js` |
| Portal desde un detalle | `portalDetalle(g, t, {x, y, t0, escena, halo})`: `escena` es una función que pinta B. Devuelve `true` cuando B ya cubre todo. Hoy B va de 1,1 a 1 y A se queda quieta: ver la corrección pendiente | `componentes/recetas_140.js` |
| Cortina de péndulo | `penduloBarrido(g, t, o)`: ≈ 31 c por cruce con `periodo: 2.1` (el kit trae 2,4) | `componentes/recetas_pinterest.js` |
| Interludio | `interludio(g, t, {txt, sub, t0, modo, col})`: una palabra en blanco o en negro, 15–18 c | `componentes/recetas_113.js` |
| Estática y glitch | `estatica(t, al)` y `glitch(t, al)`; a Juan le gusta la estática corta entre escenas del gancho | `componentes/efectos_v3.js` |
| Destello de pantalla | `destelloNov(g, t, t0, {calido})`: sube 2 c antes y cae en 8 c | `componentes/recetas_nov29.js` |
| Destello de exposición | `dgp3Destello(g, t, tc)`: la toma entra ≈ +1 EV y vuelve en 7 c | `componentes/biblioteca/DgP3JQRyANn.js` |
| Destello de tarjeta | `dfiDestello(g, t, tc)`: blanco 35 / 70 / 70 / 20 % en 4 c; el texto nuevo entra dentro del destello | `componentes/biblioteca/DfIP1uKu9xO.js` |
| Vuelta seca a color | el fin de `modoApagado`: el contraste es la transición | `componentes/recetas_140.js` |
| Barrido blanco | `barridoBlanco(t, tc)`: banda que cruza de arriba abajo en 0,3 s | `biblioteca/abogado-c1060/piezas/extra.js` |
| Negativo | `negativo(t, tc)`: 2 c invertidos | ídem |
| Fuga de luz dorada | `fugaLuz(t, tc, al)` | ídem |
| Barras de cine | `barrasCine(g, p, h)` | ídem |
| Papel rasgado | `rasgar(im, t, tr, u, al)` | ídem |

Las piezas del abogado se copian a `piezas/extra.js` del video nuevo y se cambia el dorado por el color del cliente.

## 5. El sistema que se propone por cliente

| Momento | la constructora | Iteria | Abogado |
|---|---|---|---|
| Abre una escena de la persona | zoom out 1,9 → 1 + doble destello + desenfoque de zoom | corte seco con reencuadre | corte seco |
| Entre tomas de la persona | desenfoque de la toma nueva | silueta pegada al lente, o corte seco | cambio de cámara en el corte, con desenfoque de zoom + barrido blanco |
| De ella al lugar real | latigazo vertical, corte blanco o palabra-ventana | — | — |
| Del B-roll a ella | fuga de luz cálida | flash blanco de 2 c + vuelta seca a color | — |
| Entrar a una pantalla | — | portal desde el detalle | — |
| Inserto a pantalla completa | foto que traga | — | — |
| Momento solemne | — | — | barras de cine |

## 6. Pendientes, con su receta (ninguna existe en el kit)

En orden de uso en las referencias.

### `transPico(g, t, {A, B, tc, modo, rgb})`

| Modo | Antes del corte (A) | En el corte | Después (B) |
|---|---|---|---|
| `suave` | desenfoque 0 · 3 · 5 · 6 px | — | 6 · 4 · 2 · 0 px |
| `fuerte` | 5 · 14 · 26 · 36 px, escala 1 → 1,04 | 40 px | 40 · 22 · 10 · 4 · 1 · 0 px |
| `velo` | velo radial desde el centro-abajo al 20 · 55 · 90 %, con A y B solapadas 3 c | 90 % | 90 · 60 · 30 · 10 · 0 %; B puede ser la misma toma a × 1,3 |
| `barrido` | banda blanca a 65°, pluma del 28 %, barre en 5 c | blanco pleno 2–3 c | 2 c limpios y el rebote lechoso: velo 20 · 42 · 20 · 0 % en 6 c |

### `latigazo(g, t, {A, B, tc, dir, px, giro})` (horizontal)

- A, 2 c antes del corte: x de 0 a −dir · (20 → 110 %), con desenfoque direccional de 25 → 80 px (en inmobiliario, 40–120 px).
- B, 2–3 c después: entra desde +dir · 30 % con ease-out; desenfoque 60 → 20 → 0.
- Con `giro`: A rota 0 → 20–35° y escala × 1,3; B entra desde −25°.
- Caminata invisible (inmobiliario): A 0 → 30 px en 2–3 c, corte, B 30 → 0, con +5 % de exposición en el pico.

### Corrección de `portalDetalle`

- 2 c antes, el punto «respira»: 1 → 1,08 → 1.
- Radio: `3 % * 1.35^c` de la diagonal, hasta el 130 % en ~12 c.
- B dentro va de 3,0 a 1,0 (hoy va de 1,1 a 1).
- A, detrás, rueda de 0 a −20° alrededor del punto y gana 0 → 12 px de desenfoque.
- Variante `iris` (del pin del mapa al lugar real): borde duro sin halo, radio 0 → 3 → 45 → 120 % en ~7 c.

### `zoomInmersion`, `zoomPuerta` y zoom hasta la textura

- **Inmersión:** × 1,25 por cuadro durante 12 c (≈ × 10) con radial de (2 + 2·c) px. Corte. B aterriza de 1,15 a 1 en 4 c.
- **Puerta** (a un interior se entra por la puerta): 1 → 1,8 en 3 c con radial de 25 px centrado en el vano. El regreso, al revés, en 4 c.
- **Hasta la textura:** 1 → 1,05 (c6) → 1,25 (c12) → 1,65 (c18) → 3,0 (c26), con radial 1 → 25 px. Corte seco a una toma quieta.

### `cruzaCorte(pieza, {tA, tc, tB})`

- Se pinta FUERA de las condiciones de escena, con el `t` absoluto.
- Ease-in de 5–8 c en A, la velocidad máxima cae EXACTO en el corte, ease-out de 5–8 c en B. Mismo sentido.
- Si va detrás de la persona, se pinta con el mate de CADA toma.

### Otras medidas

| Transición | Cuadros |
|---|---|
| Zoom-blur radial | × 2,5 ease-in + radial de 30 px en 5–10 c |
| Punto que traga | radio 3 → 9 → 32 → 86 → 120 % (× 3 por cuadro) |
| Lente de vidrio que se traga el cuadro | r 0 → 0,2 W, pausa de 3 c → 1,2 · diagonal |
| Rendija desde una línea | línea de 2 px que se abre en ojo a × 2,5 por cuadro (13 c) |
| Apagado CRT | 18 c en 6 etapas |
| Rack focus total | todo el cuadro se desenfoca y vuelve en 3 c |
| Fundido a negro que conserva el texto | el video baja a 0 en 12 c y el texto queda |
| Portal de B-roll detrás de la persona | rectángulo de radio 12 px y borde blanco de 4 px; el alto se abre 0 → 100 % en 5 c y el contenido va de 1,1 a 1 |
| Objeto-cortina | sin código: el corte va en el cuadro en que la columna, la planta o el marco tapa más del 90 % |

De otra skill: el match cut de forma, la tarjeta que crece a pantalla completa y el flash sobre un objeto son de `motion-graficos`; el texto que sobrevive al corte es de `efectos-texto`.

## 7. Cómo se hace en código

- **Dónde:** en `pintar.js`, sobre `fctx`, con el `t` del motor. Lo que va encima de todo se pinta al final, dentro de `luego`.
- **Desenfocar la toma:** filtro CSS sobre `#cv` y `#pers` (como la V8), o copiar la toma a `fctx` con `fctx.filter = "blur(Npx)"`.
- **Desenfoque direccional:** canvas no lo trae. Se hace con 5–8 copias corridas sobre el vector, con alfa decreciente.
- **Desenfoque radial:** 6–8 copias escaladas desde el centro (`zoomBlurGlow` usa 3). Sin `getImageData`.
- **Probar:** `renderizar.py prueba` con los cuadros del pico ±3 c, mirados a tamaño completo.

## 8. Lo que corrigió el estudio a 30 cps (no usar los números viejos de 12 cps)

| Pieza | Valor viejo | Valor medido |
|---|---|---|
| Portal | B 1,1 → 1 | B 3,0 → 1,0, y A rueda con desenfoque |
| Zoom de inmersión | × 2,5–4 en 4–10 c | × 1,25 por cuadro durante 12 c |
| Péndulo-cortina | ~15 c por cruce | ≈ 31 c por cruce |
| Rendija | 10 c lineales | 13 c |
| Apagado CRT | 6 c | 18 c en 6 etapas |
| Desenfoque de 2 c + corte | simétrico | asimétrico: la vuelta dura más |

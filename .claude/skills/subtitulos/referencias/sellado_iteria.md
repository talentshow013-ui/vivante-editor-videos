# Subtítulos SELLADOS de Iteria (VIDEO 12 v3): se copian, no se rediseñan

**Por qué está sellado** (palabras de Juan):
- 27-nov: «me gustaron los subtítulos del último video, eso sí dejémoslo así… las pequeñas ya eso lo tenemos sellado».
- 28-nov, tras una demo que los retocó: «me cambiaste un poco los subtítulos como los tenías y me gustaban».
- 28-nov, v3 entregada: «me gustó».

**Qué cubre el sello:** la letra, los tamaños, el tracking propio (−3,5 a −6 %; no se «corrige» al −4,5 %), los dos modos, la gramática de `fr.js`, las entradas por palabra y los tiempos. Tampoco se toca en demos ni pruebas.
**Qué sigue abierto:** solo las palabras GRANDES y un punto de color (§4).

**El mismo motor** (`fr.js` + las clases `.fr`) lo usan el abogado y la joyería, con su letra y sus colores (`letra_por_cliente.md`).

## 1. De dónde se copia

`~/EditorVideosPro/herramientas/motion_kit/biblioteca/iteria-v19/piezas/` (desde el 28-nov es la v3 vigente; igual a `cache/iteria-v19/piezas/`).
- La v1 rechazada, con el menta `#00796B`, está en `biblioteca/iteria-v19/_v1_rechazada/`: NO se usa.
- Antes de borrar `cache/iteria-v19`, se archiva la v3 con `biblioteca/archivar.py iteria-v19`.

## 2. Los 5 pasos para un video nuevo

1. **`ui.html`:** copia el bloque `<style>` entero (líneas 1–31): las clases `.fr`, `.blq`, `.osc`, `.claro` y `.w.*`.
2. **`pintar.js`:** copia las líneas 4–38 (el bloque «LETRAS»). Solo se ajustan al video nuevo:
   - `OSCURAS` y `esOscura(t)`: en qué escenas va la letra clara;
   - la altura de los bloques (`top` 770 por defecto; 900 en el gancho; 1130 cuando hay un objeto al lado de la cabeza).
3. **`esc.js`:**
   - `const SUBS_PROPIOS = 1;`
   - `function YC(E)`: 1330 por defecto y, por escena, según lo que haya en pantalla. En el VIDEO 12: `quejas` y `camino` 330 (las tarjetas iban abajo), `vuelo` 690, `eco` 1355.
4. **`fr.js`:** todas las palabras de `PAL`, en orden, con la gramática del §3.
5. **`ensamblar.py`:** el de la plantilla del kit ya salta el `pintarSubs(t)` del final del cuadro cuando existe `SUBS_PROPIOS`. Sin eso, el motor vuelve a pintar los subtítulos y pisa las entradas propias (pasó en el C1060).

## 3. Gramática de `fr.js`

Ejemplo: `["_está _siendo / #totalmente / ~diferente", {b: "izq"}]`

| Marca | Qué es |
|---|---|
| `_` | palabra normal o conector, SF Pro blanca |
| `#` | clave, SF Pro Bold |
| `~` | emoción o tiempo, Instrument Serif Italic |
| `!` | alerta: blanca sobre una caja roja `#FF2B3A` |
| `-` | oculta: la dice la palabra grande o un gráfico y no se ve como subtítulo (cuenta como usada) |
| ` / ` | salto de línea |
| `{b: "izq"\|"der"}` | BLOQUE al lado de la cabeza (2–4 líneas que se arman palabra por palabra). Sin `b`, es el subtítulo corrido centrado |
| `{sale: t}` | fin forzado. Las frases ocultas no cuentan como «siguiente», y sin esto el subtítulo anterior se queda hasta 2,4 s |

El motor falla si `fr.js` no usa todas las palabras de `PAL`, si una muletilla cortada queda visible o si una frase se sale de 20–1060 × 200–1420. Nunca se le quita una palabra a Juan por diseño.

## 4. Dos modos, nunca a la vez

| | Subtítulo corrido | Bloque al lado de la cabeza |
|---|---|---|
| Dónde | centrado en x 540, y = `YC(escena)` | x 64 alineado a la izquierda (`izq`) o x 1016 alineado a la derecha (`der`); `top` 770 |
| Ancho | el motor centra cada línea sobre lo YA dicho | ≤ 420 px (se escala solo) |
| `_` | 58 px SF Medium, −3,5 %, interlineado 1,02 | 80 px SF Bold, −5,5 %, interlineado 0,86 |
| `#` | 66 px SF Bold, −4,5 % | 96 px SF Bold, −6 % |
| `~` | 76 px Instrument Serif Italic, −1 %, interlineado 0,95 | 96 px Instrument Serif Italic, −1,5 % |
| `!` | 62 px SF Bold, −4 % | 90 px SF Bold, −5 % |
| Líneas | — | interlineado 0,84, margen −0,06 em; con `~`, +0,1 em |
| Control de zona | el del motor: 20–1060 × 200–1420 | el suyo, mismo rango; anota en `__errores` |

Mientras hay bloque, el bloque ES el subtítulo. Lo grande va detrás de él y el subtítulo siempre delante.

**Color** (lo decide `esOscura`):
- **`.osc`** (sobre su pared y su camisa claras): texto COSMOS `#0A0A1A` con halo blanco (22 px al 75 % + 6 px al 60 %). La `#` lleva una barra NEURAL `#00E5CB` detrás (del 14 al 90 % de su alto).
- **`.claro`** (escenas oscuras, el gancho y los bloques de la derecha sobre su monitor): blanco con sombra (16 px al 55 %); `#` y `~` en NEURAL.
- **`!`:** blanco sobre una caja roja.
- **Puerta abierta:** la orden más reciente de Juan es texto BLANCO también sobre su pared. Si se hace, cambia SOLO el color de `.osc` y lleva sombra o respaldo; nunca negro ni un turquesa oscurecido. Antes se prueba en 2 cuadros y se le muestra.

## 5. Tiempos

- Cada palabra arranca 0,03 s (≈ 1 cuadro) antes de su tiempo de voz.
- **Fin de cada frase:** el mínimo entre su fin, la siguiente palabra − 0,03 s y el fin de su escena − 0,04 s. Así nunca hay dos a la vez ni quedan encima del inserto siguiente.
- La frase entera sale en 0,13 s (4 cuadros), sin moverse.
- **`YC`:** una frase toma el `YC` de la escena donde cae su PRIMERA palabra. El límite de escena va antes de esa palabra.

## 6. Entradas por palabra (van selladas con el sistema)

Se copian con las líneas 26–38 de `pintar.js`; no se cambian por otras del catálogo de `efectos-texto`.

| Marca | Dura | Qué hace |
|---|---|---|
| `_` | 0,17 s | sube 10 px, opacidad 0 → 1, desenfoque 14 → 0 |
| `~` | 0,26 s | sube 16 px, escala 1,12 → 1, desenfoque 12 → 0 |
| `!` | 0,17 s | escala 1,18 → 1, desenfoque 8 → 0; la caja roja barre desde 0,05 s, en 0,17 s |
| `#` | 0,24 s | 5 estilos que se TURNAN en orden (contador global, módulo 5): enfoque · tracking que se cierra (0,38 em → −0,045 em) · llega desde la cámara (1,55 → 1) · barrido · cae con rebote. En `.osc`, la barra NEURAL crece desde 0,08 s, en 0,22 s |

## 7. Con la palabra grande

- Lo grande se pinta en el lienzo del frente y encima va su silueta (`personaEncima(fctx)`, que vive en el `extra.js` del proyecto).
- El motor solo carga el mate mientras hay un `BH` activo. En los tramos que necesitan silueta van `BH` vacíos: `{a, b, html: "", alto: 0}`.

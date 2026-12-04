# Piezas compuestas: firma, valores por defecto y cómo llegan y se van

Una pieza compuesta es una función que arma varios textos o un movimiento completo. Casi todas llaman a `animaTexto` por dentro, y varias traen entradas o salidas QUIETAS por defecto. Por eso cada ficha dice tres cosas: cómo llega, cómo se va y qué hay que pasarle para que cumpla la regla central.

Convenciones: `t0` = cuándo entra y `t1` = cuándo empieza a salir, en segundos. `T(i)` = segundo en que se dice la palabra i. `y` es siempre la LÍNEA BASE del texto.

## 1. En `recetas_camara.js`: la skill comprada y lo que se construyó con su look

### `parGlow(g, t, o)`: el par que vuela
- **Firma:** `{arriba, grande, x, y, fsA, fsG, famA, famG, estilo, estiloA, t0, t1, brillo, anchoMax}`. `y` es la base de la gruesa. `t0` es su primera palabra dicha. `brillo` es el segundo en que cruza la banda.
- **Por defecto:** `famA: "SLUI"`, `famG: "SLB"`, `fsA: 90`, `fsG: 200`, `estilo: "blanco"`, `anchoMax: 864`.
- **Llega:** siempre volando desde la derecha (0,30 s). **Se va:** siempre por la izquierda (0,24 s). No tiene opción de lado: es el número de la skill.
- **Sin `t1`** se queda hasta que se deje de llamar (como el par del nombre en la skill).
- Números y ejemplo: `regla_glow.md`.

### `palabraGlow(g, t, o)`: una palabra con el look del par
- **Firma:** `{txt, fam, fs, estilo, x, y, alin, t0, t1, ent, sal}`.
- **`ent`:**

| Valor | Qué hace | Clase |
|---|---|---|
| `"izq"` · `"der"` | vuela desde ese lado: 0,30 s, 62 % del ancho, estela de velocidad. Arranca 0,12 s antes de `t0` | viaje |
| `"halo"` | sube 8,2 % estirada × 1,6 con un halo que se apaga (DfIP1·C02) | viaje |
| `"golpe"` | desde la cámara: 1,6/1,25/1,08/1,02/1 (DeSBB·C05) | viaje |
| sin `ent` (o `"sube"`) | sube 26 px en 4 c | QUIETA |

- **`sal`:** `"izq"` o `"der"` = se va acelerando hacia ese lado (0,24 s, 75 % del ancho). Sin `sal` = fundido de 0,2 s con 50 px hacia arriba: QUIETA.
- El halo de `"halo"` es rojo fijo en el código (no toma el color de `estilo`).

### `brilloTexto(g, t, o)`: el brillo que cruza
- **Firma:** `{txt, fam, fs, x, y, alin, t0, dur}`. Hay que pasarle el MISMO texto, letra, tamaño y posición de la palabra que ya está pintada.
- **Por defecto:** `dur: 0.7` (el número de la skill).
- Si la palabra todavía viaja cuando cruza el brillo, se despegan: ponlo después de aterrizar.
- Si `animaTexto` achicó la palabra para caber en `anchoMax`, pásale al brillo el tamaño ya achicado; si no, queda corrido.

### `cifraImponente(g, t, o)`: la cifra que cae y golpea
- **Firma:** `{txt, x, y, fs, fam, trk, estilo, t0, t1, caida, sal, brillo}`. **`t0` es el IMPACTO**, no el arranque: la caída empieza `caida` segundos antes.
- **Por defecto:** `fam: "MONB"`, `trk: -0.09`, `estilo: "rojo"`, `caida: 0.2`.
- **Llega:** cae 680 px (35 % del alto) acelerando, de escala 1,45 a 1, con estela vertical. Al tocar se aplasta (alto 0,82/0,9/1,07/0,98/1,01/1; ancho 1,12/1,06/0,96/1,01/1) y deja una onda elíptica blanca de 0,45 s. Luego crece 3 % en 1,5 s.
- **Se va:** con `sal: "izq"` o `"der"`, como el par. **Sin `sal` se funde en 0,22 s: QUIETA.**
- Es una excepción a «las palabras enteras no rebotan»: no sale de una ref, se construyó para la cifra que Juan pidió imponente (segundo video de SL).

```js
cifraImponente(fctx, t, {txt: "10", fam: "MONB", fs: 420, trk: -0.1, estilo: "rojo", x: 560, y: 770, t0: T(56) + 0.02, t1: T(59) - 0.2, sal: "izq", brillo: T(56) + 0.55});
```

### `contadorDetras(g, t, o)`: la cifra que cuenta detrás de la cabeza (lote 3)
- **Firma:** `{de, a, t0, dur, fmt, x, y, fs, fam, trk, estilo, anchoMax, t1, sal}`. Cuenta de `de` a `a`; `fmt` da el formato (p. ej. poner el signo de pesos).
- **Por defecto:** `dur: 0.9`, `fam: "MONB"`, `trk: -0.06`, `estilo: "rojo"`, `anchoMax: 900`.
- **Qué hace:** cuenta hacia arriba frenando; cada valor se MONTA sobre el anterior (se ven dos a la vez); crece de 0,86 a 1 mientras cuenta; remata con un pop (1,07/1,04/1,01/1) y queda flotando.
- **Llega:** aparece en 2 c en su sitio y empieza a contar. No viaja: su movimiento es el conteo. **Se va:** siempre con viaje (0,24 s, 75 % del ancho), hacia `sal: "der"` o a la izquierda.
- Se pinta ANTES de la persona para que quede detrás de la cabeza. En el segundo video de SL (v7) terminó ENCIMA de la cabeza y pegada a la toma: el recorte de ella fallaba en esa toma y el número le tapaba la cara.
- **Origen:** DdcobPXoVMY @2,24–4,3 (de $33M a $100M en ≈1 s, 13 pasos). Todavía no tiene ficha en la librería.

### `letras3D(g, t, o)`: letras 3D de piedra dentro de la toma (lote 3)
- **Firma:** `{lineas: [{txt, fs}], x, y, fam, trk, prof, dir, incl, piso, t0, t1, ent, sal}`. `y` es la base de la última línea. `prof` son los px del canto y `dir` hacia dónde se va el canto. `piso` pone una sombra de contacto (la palabra queda parada en el suelo); sin `piso`, flota.
- **Por defecto:** `fam: "MONB"`, `trk: -0.03`, `prof: 22`, `dir: [0.6, 0.5]`.
- **Cómo se ve:** un bloque extruido con la cara gris clara veteada como mármol y los cantos gris oscuro. El gris está medido de la ref: blanco puro se pierde contra el cielo.
- **Llega:** con `ent: "izq"` o `"der"` vuela desde ese lado con estela (0,30 s, 62 % del ancho: los números de la skill comprada); con `ent: "arriba"` cae 460 px. Al llegar se asienta con un rebote corto. **Sin `ent` aparece en el sitio.**
- **Se va:** siempre con viaje (0,24 s, 75 % del ancho), hacia `sal: "der"` o a la izquierda.
- Va pegada a la toma (dentro de `enPlano`) y DETRÁS de la persona.
- **Origen:** Dfzlf6PudPi @0,3–2,3 («$2,000,000 / WHY SPEND / in MIAMI»), marcada por Juan en el lote 3. En el segundo video de SL (v7) es «neiva». Todavía no tiene ficha en la librería.
- No es la letra inflada ni la extrusión `dsb3D` que se rechazaron en Iteria: es piedra, dentro de la escena.

### `palabraVentana(g, t, o)`: letras que son una ventana
- **Firma:** `{txt, fam, fs, trk, x, y, img, imgEsc, imgDy, desdeY, t0, zT, zDur, letraPivote, brillo}`. `img` es la toma siguiente (fija en pantalla; las letras la recortan). `zT` es cuándo la cámara entra por la letra número `letraPivote`.
- **Por defecto:** `fam: "MONB"`, `trk: -0.05`, `zDur: 0.37`, `letraPivote: 2`.
- **Llega:** escala 0,82 → 1 y desenfoque 12 → 0 en 0,3 s. El viaje lo da `desdeY` (px desde abajo): **sin `desdeY` llega en el sitio**. En el segundo video de SL lleva `desdeY: 190` (10 % del alto).
- **Se va:** la cámara entra por la letra (zoom 1 → 71, acelerando) y la ventana llena el cuadro: el corte queda invisible. El corte de toma tiene que coincidir con el final de ese zoom (lo cuadra `camara-after-effects`).

### `textoSuelo(g, t, o)`: el texto que se acuesta en el piso
- **Firma:** `{lineas: [{txt, fam, fs, col}], x, y, plano, suelo, t0, dur, t1, grosor, colLado}`. `suelo` son las 4 esquinas en el terreno: `[TL, TR, BR, BL]`.
- **Por defecto:** `dur: 0.27`, `grosor: 8`.
- **Qué hace:** antes de `t0` se ve de frente; desde `t0` se acuesta sobre el terreno en perspectiva, con relieve (`grosor`) y sombra.
- **No trae entrada propia** y **sale con un fundido de 0,15 s**. En el segundo video de SL el texto ya venía en pantalla desde la toma anterior y `t1` cae en el corte. Úsalo así: como segunda vida de un texto que ya llegó.
- Funciona sobre una foto fija (con `fotoTraga` y `enFoto`). Sobre video en movimiento falta el seguimiento del plano.

## 2. De la librería (`biblioteca/<id>.js`)

### `pilaPegada(g, t, o)`: la pila pegada en dos profundidades (DgP3·C16)
- **Firma:** `{x, y | ancla + anclaY, anchoBloque, solape, capa, t0, t1, salida, sombra, cuidaCara, lineas: [{txt, fam, fs, col, capa, alin, t0, entrada, vida, salida, lado, acento, acabado}]}`.
- **Por defecto:** `solape: 0.30`, `anchoBloque: 860`, salida `dgp3Tijera`.
- **Trampa: cada línea entra con `seco` si no se le pasa `entrada`.** Pásale una con viaje a cada línea (`dgp3Estiron`, `dgp3Tren`, `dsbGolpe`).
- Se llama DOS veces: con `capa: "detras"` antes de pintar a la persona y con `capa: "delante"` después.
- Trae una guardia de cara: una línea de adelante nunca queda sobre la cara (baja hasta debajo del mentón). La composición de la pila (tamaños, colores, qué va detrás) es de `subtitulos`.

### `dgp3Bloque(g, t, o)` y `dgp3Pila(g, t, o)` (DgP3·C01 y C02)
- **`dgp3Bloque`:** `{x, y, chica: {txt, fam, fs, col}, grande: {…}, t0, t1, lado, sombra, salida}`. Dos líneas pisadas 30 %; la segunda entra 2 c después. Llega en tren desde `lado` (−1 izquierda, 1 derecha) y se va en `dgp3Tijera`. Cumple la regla tal cual.
- **`dgp3Pila`:** `{x, filas: [{txt, fam, fs, col, t0, y, entrada}], t1, salida, sombra}`. Cada palabra entra con `dgp3Estiron` en SU palabra dicha. **Trampa: sale con `dgp3Estrobo` (quieta) si no se le pasa `salida`.**

### `ddhCascada(g, t, o)`: pila de 3 pisos (DdHg·C01)
- **Firma:** `{x, y, solape, t1, capa, sombra, salida, pisos: [{txt, fam, fs, col, t, dx, capa, acabado}]}`.
- **Llega:** el piso 1 con `ddhP1` (viaje: desde la izquierda y abajo). Los pisos 2 y 3 con `ddhP2` y `ddhP3`, que son quietas por la medida; con cada piso nuevo la pila entera baja 2 %. **Se va:** con `sigue`.
- Las entradas van fijas en el código. Está validada contra su ref, pero los pisos 2 y 3 no viajan.

### `dwzEscalera(g, t, o)`: escalera en zigzag (DewT·C01)
- **Firma:** `{xIzq, xDer, y, fs, paso, t1, capa, sombra, salida, palabras: [{txt, t, voz, grad, fam, capa}]}`. `voz: "clave"` es la palabra que pesa (2,5 × el conector).
- **Llega:** cada palabra aparece en su renglón (`dwzConector`) y la clave nace gris y se tiñe (`dwzTine`). **Las dos son QUIETAS y van fijas en el código.** **Se va:** con `dwzGiro` y un flash, una sola vez.
- Tal como está, en la constructora choca con la regla central.

### `dfmCaeMuta(g, t, o)` y `dfmDesarma(g, t, o)` (Dfmt·C03 y C07)
- **`dfmCaeMuta`:** `{txt, desde: [x, y], hasta: [x, y], ancho, fams, col, t0, t1, raya, colRaya, vida, sombra}`. La palabra nace diminuta en `desde`, cae por una curva en 30 c hasta `hasta`, cambia de letra 4 veces (`fams`), se pasa al 95 % del ancho y asienta. Al aterrizar se dibuja una raya y queda con vida `bailan`. Llega con viaje. **Sale con un fundido de 6 c, fijo en el código.** Es LA palabra del video: una sola vez.
- **`dfmDesarma`:** `{txt, x, y, fs, fam, col, alin, t0, t1, sombra}`. Es una SALIDA física: en `t1` cada letra gira ±20–45° y cae con gravedad (+25 % del alto, 16 c, 1 c de desfase). **No trae entrada:** la palabra aparece en `t0`. Úsala para relevar a una palabra que ya llegó con otra pieza.

### Envolturas de `animaTexto`
Reciben las mismas opciones (incluidas `entrada` y `salida`) y añaden algo:

| Pieza | Añade | Origen | Ojo |
|---|---|---|---|
| `dsb3D` | extrusión hacia abajo y atrás (`prof`, `colLado`) y cara con brillo líquido (`cara: [c1, c2]`) | DeSBB·C05 ✓ | las copias de la extrusión no se pintan después de `t1`: solo la cara sale en esquirlas. Rechazada en Iteria |
| `dfiRellena` | un color (`colRelleno`) llena la palabra de izquierda a derecha desde `tRelleno`, 1 letra cada 1,2 c | DfIP1·C07 | — |
| `dgnkEco` | 3 copias apiladas en el c0 y entrada `dgnkSubeEco` (viaje) | DgNK·C08 | pone su propia entrada |
| `dgnkGlitch` | fantasmas magenta y cian que se juntan en 3 c | DgNK·C04 | pone la entrada `dgnkGlitchE`, que es QUIETA |

### `df5Pixeles(g, t, o)`: píxeles que avisan (Df-5·C02)
- **Firma:** `{x, y, t0, t1, col, lado, tam, sem}`. Grupos de 3–5 cuadritos en la esquina del bloque, 3–6 c ANTES de la palabra. La forma cambia cada cuadro.
- No es una entrada: es el anticipo de la palabra que viene.

## 3. De las refs del 29-nov (`recetas_nov29.js`)

### `cintaLateral(g, t, items, o)`: la cinta transportadora
- **Firma:** `items = [{txt, t0, t1}]` · `o = {x, y, fs, fam, col, acento, empiezaDer, sombra, anchoMax}`.
- Cada palabra entra con estela por un lado (`estelaIzq` o `estelaDer`) y sale por el otro (`estelaSale`). **Los lados se alternan solos.** Cumple la regla tal cual.

### `relevoLetras(g, t, o)`: relevo letra a letra en el mismo sitio
- **Firma:** `{x, y, fs, fam, col, viejo, nuevo, t0, tc, t1, sombra, entradaVieja, salida}`. En `tc` la palabra vieja se apaga letra a letra de izquierda a derecha y la nueva prende con 1 c de desfase (6 c, sin moverse).
- **Trampa: por defecto la vieja entra con `enfoqueSitio` y la nueva sale con `persiana`.** Pásale `entradaVieja` y `salida` con viaje. El relevo del medio es en el sitio por diseño.

### `fraseReservada(g, t, o)`: frase que se revela en su sitio
- **Firma:** `{x, y, fs, fam, col, palabras: [{txt, t}], t1, salida, entrada, vida, dir}`.
- Cada palabra aparece con la voz en su posición final ya reservada. **Por defecto usa `aparece` y `persiana`: es quieta por diseño.** La V8 la usó una vez, antes de la regla central.

### `bloqueEscalera(g, t, o)`: el bloque de la V8
- La composición (kicker fino + palabra grande + complemento) es de `subtitulos`. Aquí importa cómo llega y cómo se va.
- **Por defecto:** el kicker entra con `kicker`, la grande con `enfoqueSitio`, el complemento con `enfoqueCorto`, y todo sale con `deshace`. **Las cuatro son quietas.**
- **Así se usa hoy** (segundo video de SL, recortado de su `pintar.js`): la misma composición, con entradas y salida de viaje, alternando el lado en bloques seguidos.

```js
bloqueEscalera(fctx, t, {t0: T(9) - 0.08, t1: T(10) - 0.12, x: 540, y: 740, anchoMax: 900, salida: "dgp3Tijera",
  kicker: {txt: "y de", fam: "SLSI", fs: 100, entrada: "estelaIzq"}, grande: {txt: "terminar", fam: "SLB", fs: 210, entrada: "dgp3Tren"}});      // desde la izquierda
bloqueEscalera(fctx, t, {t0: T(12) - 0.08, t1: T(14) - 0.16, x: 540, y: 760, anchoMax: 960, salida: "dgp3Tijera",
  kicker: {txt: "con este", fam: "SLSI", fs: 100, entrada: "estelaDer"}, grande: {txt: "gran proyecto", fam: "SLB", fs: 230, entrada: "dgp3TrenDer"}});   // desde la derecha
```

### `enPlano(g, fn)`: el texto vive en la toma
- Todo lo que se pinte dentro de `fn` usa las coordenadas de la toma a zoom 1. El zoom de cámara lo agranda, lo encoge o se lo lleva.
- Con zoom, la palabra tiene que caber en x 108–972 DESPUÉS de multiplicar por el zoom que va a tener. El zoom en sí es de `camara-after-effects`.

## 4. Piezas viejas que no se usan
- **`letrasVidrio`** (`recetas_140.js`): ver `acabados.md`. Entra materializándose en el sitio y sale con un fundido de 0,17 s.
- **`bloqueSL`** y **`textoPiso`** (`recetas_constructora.js`, 28-nov): el bloque de 3 voces sale bajando 3 % con desenfoque (quieta) y no lleva sombra. Lo reemplazan `bloqueEscalera` y `textoSuelo`.
- **`palabraEnciende`**, **`palabraBicolor`**, **`palabraSandwich`** y **`posterPalabras`** (`recetas_140.js`, Iteria). La primera se enciende en el sitio, la tercera se arma letra a letra desde el desenfoque y la última sí entra desde el borde con estela (±20 % del ancho). Varias traen la letra Tusker por defecto. Son de la ficha de Iteria.

## 5. Lecciones de las pruebas contra la referencia (30-nov)
- **Un destello de pantalla por cada texto se multiplica:** con 6 palabras el cuadro quedó lavado. El destello va UNA vez por bloque (así lo hace `dwzEscalera`).
- **Las copias de una extrusión no deben romperse en esquirlas:** solo la cara (así lo hace `dsb3D`).

## Texto sobre el estudio blanco (1-dic)

Sobre fondo blanco la línea fina va casi negra: `_glPalabra` estilo **`finoN`** (#17171C, sombra suave), por ejemplo `parGlow({…, estiloA: "finoN", estilo: "rojo"})`. La gruesa sigue en el rojo Glow. Usa `SLLI` (no `SLUI`) para la fina: la ultradelgada se ve gris y débil sobre blanco.


# Acabados de la letra: vidrio, brillo, metal, foto y color que llega

Un acabado es CÓMO SE VE la letra: su material y su luz. Aquí solo va el acabado del TEXTO. El vidrio de tarjetas y cápsulas (`vidrioIOS`) es de `motion-graficos`; el apagón del fondo, los destellos y el color de la toma son de `camara-after-effects`; la letra, su tamaño, su color de base y su sombra son de `subtitulos`.

## Reglas

1. **Un solo acabado por pantalla** (estudio 28-nov). Una palabra lleva vidrio, foto, brillo o metal; lo demás va plano. «Neón y vidrio en todo» se ve IA.
2. **Primero la forma y después la luz** (estudio 28-nov). El brillo, el resplandor, el tono y el degradado llegan 4–12 cuadros después de que la palabra aterriza. La lengüeta, 12 cuadros después.
3. **Vidrio líquido transparente tipo iPhone, sí** (Juan, 28-nov: «me gusta mucho más el estilo liquid… transparente tipo iPhone, se ve más imponente»). La letra cristalina va «en algunos momentos», no en cada palabra.
4. **Rechazado** (no se propone):
   - la palabra inflada o tipo sticker (rechazada dos veces en Iteria) y la extrusión con contorno grueso;
   - el «cromo opaco» (así llamó el crítico al vidrio con brillo 1,4 sobre foto B/N);
   - el metal dorado;
   - menta, lima, arcoíris, fuego y pasteles.
5. **El look de la skill comprada no se repinta** (30-nov). `parGlow` y `palabraGlow` traen su degradado, su bisel, su resplandor y su sombra: se usan con sus estilos `"rojo"`, `"blanco"` y `"fino"`.
6. **El resplandor es del color de la propia letra y solo va sobre fondo oscuro o apagado.** Nunca neón saturado sobre fondo claro.
7. **El degradado es de 2 tonos del MISMO color** (de oscuro a vivo) o entre colores de la marca.
8. **Brillos sueltos, pocos:** máximo 1 cada 5 s (estudio 28-nov). El brillo del par Glow no cuenta: es parte de su look y va en cada par.

## Catálogo

Todo va en la opción `acabado` de `animaTexto`, salvo donde dice otra cosa. c = cuadro a 30 cps.

| Acabado | Cómo se escribe | Cómo es | Origen | Cuándo |
|---|---|---|---|---|
| **Letra cristalina** | `acabado: {tipo: "vidrio"}` | refracta lo que hay detrás aumentado × 1,06 y corrido 4 % hacia arriba · escarcha blanca al 7 % · sombra interna abajo · canto de luz arriba con halo · cantos laterales · contorno fino · sombra que flota | VIDEO 12 v3 | palabra gancho o concepto |
| **Letras de agua** | `acabado: {tipo: "vidrio", solidifica: [cuadro, duración]}` | vidrio durante 2–4 c y luego blanca sólida | sl30·534521 @1,37 | palabra que se arma (con `ensambla`) |
| **Letras gigantes de vidrio** | `letrasVidrio(g, lineas, cx, cy, fs, t, t0, t1, o)` | cada letra se materializa desde el desenfoque con su retardo (0–6 c) · barrido de luz en `tBarrido` · refracta `src` | VIDEO 12 v3 («BLACK FRIDAY», «3 DÍAS») · V8 («en ellos») | nombre gigante, una palabra por línea |
| **Escena dentro de la letra** | `acabado: {tipo: "foto", img, desliza}` | la foto o la toma DENTRO de la letra; `desliza` = px por cuadro | DdHg @0,93 · DgK9 @6,33 | palabra sobre dron o timelapse. La pieza completa es `palabraVentana` |
| **Degradado de 2 tonos** | `acabado: {tipo: "degradado", c: [c1, c2], dir}` | `dir: "h"` de izquierda a derecha, `"v"` de arriba abajo | DewT @11,43 | la clave detrás del pelo |
| **Metal** | `acabado: {tipo: "metal", stops}` · `DCE_METAL_ROJO` · `DCE_METAL_BLANCO` | bandas de claro a oscuro; `stops` = `[[posición, color], …]` | Dc_Eq·C04 ✓ | relevo, cifra. Solo con el OK de Juan |
| **Contorno hueco** | `acabado: {tipo: "contorno"}` | trazo del 1,2 % del cuerpo, sin relleno | DdSN @2,20 | voz de apoyo detrás del dato |
| **Brillo de la skill** | `brilloTexto(g, t, o)` | banda blanca al 85 % que cruza en 0,7 s | skill comprada, E2 | sobre la gruesa de cada par, después de aterrizar |
| **Brillo que barre** | `vida: "barre"` | franja del 15 % a 20° que cruza en 10 c, 4 c después de asentar | Dc_Eq·C05 | vidrio, metal |
| **Lengüeta de brillo** | `vida: "lengueta"` | franja del 16 % a 12° que llega a la mitad y se retira, 12 c después | DeZO @8,80 | clave que vive más de 0,5 s |
| **Resplandor** | `glowCol`, `glowR` | por defecto 14 % del cuerpo. SOLO se enciende con las entradas `neon`, `dsbNeon`, `lineaLuz`, `dfiHalo` o las vidas `late`, `dsbParpadeo` | DeSBB·C04 · DfIP1·C02 | nombre de lugar de noche, marca |
| **Tono que llega** | `colIni` | la palabra nace en `colIni` (gris por defecto) y llega a su color después de la forma. Solo con entradas que traen tono: `desdeBorde`, `ddhBarridoLento`, `ddhCrece`, `dwzDesliza`, `dwzTine`, `entinta`, `brotaCrece`, `desdeFondo` | DfpC @4,03 | palabra de color |
| **Color que recorre** | `vida: "ola"`, `"dklPulso"` o `"dwzBrillo"` + `acento` | cada letra pasa al color `acento` y vuelve | DgNK·C05 · Ddkl·C08 ✓ · DewT·C03 | cifra o palabra que hay que mirar |
| **Color que llena** | `dfiRellena(g, t, o)` | un color llena la palabra de izquierda a derecha, 1 letra cada 1,2 c | DfIP1·C07 | palabra que «se carga» |
| **Bandera** | `vida: "dsbOndea"` + `acento` | onda por letra; la cresta se aclara | DeSBB·C06 | adjetivo que «se mueve» |
| **Letra que se invierte** | `mezcla: "difference"` | blanca que se ve negra sobre pared blanca y se aclara sola sobre lo oscuro | DdCn @3,60 | tour de interiores claros |
| **Extrusión con brillo líquido** | `dsb3D(g, t, o)` | profundidad del 8 % hacia abajo y atrás; ondas claras que bajan por la cara | DeSBB·C05 ✓ | rechazada en Iteria; en SL solo se probó en una copia |
| **Letras 3D de piedra** | `letras3D(g, t, o)` | bloque extruido: cara gris clara veteada y cantos oscuros, DENTRO de la toma | Dfzlf6PudPi (lote 3) | nombre del lugar flotando sobre la toma o parado en el piso (`compuestas.md`) |

`mezcla` acepta cualquier modo de mezcla del lienzo (aclarar, pantalla…), pero solo `"difference"` sale de una ref medida: los demás se prueban en 2 cuadros antes.

## La letra cristalina, en detalle

**Opciones de `acabado: {tipo: "vidrio", …}`:**

| Opción | Qué hace | Por defecto |
|---|---|---|
| `fondo` | qué refracta. `"auto"` (o nada) = lo que ya está pintado en el lienzo | `"auto"` |
| `brR` | brillo de la refracción | 1,12 |
| `blurR` | desenfoque de la refracción, en px | 1,5 |
| `frost` | escarcha blanca | 0,07 |
| `bn` | refracción en blanco y negro | no |
| `tinte` | un color muy suave encima, p. ej. `"rgba(0,229,203,.05)"` | ninguno |
| `solidifica` | `[cuadro, duración]`: de vidrio a blanca sólida | no |

**Cómo se usa:**
1. **El vidrio necesita algo que refractar.** Refracta lo que YA está pintado: pinta antes el fondo (la toma, una foto) y, sobre una pared oscura o apagada, UNA luz suave detrás de la palabra (radial blanco al 25 %). Sin eso se ve gris.
2. **El brillo depende del fondo.** Sobre una foto B/N, `brR` ≤ 1,12. Sobre una pared apagada con una luz, `brR` 1,5–1,7 y `frost` 0,13.
3. **Que no se tiña con lo de atrás.** En Iteria va con `bn: 1`: la piel lo teñía de durazno y el monitor de magenta.
4. **Funciona con cualquier entrada, vida y salida.** El tono (`colIni`) no se aplica al vidrio.
5. **`DDH_VIDRIO`** (DdHg·C02) es un vidrio ya armado con el tinte lavanda de su referencia. En un cliente, cámbiale el tinte por el suyo.

```js
// 1 · una luz suave detrás de la palabra (el fondo ya está pintado)
const luz = fctx.createRadialGradient(540, 700, 40, 540, 700, 560); luz.addColorStop(0, "rgba(255,255,255,.26)"); luz.addColorStop(1, "rgba(255,255,255,0)");
fctx.save(); fctx.fillStyle = luz; fctx.fillRect(0, 0, 1080, 1920); fctx.restore();
// 2 · la palabra de vidrio (combo probado en la demo, sobre el dron de la constructora)
animaTexto(fctx, t, {txt: "HOGAR", fam: "SLB", peso: "heavy", fs: 260, x: 540, y: 790, entrada: "sube", vida: "lengueta", salida: "evapora", t0: T(13) - 4 / 30, t1: T(19),
  acabado: {tipo: "vidrio", brR: 1.6, frost: 0.13}});
// 3 · después se pinta a la persona encima (la palabra queda detrás) y, al final, los textos chicos
```

**Los dos combos probados salen con `evapora`**, que es una salida quieta: `enfoque` + `barre` + `evapora` (Iteria) y `sube` + `lengueta` + `evapora` (dron). En la constructora la regla central pide una salida con viaje. Vidrio con salida de viaje no está probado: saca 2 cuadros antes.

**`letrasVidrio`** (`recetas_140.js`):
- Opciones: `{src, bn, lh, esp, fam, tBarrido, frost, brR, paso, anchoMax}`. `src` es una copia de lo que hay detrás.
- Por defecto: `fam: "SFB"`, `esp: -0.035`, `lh: 0.86`. Lleva su propio espaciado (`esp`): NO lee el tracking del proyecto.
- Va una palabra por línea, porque su espaciado también achica los espacios.
- **Entra y sale en el sitio:** las letras se materializan desde el desenfoque y se van con un fundido de 0,17 s. Está aprobada así en Iteria (VIDEO 12 v3) y la V8 la usó una vez. Con la regla central, en la constructora es quieta.

## El look de la skill comprada

`parGlow`, `palabraGlow` y `cifraImponente` pintan la palabra con cuatro capas: sombra, resplandor exterior, degradado y bisel (luz arriba a la izquierda, sombra abajo a la derecha).

| `estilo` | Qué es |
|---|---|
| `"rojo"` | degradado rojo de la marca con resplandor rojo: la palabra clave |
| `"blanco"` | blanco con bisel y resplandor blanco |
| `"fino"` | la línea delgada: blanco con sombra suave |

Los colores del degradado están escritos en `recetas_camara.js` con los de la constructora. Para otro cliente hay que cambiarlos ahí (su color lo manda su ficha en `motion-pro`).

## Por cliente (el detalle vive en la ficha de cada uno, en `motion-pro`)

- **la constructora:** el sistema de la V8. El look Glow completo, sin repintar. Letra cristalina «en algunos momentos». Metal solo con el OK de Juan. Letras 3D de piedra dentro de la toma (`letras3D`): las marcó en el lote 3 y están en el segundo video (v7).
- **Iteria:** vidrio con `bn: 1` y un tinte muy suave de su color; `letrasVidrio` para el nombre gigante. Nunca inflada, extrusión ni cromo.
- **la joyería (joyería):** letra dorada sobre su pared CLARA. Su oro (`ORO2`), su sombra y sus destellos viven en `~/EditorVideosPro/cache/joyeria-argollas/piezas/extra.js`, no en `componentes/`. Es la única excepción conocida a «metal dorado, no» (ver `pendiente.md`, dudas).

## Trampas

- **`getImageData` revienta el render** (el lienzo queda contaminado). La refracción se hace dibujando, nunca leyendo píxeles.
- **La curva `eb` del motor no da 0 en su arranque** (da 2e-16): el vidrio se condiciona por tiempo (`t >= t0`), nunca con `> 0`. Si no, aparece una burbuja fantasma antes de tiempo.
- **La capa de efectos es transparente.** Si el vidrio va a refractar la toma, pásale la toma en `fondo` (o cópiala antes en el lienzo): con `"auto"` solo ve lo que ya se pintó en esa capa.
- **El resplandor no se enciende solo.** `glowCol` sin una entrada o una vida que lo prenda no hace nada.
- **El metal y el degradado se pintan antes del tono y del brillo.** Si la entrada trae tono, la palabra nace en `colIni` y el metal aparece después.

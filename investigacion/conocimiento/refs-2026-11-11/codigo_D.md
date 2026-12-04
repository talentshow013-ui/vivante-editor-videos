# Estudio técnico · lote D «PURO CÓDIGO» (13 videos de Pinterest)

> **Fuente:** solo las hojas jpg de `cache/refs_pinterest_nov11/hojas_codigo/`. Los mp4 no se abrieron.
> - **Hojas de 1 cuadro/s:** los 13 videos.
> - **Hojas densas de 24 cuadros (`<id>_n24.jpg`):** 72761350251141725, 778911698106657356, 968273988657956593,
>   925700898419550376 y 463800461645990626.
>
> **Convenciones:**
> - Las duraciones están en cuadros a **30 fps** (nuestro motor): 0,13 s = 4 cuadros; 0,33 s = 10; 0,5 s = 15.
> - Los helpers son los de `motor_base.html`: `cl`, `lerp`, `eo` (easeOutCubic), `eio` (easeInOutCubic),
>   `eb` (easeOutBack, c1 = 1,70158, sobrepaso ≈ 1,10) y `R(k)` (azar determinista). En el kit, `ctx` es `fctx`.
> - Los colores de las referencias se pasan a la marca: negro #000000, cosmos #0A0A1A, **neural #00E5CB** (acento),
>   synapsis #7B5EA7 y blanco.
> - Si algo **no se distingue** en los cuadros, lo digo.

---

### 463800461645990626 · Tarjeta-persona que gira (Chrome) (8,34 s, 720×810 casi cuadrado, 50 fps, bucle)

- **Qué pasa:**
  - **0,0 s.** Tarjeta vertical azul con esquinas redondeadas y el nombre partido: «June's» arriba y «Chrome» abajo.
    - En el centro, un círculo azul más oscuro con la persona recortada. **La cabeza sobresale del círculo** por arriba.
    - Arriba a la derecha va un bolso recortado.
    - 3 o 4 tarjetitas de interfaz tipo Google (búsqueda, producto, pestaña) montadas sobre los bordes de la tarjeta.
    - Fondo azul muy pálido y 4 puntos de paginación abajo.
  - **0,35 s.** La tarjeta entera está girada en Y unos 25–30°, con perspectiva y todo el contenido pegado: es un solo
    plano.
  - **0,70 s.** Ya es otra tarjeta: **horizontal**, roja, «Mary's · Chrome».
    - El nombre queda a ambos lados de la cara; hay un suéter y un bordado recortados.
    - El fondo pasa a rosa pálido y se activa el punto 2.
  - **1,04 → 1,39 → 1,74 s.** Entran por pasos un chip «Mary's Passwords», insignias redondas con ícono en las esquinas
    de las tarjetitas y un panel blanco que pasa de esqueleto a contenido.
  - **2,78 s.** Gira de nuevo: la tarjeta en pleno giro se ve **naranja**, a medio camino entre rojo y amarillo.
    - Queda amarilla y vertical: «El Chrome de Diana», con audífonos recortados y fondo crema.
    - Las insignias amarillas aparecen entre 3,8 y 4,2 s.
  - **4,87 s.** Gira a verde: «Il Chrome di Vittorio», con un dron recortado.
  - **6,60 s.** Empieza a girar y en **6,95 s** vuelve a June: el bucle cierra perfecto.
  - **No se distingue** si el giro es de 180° con el cambio en el canto o de unos 30° con un corte escondido a mitad del
    giro. Ningún cuadro muestra la tarjeta de canto.
- **Técnicas clave:**
  - giro 3D de tarjeta (rotateY con perspectiva) con **cambio de contenido y de color** a mitad del giro;
  - collage por capas con **persona que rompe el marco** (sobresale del círculo);
  - objetos recortados que se salen de la tarjeta;
  - chips de interfaz y pop escalonado de insignias;
  - fondo teñido con el color de la tarjeta;
  - paginación de carrusel.
- **Letra:**
  - una sola sans (Google Sans Medium), blanca, a ~13 % del ancho de la tarjeta;
  - el nombre se parte en dos bloques (arriba/abajo o izquierda/derecha de la cara);
  - no tiene animación propia: viaja con la tarjeta;
  - los chips llevan la misma familia a ~1/6 del tamaño.
- **Color y fondo:**
  - la tarjeta va en un color saturado (azul, rojo, amarillo o verde);
  - el fondo es el mismo tono al ~10 % sobre blanco;
  - el círculo es un tono más oscuro que la tarjeta.
- **Ritmo y transiciones:**
  - 4 personas en 8,3 s, unos 2,1 s cada una: giro de ~0,35–0,45 s y 1,7 s casi quieta con 2 o 3 micro-entradas cada
    ~0,35 s;
  - el fondo cambia de color durante el giro.
- **Receta de código** (vertical 1080×1920, tarjeta de 760×1100):
  - **Capas** (de atrás hacia adelante):
    1. fondo plano;
    2. un lienzo aparte con la tarjeta, montado en el DOM con transformación CSS 3D. Lleva, en orden: rectángulo
       redondeado de radio 56, círculo de radio 300, persona, nombre, objetos recortados y chips;
    3. insignias;
    4. paginación.
  - **Persona que sale del círculo:**
    - recorte = círculo ∪ franja rectangular encima del círculo;
    - se hace con un solo `beginPath` con `arc` y `rect`, y luego `clip()`;
    - el cuerpo queda recortado por el círculo y la cabeza sale por arriba.
  - **Giro:**
    - `rotateY` de 0 a +28° con easeInOutCubic en 6 cuadros (sale);
    - cambio de datos;
    - de −28° a 0 con `eb` en 8 cuadros (entra con sobrepaso ~1,1);
    - escala de 1 a 0,9 a 1 en el mismo tramo;
    - `perspective: 1400px`.
  - **Color de la tarjeta y del fondo:** interpolación RGB en 13 cuadros (el naranja de 2,78 s sale de ahí).
  - **Chips:**
    - escala de 0,6 a 1 con `eb` en 9 cuadros y opacidad de 0 a 1 en 4 cuadros;
    - desfase de 10 cuadros (0,35 s) entre chips;
    - el primero empieza a 0,5 s de la escena.
  - **Insignias:** escala de 0 a 1,15 y a 1 en 8 cuadros, con 3 cuadros de desfase.
  - **Objetos recortados:**
    - entran desde afuera 40 px con rotación de 8° a 0 (easeOutCubic, 10 cuadros);
    - después flotan ±6 px con senos desfasados.
  - **API:** Canvas 2D en un lienzo aparte para la tarjeta, más CSS 3D en el `<canvas>`, igual que el iPhone de
    `telefono.js`. En Canvas 2D puro serviría un falso 3D con `setTransform(cos θ, 0.12·sin θ, 0, 1, …)`, pero solo hasta
    ±30°.

```js
const DUR = 2.1, TR = 0.44;                                   // escena y transición (13 cuadros)
function tarjetaPersona(t, P) {                               // P: [{color, fondo, nombre:[a,b], persona, objetos, chips}]
  const k = Math.floor(t / DUR), u = t - k * DUR;
  const ant = P[(k + P.length - 1) % P.length], act = P[k % P.length];
  const sale = u < TR / 2, datos = sale ? ant : act;
  const ang = sale ? 28 * eio(u / (TR / 2)) : -28 * (1 - eb((u - TR / 2) / (TR / 2)));
  pintarTarjeta(off, datos, u, mezclarHex(ant.color, act.color, eio(u / TR)));
  lienzoTarjeta.style.transform = `perspective(1400px) rotateY(${ang}deg) scale(${1 - Math.abs(ang) / 280})`;
  fondo(mezclarHex(ant.fondo, act.fondo, eio(u / TR)));
}
// dentro de pintarTarjeta: la persona sale del círculo por arriba
g.save(); g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.rect(cx - r, cy - 1.9 * r, 2 * r, 1.9 * r); g.clip();
g.drawImage(persona, cx - r * 1.1, cy - 1.7 * r, r * 2.2, r * 2.9); g.restore();
datos.chips.forEach((c, i) => chip(g, c, eb(cl((u - 0.5 - i * 0.35) / 0.3))));
```

- **Qué necesitaría de afuera:**
  - la persona recortada (MODNet de Juan o B/N de MATERIAL);
  - 2 o 3 objetos recortados B/N por tarjeta (celular, agenda, audífonos);
  - logos de canales (WhatsApp, Gmail) tal cual, más pequeños que Iteria.
- **¿Ya lo tenemos?:**
  - parcial: «Tarjeta que se voltea» (`iteria-v07` `#susc`), «tarjetas de vidrio» y el recorte MODNet;
  - el collage tarjeta + círculo + persona que rompe el marco con cambio de color: no.
- **Dificultad 3 · Utilidad 5:** «El agente de Laura (clínica) / de Pedro (inmobiliaria) / de Ana (restaurante)», con
  una tarjeta por nicho que gira y sus chips de WhatsApp, agenda y CRM. Se alternan cosmos, neural, synapsis y blanco.

---

### 517562182182619398 · Manifiesto palabra por golpe (Pinterest) (49,4 s, 640×368 horizontal, 24 fps)

- **Qué pasa:** la hoja tiene un cuadro cada 2,06 s, así que solo se ven estados sueltos.
  - **0 s.** «Inspire» blanco al centro sobre rojo.
  - **2,06 s.** Barrido geométrico: cuñas verde y blanca en forma de V, con una palabra cortada arriba («…side»). Es una
    transición.
  - **4,1 y 6,2 s.** «catalog» y «you» sobre rojo.
  - **8,2 s.** Video de manos con un **semicírculo rojo que crece desde abajo** y la cita «"Yes please"».
  - **10,3 s.** **Círculo rojo grande** arriba a la izquierda con «"Buying that"» sobre otro video: el círculo es la
    caja del texto.
  - **12,3 s.** «that» sobre morado. **14,4 s.** «act» sobre video.
  - **16,5 s.** «Ideas» alineado a la izquierda y grande, sobre amarillo. **18,5 s.** «Like.» sobre video.
  - **20,6 s.** «Brands are essential», 2 líneas a la izquierda, sobre rojo.
  - **22,6–26,8 s.** Tablero de pines (fotos) sobre blanco. Entre fotos dispersas aparecen palabras **rojas**,
    «Brands» y «the»: las fotos se reacomodan.
  - **28,8 s.** «So, give us your best ideas», abajo a la izquierda, sobre amarillo. **30,9 s.** «results» sobre video.
  - **32,9 s.** «Brands help people design their lives», 3 líneas, sobre morado.
  - **35–39 s.** «Inspire people to **design / build / discover**»: el arranque queda fijo y la última palabra cambia
    con cada corte de video.
  - **41,2 s.** «love» **gigante, cortada por el borde** (más del 100 % del cuadro).
  - **43,2 s.** «ideas» sobre rojo. **45,3–47,3 s.** Logo pequeño sobre blanco.
- **Técnicas clave:**
  - kinetic type de una palabra por golpe;
  - bloques de color a pantalla completa;
  - texto sobre video;
  - máscaras geométricas (círculo y cuña);
  - collage tipo tablero;
  - palabra que rebasa el cuadro;
  - cambio de la última palabra (swap).
- **Letra:**
  - una sola sans grotesca en negrita (tipo Pinterest Sans / Helvetica Now Display Bold), blanca;
  - interletra cerrada (~−2 %) e interlineado ~0,9;
  - palabra suelta a ~10 % del alto; frases de 2–3 líneas a la izquierda a ~13 %; «love» a ~70 %;
  - las entradas y salidas **no se distinguen** con un cuadro cada 2 s. No se ve desenfoque, así que lo probable son
    cortes secos.
- **Color y fondo:** rojo de marca, morado, amarillo mostaza, verde oscuro, video a color y blanco para el cierre.
- **Ritmo y transiciones:**
  - cambia en cada muestra (≤ 2 s); lo más probable es que vaya a cada golpe de música (0,5–1 s), pero no se puede
    medir;
  - transiciones vistas: corte, círculo que crece y cuñas.
- **Receta de código:**
  - **Capas:**
    1. fondo de color o la persona (MODNet) / video B/N;
    2. máscara geométrica (círculo o cuña);
    3. palabra.
  - **Palabra:**
    - escala de 1,04 a 1 en 4 cuadros con easeOutCubic;
    - opacidad de 0 a 1 en 2 cuadros;
    - corte seco a la siguiente.
  - **Círculo-caja:** radio de 0 a R con easeOutCubic en 8 cuadros; el texto entra 3 cuadros después.
  - **Cuña:** 2 triángulos que barren desde el centro hacia arriba en 6 cuadros con easeInCubic.
  - **«love»:** escala de 1 a 1,6 en 20 cuadros con easeInCubic y corte.
  - **API:** Canvas 2D (`arc` + `fill`, `clip` para el texto dentro del círculo, `ctx.letterSpacing`).

```js
const GOLPES = [{t: 0, txt: "Responde", fondo: "#0A0A1A"}, {t: .6, txt: "agenda", fondo: "#00E5CB", tinta: "#0A0A1A"},
                {t: 1.2, txt: "vende.", fondo: "pers", circulo: "#7B5EA7", cx: 260, cy: 520}, {t: 1.8, txt: "todo", zoom: 1}];
function palabraGolpe(ctx, t) {
  const g = GOLPES.findLast(x => x.t <= t), u = t - g.t;
  if (g.fondo === "pers") pintarPersona(t); else { ctx.fillStyle = g.fondo ?? "#000"; ctx.fillRect(0, 0, 1080, 1920); }
  if (g.circulo) { ctx.beginPath(); ctx.arc(g.cx, g.cy, 620 * eo(u / .27), 0, 2 * Math.PI); ctx.fillStyle = g.circulo; ctx.fill(); }
  const s = g.zoom ? lerp(1, 1.6, Math.pow(cl(u / .67), 3)) : 1 + .04 * (1 - eo(u / .13));
  ctx.save(); ctx.translate(g.cx ?? 540, g.cy ?? 960); ctx.scale(s, s); ctx.globalAlpha = cl(u / .07);
  ctx.font = `800 ${g.tam ?? 200}px "SF Pro Display"`; ctx.letterSpacing = "-6px"; ctx.textAlign = "center";
  ctx.fillStyle = g.tinta ?? "#fff"; ctx.fillText(g.txt, 0, 0); ctx.restore();
}
```

- **Qué necesitaría de afuera:** nada. Si se quiere tablero, fotos B/N de MATERIAL.
- **¿Ya lo tenemos?:** parcial: «zoom por frase», el subtítulo que aparece con golpe (06 §1.18) y los ordinales
  gigantes. Las máscaras de círculo/cuña y la tarjeta de palabra a pantalla completa como sistema: no.
- **Dificultad 2 · Utilidad 3:** sirve para ganchos y CTA de 2 s («Responde. Agenda. Vende.»). Cuidado: si se alarga, cae
  en la «presentación con subtítulos» que él castiga. Siempre debe ir mezclado con la persona.

---

### 590182726215461953 · Carpeta de vidrio que escupe tarjetas (9,57 s, 720×1280 vertical, 30 fps, bucle ~4,8 s)

- **Qué pasa:**
  - **0 s.** Carpeta cerrada y pequeña (~30 % del ancho), de **vidrio violeta translúcido** con borde luminoso y pestaña
    arriba a la derecha.
    - A través del frente se ve, desenfocada, una tarjeta con foto.
    - En el frente: ícono «Ae» más el rótulo «ПОРТФОЛИО» blanco con resplandor.
  - **0,8 s.** Crece a ~1,5× y se ve con algo de perspectiva; salen las tarjetas.
  - **1,6–2,4 s.** Tres tarjetas afuera, en abanico:
    - a la izquierda, una interfaz clara inclinada ~−15°;
    - al centro, una tarjeta oscura de perfil con la foto de una persona dentro de un anillo violeta, más alta;
    - a la derecha, una tarjeta blanca inclinada ~+15°;
    - flotan suavemente;
    - el resplandor bajo la carpeta ilumina el «piso».
  - **3,2 s.** La carpeta se va a la izquierda y abajo, y las tarjetas se meten.
  - **4,0–4,8 s.** Cerrada, pequeña, al centro.
  - **5,6–7,2 s.** Se abre de nuevo, ahora más abajo y más grande (otro encuadre).
  - **8,0 s.** Se cierra; a los 8,8 s está cerrada.
  - **No se distingue** si la cara frontal se abre (gira en X) o si solo suben las tarjetas: el frente parece
    quedarse fijo.
- **Técnicas clave:**
  - glassmorfismo 3D: plano translúcido, lo de atrás desenfocado a través del vidrio y **borde con luz (rim light)** con
    bloom;
  - tarjetas que salen de un contenedor gracias al orden de capas (entre la cara trasera y la frontal);
  - flotación;
  - resplandor en el piso;
  - encuadre que cambia entre ciclos.
- **Letra:**
  - un solo rótulo en sans condensada en negrita, mayúsculas, blanca con brillo (`shadowBlur`), a ~45 % del ancho de la
    carpeta;
  - viaja con el frente.
- **Color y fondo:**
  - fondo en degradado vertical de índigo #14093F a negro, con viñeta;
  - carpeta violeta (synapsis casi exacto) al ~45 % con borde lila claro y halo;
  - es casi la paleta de Iteria.
- **Ritmo y transiciones:**
  - lento: abrir en 0,8 s (24 cuadros), quieta ~1,6 s, cerrar ~0,8 s y cerrada ~0,8 s;
  - no hay cortes: es un bucle continuo.
- **Receta de código:**
  - **Capas:**
    1. fondo degradado;
    2. resplandor elíptico en el piso (`filter: blur(40px)`, `lighter`);
    3. cara trasera con pestaña (rgba synapsis .35 y borde);
    4. tarjetas;
    5. cara frontal de vidrio;
    6. rótulo.
  - **Vidrio en Canvas 2D:**
    1. pintar las tarjetas en un lienzo aparte, `atras`;
    2. en la cara frontal: `clip(panel)`, luego `ctx.filter = "blur(14px)"` y `drawImage(atras)`;
    3. relleno rgba(123,94,167,.42);
    4. borde de 2 px con degradado lineal (blanco .9 arriba a la izquierda → synapsis claro → transparente abajo);
    5. el mismo trazo otra vez con `shadowBlur 22` y `shadowColor #9d86ff`.
  - **Apertura** (`ab` de 0 a 1, 24 cuadros, easeInOutCubic):
    - escala del grupo de 1 a 1,5;
    - tarjeta i: `translateY` de 0 a −(300, 360, 280) px con `eb` en 18 cuadros, desfase de 3 cuadros, rotación de 0 a
      (−15°, 0°, +16°);
    - durante la pausa, flotación ±6 px con seno de 2,4 s desfasado por tarjeta;
    - el cierre es el mismo camino al revés con easeInCubic en 18 cuadros.
  - **API:** Canvas 2D (filtro de desenfoque recortado, `shadowBlur`, `lighter`). Otra opción es CSS 3D con
    `backdrop-filter`. Ojo con la trampa del 06 §3: nada de `opacity` < 1 en contenedores `preserve-3d`; usar rgba.

```js
function carpetaVidrio(ctx, t, {cx, cy, s = 1, tarjetas, rotulo}) {
  const u = t % 4.8, ab = u < .8 ? eio(u / .8) : u < 3.0 ? 1 : 1 - eio((u - 3.0) / .8);
  const e = s * lerp(1, 1.5, ab);
  resplandor(ctx, cx, cy + 190 * e, 300 * e, .35 + .4 * ab);
  caraTrasera(ctx, cx, cy, e);
  const at = atras.getContext("2d"); at.clearRect(0, 0, 1080, 1920);
  tarjetas.forEach((c, i) => { const q = eb(cl((ab - i * .12) / .75));
    tarjeta(at, c, cx + [-150, 0, 150][i] * e * q, cy - [300, 360, 280][i] * e * q + 6 * Math.sin(t * 2.6 + i), e, [-.26, 0, .28][i] * q); });
  ctx.drawImage(atras, 0, 0);
  ctx.save(); panelFrontal(ctx, cx, cy, e); ctx.clip(); ctx.filter = "blur(14px)"; ctx.drawImage(atras, 0, 0);
  ctx.filter = "none"; ctx.fillStyle = "rgba(123,94,167,.42)"; ctx.fill(); ctx.restore();
  bordeLuz(ctx, () => panelFrontal(ctx, cx, cy, e), "#00E5CB");   // trazo con degradado y luego con shadowBlur
  texto(rotulo, cx - 110 * e, cy + 120 * e, e);
}
```

- **Qué necesitaría de afuera:** capturas o recortes para las tarjetas (foto de Juan, ficha de lead, chat) y el logo de
  Iteria para el rótulo.
- **¿Ya lo tenemos?:** no. Tenemos la tarjeta de vidrio plana (`vidrio()` en `efectos_extra.js`), pero no el contenedor
  3D con tarjetas que salen.
- **Dificultad 3 · Utilidad 4:**
  - carpeta «CLIENTES» o «CRM» de la que salen fichas de leads;
  - «tu portafolio de casos»;
  - con Cosmos y synapsis queda dentro de la marca sin tocar nada.

---

### 704250460527826875 · Enjambre de íconos de vidrio que termina en «enviar» (16,68 s, 720×1280, 60 fps, bucle ~4,9 s)

- **Qué pasa:** el ciclo se repite en 0 / 4,9 / 9,8 / 14,7 s.
  - **0–1 s.** «Any case» gris claro al centro.
    - Alrededor, 7 u 8 íconos squircle oscuros con borde iridiscente, a la deriva hacia afuera y cortados por los bordes.
    - Detrás del texto hay un anillo gris muy tenue.
  - **1,96 s.** «Any Need» con otro juego de íconos (flor, gota de tinta, burbuja de chat, rayo): cambian las dos cosas.
  - **2,94 s.** Todo se colapsa en **un solo ícono «…»** (puntos de «escribiendo») al centro, con borde naranja-violeta.
  - **3,93 s.** El «…» pasa a ser un **botón «↑» (enviar)** con un resplandor radial violeta grande.
  - **5,9 / 10,8 / 15,7 s.** Los íconos **convergen** hacia el centro, crecen y se superponen sobre el texto: el enjambre
    entra.
  - En resumen, cada ciclo hace: explosión → cambio de juego → colapso → «…» → «↑» → explosión.
- **Técnicas clave:**
  - íconos de vidrio oscuro con **rim light de degradado cónico** y halo;
  - glifos con degradado;
  - **enjambre radial** (explosión e implosión) con escala por profundidad;
  - **morph de ícono** («…» → «↑»);
  - bloom radial;
  - texto pequeño fijo.
- **Letra:**
  - sans medium (SF Pro Text o Inter Medium), gris #CFCFD4, a ~4 % del ancho, quieta;
  - **no se distingue** cómo cambia «case» por «Need» (corte o fundido).
- **Color y fondo:**
  - negro puro;
  - bordes azul, violeta, naranja y rosa; glifos verde-cian, cian, violeta y naranja;
  - en Iteria: borde cónico neural → synapsis → blanco y glifos en neural.
- **Ritmo y transiciones:**
  - unos 0,98 s por fase y 5 fases por ciclo;
  - el movimiento nunca para;
  - las transiciones son de forma (colapso y morph), no de corte.
- **Receta de código:**
  - **Capas:**
    1. negro;
    2. anillo tenue (`arc` con trazo de 2 px, alpha .08);
    3. texto;
    4. íconos lejanos con `blur(3px)`;
    5. íconos cercanos;
    6. bloom del botón.
  - **Ícono:**
    - `roundRect` con radio 0,28·s y relleno lineal de #16161f a #050508;
    - borde de 3 % de s con `createConicGradient(t·0,8)`;
    - halo: el mismo trazo con `blur(6 % s)` y `lighter`;
    - brillo interno: trazo de 1 px blanco .3 recortado a la mitad de arriba;
    - glifo `Path2D` con relleno degradado.
  - **Explosión:**
    - radio de 60 a 480·d px con easeOutCubic en 15 cuadros y 1 cuadro de desfase por ícono;
    - `d` = profundidad de 0,6 a 1,5 al azar: la escala va con d y los de d > 1,2 se desenfocan;
    - deriva continua de ±18 px y rotación de ±6°.
  - **Colapso:** posición hacia el centro con easeInOutCubic en 14 cuadros, escala ×0,3 y opacidad hacia 0. Al mismo
    tiempo, el «…» entra con escala de 0,4 a 1 con `eb` en 12 cuadros.
  - **«…» → «↑»:**
    - los 3 puntos viajan a 3 vértices de la flecha mientras se dibuja el trazo (`lineDashOffset`) en 9 cuadros;
    - halo radial de radio 0 a 420 con alpha .7 y easeOutCubic en 15 cuadros.
  - **API:** Canvas 2D (`createConicGradient`, `filter: blur`, `lighter`, `Path2D`).

```js
function iconoVidrio(ctx, x, y, s, glifo, t, al = 1) {
  ctx.save(); ctx.globalAlpha = al; ctx.translate(x, y);
  ctx.beginPath(); ctx.roundRect(-s / 2, -s / 2, s, s, s * .28);
  const f = ctx.createLinearGradient(0, -s / 2, 0, s / 2); f.addColorStop(0, "#16161f"); f.addColorStop(1, "#050508");
  ctx.fillStyle = f; ctx.fill();
  const b = ctx.createConicGradient(t * .8, 0, 0); ["#00E5CB", "#7B5EA7", "#fff", "#7B5EA7", "#00E5CB"].forEach((c, i) => b.addColorStop(i / 4, c));
  ctx.strokeStyle = b; ctx.lineWidth = s * .03;
  ctx.globalCompositeOperation = "lighter"; ctx.filter = `blur(${s * .06}px)`; ctx.stroke();
  ctx.globalCompositeOperation = "source-over"; ctx.filter = "none"; ctx.stroke();
  glifo(ctx, s * .55); ctx.restore();
}
function enjambre(ctx, t, t0, iconos, cx, cy) {
  const u = t - t0, col = eio((u - 1.9) / .47);                         // colapso a los 1,9 s
  iconos.forEach((ic, i) => {
    const th = i / iconos.length * 2 * Math.PI + R(i) * .6, d = lerp(.6, 1.5, R(i + 9));
    const rad = (lerp(60, 480, eo((u - i * .033) / .5)) * d + 18 * Math.sin(t * 1.3 + i)) * (1 - col);
    iconoVidrio(ctx, cx + Math.cos(th) * rad, cy + Math.sin(th) * rad * 1.4, 190 * d * (1 - .7 * col), ic, t, 1 - col);
  });
}
```

- **Qué necesitaría de afuera:** nada. Los glifos (chat, calendario, base de datos, rayo, sobre, lupa) se dibujan con
  `Path2D`. Los logos de terceros (WhatsApp) van tal cual.
- **¿Ya lo tenemos?:** no. Hay `orbe()` y burbujas, pero no el ícono de vidrio iridiscente ni el enjambre.
- **Dificultad 3 · Utilidad 5:** «Clientes por WhatsApp, Instagram, correo, llamadas…»: los íconos de canales se
  colapsan en un solo chat «escribiendo…» y luego en «enviar». Explica en 3 s qué hace un agente.

---

### 72761350251141725 · Kinetic type de producto: Active / Online / Ready (12,54 s, 726×396 horizontal, 120 fps)

- **Qué pasa** (hoja densa, un cuadro cada 0,52 s):
  - **0 s.** «Active» blanco con **degradado vertical** (de blanco a gris), sans muy gruesa, sobre negro.
  - **0,52–1,05 s.** Corte a fondo **lavanda claro con viñeta** (centro blanco): «Online» en degradado de índigo a
    violeta, con zoom leve.
  - **1,57 s.** «Ready» violeta claro con **resplandor (bloom)** sobre negro. A los 2,09 s está más chica y corrida a la
    izquierda: zoom out con paneo.
  - **2,61–3,13 s.** Fondo blanco, «Text drives motion / built for real projects» en 2 líneas de sans medium negra; zoom
    out de ~6 %.
  - **3,66–4,70 s.** Celular (marco redondeado con contorno violeta) con video de una mujer.
    - Adentro se escribe «Works on mobile / all formats ready».
    - El celular se encoge de ~1,25 a ~0,9.
  - **5,23 s.** «Build» con resplandor violeta que sube desde abajo.
  - **5,75 s.** «Build digital motion»: «Build» blanco, «digital» **violeta** y «motion» **gris** (todavía entrando).
    - **6,27 s.** Todo blanco: la palabra activa entra gris, se pone violeta y luego blanca.
  - **6,79 s.** «Shaping what's next ✦», con «next» en violeta y un destello de 4 puntas. **7,32 s.** Todo blanco.
  - **7,84 s.** Fondo blanco, máquina de escribir: «This system f|» con cursor.
  - **8,36–9,41 s.** Fondo negro y letra ~2× más grande. **La cámara sigue al cursor**: el texto se corre a la izquierda
    mientras se escribe («s sytem feels bui|» → «feels built to ship» → «s built to ship now»).
  - **9,93 s.** Queda solo el cursor, violeta, al centro.
    - **10,45 s.** El cursor ya es un destello ✦ a la izquierda de «Sound effects included»: **el cursor se transforma
      en ícono**.
  - **10,97 s.** «Screen» aparece oscuro (fundido desde ~15 %). **11,50 s.** «Screen motion for video», con «video» en
    violeta. **12,02 s.** Todo blanco.
  - Abajo hay una línea horizontal gris fina fija todo el tiempo.
- **Técnicas clave:**
  - palabra héroe con degradado y bloom;
  - **resaltado de la palabra activa** (de gris a acento a blanco);
  - **máquina de escribir con cámara que sigue el cursor**;
  - **morph de cursor a ícono**;
  - zoom continuo sutil en cada golpe;
  - cortes de fondo negro / blanco / lavanda;
  - celular con video.
- **Letra:**
  - una sola grotesca (tipo Inter Display o SF Pro Display);
  - palabras sueltas en peso 800 a ~20 % del alto; frases en peso 500 a ~6 %; interletra de −2 a −3 %;
  - entradas: corte seco con zoom, o la palabra entra en gris y toma color;
  - salidas: corte seco. El único fundido visible es la entrada de «Screen».
- **Color y fondo:**
  - negro, blanco, violeta #7C6CF8 y lavanda #D9D4FA con viñeta blanca;
  - en Iteria, directo: cosmos / blanco / synapsis, y neural para la palabra activa.
- **Ritmo y transiciones:** un golpe cada 0,5–1,0 s (13 estados en 12,5 s). Hay cortes de fondo, pero el texto mantiene
  la posición, así que se lee continuo.
- **Receta de código:**
  - **Capas:**
    1. fondo (color plano o radial lavanda);
    2. glow (copia desenfocada);
    3. texto;
    4. cursor e ícono;
    5. línea guía inferior.
  - **Palabra héroe:**
    - relleno con `createLinearGradient` vertical (blanco → #9a9aa6 o neural → synapsis);
    - glow: el mismo `fillText` con `filter: blur(0,25·px)`, alpha .6 y `lighter`;
    - escala de 1,06 a 1 a lo largo del golpe con easeOutCubic (15–30 cuadros).
  - **Palabra activa:** opacidad de 0 a 1 y desenfoque de 8 a 0 en 4 cuadros. Color: gris 35 % → synapsis con
    easeOutCubic en 3 cuadros → blanco, de los 0,35 a los 0,55 s. Desfase entre palabras = el de la voz.
  - **Máquina de escribir:**
    - unos 14 caracteres/s, con `n` fraccionario para que la cámara no salte;
    - cámara: `camX = max(0, caret − 0,62·W)`;
    - cursor de 0,06·px de ancho que parpadea a 2 Hz (`floor(t·4) % 2`) solo cuando no escribe.
  - **Cursor → destello:** el rectángulo del cursor y la estrella de 4 puntas se definen con 8 vértices cada uno; se
    interpolan con easeInOutCubic en 9 cuadros y se rellenan con un degradado synapsis → neural.
  - **API:** Canvas 2D (`ctx.letterSpacing`, `filter`, `createLinearGradient`, `measureText`).

```js
function tecleoGrande(ctx, t, {txt, t0, cps = 14, px = 150, y = 960, acento = []}) {
  const nf = cl((t - t0) * cps, 0, txt.length), n = Math.floor(nf), vis = txt.slice(0, n);
  ctx.font = `600 ${px}px "SF Pro Display"`; ctx.letterSpacing = `${-px * .025}px`;
  const caret = ctx.measureText(vis).width + (nf - n) * ctx.measureText(txt[n] ?? " ").width;
  const camX = Math.max(0, caret - 1080 * .62);                       // la cámara sigue al cursor
  ctx.save(); ctx.translate(90 - camX, y); let x = 0;
  for (const w of vis.split(/(?<= )/)) {                             // palabra por palabra
    const k = txt.indexOf(w), ta = t0 + k / cps, u = t - ta;
    ctx.fillStyle = acento.includes(w.trim()) && u < .55 ? "#7B5EA7" : u < .1 ? "#666" : "#fff";
    ctx.fillText(w, x, 0); x += ctx.measureText(w).width;
  }
  if (n < txt.length || Math.floor(t * 4) % 2 === 0) { ctx.fillStyle = "#00E5CB"; ctx.fillRect(caret + 8, -px * .72, px * .06, px * .9); }
  ctx.restore();
}
```

- **Qué necesitaría de afuera:** nada. El video del celular se reemplaza por la toma de Juan.
- **¿Ya lo tenemos?:**
  - parcial: subtítulo estilo A con entrada desenfocada (06 §4.4) y `tecleo()` en el chat del iPhone;
  - la máquina de escribir grande con cámara, la palabra con degradado y glow, y el cursor que se transforma: no.
- **Dificultad 2 · Utilidad 5:** ganchos de 1–2 s («Activo. En línea. Listo.»), CTA y la idea de «le escribes al agente»
  con el tecleo grande. Es lo más barato y lo más reutilizable del lote.

---

### 778911698106657356 · Píldora de vidrio: correo → «Join Waitlist» (Sanctum) (14,83 s, 736×414 horizontal, 30 fps)

- **Qué pasa** (hoja densa, un cuadro cada 0,62 s):
  - **0 s.** Píldora pequeña de **vidrio** (campo de texto) con un botón-píldora interno a la derecha, sobre un fondo
    oscuro verde-azulado con manchas de color desenfocadas.
  - **0,62 s.** **Zoom fuerte**: la píldora llena el ancho y se escribe «alb|». **1,24 s.** «albus@gmail.c|».
  - **1,85 s.** **Paneo a la derecha**: el correo sale por la izquierda («.com») y el botón «Join Waitlist» (píldora
    oscura, texto blanco) queda al centro.
    - La píldora exterior tiene un **borde de luz cian** intenso.
  - **2,47 s.** Entra por la izquierda un avión de papel blanco. **3,09 s.** Pasa por encima del botón con un brillo.
  - **3,71 s.** Transición con **desenfoque de movimiento** fuerte (manchas roja y azul).
  - **4,33 s.** Fondo azul brillante con **manchas desenfocadas** de colores en los bordes. Entra volando una mascota
    (gota azul con alitas) y aparecen destellos verdes de 4 puntas.
  - **4,94–6,18 s.** «Join the / **Waitlist** / now» con zoom de ~1 a 1,6. «Waitlist» va en degradado de blanco a rosa.
    La mascota se acerca a cámara a la izquierda.
  - **6,80 s.** Un celular **baja desde arriba** y el texto sale por abajo (barrido vertical).
  - **7,42–8,04 s.** Pantalla del celular en primer plano («Get rewards, paid daily.»), con zoom out.
  - **8,65–9,89 s.** Celular inclinado en 3D a la derecha (rotateY ~−20°), girando lento. A la izquierda, «and Grow
    your SOL» palabra por palabra, con «Grow» y «SOL» en degradado rosa-naranja.
  - **10,51 s.** Carita de nube blanca **desenfocada → nítida (11,13 s)**, girando.
    - **11,74 s.** Se encoge a ícono y aparece «sanctum» a su derecha (logo).
  - **13,6 s.** Fundido a oscuro.
- **Técnicas clave:**
  - glassmorfismo con **rim light**;
  - campo de texto que se escribe;
  - **cámara que hace zoom y paneo sobre la interfaz**;
  - clic con brillo;
  - transición con desenfoque de movimiento (whip);
  - fondo de manchas desenfocadas (mesh gradient);
  - celular 3D;
  - texto con degradado;
  - mascota que pasa a ser el logo.
- **Letra:**
  - sans geométrica semibold (tipo SF Pro Rounded o Inter) blanca; el correo en regular;
  - títulos de 2–3 líneas centrados, con la palabra clave más grande y en degradado;
  - **no se distingue** si «and Grow your SOL» entra con desenfoque o con fundido.
- **Color y fondo:**
  - escena 1: verde-cian oscuro #0D2A2E con manchas, borde cian;
  - escena 2: azul #2F8CFF con manchas roja, amarilla y verde;
  - en Iteria: cosmos con borde neural y manchas synapsis / neural.
- **Ritmo y transiciones:** la escena de interfaz dura 3,7 s con 2 movimientos de cámara y 1 clic; luego hay un cambio
  cada ~1,2 s. Las transiciones son whip y barrido vertical.
- **Receta de código** (lo construible y útil es la píldora):
  - **Capas:**
    1. fondo cosmos;
    2. 4 manchas: radiales grandes con `blur(80px)` que se mueven con senos lentos (6–9 s de período);
    3. píldora de vidrio;
    4. texto del campo;
    5. botón;
    6. cursor o avión;
    7. brillo.
  - **Vidrio:** `clip()` a la píldora → el fondo otra vez con `blur(20px)` → relleno rgba(255,255,255,.06).
    - Borde de 2 px con degradado lineal (blanco .9 arriba a la izquierda → neural .6 → transparente), luego el mismo con
      `shadowBlur 24` y `shadowColor #00E5CB`.
    - Sombra interna: trazo de 10 px negro .25 con desenfoque dentro del recorte.
  - **Cámara** (escala global):
    - escala de 0,35 a 1 con easeInOutCubic en 18 cuadros;
    - después, `translateX` que sigue al cursor (igual que en 72761);
    - al terminar el correo, paneo al botón con easeInOutCubic en 12 cuadros.
  - **Clic:** el botón escala de 1 a 0,94 (3 cuadros) y vuelve a 1 con `eb` en 6 cuadros. Barrido de luz diagonal con
    `source-atop` sobre el botón en 9 cuadros (la técnica del logo, 06 §1.7).
  - **Whip:** el cuadro se pinta 8 veces corrido en x (0 → 120 px) con alpha 1/8 y escala de 1 a 1,3 en 6 cuadros. Corte
    en el cuadro de máximo desenfoque.
  - **API:** Canvas 2D.

```js
function pildoraInput(ctx, t, {t0, txt, boton, cps = 16}) {
  const u = t - t0, zoom = lerp(.35, 1, eio(u / .6));
  const nf = cl((u - .5) * cps, 0, txt.length), caret = anchoTexto(txt, nf);
  const fin = anchoTexto(txt, txt.length), xb = 140 + fin + 260;              // centro del botón
  const pan = u < 1.7 ? Math.max(0, caret - 560) : lerp(Math.max(0, fin - 560), xb - 540, eio((u - 1.7) / .4));
  ctx.save(); ctx.translate(540, 960); ctx.scale(zoom, zoom); ctx.translate(-540 - pan, -960);
  vidrioPildora(ctx, 60, 890, fin + 560, 140);            // recorte + fondo borroso + tinte + borde con luz
  textoCampo(ctx, txt.slice(0, Math.floor(nf)), 140, 960, u);
  botonPildora(ctx, xb, 960, boton, u > 2.3 ? 1 - .06 * Math.sin(Math.PI * cl((u - 2.3) / .3)) : 1);
  ctx.restore();
}
```

- **Qué necesitaría de afuera:** nada. La mascota se reemplaza por el orbe neural (`orbe()`) o el logo de Iteria.
- **¿Ya lo tenemos?:** parcial: `vidrio()`, `tecleo()` y el barrido de luz del logo. La píldora con rim light, la cámara
  que la recorre y el whip: no.
- **Dificultad 3 · Utilidad 4:** «Escribe tu número → **Activar agente**», el CTA de agendar demo, o un formulario que
  cae directo al CRM.

---

### 911838255825195438 · Portátil con pantallas de motion (Claude 5.5) (14,43 s, 720×1280 vertical, 60 fps)

- **Qué pasa:**
  - **Siempre en cuadro:**
    - un portátil fijo y abierto, en vista 3/4 desde la izquierda, sobre una **mesa negra brillante que lo refleja**;
    - arriba, un rótulo inclinado «5.5 is ridiculous at motion» con el asterisco naranja de Claude;
    - el rótulo **también se refleja en la mesa**: está dentro de la escena;
    - la cámara está quieta.
  - **La pantalla cambia cada ~1 s:**
    - 0 s: rejilla de puntos azul oscuro con un punto blanco;
    - 1,0 s: destello melocotón que **ilumina la mesa**;
    - 2,06 s: «CLAUDE. / *motion designer*» (sans negra + serif cursiva) sobre naranja;
    - 3,09 s: baldosas 3D deformadas por una esfera (desplazamiento), en rosa y azul;
    - 4,12 s: malla de olas naranja con una esfera encima;
    - 5,16 s: «SINGLE» repetido en filas de contorno, con la del centro rellena en naranja;
    - 6,19 s: dashboard blanco con «+228%» y un anillo de 18 %;
    - 7,22 s: «+312%», anillo de 78 % y barras que crecen con una línea;
    - 8,25 s: campo de partículas blancas (flow field);
    - 9,28 s: estallido radial de líneas con núcleo azul;
    - 10,31 s: azul con un diálogo «Render queue» e interruptores;
    - 11,34 s: naranja con un círculo de puntos negros;
    - 12,37 s: un solo punto negro;
    - 13,40 s: «● Claude / motion designer» sobre oscuro.
  - **No se distingue** si es una foto del portátil con la pantalla reemplazada o un render 3D completo. Entre muestras
    solo se ven cortes secos.
- **Técnicas clave:**
  - reemplazo de pantalla en un mockup con perspectiva;
  - **reflejo en el piso**;
  - **luz de la pantalla que tiñe la escena**;
  - mini-demos: rejilla de puntos, malla deformada, texto repetido en contorno, contador + anillo + barras, flow field y
    estallido radial.
- **Letra:**
  - rótulo en sans medium blanca, ~5 % del ancho, rotado ~−5° y con perspectiva;
  - en las pantallas: sans negra + serif cursiva (como 968273).
- **Color y fondo:** escena gris oscuro #2A2A2A con viñeta; pantallas naranja #E8572A, azul #1F3BD8 y blanco.
- **Ritmo y transiciones:** un cambio de pantalla cada ~1,0 s, con corte seco; la escena no se mueve.
- **Receta de código:**
  - **Capas:**
    1. fondo gris con viñeta;
    2. luz de pantalla sobre la mesa: radial del color medio de la pantalla, `screen`, alpha .35;
    3. reflejo;
    4. base del portátil;
    5. pantalla;
    6. rótulo.
  - **Pantalla:**
    - un lienzo de 1280×800 con la demo del momento;
    - se monta en el DOM con `transform: matrix3d(...)` calculado de las 4 esquinas medidas sobre la foto (homografía);
    - en Canvas 2D puro no hay transformación proyectiva: habría que dibujar en ~40 tiras verticales, cada una con
      `drawImage` escalado (aproximación afín).
  - **Reflejo:**
    - la escena volteada (`scale(1, −1)` alrededor de `Y_MESA`);
    - `destination-in` con un degradado de alpha .4 a 0 en 520 px;
    - `blur(3px)`.
  - **Demos que valen para Iteria:** dashboard con contador (`eo`, 228 → 312 en 18 cuadros), anillo
    (`arc(−π/2, −π/2 + 2π·p)` con `lineCap round`, 15 cuadros), barras (altura con `eb` y 1 cuadro de desfase) y línea
    que se dibuja (recorte de ancho p).
  - **API:** CSS 3D (`matrix3d`) para la pantalla y Canvas 2D para el resto. Con WebGL basta un quad texturizado.

```js
pantalla.style.transform = matrix3dDesde4Puntos([0, 0, 1280, 0, 1280, 800, 0, 800], ESQ);   // ESQ: esquinas en la foto
function reflejo(ctx, escena, Y) {
  r.clearRect(0, 0, 1080, 1920); r.save(); r.translate(0, 2 * Y); r.scale(1, -1); r.drawImage(escena, 0, 0); r.restore();
  r.globalCompositeOperation = "destination-in";
  const m = r.createLinearGradient(0, Y, 0, Y + 520); m.addColorStop(0, "rgba(0,0,0,.4)"); m.addColorStop(1, "rgba(0,0,0,0)");
  r.fillStyle = m; r.fillRect(0, Y, 1080, 520); r.globalCompositeOperation = "source-over";
  ctx.filter = "blur(3px)"; ctx.drawImage(r, 0, 0); ctx.filter = "none";
}
function luzPantalla(ctx, col, x, Y) { ctx.save(); ctx.globalCompositeOperation = "screen"; ctx.globalAlpha = .35;
  const g = ctx.createRadialGradient(x, Y + 40, 0, x, Y + 40, 520); g.addColorStop(0, col); g.addColorStop(1, "transparent");
  ctx.fillStyle = g; ctx.fillRect(0, Y - 200, 1080, 900); ctx.restore(); }
```

- **Qué necesitaría de afuera:** foto de un portátil recortada en B/N (o construirlo con trapecios); el contenido de las
  pantallas se hace por código o con capturas de los dashboards.
- **¿Ya lo tenemos?:**
  - parcial: el iPhone 3D (`telefono.js`) es el mismo concepto de mockup, y existen «contador que golpea + barras»
    (`iteria-v08`) y el odómetro;
  - el portátil con reflejo, la luz de pantalla y `matrix3d` por 4 puntos: no.
- **Dificultad 4 · Utilidad 4:** «Así se ve tu CRM / tu tablero de ventas», con el agente trabajando en la compu. El
  reflejo y la luz de pantalla le dan la profundidad real que él premia.

---

### 925700898419550376 · WizArt: píldoras 3D, morph a ícono y logo (14,33 s, 736×414 horizontal, 60 fps)

- **Qué pasa** (hoja densa, un cuadro cada 0,6 s):
  - **0 s.** Logo-mascota blanco (cara con sombrero) sobre morado eléctrico, entrando rotado. **0,6 s.** Sale arriba a
    la derecha, girando.
  - **1,19 s.** Corte a blanco: **ícono de app** (squircle morado con el logo) aparece de golpe al centro.
  - **1,79–2,99 s.** Ficha oscura de App Store («WizArt Studios», botón «Open», 5.0 / 12+ / Nº1). La **cámara empuja
    hacia el ícono** (zoom de ~1 a 1,6).
  - **3,58 s.** Fondo gris: píldora azul «Do so…» entrando muy inclinada y con desenfoque de movimiento.
  - **4,18 s.** Fondo blanco, píldora morada «Do some magic» con botón redondo y destello.
    - **4,78 s.** La píldora se inclina ~−12° y **gotea**: caen gotas.
    - **5,38 s.** Vuelve recta y una **mano-cursor hace clic** en el botón.
  - **5,97 s.** La píldora **se encoge a un rectángulo morado** sin texto.
    - **6,57 s.** Ya es el **ícono con una insignia roja «3»** que brota como una gota (squash).
    - **7,17 s.** El ícono, más pequeño e inclinado, rebota.
  - **7,76 s.** Fondo morado y una barra blanca (píldora vacía).
    - **8,36 s.** Píldora pequeña «Animations».
    - **8,96 s.** **Píldora blanca grande con grosor 3D**: «Design» encima y «Animations» asomando debajo.
    - **9,56 s.** «Design». **10,15 s.** «UI/UX» con la píldora inclinada. **10,75 s.** «UI/UX».
    - **No se distingue** si el cambio de palabra es un rodillo en X o una pila de píldoras.
  - **11,35 s.** El logo cae desde arriba con desenfoque.
    - **11,94 s.** Logo + «WizArt» en negrita + «Studios» escribiéndose. **12,5–13,7 s.** Quieto.
- **Técnicas clave:**
  - **morph de formas** (píldora → rectángulo → ícono);
  - insignia que brota (squash & stretch / metaball);
  - gotas;
  - cursor que hace clic;
  - **píldora 3D extruida**;
  - rodillo de palabras;
  - empujón de cámara sobre la interfaz;
  - logo que cae y rebota;
  - cortes de color de fondo.
- **Letra:**
  - sans geométrica redondeada (tipo Gilroy o Poppins SemiBold);
  - en las píldoras: morado sobre blanco o blanco sobre morado, a ~3 % del ancho;
  - logo: en negrita, con «Studios» en regular, que entra letra a letra.
- **Color y fondo:**
  - morado eléctrico #4B0FD0, blanco, rojo de la insignia, negro de la App Store y gris de transición;
  - en Iteria: synapsis o cosmos + blanco + neural (la insignia en neural o en rojo #FF2B3A, como las cajas rojas del
    PLAYBOOK).
- **Ritmo y transiciones:** un evento cada ~0,6 s. Los fondos cortan en seco (morado → blanco → negro → gris → blanco →
  morado); la continuidad la dan las formas que se transforman.
- **Receta de código:**
  - **Píldora 3D:**
    - 10 capas `roundRect` corridas +2,2 px en y, en degradado de #CFC6EE a #9C8FD6: es el grosor;
    - cara de arriba con degradado vertical de #fff a #ECE8F8;
    - luz: trazo blanco de 2 px solo en la mitad de arriba;
    - sombra suave: `shadowBlur 30`, `shadowOffsetY 18`, rgba(0,0,0,.25).
  - **Rodillo:** `clip()` a la cara. La palabra vieja sale con y de 0 a −h y la nueva entra de +h a 0, con easeInOutCubic
    en 12 cuadros, cada 18 cuadros, y `blur(3px)` en el pico. La píldora se inclina de −5° a 0 con `eb`.
  - **Morph píldora → ícono:** w de 560 a 200, h de 96 a 200 y radio de 48 a 56, con easeInOutCubic en 10 cuadros. Al
    final, aparece el glifo con escala de 0,6 a 1 y `eb` en 8 cuadros.
  - **Insignia:**
    - círculo rojo con radio de 0 a 26 y `eb` (c1 = 2,5) en 8 cuadros;
    - squash: escala x/y de 1,25/0,8 a 1/1 en 6 cuadros;
    - el ícono se aplasta: escala y de 1 a 0,92 y vuelve.
  - **Clic:**
    - la mano llega por una curva con easeOutCubic en 12 cuadros;
    - escala de 1 a 0,85 y vuelve en 6 cuadros;
    - anillo con radio de 0 a 46 y alpha de 1 a 0 en 9 cuadros.
  - **Logo que cae:** y de −300 a 0 con `eb` en 12 cuadros y 4 cuadros de desenfoque vertical falso (el logo pintado 5
    veces en y con alpha .2).
  - **API:** Canvas 2D.

```js
function pildora3D(ctx, x, y, w, h, palabras, t, t0) {
  for (let k = 10; k > 0; k--) { ctx.fillStyle = mezclarHex("#CFC6EE", "#9C8FD6", k / 10);
    ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2 + k * 2.2, w, h, h / 2); ctx.fill(); }     // grosor
  const f = ctx.createLinearGradient(0, y - h / 2, 0, y + h / 2); f.addColorStop(0, "#fff"); f.addColorStop(1, "#ECE8F8");
  ctx.beginPath(); ctx.roundRect(x - w / 2, y - h / 2, w, h, h / 2); ctx.fillStyle = f; ctx.fill();
  ctx.save(); ctx.clip();
  const i = Math.floor((t - t0) / .6), p = eio(cl(((t - t0) % .6) / .4));
  ctx.font = `600 ${h * .42}px "SF Pro Rounded"`; ctx.textAlign = "center"; ctx.fillStyle = "#7B5EA7";
  ctx.filter = `blur(${3 * Math.sin(Math.PI * p)}px)`;
  ctx.fillText(palabras[i % palabras.length], x, y + h * .15 - h * p);             // sale hacia arriba
  ctx.fillText(palabras[(i + 1) % palabras.length], x, y + h * .15 + h * (1 - p)); // entra desde abajo
  ctx.restore();
}
```

- **Qué necesitaría de afuera:** el logo de Iteria (`MATERIAL/4_LOGOS/`) y el ícono de app (squircle con el logo; se
  puede generar por código).
- **¿Ya lo tenemos?:** no. Los botones de la checklist Apple y las notificaciones se parecen, pero no hay morphs, píldora
  3D ni rodillo.
- **Dificultad 3 · Utilidad 4:**
  - rodillo «Agentes · Automatizaciones · CRM · Datos» en una píldora;
  - botón «Activar agente» con clic;
  - el ícono de la app de Iteria con «3» mensajes nuevos.

---

### 933230354050316393 · Personaje-mancha y stats de Instagram (Djamel) (20,8 s, 720×1280 vertical, 30 fps)

- **Qué pasa:**
  - **0 s.** Fondo azul eléctrico #1450F0 con «Okay» blanco en negrita, pequeño.
  - **0,99 s.** Negro: «We went from» y una mini-tarjeta de perfil («21 posts»).
  - **1,98–3,96 s.** Blanco con una **banda negra horizontal** de borde a borde: encabezado de perfil de Instagram
    («Djamel Haroual | Motion Designer · 21 posts · 1.591 followers · 180 following»).
    - La banda **se desliza en horizontal**: a los 1,98 s está corrida a la derecha, a los 2,97 s centrada y a los
      3,96 s a la izquierda.
    - Un **óvalo azul a mano** se dibuja alrededor de «1.591 followers».
  - **4,95 s.** Blanco: un **personaje-mancha negra peluda** con dos ojos ovalados blancos, y «In 1 week».
  - **5,94–6,93 s.** Silueta negra de un personaje con tablet y texto gris fino arriba («but since we're techincally
    strangers»).
  - **7,92–8,91 s.** Corte a un primer plano enorme del personaje.
  - **9,9 s.** «(Technically)» negro en negrita, solo.
  - **10,9–11,9 s.** Dos personajes: la silueta y uno calvo con camiseta gris. Texto abajo: «how about we fix that?» /
    «and we get to know each other?».
  - **12,9 s.** La mancha sola al centro.
  - **13,9–15,8 s.** Desde la mancha sale un **cono de luz en V** que **revela detrás un collage** (capturas de su
    moodboard, un globo de diálogo pixelado y tazas de café). El cono se abre hacia arriba y luego también hacia abajo.
  - **16,8–18,8 s.** Negro: «also» → «tell me what kind of» → «tell me what kind of / **content** / you'd love to see
    more», con «content» ~3× más grande.
  - **19,8 s.** «Bybye :)».
- **Técnicas clave:**
  - personaje dibujado (silueta con borde peludo);
  - banda de interfaz con paneo;
  - **óvalo a mano que se dibuja**;
  - **máscara de cono de luz** que revela;
  - kinetic type minimalista con jerarquía de tamaño;
  - cortes secos y humor.
- **Letra:**
  - sans tipo SF Pro: negrita para las palabras sueltas, regular gris fina para las frases;
  - la palabra clave a ~3× del resto;
  - **no se distinguen** las entradas: parecen cortes.
- **Color y fondo:** blanco y negro dominantes, con azul eléctrico en «Okay» y en el óvalo.
- **Ritmo y transiciones:** una idea por segundo, con corte seco entre tarjetas.
- **Receta de código:**
  - **Mancha:**
    - contorno de 140 puntos con radio = R0·(1 + 0,05·sin(5a + 3t) + pelo);
    - pelo = 0,18·R(k) cada 7 puntos: puntas fijas, sin temblor;
    - respira con escala 1 + 0,02·sin(4t);
    - ojos: elipses blancas que parpadean (escala y de 1 a 0,15 y vuelve en 4 cuadros, cada 2,6 s).
  - **Óvalo a mano:** el «garabato» del 06 §5.3 (1,1 vueltas con temblor, 12 cuadros).
  - **Banda:** rectángulo negro de 1080×180 con `translateX` de +120 a −120 px, lineal en 60 cuadros.
  - **Cono:** `clip` triangular desde la mancha, abertura p de 0 a 1 con easeOutCubic en 12 cuadros; borde suave con un
    segundo recorte más ancho a alpha .4. Detrás, el collage.
  - **API:** Canvas 2D (`Path2D`, `clip`).

```js
function mancha(ctx, cx, cy, R0, t) {
  ctx.beginPath();
  for (let k = 0; k <= 140; k++) { const a = k / 140 * 2 * Math.PI, pelo = k % 7 === 0 ? .18 * R(k) : 0;
    const r = R0 * (1 + .05 * Math.sin(a * 5 + t * 3) + pelo) * (1 + .02 * Math.sin(t * 4));
    ctx.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r); }
  ctx.fillStyle = "#000"; ctx.fill();
  const parp = (t % 2.6) < .13 ? .15 : 1;
  for (const dx of [-.3, .3]) { ctx.beginPath(); ctx.ellipse(cx + dx * R0, cy, R0 * .13, R0 * .22 * parp, 0, 0, 2 * Math.PI); ctx.fillStyle = "#fff"; ctx.fill(); }
}
function conoLuz(ctx, cx, cy, p, img) { ctx.save(); ctx.beginPath(); ctx.moveTo(cx, cy);
  ctx.lineTo(cx - 760 * p, -80); ctx.lineTo(cx + 520 * p, -80); ctx.closePath(); ctx.clip(); ctx.drawImage(img, 0, 0); ctx.restore(); }
```

- **Qué necesitaría de afuera:** una captura del perfil de Iteria (o recrearlo) y fotos para el collage. Los personajes
  se dibujan por código.
- **¿Ya lo tenemos?:** parcial: el garabato a mano (06 §5.3) y `personita()`. La mancha y el cono de luz: no.
- **Dificultad 2 · Utilidad 2:** el estilo naíf no es lo suyo (él quiere After Effects atrevido). Sí sirven sueltos el
  **óvalo a mano sobre una cifra** («1.591 seguidores», «+38 % ventas») y el **cono que revela**.

---

### 933934041499199837 · Persona a cámara con tipografía editorial (Halmarr) (68,77 s, 736×414 horizontal, 29,97 fps)

- **Qué pasa:** la hoja tiene un cuadro cada ~2,9 s, así que **no se ven entradas ni salidas**; solo estados.
  - **0 s.** «Introducing Halmarr» **desenfocado** sobre un degradado oscuro violeta con resplandor naranja-rosa abajo.
  - **2,9 s.** Hombre a cámara.
    - Una **cinta 3D morada** barre desde la izquierda.
    - «Building a *great product*» con la parte en serif cursiva.
    - Una fila de íconos de apps de colores y «*Hard*» en serif cursiva grande.
  - **5,7 s.** «*Dedication*», serif cursiva abajo a la izquierda, sobre él.
  - **8,6 s.** Inserto: **globo rosa 3D** con avatares y chips «+400» sobre lila claro, y «*Distribution*» morado arriba.
  - **11,5 s.** «Around your / *Product*» a la izquierda: sans fina + serif cursiva.
  - **14,3 s.** «You're losing / customers» con **bloque morado detrás** de «customers» y un chip blanco con avatares
    «−40 customers» y una x roja.
  - **17,2 s.** Inserto: dos tarjetas de dashboard (34 %, 9,1 %) sobre lila claro **con cuadrícula fina**.
  - **20,1 s.** «And the thing / meant to fix that», sans a la derecha.
  - **22,9 s.** Embudo de tarjetas blancas a la izquierda: Landing Page → Watched the video → Signed up → Paid
    Customers.
  - **25,8 s.** «It runs long» en sans fina grande sobre el degradado.
  - **31,5 s.** «of          tools»: **palabras muy separadas** (tracking o espacio animado).
  - **34,4 s.** «*CLOSE*» en serif cursiva **expandida**, con mucho tracking, lila.
  - **37,2 s.** Inserto: monitor en un cuarto con «Scattered.» y un post-it «Trust the process».
  - **40,1 s.** «*Script*». **43,0 s.** Pila de tarjetas de chat lila.
  - **45,8 s.** «*Design / Animation*» a la izquierda, cortadas por el borde: entran o salen deslizándose.
  - **48,7 s.** Dibujo de líneas de una sala.
  - **51,6 s.** «…plainers» y «Launch / videos» a los lados de él.
  - **54,4 s.** «*Everything that's part of your*».
  - **57,3 s.** «next / *great* / product / if you build» alrededor de la cabeza.
  - **60,2 s.** «Hype and **Clarity**», con «Clarity» en morado.
  - **65,9 s.** Logo «Halmarr» con trazo verde neón y botón «Book a Call».
- **Técnicas clave:**
  - **subtítulo de dos voces** (sans fina + serif cursiva) **en el espacio libre junto a la persona**, no centrado;
  - bloque resaltador detrás de la palabra;
  - chips de interfaz;
  - entrada desde desenfoque;
  - **tracking animado**;
  - texto que se desliza desde el borde;
  - fondo «aurora» (resplandor de color en la base);
  - insertos de interfaz clara con cuadrícula;
  - cinta y globo 3D.
- **Letra:**
  - sans geométrica **fina** (peso 300, tipo Satoshi o Inter Light) y serif display **cursiva** (tipo Instrument Serif
    Italic);
  - todo blanco salvo el acento morado;
  - palabras sueltas al 8–15 % del alto;
  - «CLOSE» con tracking de ~+30 %.
- **Color y fondo:**
  - oscuro violeta-negro con resplandor naranja-rosa abajo y acento morado #8B3DFF;
  - insertos lila claro;
  - en Iteria: cosmos + aurora synapsis/neural + blanco.
- **Ritmo y transiciones:**
  - alterna persona / tarjeta de texto / inserto;
  - hay texto en casi todas las muestras, así que lo probable es que cambie cada 1–1,5 s;
  - los cortes no se ven.
- **Receta de código:**
  - **Capas:**
    1. aurora o la toma de Juan;
    2. texto «detrás» (BH, con mate);
    3. Juan (mate);
    4. texto lateral;
    5. chips.
  - **Aurora:**
    - cosmos;
    - 2 elipses grandes (synapsis .85 y neural .35) bajo el borde inferior;
    - `blur(90px)` y `lighter`;
    - se mueven ±160 px con senos de 15 s.
  - **Texto lateral:** x = la cara ± 300 px, del lado libre. Línea 1 en sans 300; línea 2 en serif cursiva al 1,6× del
    tamaño. Cada línea entra con desenfoque de 12 a 0, opacidad de 0 a 1 y y de +10 a 0 en 4 cuadros, con 6 cuadros
    entre líneas (06 §4.1).
  - **Tracking animado:** `ctx.letterSpacing` de 0 a 90 px con easeOutCubic en 12 cuadros. Para dos palabras, el espacio
    entre ellas va de 20 a 360 px.
  - **Resaltador:** rectángulo con radio 8; ancho de 0 a w desde la izquierda con easeOutCubic en 6 cuadros; la palabra
    entra 2 cuadros después.
  - **API:** Canvas 2D (`letterSpacing`, `filter`). La cinta y el globo 3D necesitarían WebGL o imagen; no son
    prioridad.

```js
function aurora(ctx, t, base = "#0A0A1A") {
  ctx.fillStyle = base; ctx.fillRect(0, 0, 1080, 1920);
  ctx.save(); ctx.filter = "blur(90px)"; ctx.globalCompositeOperation = "lighter";
  [["#7B5EA7", 0, .85], ["#00E5CB", 2.1, .35]].forEach(([c, f, a]) => { ctx.globalAlpha = a; ctx.fillStyle = c;
    ctx.beginPath(); ctx.ellipse(540 + 160 * Math.sin(t * .4 + f), 1990, 760, 360, 0, 0, 2 * Math.PI); ctx.fill(); });
  ctx.restore();
}
function lineaEditorial(ctx, t, {t0, txt, x, y, px, voz, align = "left"}) {   // voz: "sans" | "serif"
  const u = t - t0, q = eo(u / .13);
  ctx.save(); ctx.globalAlpha = q; ctx.filter = `blur(${12 * (1 - q)}px)`; ctx.textAlign = align;
  ctx.font = voz === "serif" ? `italic 400 ${px * 1.6}px "Instrument Serif"` : `300 ${px}px "SF Pro Display"`;
  ctx.fillStyle = "#fff"; ctx.fillText(txt, x, y + 10 * (1 - q)); ctx.restore();
}
```

- **Qué necesitaría de afuera:** el recorte MODNet de Juan, la serif cursiva con licencia (Instrument Serif, OFL; ya
  pendiente en 06 §4.4) y los íconos de apps (`MATERIAL/4_LOGOS/`).
- **¿Ya lo tenemos?:**
  - casi todo: subtítulo estilo A, texto detrás de la cabeza (`BH` + `mates.py`) y tarjetas de vidrio;
  - nuevo: fondo aurora, texto **lateral** (no centrado), tracking animado y resaltador que crece.
- **Dificultad 2** (la letra) **/ 4** (cinta y globo 3D) **· Utilidad 5:** es exactamente su formato: él a cámara +
  palabras editoriales + insertos de interfaz.

---

### 937452478677995384 · Lista de perfiles en vidrio 3D (4,02 s, 720×720 cuadrado, 60 fps)

- **Qué pasa** (un cuadro cada 0,33 s):
  - **0 s.** Cámara muy cerca y girada: se ve «Profiles» enorme, en perspectiva, sobre un panel de **vidrio esmerilado
    blanco**. Fondo celeste.
  - **0,33 s.** La tarjeta se aleja. La primera fila, «Tatsiana Rok» (avatar + nombre), está grande, aún cerca de la
    cámara.
  - **0,67 s.** Tatsiana ya está en su lugar, con «Admin» a la derecha.
    - **Entra «Abduweli Culhwch» grande abajo**, girada (texto en perspectiva) y con los bordes desenfocados.
  - **1,0–1,34 s.** Abduweli se acomoda («Editor») y entra «Katerina Aludra».
  - **1,67–2,0 s.** Entra «Austyn Walker» («Viewer»).
  - **2,34–3,68 s.** Panel completo con 4 filas, que sigue girando y alejándose muy lento hasta quedar casi quieto
    (rotateY final ~−8°, rotateZ ~−3°).
- **Técnicas clave:**
  - glassmorfismo claro (esmerilado);
  - **filas que aterrizan desde la cámara** (translateZ positivo → 0);
  - **cámara que retrocede** con rotación 3D;
  - desenfoque por cercanía;
  - desfase uniforme.
- **Letra:**
  - sans geométrica (tipo Manrope o Inter Medium) gris oscuro #1E2430;
  - «Profiles» en regular a ~2× los nombres;
  - el rol en gris claro, pequeño, alineado a la derecha;
  - las letras no tienen animación propia: viajan con la fila.
- **Color y fondo:**
  - fondo en degradado diagonal de #D8F0FB a #A9DDF3;
  - panel blanco al ~55 % con borde blanco al 80 %; filas blanco al ~70 %.
- **Ritmo y transiciones:** 4 filas en ~1,7 s (una cada 0,33–0,4 s) y 1,7 s de asentamiento. No hay cortes.
- **Receta de código** (CSS 3D: es lo más simple y se ve real):
  - **Panel:** `translateZ` de 620 a 0, rotateY de −38° a −8°, rotateX de 14° a 4° y rotateZ de −6° a −2°, con
    easeOutCubic en 70 cuadros. Después, deriva de −2° en 40 cuadros.
  - **Fila i:** t0 = 0,25 + i·0,36 s, 14 cuadros con easeOutCubic **sin rebote**:
    - `translate3d(0, 180→0, 520→0)` y rotateX de −25° a 0;
    - opacidad de 0 a 1 en 4 cuadros;
    - `blur` de 8 a 0 px en 10 cuadros.
  - **Vidrio:**
    - `background: rgba(255,255,255,.45); backdrop-filter: blur(24px) saturate(1.4)`;
    - borde de 1,5 px blanco .8, radio 36;
    - `box-shadow: 0 30px 80px rgba(40,90,140,.18)`.
  - **Trampa:** sin `opacity` en el contenedor `preserve-3d` (06 §3). Si `backdrop-filter` falla dentro del 3D, el fondo
    es plano y basta con rgba.
  - **API:** CSS 3D (DOM).

```js
// DOM: <div id=esc style="perspective:1600px"><div id=panel style="transform-style:preserve-3d"> <div class=fila>×N </div></div>
function listaVidrio3D(t, {t0, panel, filas, stagger = .36}) {
  const u = t - t0, c = eo(u / 2.33), d = eio(cl((u - 2.33) / 1.33));
  panel.style.transform = `translateZ(${lerp(620, 0, c)}px) rotateY(${lerp(-38, -8, c) - 2 * d}deg) ` +
                          `rotateX(${lerp(14, 4, c)}deg) rotateZ(${lerp(-6, -2, c)}deg)`;
  filas.forEach((el, i) => {
    const q = eo((u - .25 - i * stagger) / .47);
    el.style.opacity = cl(q * 4);
    el.style.transform = `translate3d(0, ${lerp(180, 0, q)}px, ${lerp(520, 0, q)}px) rotateX(${lerp(-25, 0, q)}deg)`;
    el.style.filter = `blur(${lerp(8, 0, cl(q * 1.4))}px)`;
  });
}
```

- **Qué necesitaría de afuera:**
  - avatares: iniciales en círculo o `personita()`, o retratos B/N de MATERIAL;
  - **nunca fotos de clientes reales** (constitución, privacidad).
- **¿Ya lo tenemos?:** parcial: la «Lista Apple» (06 §6: filas de vidrio que entran desde la izquierda) y las tarjetas de
  vidrio. La llegada desde la cámara con el retroceso 3D: no.
- **Dificultad 2 · Utilidad 5:** el CRM («Tus leads de hoy»: nombre + estado Nuevo / Agendado / Cliente en neural), los
  agentes con su rol y la lista de contactos que respondió el bot. En blanco con cuadrícula fina, o en cosmos con vidrio
  oscuro.

---

### 968273988657956593 · Showreel «CLAUDE '26»: 7 verbos del motion (15,0 s, 720×1280 vertical, 30 fps)

Ya se nombra en el 06 §4.2 como «showreel tipográfico»; aquí va el detalle (hoja densa, un cuadro cada 0,625 s).

- **Qué pasa:**
  - **Marco fijo (HUD de visor):**
    - arriba, «SHOWREEL '26» (izquierda) y el código de tiempo «00:00:01:14» (derecha), en mono diminuta;
    - abajo, la etiqueta «0N/07 NOMBRE», «● 120 BPM» y una **regla de tiempo** con marcas y barra roja de progreso;
    - escuadras en L en las esquinas.
  - **0 s.** Negro con «'26» gigante en gris oscuro arriba, guías en cruz, rejilla de puntos tenue, un arco blanco fino
    que se dibuja, un punto rojo y «> INIT▌».
  - **0,63 s.** Círculo blanco fino con el punto rojo dentro, «> INITIALIZING MOTION▌» y «120 BPM · 30 FPS ·
    1080×1920».
  - **1,0–1,25 s.** El **círculo rojo crece hasta llenar** la pantalla: transición por círculo.
  - **1,88 s.** «SHAPE» con **letras a distintos tamaños y rotaciones** (la S chica, la E rotada); a los 2,0 s ya están
    alineadas. «VERB 01/04» y un círculo fino de fondo.
  - **2,5 s.** «*bend*» en serif cursiva negra gigante (VERB 03/04).
  - **3,13 s.** «BREAK»: un **polígono crema en zigzag rasga** la pantalla y parte la palabra. Hay un círculo negro y otro
    rosa translúcido.
  - **3,75–4,38 s.** Fondo crema con cuadrícula: «*form.*» y primitivas.
    - Las primitivas: triángulo de contorno, círculo negro con anillo, semicírculo rojo, rombo negro, barra roja y
      rejilla de 4×4 puntos.
    - Entre las dos muestras el triángulo **se voltea** y la barra pasa de horizontal a vertical.
    - Rótulo: «FIG. 01 — COMPOSITION IN 7 PRIMITIVES».
  - **5,0–5,63 s.** Negro con una **esfera de partículas** (1.200 puntos), 2 órbitas elípticas y resplandor rojo.
    - «sys» → «*systems*» escribiéndose.
    - HUD: PARTICLES 1,200 · ROT.Y 044.7° · STATE SPHERE → **TORUS** · MORPH 0.00 → 0.89.
    - A los 6,0 s **se colapsa en un círculo rojo sólido** (STATE POINT).
  - **6,25–7,5 s.** Rojo con un **anillo de ~10 tarjetas en 3D** (cilindro) que gira mientras la cámara se acerca.
    - Las tarjetas son negras y blancas, con figuras (triángulo, +, puntos, líneas, semicírculo) y numeradas 03–07.
    - «DEPTH» en contorno, repetido arriba y abajo como cinta.
  - **8,13–8,75 s.** Crema con un dashboard:
    - «FRAMES RENDERED» de 423 a 450;
    - «EASING CURVES» de 30 a 37, con barras;
    - «KEYFRAMES BY HAND 0» con **interruptor que se enciende** (rojo);
    - «MOTION ENERGY — 1S», gráfica de área que se dibuja;
    - cae un banner negro: «■ RENDER COMPLETE — 450/450 FRAMES · 0 DROPPED».
  - **9,0 s.** **Barrido en escalera**: un bloque crema escalonado sale por abajo a la derecha.
  - **9,38–10,63 s.** Negro con **metaballs rojas** (gotas que se separan y se funden) y anillos concéntricos tenues.
    - «f» → «*fluid.*».
    - HUD: VISCOSITY 0.82 · BLOBS 06 · **FILTER GOO** · 122.
    - Al final se funden en un círculo grande.
  - **11,25–12,5 s.** **Marquesina**: filas alternas que se desplazan en sentidos opuestos.
    - Banda negra con «MOTION • MOTION» en sans negra, mayúsculas, rojo.
    - Banda roja con «*motion • motion*» en serif cursiva negra.
  - **13,13 s.** Negro con resplandor rojo: «CLAUDE» crema y muy grueso entra con estiramiento vertical, y un **punto
    rojo cae** desde arriba a la derecha.
    - **13,75 s.** El punto **es el punto final** de «CLAUDE.».
    - Debajo: «*motion designer*» en serif cursiva roja, una ficha técnica (450 FRAMES · 0 KEYFRAMES BY HAND · HTML ·
      CSS · SVG · CANVAS · GSAP) y la píldora «● OPEN FOR PROJECTS — 2026».
    - **14,38 s.** «CLAUDE» se apaga a gris.
- **Técnicas clave:**
  - **HUD / visor técnico persistente**;
  - kinetic type por letra;
  - **sans negra + serif cursiva + mono**;
  - transición por círculo;
  - rasgado poligonal;
  - primitivas geométricas animadas;
  - **morph de partículas** (esfera → toro → punto);
  - carrusel cilíndrico 3D;
  - contadores, interruptor y gráfica que se dibuja;
  - barrido en escalera;
  - **metaballs (goo)**;
  - **marquesina en dos sentidos**;
  - logo con un punto que cae y se vuelve signo.
- **Letra:** 3 voces.
  1. Grotesca extranegra y ancha (tipo Archivo Black o Druk Wide), en mayúsculas y con interletra cerrada; héroe a
     ~20–25 % del ancho por letra.
  2. Serif cursiva de revista (tipo Instrument Serif o Fraunces Italic), en minúsculas y con **punto final** («form.»,
     «fluid.»), del mismo tamaño o mayor.
  3. Mono pequeña (tipo JetBrains o IBM Plex Mono) para el HUD, a ~1 % del ancho.
  - **Entradas:**
    - SHAPE: letras dispersas que se alinean;
    - systems / fluid: escritura letra a letra;
    - CLAUDE: estiramiento vertical.
  - **Salida:** fundido a gris.
- **Color y fondo:**
  - solo negro #111, rojo-naranja #E8452C y crema #ECE7DE;
  - en Iteria: cosmos, **neural en vez del rojo**, y blanco con cuadrícula fina en vez del crema (el crema no está en la
    paleta);
  - synapsis como segundo acento.
- **Ritmo y transiciones:**
  - 7 capítulos de ~1,8 s a **120 BPM**: un golpe cada 0,5 s (15 cuadros) y cada cambio cae en golpe;
  - la regla de abajo avanza siempre;
  - transiciones de forma: círculo, rasgado, escalera y colapso.
- **Receta de código:**
  - **Capas:**
    1. fondo del capítulo;
    2. gráfico (partículas, goo, primitivas o cartas);
    3. palabra;
    4. HUD.
  - **HUD:**
    - `fillText` en mono 22 px, blanco .7;
    - escuadras de 36 px;
    - regla: una marca cada 24 px (14 px cada 120);
    - progreso = t / DUR en neural, 3 px.
  - **Círculo que llena:** radio de 12 a 1300 con easeInCubic en 8 cuadros.
  - **SHAPE por letra:**
    - cada letra empieza con rotación ±25°·R(i), escala 0,4–1,3 y desplazamiento ±60 px;
    - termina en su sitio con `eb` en 9 cuadros, con 1 cuadro de desfase.
  - **Rasgado:**
    - polígono de 10–14 vértices en zigzag (y = base ± 120·R(k));
    - se desplaza de 0 a 260 px en diagonal con easeOutCubic en 8 cuadros;
    - recorta la palabra en dos mitades que se separan.
  - **Partículas:** ver el pseudocódigo. La rotación Y va a 0,6 rad/s y el morph M de 0 a 1 tarda 30 cuadros con
    easeInOutCubic.
  - **Goo:**
    - círculos en un lienzo aparte;
    - `ctx.filter = "url(#goo)"`, con un filtro SVG de `feGaussianBlur` 16 + `feColorMatrix`
      `0 0 0 24 -10` en alfa;
    - si el `url()` no funciona en el render, umbral manual con `getImageData`.
  - **Cilindro de cartas:** igual que el carrusel 3D existente, pero con `rotateY(i·36° + giro)` y `translateZ(R)`; la
    cámara se acerca con `translateZ`.
  - **Marquesina:** fila k: offset = (k par ? 1 : −1)·v·t mod (ancho de «MOTION • »), con v = 220 px/s. Se alternan
    bandas cosmos y neural.
  - **Punto que cae:** y de −200 a la línea base con `eb` en 10 cuadros; al tocar, la palabra se aplasta (escala y de
    1 a 0,94 y vuelve).
  - **API:** Canvas 2D + filtro SVG (goo) + CSS 3D (cartas).

```js
const N = 1200, ESF = [], TOR = [];                       // misma partícula i en las dos formas
for (let i = 0; i < N; i++) {
  const y = 1 - 2 * (i + .5) / N, r = Math.sqrt(1 - y * y), a = i * 2.39996;      // esfera de Fibonacci
  ESF.push([Math.cos(a) * r, y, Math.sin(a) * r]);
  const u = (i % 60) / 60 * 2 * Math.PI, v = Math.floor(i / 60) / 20 * 2 * Math.PI, w = .75 * (1 + .38 * Math.cos(v));
  TOR.push([w * Math.cos(u), .285 * Math.sin(v), w * Math.sin(u)]);               // toro
}
function particulas(ctx, t, m, colapso, cx, cy, S, col = "#00E5CB") {
  const cs = Math.cos(t * .6), sn = Math.sin(t * .6), k0 = 1 - eio(colapso); ctx.fillStyle = col;
  for (let i = 0; i < N; i++) {
    let [x, y, z] = ESF[i].map((a, j) => lerp(a, TOR[i][j], eio(m)) * k0);
    [x, z] = [x * cs - z * sn, x * sn + z * cs]; [y, z] = [y * .94 - z * .34, y * .34 + z * .94];  // giro Y + inclinación X
    const p = 3 / (3 + z); ctx.globalAlpha = lerp(.25, .95, (1 - z) / 2);
    ctx.fillRect(cx + x * S * p, cy + y * S * p, 2.4 * p, 2.4 * p);
  }
  ctx.globalAlpha = 1;
}
```

- **Qué necesitaría de afuera:** fuentes OFL: una serif cursiva (Instrument Serif), una mono (JetBrains Mono) y una sans
  extranegra (Archivo Black, o SF Pro Heavy si ya está). Nada más.
- **¿Ya lo tenemos?:**
  - parcial: el carrusel 3D de tarjetas, el odómetro, el contador que golpea + barras, la matriz de puntos
    (`iteria-v09` `E.puntos`) y el checklist;
  - el HUD de visor, el morph de partículas, el goo, la marquesina, el rasgado y el círculo que llena: no.
- **Dificultad 4** (completo; cada pieza 2–3) **· Utilidad 5:**
  - es un **sistema visual propio** para Iteria: «AGENTE 01/07 · RESPONDE», «02/07 · AGENDA», «03/07 · COBRA»…;
  - mezcla las dos letras que le gustan y no se ve plantilla de IA.

---

### 974114594426581619 · Rueda vertical de tarjetas de portafolio (Noteform) (5,3 s, 720×1280 vertical, 30 fps, bucle)

- **Qué pasa:**
  - **0 s.** 7 u 8 tarjetas horizontales (~16:10) en **arco vertical** sobre gris claro (#E4E5E7, con una franja más
    clara abajo que hace de piso).
    - **Las tarjetas son radios de una rueda con el pivote fuera de cuadro, a la izquierda:** las de los extremos están
      más giradas y más a la izquierda, y las del centro de frente y más a la derecha.
    - Cada tarjeta tapa en parte a la de arriba.
    - Hay algo de perspectiva: las tarjetas se ven un poco trapezoidales.
  - **Contenido:**
    - roja: «Noteform» gigante cortado por el borde, o un «4»;
    - negra: «DISCOVER / DIRECTION / DESIGN / DELIVERY», o «METRICS» con una foto B/N de una persona y una **barra roja
      sobre los ojos**;
    - blanca: «OPPORTUNITY / GAP» con la foto de una puerta.
  - **0,44–1,33 s.** La rueda gira: todo baja ~1 tarjeta y entra por arriba la roja «4».
  - **1,77–3,98 s.** Casi quieta.
  - **4,42–4,86 s.** Vuelve a subir a la posición de inicio (bucle).
- **Técnicas clave:**
  - **carrusel en rueda** (pivote fuera de cuadro) con vista oblicua;
  - superposición por profundidad;
  - tarjetas editoriales de interfaz;
  - foto B/N recortada con una barra de color como acento.
- **Letra:**
  - grotesca (tipo Neue Haas o Helvetica Now) en mayúsculas apretadas, blanca sobre negro;
  - «Noteform» en sans media gigante, cortada por el borde de la tarjeta;
  - las letras no tienen animación propia.
- **Color y fondo:**
  - rojo #E8392B, negro, blanco y gris claro;
  - en Iteria: neural (o el rojo #FF2B3A del PLAYBOOK) + cosmos + blanco, sobre blanco con cuadrícula fina.
- **Ritmo y transiciones:** un paso de 1 tarjeta en ~0,9 s (easeInOut), ~2,5 s quieta y vuelta en ~0,6 s.
- **Receta de código** (CSS 3D):
  - **Rueda:**
    - contenedor con `perspective(2200px) rotateY(16deg) rotateX(-6deg)` para la vista oblicua;
    - tarjeta i (760×470) con
      `translate(PIV) rotate(a_i) translate(R, 0) translate(-50%, -50%)`, donde a_i = (i − n/2)·13° + giro,
      PIV = (−420, 960) y R = 1120;
    - `zIndex = i`: la de abajo tapa a la de arriba.
  - **Giro:** +13° con easeInOutCubic en 27 cuadros (desde 0,45 s), quieta, y −13° con easeInOutCubic en 18 cuadros
    (desde 4,0 s).
  - **Profundidad:** `brightness(1 − |a|/120)` y una sombra de 0 20 50 rgba(0,0,0,.25).
  - **API:** CSS 3D (DOM). En Canvas 2D se puede hacer sin perspectiva, con `rotate` alrededor del pivote, y se ve casi
    igual.

```js
const PIV = {x: -420, y: 960}, R = 1120, PASO = 13;
function ruedaTarjetas(t, {t0, rueda, tarjetas}) {
  const u = t - t0, giro = PASO * (eio((u - .45) / .9) - eio((u - 4.0) / .6));      // baja 1, quieta, vuelve
  rueda.style.transform = "perspective(2200px) rotateY(16deg) rotateX(-6deg)";
  tarjetas.forEach((el, i) => {
    const a = (i - tarjetas.length / 2) * PASO + giro;
    el.style.transform = `translate(${PIV.x}px, ${PIV.y}px) rotate(${a}deg) translate(${R}px, 0) translate(-50%, -50%)`;
    el.style.zIndex = i; el.style.filter = `brightness(${1 - Math.abs(a) / 120})`;
  });
}
```

- **Qué necesitaría de afuera:** el contenido de las tarjetas (capturas de chat, CRM y reportes, o fotos B/N recortadas
  de MATERIAL) y el logo.
- **¿Ya lo tenemos?:** muy parecido: el «carrusel 3D de tarjetas» (eje Y, horizontal) y el túnel. Esta versión vertical
  en rueda es una variante de parámetros, no una receta nueva.
- **Dificultad 2 · Utilidad 4:** «Todo lo que hace el agente» o los casos y reportes pasando rápido. Aprovecha bien el
  formato vertical.

---

## Patrones del lote

- **El fondo cambia de color entero, en seco, cada 0,5–1 s** (72761, 517562, 925700, 968273). Lo que da continuidad no
  es el fundido sino que el elemento sigue en la misma posición o se transforma.
- **Transiciones de forma en vez de cortes:** el cursor se vuelve destello, la píldora un ícono, el «…» una flecha, la
  mascota el logo, el punto rojo el punto final y la esfera de partículas un toro y luego un punto. Un objeto **se vuelve**
  el siguiente.
- **Tipografía de 2–3 voces:** sans pesada + serif cursiva (+ mono técnica) en 968273, 933934 y 911838. Confirma lo que
  él ya pidió (06 §4.1): la serif cursiva es la palabra con emoción.
- **El vidrio que se ve caro es oscuro y tiene borde de luz:** rim light con degradado (cónico o lineal) + halo con
  `lighter`/`shadowBlur` (590182, 704250, 778911). El vidrio claro solo funciona sobre degradado pastel (937452).
- **La cámara recorre la interfaz:** zoom a la píldora, paneo que sigue al cursor, empujón al ícono, dolly que retrocede
  en la lista (778911, 72761, 925700, 937452). Nunca se muestra una interfaz quieta.
- **3D real y simple con CSS:** tarjeta que gira, filas que llegan desde la cámara, rueda y cilindro de cartas
  (463800, 937452, 974114, 968273). Son planos con `rotateX/Y` + `translateZ`; nada de modelos.
- **Bucles cortos y métrica musical:** 120 BPM = un golpe cada 15 cuadros; ciclos de 4–5 s (704250, 590182, 974114,
  463800). Se pueden poner capítulos al compás de su música.
- **La persona rompe el marco:** la cabeza sale del círculo o de la tarjeta (463800) y el texto vive en el espacio libre
  junto a ella (933934). Con nuestro mate MODNet sale casi gratis.

## Top 5 para construir primero como componentes reutilizables

1. **`listaVidrio3D(t, {t0, panel, filas: [{avatar, nombre, rol, estado}], tema: "claro" | "oscuro", stagger = 0.36, cam = {ry: [-38, -8], rx: [14, 4], rz: [-6, -2], z: [620, 0]}})`**
   - **De:** 937452.
   - **Cómo:** CSS 3D; filas que aterrizan desde la cámara en 14 cuadros con easeOutCubic.
   - **Uso:** CRM, leads del día, agentes con rol y contactos que respondió el bot.
2. **`enjambreIconos(ctx, t, {t0, cx, cy, iconos: [Path2D | img], textos: ["Cualquier canal", "Cualquier hora"], final: "escribiendo" | "enviar"})`**
   + **`iconoVidrio(ctx, x, y, s, glifo, t, al)`**
   - **De:** 704250.
   - **Cómo:** explosión → colapso → «…» → «↑» en un ciclo de 4,9 s.
   - **Uso:** «todos tus canales en un solo agente». `iconoVidrio` además sirve suelto en cualquier escena.
3. **`tipoProducto(ctx, t, {golpes: [{t, txt, fondo, estilo: "degradado" | "glow" | "frase" | "tecleo", acento: []}]})`**
   - **De:** 72761 (+ los bloques de 517562).
   - **Cómo:** por dentro usa `palabraGlow(ctx, txt, x, y, px, col, glow)` y
     `tecleoGrande(ctx, t, {txt, t0, cps = 14, px, y, acento})`, con cámara que sigue al cursor y cursor que se
     transforma en destello.
   - **Uso:** ganchos y CTA de 1–2 s.
4. **`tarjetaPersona(t, {personas: [{color, fondo, nombre: [a, b], recorte, objetos, chips}], dur = 2.1, giro = 28})`**
   - **De:** 463800.
   - **Cómo:** giro en Y con cambio de contenido y color, persona que sale del círculo y chips con desfase de 0,35 s.
   - **Uso:** «el agente de la clínica / la inmobiliaria / el restaurante».
5. **`marcoHUD(ctx, t, {seccion, total, titulo, bpm = 120, acento = "#00E5CB"})`**
   + **`verbo(ctx, t, {t0, txt, voz: "sans" | "serif", entrada: "letras" | "escribe" | "rasga" | "circulo"})`**
   - **De:** 968273.
   - **Cómo:** el visor técnico fijo con capítulos «01/07» y las 3 voces de letra.
   - **Extras opcionales:** `particulas(ctx, t, m, colapso, cx, cy, S)` y `goo(ctx, blobs)`.
   - **Uso:** series tipo «7 cosas que hace tu agente», con un look propio y nada de plantilla de IA.

**Siguientes en la fila:**
- `pildoraInput` (778911): CTA «Activar agente»;
- `ruedaTarjetas` (974114);
- `carpetaVidrio` (590182);
- `pildora3D` con rodillo (925700);
- `aurora` + `lineaEditorial` (933934). Esta es casi gratis y conviene meterla ya en el motor.

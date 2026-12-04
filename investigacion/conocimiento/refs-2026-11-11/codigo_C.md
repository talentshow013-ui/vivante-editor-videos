# Análisis técnico · lote «PURO CÓDIGO» C (14 videos)

> **Fuente:** hojas de `hojas_codigo/<id>.jpg`, con 1 cuadro cada 0,5–2 s.
>
> **Cuadros densos:** se pidieron para 5 videos:
> - `1007961960381619778_n32`: 0,53 s;
> - `333759022407379108_n48`: 0,83 s;
> - `333759022407379112_n48`: 0,61 s;
> - `1093741459784944914_n24`: 0,6 s;
> - `1132373900083525385_n48`: 0,95 s.
>
> **Cómo leer los tiempos:**
> - Los momentos (en segundos) son los que se VEN.
> - Las duraciones en cuadros y las curvas de easing son una **propuesta para nuestro motor (30 fps)**: con estas hojas no se puede medir una curva. Lo que sí se midió dice «(medido)».
> - Las medidas en px son para 1080×1920.
>
> **Pseudocódigo:** usa los helpers del motor: `cl`, `lerp`, `eo` (easeOutCubic), `eio` (easeInOutCubic), `eb` (easeOutBack 1,70158) y `R` (hash determinista).
>
> **Colores:** al construir, todos se pasan a los 5 de Iteria: #000000, cosmos #0A0A1A, neural #00E5CB, synapsis #7B5EA7 y blanco.

---

### 1007961960381619778 · «Tablero de agente en vidrio azul» (17,1 s · 740×1260; en realidad son 3 paneles 16:9 apilados)

- **Qué pasa:** es un *showreel* con 3 paneles horizontales que pasan mini-clips en bucle de unos 4–6 s cada uno.
  - **Camino de tarjetas** (panel superior, 0–10,2 s):
    - tarjetas de vidrio oscuro con un número gigante translúcido a la izquierda: «1 AI Agent» (0 s), «2 App Building» (2,1 s), «3 Automate» (4,3 s), «4 Find Problem» (5,9 s) y «5 Find Client» (8,0 s);
    - las une una línea discontinua ondulada, y la cámara viaja de una tarjeta a la siguiente;
    - la tarjeta enfocada está nítida y con borde azul encendido; las demás se ven desenfocadas y más oscuras;
    - **9,6–10,2 s:** zoom out, y se ven las 5 tarjetas en zigzag (2 columnas) unidas por el camino.
  - **Problema/Solución** (10,7–12,8 s): baldosa vertical de vidrio con ícono dorado y el rótulo «Problem». A los 11,8 s entra «Solution» a la derecha y el par se re-centra.
  - **Contador en manos** (panel medio, 0–1,6 s y 16,1–16,6 s):
    - manos 3D azules sostienen un rombo de vidrio dentro de un anillo fino;
    - la cifra sube de forma continua: «$10727 → $15000» (medido: unos 2.700/s);
    - **2,1–3,2 s:** la misma toma en naranja, con el rombo encendido y un ícono de chispa.
  - **Arco de íconos + contador** (3,7–6,4 s y 13,4–16,6 s):
    - 6 íconos circulares de vidrio en semicírculo, con rayitas que apuntan al centro;
    - abajo, una cifra que sube: «$7138 → $8899» y «$7220 → $8706»;
    - la cifra se cambia por «Every single month» (6,4 s y 16,1 s).
  - **Píldora + baldosas** (7,0–11,8 s):
    - la píldora «The Hardest part is» entra desenfocada, se enfoca (7,0 → 7,5 s) y se queda;
    - a los 10,2 s se desenfoca y sube;
    - debajo aparecen 4 baldosas con «?», persona, lupa y flecha circular.
  - **Carrusel de baldosas altas** (12,3–16,6 s): «What do You Build», «Who do you Build it for», «How to find paying Client» y «How do you make it recurring». Entran por la derecha, una cada ~0,5 s, y la fila se corre a la izquierda.
  - **«You Needed»** (panel inferior, 0–6,4 s):
    - «You» aparece y luego «Needed» (0,5 s);
    - baldosas con íconos de bombillo, personas, documento y dinero en mano, unidas por una línea discontinua curva;
    - la cámara sigue la línea, y cada ícono aparece cuando la línea llega a él;
    - a los 5,9 s se ve la cadena completa.
  - **Búsqueda + lista que empuja** (6,4–11,2 s):
    - barra «How to find clients» con lupa;
    - luego entran «How to close deal» y «How to package software»;
    - cada ítem nuevo entra abajo y empuja los anteriores hacia arriba, que se van apagando.
  - **Silueta en monitores** (11,2–16 s): render en duotono azul con el título «MOST TRADERS THINK». Sobre los monitores aparecen íconos y rótulos («Strategy problem», «Math problem»).
- **Técnicas clave:**
  - glassmorfismo oscuro con *rim light* azul;
  - cámara 2D que viaja por un «mundo» más grande que la pantalla;
  - profundidad de campo falsa (desenfoque según la distancia al foco);
  - línea discontinua que avanza y se dibuja;
  - contador que sube;
  - íconos en arco con stagger;
  - texto que pasa de desenfocado a nítido;
  - lista apilada que empuja;
  - carrusel horizontal.
  - Las manos, el rombo y la silueta son render 3D: no son código.
- **Letra:**
  - **Familia:** sans geométrica tipo Inter o SF Pro.
  - **Títulos de tarjeta:** SemiBold, unos 44 px.
  - **Número de fondo:** Heavy de unos 300 px, con alfa 0,06 y contorno de 1,5 px al 15 %.
  - **Cifras:** Bold de unos 120 px, con gradiente vertical de blanco a azul hielo y resplandor azul.
  - **«MOST TRADERS THINK»:** condensada Bold en mayúsculas, gris azulado.
  - **Entradas:** de desenfocado a nítido. **Salidas:** desenfoque mientras sube.
- **Color y fondo:**
  - azul marino casi negro (#06101f → #0d2238) con viñeta;
  - niebla azul difusa que deriva;
  - acento azul eléctrico (#3a8dff) en bordes y brillos, más blanco.
  - Para Iteria: cosmos + neural.
- **Ritmo y transiciones:**
  - cada clip dura ~2 s por tarjeta: la cámara viaja ~0,5 s y se queda ~1,5 s;
  - entre clips hay corte seco o fundido a oscuro (6,96 s, panel medio vacío);
  - siempre se mueve algo: el camino marcha y la niebla deriva.
- **Receta de código:**
  - **Capas en orden:**
    1. fondo radial (#0A0A1A con centro #10203a);
    2. niebla: 3 radiales grandes con alfa 0,15 que derivan;
    3. mundo con cámara: el camino (Path2D) y las tarjetas;
    4. el texto fijo de pantalla, como «You Needed».
  - **Cámara:**
    - centro = interpolación entre las paradas;
    - viaje de 15 cuadros con `eio`;
    - quieta 45 cuadros;
    - el zoom out final pasa la escala de 1 a 0,38 en 18 cuadros con `eio`.
  - **Tarjeta:**
    - `roundRect` de 760×260, r = 28, relleno rgba(16,30,52,.6);
    - gradiente de brillo diagonal de blanco 0,12 a 0;
    - borde de 2 px: rgba(255,255,255,.12) en las inactivas; en la enfocada, rgba(90,170,255,α) con `shadowBlur` 30;
    - la α del borde sube de 0 a 1 en 8 cuadros con `eo` cuando la cámara llega.
  - **Profundidad de campo:** `ctx.filter = blur(min(8, d·6)px)` y alfa 1 − min(0,6; d·0,4), con d = distancia al centro / 600.
  - **Camino:** `setLineDash([16,12])` y `lineDashOffset = −t·40`, para que marche. Al dibujarse, avanza recortando con `clip` por x, o con un *dash* [L·p, L].
  - **Contador:** `valor = lerp(a, b, eio(u))` en 1,6 s; números tabulares (`font-variant-numeric` no existe en Canvas: usar ancho fijo por dígito).
  - **Arco de íconos:**
    - ángulos de 200° a 340°, R = 300;
    - entrada: escala de 0,6 a 1 con `eb`, 9 cuadros, stagger de 2 cuadros;
    - cada rayita (40 px) se dibuja en 6 cuadros.
  - **Lista que empuja:**
    - y_i = base − (n−1−i)·72;
    - opacidades [1; 0,45; 0,2];
    - el ítem nuevo entra desde y + 40 con desenfoque de 8 a 0, en 9 cuadros con `eo`.
  - **API:** Canvas 2D (`filter` blur, `roundRect`, `setLineDash`, `shadowBlur`).

  ```js
  function caminoTarjetas(ctx, t, {tarjetas, paradas, camino}) {           // paradas[0] = 0
    const i = paradas.findLastIndex(p => t >= p), u = eio((t - paradas[i]) / 0.5);
    const a = tarjetas[Math.max(0, i - 1)], b = tarjetas[i];
    const cx = lerp(a.x, b.x, u), cy = lerp(a.y, b.y, u);                   // cámara
    ctx.save(); ctx.translate(540 - cx, 960 - cy);
    ctx.setLineDash([16, 12]); ctx.lineDashOffset = -t * 40;
    ctx.strokeStyle = "rgba(160,190,230,.45)"; ctx.lineWidth = 3; ctx.stroke(camino); ctx.setLineDash([]);
    tarjetas.forEach((c, k) => { const d = Math.hypot(c.x - cx, c.y - cy) / 600;
      ctx.filter = `blur(${Math.min(8, d * 6).toFixed(1)}px)`; ctx.globalAlpha = 1 - Math.min(.6, d * .4);
      tarjetaVidrio(ctx, c, k === i ? eo((t - paradas[i] - .35) / .25) : 0); });   // 3.er arg = brillo del borde
    ctx.restore(); ctx.filter = "none"; ctx.globalAlpha = 1;
  }
  ```
- **Qué necesitaría de afuera:** íconos de línea (Lucide, licencia ISC, o SF Symbols dibujados). Las manos, el rombo y la silueta serían imágenes: mejor cambiarlos por un objeto recortado en B/N.
- **¿Ya lo tenemos?:** en parte:
  - `vidrio()` de `componentes/efectos_extra.js` (la tarjeta);
  - el odómetro (contador);
  - «Ruta A → B con un orbe» (iteria-v08, el camino).
  - El **camino de tarjetas con cámara y profundidad de campo** y la **lista que empuja** no existen.
- **Dificultad 3 · Utilidad 5.** Son los pasos del agente: «1 Llega el WhatsApp → 2 Consulta el CRM → 3 Agenda → 4 Cobra → 5 Hace seguimiento».

---

### 1023302346607135756 · «Malla de degradado + destello tipo Gemini» (14,0 s · horizontal 736×414)

- **Qué pasa:**
  - **0–6 s:** fondo de malla de degradado en movimiento continuo. Son formas curvas gigantes, como círculos enormes de bordes suaves. Los tonos pasan de azul y cian (0–2 s) a verde y lima (3–5 s) y luego a amarillo y crema (6 s).
  - **6,98 s:** un círculo blanco enorme entra por la derecha y cubre todo (wipe circular).
  - **7,98 s:** fondo gris muy claro (#eef0f2) con una estrella de 4 puntas multicolor (azul, rojo, amarillo y verde) pequeña al centro. Cambia de ángulo entre 7,98 y 8,98 s, así que rota.
  - **8,98 s:** la malla vuelve a entrar desde abajo, con una curva verde y azul en el borde inferior.
  - **9,98–13 s:** la estrella, ahora blanca, sigue sobre la malla, que fluye.
- **Técnicas clave:** malla de degradado animada (blobs), wipe circular, destello de 4 puntas con gradiente cónico y rotación lenta.
- **Letra:** ninguna.
- **Color y fondo:**
  - azul #1e8be0, cian #8fe3f0, verde #3ccf6e, lima #b6f03a, amarillo #f2ef6a y blanco;
  - para Iteria: una malla oscura (cosmos con manchas de synapsis y neural) o una clara (blanco con neural al 30 %).
- **Ritmo y transiciones:** el color cambia lento (~2 s por paleta). Hay un solo evento: el wipe a blanco a los 7 s y el regreso de la malla.
- **Receta de código:**
  - **Capas en orden:**
    1. color base;
    2. 5–6 blobs en un lienzo aparte de **270×480** (1/4), escalado a 1080×1920 con suavizado: el desenfoque sale gratis y el render es barato;
    3. wipe;
    4. destello.
  - **Blob:**
    - `radialGradient` del color al mismo color con alfa 0 (nunca «transparent», que ensucia el borde de gris);
    - el centro sigue una trayectoria de Lissajous: x = cx + A·sin(ω·t + φ), con ω de 0,2 a 0,35 rad/s;
    - se alterna `source-over` y `screen`.
  - **Wipe:** círculo blanco con centro en (1,4W; 0,5H) y radio de 0 a 1,6W, en 15 cuadros con easeInCubic.
  - **Destello:**
    - escala de 0 a 1 con `eb`, 12 cuadros;
    - rota 15°/s;
    - relleno con `createConicGradient` de 4 colores;
    - al volver la malla, el relleno pasa a blanco (fundido de 10 cuadros).
  - **API:** Canvas 2D. La alternativa es un *shader* de WebGL con ruido deformado, más suave pero innecesario.

  ```js
  const OFF = Object.assign(document.createElement("canvas"), {width: 270, height: 480}), g = OFF.getContext("2d");
  function mallaDegradado(ctx, t, {colores, base = "#0A0A1A", n = 6, vel = .25}) {     // colores en #rrggbb
    g.globalCompositeOperation = "source-over"; g.fillStyle = base; g.fillRect(0, 0, 270, 480);
    for (let i = 0; i < n; i++) {
      const x = 135 + 150 * Math.sin(t * vel * (1 + i * .13) + i * 1.7), y = 240 + 260 * Math.cos(t * vel * (.8 + i * .11) + i * 2.3);
      const r = 170 + 60 * Math.sin(t * vel + i), c = colores[i % colores.length], gr = g.createRadialGradient(x, y, 0, x, y, r);
      gr.addColorStop(0, c + "ff"); gr.addColorStop(1, c + "00");
      g.globalCompositeOperation = i % 2 ? "screen" : "source-over"; g.fillStyle = gr; g.fillRect(0, 0, 270, 480); }
    ctx.imageSmoothingQuality = "high"; ctx.drawImage(OFF, 0, 0, 1080, 1920);
  }
  function destello4(ctx, x, y, s, rot, fill) { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.beginPath();
    for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2, b = a + Math.PI / 2;
      ctx.lineTo(Math.cos(a) * s, Math.sin(a) * s); ctx.quadraticCurveTo(0, 0, Math.cos(b) * s, Math.sin(b) * s); }
    ctx.closePath(); ctx.fillStyle = fill; ctx.fill(); ctx.restore(); }
  ```
- **Qué necesitaría de afuera:** nada. En lugar de la estrella va el isotipo de Iteria.
- **¿Ya lo tenemos?:** no. Hay `orbe()` y fondos de degradado fijos, pero no una malla animada.
- **Dificultad 2 · Utilidad 2.** La malla de degradado es el cliché de «estética IA» que él castiga. Sirve solo como fondo de apoyo detrás de otra cosa: oscura, con synapsis y neural, nunca como protagonista.

---

### 1093741459784944914 · «Stickers sobre titular gigante» (14,5 s · vertical 720×1280)

- **Qué pasa** (cuadros densos de 0,6 s):
  - **0,0 s:** píldora blanca grande «We Build», con texto negro, al centro (~60 % del ancho).
  - **0,0 → 0,6 s:** la píldora se encoge (escala ~1 → 0,36) y sube hasta y ≈ 37 %.
  - **1,2 s:** ya está «Social / Media», blanco, en 2 líneas. No se ve cómo entra: aparece entre 0,6 y 1,2 s.
  - **Stickers:**
    - **1,2 s:** «BRANDS» (píldora lima con texto negro, −15°) encima de la «S»;
    - **2,4 s:** «CAMPAIGNS» (píldora negra con texto blanco, −12°) entre las dos líneas y «CONTENT» (lima, −10°) a la izquierda de «Media»;
    - **3,0 s:** «PERFORMANCE» (lima, −8°) abajo a la derecha.
  - **3,0–9,7 s:** los stickers se **mecen**. Su ángulo cambia entre cuadros: PERFORMANCE va de −5° a −18° y BRANDS de −10° a −20°.
  - **5,4 s:** «EVERYTHING YOUR BRAND NEEDS» aparece por palabras (5,45 s «… YOUR BRAND»; 6,06 s completa).
  - **6,06–9,1 s:** una flecha → se dibuja de izquierda a derecha y se borra desde la izquierda, en bucle: completa a los 6,06 s, mitad derecha a los 6,66 s, corta a los 7,27 s, nada a los 7,87 s y completa otra vez a los 8,48 s. El ciclo dura ~2,4 s (medido).
  - **9,7 → 10,3 s:** **implosión**. El bloque se encoge hacia el centro (escala ~0,35) y los stickers salen disparados como rayitas lima y negras. A los 10,9 s quedan puntitos.
  - **11,5 s:** el logo «EXAR DIGITAL» entra rotado ~+15°; a los 12,1 s está asentado en 0°.
  - **12,7 s:** el email aparece en gris (fundido); a los 13,3 s se ve blanco y con el teléfono debajo.
- **Técnicas clave:**
  - kinetic type con **stickers** (pegatinas rotadas que tapan parte del titular);
  - *wiggle* continuo;
  - reposicionamiento con escala (la píldora que «se va a su sitio»);
  - escritura por palabras;
  - **flecha que se dibuja y se borra** en bucle;
  - implosión con partículas;
  - logo que se asienta girando.
- **Letra:**
  - **Titular:** sans geométrica Black (tipo Montserrat Black) de ~250 px, interlineado ~0,85.
  - **Stickers:** Montserrat Medium en mayúsculas, ~34 px.
  - **«We Build»:** SemiBold de ~120 px al inicio y ~44 px al final.
  - **Línea chica:** mayúsculas de 18 px con tracking +1.
- **Color y fondo:** granate oscuro plano (#520000), blanco, lima (#C8F542) y negro. Para Iteria: fondo cosmos, titular blanco y stickers en neural, synapsis y blanco.
- **Ritmo y transiciones:**
  - un elemento nuevo cada ~0,6 s en los primeros 3 s;
  - luego un *hold vivo* de 6 s (*wiggle* y flecha);
  - salida en 0,6 s y cierre con el logo.
- **Receta de código:**
  - **Capas en orden:**
    1. fondo;
    2. titular;
    3. stickers (sin sombra visible);
    4. píldora;
    5. línea chica y flecha;
    6. partículas de salida.
  - **Píldora:** escala de 1 a 0,36 e y de 0,5H a 0,37H, en 18 cuadros con `eio`.
  - **Titular** (no se vio la entrada; propuesta): cada línea con escala de 1,15 a 1 y opacidad, 8 cuadros con `eo` y stagger de 4.
  - **Sticker:**
    - entra con escala 0 → 1 (`eb`, el sobrepaso llega a ~1,1) en 10 cuadros, girando desde rot0 − 25°;
    - stagger de 9–18 cuadros;
    - *wiggle*: rot = rot0 + 5°·sin(2π·t/2,2 + φ) e y += 3·sin(…).
  - **Flecha:** ciclo de 72 cuadros: se dibuja en los cuadros 0–32 y se borra desde el inicio en los cuadros 36–68.
  - **Implosión:**
    - el grupo escala de 1 a 0,3 en 12 cuadros con easeInCubic;
    - cada sticker sale por su vector desde el centro, 600 px;
    - se aplasta en rayita (scaleX de 1 a 0,15 en la dirección del movimiento);
    - su alfa baja de 1 a 0 en 15 cuadros.
  - **Logo:** rotación de 15° a 0°, escala de 1,2 a 1 y alfa de 0 a 1, en 14 cuadros con `eo`.
  - **API:** Canvas 2D.

  ```js
  function sticker(ctx, t, {x, y, txt, rot, t0, fondo = "#00E5CB", tinta = "#0A0A1A", fs = 34}) {
    const u = (t - t0) / .33; if (u < 0) return;
    const s = eb(u), wig = 5 * Math.sin(t * 2.86 + x * .01), r = (rot - 25 * (1 - cl(u)) + wig) * Math.PI / 180;
    ctx.save(); ctx.translate(x, y); ctx.rotate(r); ctx.scale(s, s);
    ctx.font = `600 ${fs}px Montserrat`; const w = ctx.measureText(txt).width + fs * 1.1, h = fs * 1.5;
    ctx.fillStyle = fondo; ctx.beginPath(); ctx.roundRect(-w / 2, -h / 2, w, h, h / 2); ctx.fill();
    ctx.fillStyle = tinta; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(txt, 0, 2); ctx.restore();
  }
  function flechaBucle(ctx, t, x0, x1, y, per = 2.4) { const u = (t % per) / per, a = eio(cl(u / .45)), b = eio(cl((u - .5) / .45));
    const xa = lerp(x0, x1, b), xb = lerp(x0, x1, a); if (xb - xa < 1) return;
    ctx.strokeStyle = "#fff"; ctx.lineWidth = 3; ctx.lineCap = "round"; ctx.beginPath(); ctx.moveTo(xa, y); ctx.lineTo(xb, y);
    ctx.moveTo(xb - 14, y - 10); ctx.lineTo(xb, y); ctx.lineTo(xb - 14, y + 10); ctx.stroke(); }
  ```
- **Qué necesitaría de afuera:** una sans Black (Montserrat Black con licencia OFL, o SF Pro Heavy si la tenemos). Nada más.
- **¿Ya lo tenemos?:** en parte:
  - `pastilla()` del motor, que es una píldora con texto pero sin rotación ni *wiggle*;
  - `sello()`, que tiene rotación y golpe.
  - El sistema de stickers sobre titular y la flecha en bucle no existen.
- **Dificultad 2 · Utilidad 4.** Titular «Agentes de WhatsApp» con stickers «ventas», «citas», «24/7» y «CRM».

---

### 1102185708838278817 · «Personitas de vidrio: trading como negocio» (18,5 s · vertical, 23,976 fps)

- **Qué pasa:**
  - **0 s:** escena 3D clara: una personita de vidrio (cabeza esférica y cuerpo en cúpula) en un escritorio blanco con monitor, sobre piso reflectante. Subtítulo pequeño arriba: «Most traders fail».
  - **1,0 s:** la cámara se acerca y una tarjeta oscura con una gráfica de línea (UI de trading) entra por la izquierda: «because they treat».
  - **2,0 s:** «trading like a hobby.».
  - **3,1 s:** «A business», con la cámara más abierta.
  - **4,1–6,2 s:** fondo de marino a negro con 3 píldoras de vidrio brillante apiladas (gradiente de blanco a azul eléctrico, con brillo especular). El texto **se teclea** dentro de cada una:
    - a los 4,1 s se lee «St»;
    - a los 5,1 s están «Structure», «Rules» y «Ris…»;
    - a los 6,2 s están las 3: «Structure», «Rules» y «Risk controls».
    - Una personita con corbata asoma abajo al centro.
  - **7,2 s:** degradado de blanco a azul con «Trading» en texto oscuro y una gran cúpula azul abajo (horizonte).
  - **8,2 s:** «same», grande, en azul.
  - **9,2–12,3 s:** las personitas con objetos:
    - con documento: «trades, manage»;
    - con escudo azul: «risk and review»;
    - con lupa sobre una esfera: «performance»;
    - un ojo dentro de una lupa gigante: «like a business owner.».
  - **13,3 s:** sobre negro azulado, «…ou stop» entra deslizándose desde la izquierda y aparece «gambling» en condensada gigante blanca. Tres barras 3D blancas y celestes crecen desde abajo, y una bolita azul rebota encima.
  - **14,4 s:** «gambling» sale con **desenfoque de movimiento horizontal** hacia la izquierda; el subtítulo dice «building consistency.». La bola salta de barra en barra.
  - **15,4 s:** hay 4 barras y la bola está arriba a la derecha.
  - **16,4–17,5 s:** cierre «Share *this post*»: «Share» en condensada pesada azul marino y «this post» en sans cursiva. Entra desde la izquierda con fundido, y una personita de vidrio está a la derecha.
- **Técnicas clave:**
  - personajes de vidrio (render 3D, que en código se finge con gradientes radiales y un borde *fresnel*);
  - píldoras de vidrio brillante con texto tecleado;
  - subtítulo pequeño, frase por frase;
  - barras con falso 3D que crecen;
  - bola con física simple;
  - palabra que sale con desenfoque de movimiento;
  - mezcla de condensada pesada y sans cursiva.
- **Letra:**
  - **Subtítulos:** sans geométrica tipo Montserrat Medium, ~36 px, centrados arriba. Cambian con corte seco.
  - **Palabra clave:** Montserrat Bold azul de ~160 px.
  - **«gambling»:** condensada extra negrita (tipo Anton) de ~250 px.
  - **«Share»:** condensada de ~300 px, más «this post» en Montserrat Italic de ~110 px.
- **Color y fondo:** monocromo azul: blanco azulado #eef2ff, cobalto #2448ff y marino #050a2a. Alterna escenas claras (degradado de blanco a azul) y oscuras.
- **Ritmo y transiciones:** escena o frase cada ~1 s, con cortes secos y movimientos de cámara 3D. La bola rebota cada ~0,5 s (estimado).
- **Receta de código** (lo que se puede hacer sin render):
  - **Capas en orden:**
    1. fondo de degradado lineal;
    2. bokeh o cúpula (`radialGradient`);
    3. personitas y objetos;
    4. barras;
    5. bola;
    6. titular;
    7. subtítulo.
  - **Personita de vidrio:**
    - cabeza = círculo r; cuerpo = semicírculo de radio 1,6r;
    - `radialGradient` con el punto de luz arriba a la izquierda, de blanco 0,95 a azul 0,55 a cobalto 0,85;
    - trazo blanco de 3 px al 70 % como *fresnel*;
    - ojos de 0,07r que parpadean (scaleY de 1 a 0,1 en 3 cuadros, cada ~3 s);
    - respira con escala 1 ± 0,015.
  - **Píldora:**
    - gradiente horizontal #fff → #dfe6ff (55 %) → #2f5bff;
    - elipse blanca al 60 % en la mitad superior como brillo;
    - sombra 0 12px 30px en rgba(20,40,160,.35);
    - entra desde x − 40 en 10 cuadros con `eo`, stagger de 10 cuadros;
    - el texto se teclea a 18 caracteres/s.
  - **Barras:**
    - cara frontal con gradiente blanco → celeste, más un lado de 12 px más oscuro (falso 3D);
    - h_i = H_i·eb((t − t_i)/0,4), stagger de 0,3 s.
  - **Bola:**
    - parábola entre los topes de las barras;
    - se aplasta en el contacto (scaleY 0,75, scaleX 1,25, 3 cuadros).
  - **Salida con desenfoque de movimiento:** 8 copias desplazadas dx = −k·v/8, con alfa 1/8 cada una (Canvas no tiene desenfoque direccional).
  - **API:** Canvas 2D.

  ```js
  function personitaVidrio(ctx, x, y, r, t) {
    const vid = (cx, cy, rr) => { const g = ctx.createRadialGradient(cx - rr * .35, cy - rr * .4, rr * .05, cx, cy, rr);
      g.addColorStop(0, "rgba(255,255,255,.95)"); g.addColorStop(.55, "rgba(140,175,255,.55)"); g.addColorStop(1, "rgba(40,80,230,.85)"); return g; };
    ctx.save(); ctx.translate(x, y); const s = 1 + .015 * Math.sin(t * Math.PI); ctx.scale(s, s);
    ctx.fillStyle = vid(0, r * 2.6, r * 1.6); ctx.beginPath(); ctx.arc(0, r * 2.6, r * 1.6, Math.PI, 0); ctx.fill();   // cuerpo
    ctx.fillStyle = vid(0, 0, r); ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.fill();
    ctx.strokeStyle = "rgba(255,255,255,.7)"; ctx.lineWidth = 3; ctx.stroke();                                       // fresnel
    const bl = (t % 3.2) < .1 ? .1 : 1; ctx.fillStyle = "#0A0A1A";
    [-.28, .28].forEach(d => { ctx.beginPath(); ctx.ellipse(d * r, -.05 * r, .07 * r, .07 * r * bl, 0, 0, 7); ctx.fill(); });
    ctx.restore();
  }
  function bolaBarras(ctx, t, barras, t0, paso = .5) { if (t < t0) return;            // barras: [{x, top}]
    const k = Math.floor((t - t0) / paso), u = ((t - t0) % paso) / paso, n = barras.length - 1;
    const A = barras[Math.min(k, n)], B = barras[Math.min(k + 1, n)], sq = u < .08 ? .75 + .25 * u / .08 : 1;
    const x = lerp(A.x, B.x, u), y = lerp(A.top, B.top, u) - 140 * 4 * u * (1 - u);
    ctx.beginPath(); ctx.ellipse(x, y - 22 * sq, 22 / sq, 22 * sq, 0, 0, 7); ctx.fill(); }
  ```
- **Qué necesitaría de afuera:**
  - las escenas 3D (escritorio, documento, escudo, lupa): imágenes recortadas o íconos;
  - una fuente condensada (Anton o Bebas Neue, ambas OFL) y Montserrat (OFL).
- **¿Ya lo tenemos?:** en parte:
  - «Contador que golpea + barras» (iteria-v08);
  - «Escalera con orbe» (iteria-v07), pariente de la bola que salta;
  - `personita()`, que es un ícono plano, no de vidrio.
  - Las píldoras de vidrio claras no existen: `vidrio()` es oscuro.
- **Dificultad 3 · Utilidad 3.** Las personitas pueden leerse como «mascota», algo que él vetó. Lo útil son las **píldoras tecleadas** («Responde · Agenda · Cobra») y las **barras con la bola que salta** (crecimiento).

---

### 1102185708841668584 · «Cripto: ojo con texto en arco, LOSE y píldoras» (34,5 s · vertical)

- **Qué pasa** (hoja de 1,4 s; las entradas exactas no se ven):
  - **0–1,4 s:** escena oscura azul: personita de vidrio entre cilindros (pilas de monedas 3D) con profundidad de campo y cámara baja.
  - **2,9 s:** «isn't a bad / strategy» en condensada gris gigante, a todo el ancho y en 2 líneas, **detrás** de la cabeza-esfera, que tapa letras.
  - **4,3 s:** lista de tarjetas claras en perspectiva (BNB, ETH, USDT y XRP con precio y %) que sube en diagonal, con las de abajo desenfocadas. Detrás hay letras grandes cortadas («S…», «Statis…»); no se distingue la palabra completa.
  - **5,7 s:** píldora oscura «Right dicision» y un cursor triangular que avanza hacia ella, sobre una onda de luz azul.
  - **7,2–8,6 s:** una esfera de vidrio negra gigante pasa por delante (funciona de wipe). Detrás aparecen letras **rojas 3D «LOSE»**, verticales y deformadas como vistas a través de una lente, con la píldora pequeña en medio.
  - **10,1–11,5 s:** la tarjeta de vidrio «Crypto Statistics», con gráfica, pasa de desenfocada a nítida; hay una esfera azul al lado.
  - **12,9–14,4 s:** la misma tarjeta, pequeña, sobre piso reflectante. Alrededor, **rayos radiales** blancos que parpadean.
  - **15,8 s:** un ojo pequeño en forma de almendra.
  - **17,2–18,7 s:** el ojo crece (iris azul) con **texto en arco**: «managing risk» por arriba y «defending ego» por abajo.
  - **20,1 s:** calendario en perspectiva («Month», «week», «March») y una gráfica quebrada que se dibuja, con «Confrim Prediction».
  - **21,5–24,4 s:** **carrusel vertical** de píldoras de vidrio: «Flexibility» → «Humility» → «Adaptation». La activa está nítida al centro y las otras, desenfocadas arriba y abajo.
  - **25,9 s:** esfera brillante encima de un cono azul (pedestal de luz), con rayos verticales.
  - **27,3 s:** «proving themselves», con copias superpuestas (eco).
  - **28,7–30,1 s:** «start protecting capital» entra deslizándose desde la izquierda.
  - **31,6–33,0 s:** cierre «Share *this post*».
- **Técnicas clave:**
  - render 3D con profundidad de campo (monedas, LOSE);
  - texto detrás de un objeto;
  - lista de tarjetas en perspectiva con desenfoque;
  - cursor que clica;
  - **texto sobre arco**;
  - **ojo que parpadea**;
  - rayos de impacto;
  - gráfica que se dibuja;
  - **carrusel vertical con profundidad de campo**;
  - esfera-lente como wipe;
  - eco de texto.
- **Letra:**
  - **Subtítulos:** sans geométrica (tipo Poppins SemiBold) pequeña, blanca.
  - **Titular:** condensada pesada gris.
  - **Texto en arco:** Poppins Bold de ~70 px, que entra girando sobre el arco (estimado).
- **Color y fondo:** marino #030a24, cobalto #2346e0 y blanco hielo. El único acento es el rojo #e01a2b de «LOSE».
- **Ritmo y transiciones:** escena cada ~1,4 s. Las transiciones son de cámara o de lente: la esfera negra que cruza tapa el corte.
- **Receta de código:**
  - **Texto en arco** (ver código): cada letra se coloca en el ángulo acumulado (ancho/R) y se rota a + π/2. Entra con el ángulo de partida −0,6 rad → 0 en 15 cuadros con `eo`, y alfa por letra con stagger de 0,02 s.
  - **Ojo:**
    - almendra = 2 `quadraticCurveTo`, usada como `clip`;
    - iris con `radialGradient` (neural → cosmos), pupila y brillo blanco;
    - parpadeo: escala Y del clip de 1 a 0,05 y de vuelta a 1, en 6 cuadros;
    - la pupila sigue un punto (lerp).
  - **Carrusel vertical:**
    - f(t) avanza un paso por segundo, con 12 cuadros de `eio`;
    - para cada píldora, d = i − f;
    - y = 960 + d·190, escala 1 − 0,15·|d|, desenfoque 10·|d| px y alfa 1 − 0,4·|d|.
  - **Rayos:** 14 segmentos a ángulos fijos, con radio interior de 260 a 300 y alfa de 1 a 0, en ciclos de 0,5 s.
  - **Esfera-lente:**
    - círculo negro con reflejo;
    - dentro, la escena se redibuja ampliada 1,4× desde el centro de la esfera (`clip` + `drawImage`);
    - cruza la pantalla en 18 cuadros con `eio`.
  - **Lista en perspectiva:** CSS 3D (contenedor con `rotateX(35deg) rotateZ(-20deg)`, `translateY` de −80 px/s y `filter: blur` por profundidad).
  - **API:** Canvas 2D (arco, ojo, carrusel) y CSS 3D (lista).

  ```js
  function textoArco(ctx, txt, cx, cy, R, aC, u, abajo = false) {      // aC: −π/2 arriba, +π/2 abajo; u: 0→1
    ctx.font = "700 64px Poppins"; const L = [...txt], ws = L.map(c => ctx.measureText(c).width), s = abajo ? -1 : 1;
    let a = aC - s * ws.reduce((p, q) => p + q, 0) / R / 2 - (1 - eo(u)) * .6;
    L.forEach((c, i) => { const am = a + s * ws[i] / 2 / R; ctx.save();
      ctx.translate(cx + R * Math.cos(am), cy + R * Math.sin(am)); ctx.rotate(am + s * Math.PI / 2);
      ctx.globalAlpha = cl(u * 3 - i * .08); ctx.textAlign = "center"; ctx.fillText(c, 0, 0); ctx.restore(); a += s * ws[i] / R; });
  }
  function carruselVertical(ctx, t, items, t0, paso = 1, dur = .4) {
    const n = Math.max(0, (t - t0) / paso), k = Math.floor(n), f = k + eio(cl((n - k) * paso / dur));
    items.forEach((txt, i) => { const d = i - f, a = Math.abs(d); if (a > 2) return; ctx.save();
      ctx.filter = `blur(${(a * 10).toFixed(1)}px)`; ctx.globalAlpha = 1 - .4 * a;
      ctx.translate(540, 960 + d * 190); ctx.scale(1 - .15 * a, 1 - .15 * a); pildoraVidrio(ctx, 0, 0, 560, 130, txt); ctx.restore(); });
    ctx.filter = "none"; }
  ```
- **Qué necesitaría de afuera:** el render de monedas y de «LOSE» (o fingir LOSE con texto, gradiente metálico y la lente); los logos de cripto no aplican a Iteria.
- **¿Ya lo tenemos?:** en parte:
  - «lupa» (iteria-v07), base de la esfera-lente;
  - la gráfica que se dibuja (iteria-v07, `E.crash`).
  - El **texto en arco**, el **ojo** y el **carrusel vertical** no existen.
- **Dificultad 4 · Utilidad 3.** El carrusel vertical sirve para las cualidades del agente («rápido · amable · 24/7»). El ojo con texto en arco sirve para «el agente ve todo: chats · pedidos».

---

### 1102185708842189206 · «Pagos sin complicaciones: tarjeta, teléfono y logo 3D» (30,3 s · vertical, 29,97 fps)

- **Qué pasa** (hoja de 1,26 s):
  - **0–1,3 s:** fondo de **esferas gigantes desenfocadas**, azules y blancas (bokeh). Subtítulo blanco pequeño al centro: «Depositing funds» → «shouldn't be so complicated».
  - **2,5 s:** una mano estilizada azul (silueta con gradiente) sostiene 2 tarjetas de crédito 3D en abanico, sobre fondo oscuro.
  - **3,8 s:** 2 íconos de banco (edificio con columnas) con monedas que caen entre ellos.
  - **5,0–6,3 s:** una billetera 3D entra desde la izquierda siguiendo una curva (línea fina de trayectoria) y gira hasta mostrar el broche.
  - **7,6 s:** «any», grande, en azul marino.
  - **8,8 s:** una tarjeta **de canto**, casi una línea: está girando en Y.
  - **10,1–11,4 s:** la tarjeta «Debit card» llena la pantalla de lado y la cámara recorre el chip, el contactless y el número.
  - **12,6 s:** teléfono 3D con la pantalla «Thank you! continue»; la tarjeta asoma por debajo del teléfono.
  - **13,9–15,1 s:** «Payment Done»: check en un círculo con **estallido de puntos y estrellitas**, y botón continue; la cámara se acerca a la pantalla.
  - **16,4–17,7 s:** «No complicated steps» y «No learning curve» sobre el bokeh.
  - **18,9–20,2 s:** UI oscura de trading en perspectiva fuerte (login «Remember me» y velas); la cámara pasa rasante.
  - **21,5 s:** «Because» en blanco dentro de un círculo-lente oscuro con 2 orbes de luz.
  - **22,7 s:** «promises» en el centro de un **estallido de plasma eléctrico** blanco y azul.
  - **24,0–25,2 s:** «it's built on systems», «that feel right from the start.».
  - **26,5–27,8 s:** **logo extruido** («G» azul) que gira en Y y se asienta en un ícono de app de vidrio.
  - **29,0 s:** «upgrade the way you trade».
- **Técnicas clave:**
  - bokeh gigante;
  - objetos 3D renderizados (tarjeta, billetera, teléfono);
  - **tarjeta que gira en Y**;
  - **check con estallido**;
  - UI en perspectiva;
  - **rayos eléctricos**;
  - logo extruido que gira;
  - subtítulos mínimos.
- **Letra:** sans geométrica (tipo Poppins SemiBold) de ~40 px, blanca, que cambia con corte seco. «any» va en Poppins Bold de ~150 px.
- **Color y fondo:** cobalto #2a4fe0, celeste #b7c8ff, blanco y negro azulado.
- **Ritmo y transiciones:** escena cada ~1,2 s, subtítulos de 2–4 palabras y cortes secos. Las transiciones de cámara pasan por los objetos.
- **Receta de código:**
  - **Bokeh:** 4–5 círculos de radio 300–700 con `radialGradient` (blanco → azul → alfa 0), en un lienzo de 1/4 que se escala. Derivan a 10–20 px/s.
  - **Tarjeta** (CSS 3D):
    - div de 856×540 (proporción ISO), border-radius 36;
    - fondo linear-gradient(135deg, #0A0A1A, #7B5EA7) más chip y números dibujados;
    - grosor con 2–3 capas en `translateZ(-2…-6px)`, como `telefono.js`;
    - `rotateY` de −80° a 0° en 18 cuadros con `eb`;
    - brillo: banda blanca al 20 % cuya x = 50 % + 120 %·sin(rotY).
  - **Check con estallido:**
    - el círculo escala de 0 a 1 con `eb` en 9 cuadros;
    - el check se dibuja en 8 cuadros;
    - 12 partículas salen del radio 110 al 270 en 15 cuadros con `eo`, con alfa de 1 a 0.
  - **Rayos:**
    - 10 polilíneas radiales con desplazamiento del punto medio en 5 niveles;
    - la semilla cambia cada 2 cuadros: `floor(t·15)`;
    - trazo blanco de 3 px, `shadowBlur` 30 en neural y `globalCompositeOperation = "lighter"`.
  - **Logo extruido:** 12 copias desplazadas 1 px (de oscuro atrás a claro), con scaleX = cos(θ) para fingir el giro; o capas CSS con `translateZ`.
  - **API:** Canvas 2D y CSS 3D (tarjeta).

  ```js
  function pagoListo(ctx, t, x, y, t0) { const u = t - t0; if (u < 0) return;
    ctx.fillStyle = "#00E5CB"; ctx.beginPath(); ctx.arc(x, y, 90 * eb(u / .3), 0, 7); ctx.fill();
    checkEn(ctx, x - 40, y, 1, "#0A0A1A", eo((u - .15) / .25));          // = check() de efectos_extra pasado a ctx
    for (let i = 0; i < 12; i++) { const a = i / 12 * 2 * Math.PI + R(i) * .3, q = eo((u - .1) / .5), r = 110 + 160 * q;
      ctx.globalAlpha = 1 - q; ctx.beginPath(); ctx.arc(x + r * Math.cos(a), y + r * Math.sin(a), 4 + 6 * R(i + 9), 0, 7); ctx.fill(); }
    ctx.globalAlpha = 1; }
  function rayo(ctx, x0, y0, x1, y1, sem, niv = 5) { let p = [[x0, y0], [x1, y1]];
    for (let n = 0; n < niv; n++) { const q = [p[0]];
      for (let i = 1; i < p.length; i++) { const [ax, ay] = p[i - 1], [bx, by] = p[i], L = Math.hypot(bx - ax, by - ay);
        q.push([(ax + bx) / 2 + (R(sem + i * 7 + n * 31) - .5) * L * .35, (ay + by) / 2 + (R(sem + i * 13 + n * 17) - .5) * L * .35], p[i]); }
      p = q; }
    ctx.beginPath(); p.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.stroke(); }
  ```
- **Qué necesitaría de afuera:** la billetera y la mano (o quitarlas); el ícono de banco; el logo de Iteria. La tarjeta y el teléfono se hacen en código: ya tenemos el iPhone 3D.
- **¿Ya lo tenemos?:** en parte:
  - iPhone 3D (`telefono.js`);
  - `check()`;
  - «Tarjeta que se voltea» (iteria-v07 `#susc`);
  - barrido de luz en el logo.
  - El bokeh, el estallido del check y los rayos eléctricos no existen.
- **Dificultad 3 · Utilidad 4.** Cobros por WhatsApp: «el agente cobra» → tarjeta que gira → iPhone «Pago recibido ✓» con estallido.

---

### 1102185708847908975 · «Sobreanálisis: tarjeta que se deforma y SELL rojo» (30,3 s · vertical)

- **Qué pasa** (hoja de 1,26 s):
  - **0–1,3 s:** tarjeta de vidrio claro «Statistics» (gráfica de área) en perspectiva fuerte, que se endereza hacia el frente: «Over analysis» → «your trading».
  - **2,5 s:** «distorts it»: la tarjeta **se deforma**, con bordes ondulados como una bandera, y un anillo o onda azul enorme cruza el fondo.
  - **3,8 s:** gráfico de velas oscuro en perspectiva rasante, con profundidad de campo y una etiqueta «BUY» flotando: «set setup».
  - **5,1–6,3 s:** etiqueta roja «SELL» (rectángulo con punta) que aparece y **se acerca a cámara**: «into a sell», «long enough.».
  - **7,6 s:** negro con «The same chart».
  - **8,8 s:** «The same levels»; **2 esferas azules entran por esquinas opuestas**.
  - **10,1 s:** personita de vidrio con cara de enojo, aplastada entre 2 esferas grandes: «you analyze».
  - **11,4–13,9 s:** personita pequeña frente a un gráfico desenfocado: «you create», «And suddenly», «your plan».
  - **15,2–16,4 s:** 2 personitas enfrentadas que se desplazan: «You're», «yourself».
  - **17,7–20,2 s:** degradado con «Clarity comes from structure» y «not endless confirmation».
  - **21,5 s:** vuelve la tarjeta «Statistics»: «the best».
  - **22,8 s:** «DEFINE» gigante en **letras de vidrio esmerilado**, detrás de la tarjeta.
  - **24,0 s:** un candado de vidrio aparece encima: «and trust it».
  - **25,3 s:** el bloque baja y sale.
  - **26,5–29,1 s:** cierre «Share *this post*».
- **Técnicas clave:**
  - deformación de tarjeta (*warp* por franjas);
  - gráfico de velas con profundidad de campo;
  - etiqueta con *pop* y acercamiento;
  - esferas que entran por las esquinas (wipe orgánico);
  - texto de vidrio esmerilado;
  - candado.
- **Letra:** sans geométrica SemiBold de ~38 px, blanca, que cambia con corte seco. «DEFINE» va en sans Black con efecto vidrio. «SELL» va en bold itálica blanca.
- **Color y fondo:** azules; el único acento es el rojo de SELL. Escenas oscuras y claras alternadas.
- **Ritmo y transiciones:** ~1,2 s por frase y cortes secos.
- **Receta de código:**
  - **Tarjeta que se deforma:**
    - se dibuja en un lienzo aparte;
    - luego se copia en franjas verticales de 4 px, cada una con desplazamiento dy = A·sin(2π·x/w + 5t);
    - A sube de 0 a 30 y vuelve a 0 en 24 cuadros (`sin(π·u)`).
  - **SELL:**
    - aparece con escala de 0,4 a 1 (`eb`, 9 cuadros);
    - después crece de 1 a 1,6 en 30 cuadros con `eio` (se acerca);
    - la sombra crece de 20 a 60 de desenfoque.
  - **Esferas:** 2 círculos de radio 520 con `radialGradient` (luz arriba a la izquierda: blanco → azul → marino), desde (−r, −r) y (W+r, H+r) hasta su sitio, en 15 cuadros con `eo`.
  - **Texto de vidrio:**
    - recortar al texto con `clip` (`ctx.clip()` sobre la ruta de texto no existe: se usa el texto en un lienzo aparte + `destination-in`);
    - dentro, el fondo con `filter: blur(20px)` y brillo 1,3 + blanco al 25 %;
    - borde de 2 px blanco al 50 %.
  - **API:** Canvas 2D (`drawImage` por franjas, `destination-in`).

  ```js
  function tarjetaOndulada(ctx, img, x, y, w, h, t, amp) {          // img = la tarjeta ya pintada en otro lienzo
    for (let sx = 0; sx < w; sx += 4) {
      const dy = amp * Math.sin(sx / w * Math.PI * 2 + t * 5), k = 1 + amp / h * Math.cos(sx / w * 6 + t * 4);
      ctx.drawImage(img, sx * img.width / w, 0, 4 * img.width / w, img.height, x + sx, y + dy, 4.5, h * k); } }
  // amp = 30 * Math.sin(Math.PI * cl((t - t0) / .8));
  function textoVidrio(ctx, fondo, txt, x, y, fs) { const c = TMP.getContext("2d"); c.clearRect(0, 0, 1080, 1920);
    c.filter = "blur(20px) brightness(1.3)"; c.drawImage(fondo, 0, 0); c.filter = "none";
    c.globalCompositeOperation = "destination-in"; c.font = `900 ${fs}px SFB`; c.textAlign = "center"; c.fillText(txt, x, y);
    c.globalCompositeOperation = "source-over"; ctx.drawImage(TMP, 0, 0);
    ctx.strokeStyle = "rgba(255,255,255,.5)"; ctx.lineWidth = 2; ctx.font = c.font; ctx.textAlign = "center"; ctx.strokeText(txt, x, y); }
  ```
- **Qué necesitaría de afuera:** nada. El gráfico de velas, las esferas y el candado se dibujan en código.
- **¿Ya lo tenemos?:** en parte: `vidrio()`, `sello()` (pariente de SELL) y «Grieta en la pantalla» (otra forma de «se rompe»). La tarjeta ondulada, las esferas por esquinas y el texto de vidrio no existen.
- **Dificultad 3 · Utilidad 2.** Solo el **texto de vidrio esmerilado** detrás de una tarjeta, para la palabra fuerte, y la tarjeta que se deforma («tus datos se distorsionan en Excel»).

---

### 1113092864155046423 · «Interfaz AR que sale de una tarjeta SD» (17,6 s · vertical; contenido solo hasta ~11,7 s, luego negro)

- **Qué pasa:**
  - **0 s:** toma cenital de un escritorio oscuro con una mano que sostiene una tarjeta SD. Flota un **widget de reloj gigante «11:11»** con fecha, estilo pantalla de bloqueo o visionOS.
  - **1,0 s:** aparecen 2 widgets de vidrio («keanu 01» y «keanu 02») con miniaturas, pegados a la mesa.
  - **2,0 s:** plano en primera persona: la mano mete la tarjeta y junto a ella aparece una **barra de progreso turquesa** brillante.
  - **2,9–3,9 s:** una ventana de Finder (íconos, luego lista «Car Clips») flota en el aire, con el reloj arriba.
  - **4,9–10,7 s:** **carrusel curvo de fotos verticales** de autos (tono teal-naranja): 3 visibles, la central de frente y las laterales giradas en Y sobre un cilindro, con borde fino. Gira y muestra fotos nuevas cada ~1 s, mientras la mano «toca» el aire. Debajo, la etiqueta «keanu.visuals».
  - **11,7 s:** la toma vuelve a la pared sin UI y se oscurece.
  - **12,7–17,6 s:** negro (cola muerta del archivo).
- **Técnicas clave:**
  - UI flotante compuesta sobre video real (estilo visionOS);
  - la UI sigue la cámara (seguimiento);
  - **carrusel cilíndrico 3D**;
  - widgets de vidrio;
  - barra de progreso;
  - reloj integrado al video con modo de mezcla.
- **Letra:** el reloj va en SF Pro Display Bold de ~220 px, gris translúcido. Las etiquetas, en SF Pro de ~26 px.
- **Color y fondo:** el del video (cálido, pared de ladrillo); UI en grises translúcidos, con turquesa solo en la barra.
- **Ritmo y transiciones:** cambio de plano cada ~1–2 s; el carrusel avanza un paso por segundo.
- **Receta de código:**
  - **Base:** video de Juan. Si el plano es fijo, la UI se ancla con `translate` y fotogramas clave manuales. Con cámara en mano hace falta seguimiento de 4 puntos, que no es «puro código».
  - **Carrusel** (CSS 3D):
    - el padre lleva `perspective: 1800px`;
    - N = 10 fotos de 300×520, cada una con `rotateY(i·36°) translateZ(R)`, R = 300/(2·tan 18°) ≈ 460;
    - el anillo gira θ en pasos de 36°, con 10 cuadros de `eio` y 20 de pausa;
    - opacidad y desenfoque según el ángulo relativo; `backface-visibility: hidden`.
  - **Reloj:** texto blanco al 70 % con `globalCompositeOperation = "overlay"` sobre el video, para que se integre.
  - **Barra:** píldora con ancho de 0 a 100 % en 30 cuadros con `eio`, gradiente neural y `shadowBlur` 24.
  - **Widgets:** `vidrio()` claro, con `backdrop-filter` en el DOM (como las notificaciones Apple).
  - **API:** CSS 3D para el carrusel y Canvas 2D para el resto.

  ```js
  // HTML: <div style="perspective:1800px"><div id="anillo" style="transform-style:preserve-3d"> + 10 × <img class="foto">
  const N = 10, PASO = 360 / N, RAD = 460;
  fotos.forEach((el, i) => el.style.transform = `translate(-50%,-50%) rotateY(${i * PASO}deg) translateZ(${RAD}px)`);
  function carruselCilindro(t, t0, cada = 1) { const n = Math.max(0, (t - t0) / cada), k = Math.floor(n), f = k + eio(cl((n - k) / .35));
    anillo.style.transform = `translateZ(-${RAD}px) rotateY(${-f * PASO}deg)`;
    fotos.forEach((el, i) => { const a = ((i - f) * PASO % 360 + 540) % 360 - 180;          // ángulo relativo −180..180
      el.style.opacity = Math.abs(a) > 75 ? 0 : 1 - Math.abs(a) / 150; el.style.filter = `blur(${(Math.abs(a) / 18).toFixed(1)}px)`; }); }
  ```
- **Qué necesitaría de afuera:** un video de Juan con el celular o el gesto, y fotos o capturas para el carrusel (chats y casos de clientes).
- **¿Ya lo tenemos?:** sí, en parte: el «carrusel 3D de tarjetas» cubre el cilindro, y las notificaciones Apple cubren los widgets de vidrio. La composición AR que sigue la mano no existe.
- **Dificultad 4** (por el seguimiento; sin él, 2) **· Utilidad 3.** Juan saca del celular «las conversaciones que atendió el agente» en un cilindro flotante.

---

### 1132373900083525385 · «finqube: SaaS de finanzas en verde» (45,4 s · vertical, 60 fps)

- **Qué pasa** (cuadros densos de 0,95 s):
  - **0–2,8 s:** fondo blanco con manchas lima difusas y una **frase que se desplaza** de derecha a izquierda (la cámara corre por una línea de texto): «Are You a [Freelancer]» → «[Creator] who is…».
    - La palabra variable va en una **caja verde translúcida con borde lima**, más una barra-cursor lima.
    - La palabra de la caja cambia (Freelancer → Creator) mientras la cámara corre.
  - **3,8–4,7 s:** «Managing … (financ)es through», con el mismo desplazamiento; el fondo pasa a verde oscuro.
  - **5,7–7,6 s:** **lluvia diagonal en 3D** de íconos de hoja de cálculo («XLS» y Sheets) y de notificaciones tipo iMessage («Client $$$ — Is the invoice available?»), todo inclinado ~−20° y con profundidad de campo.
  - **8,5–10,4 s:** una colina de pasto lima (textura granulada) sube desde abajo, con íconos XLS encima. Un cursor entra y hace clic: «Expenses».
  - **11,3–12,3 s:** «Where is my Money?» con billetes alados (emoji 💸) volando, y el cursor.
  - **13,2 s:** «finqube» gigante y cortado, con un dashboard oscuro que sube desde abajo.
  - **14,2–15,1 s:** el dashboard se inclina en perspectiva a la izquierda: «AI Powered / Finance / Manager» entra por palabras, con un ✦.
  - **16,1–18,0 s:** «Built For»: un **anillo orbital discontinuo** con 8 avatares circulares que aparecen escalonados y giran, más una estela lima rápida (cometa).
  - **18,9–25,5 s:** tarjetas de UI blancas (listas, «INVOICE», donas, barras) **flotando a distintas profundidades** y desfilando. Titulares blancos: «Track Income», «Manage Invoices», «Organize Transactions», «Understand Business».
  - **26,4 s:** «Simple / Workspace», con una captura entre las dos palabras.
  - **27,4–28,3 s:** dashboard con píldoras lima flotando alrededor («Income», «Expenses», «Charts», «Transactions», «AI Sync»): «The Best Part?».
  - **28,3–31,2 s:** fondo blanco y lima con «Completely **FREE!!** to Start» en verde oscuro; emojis (😎 🔥 🫠) flotando y rebotando. A los 31,2 s: «Untill You Wanna Upgrade».
  - **32,1–34,9 s:** desplazamiento «…That too … no monthly … Subscription» y tarjeta de precio: «$24.99» se apaga y queda «$13.26 One Time Payment [Get Premium]».
  - **35,9–37,8 s:** «Lifetime Access» con ∞ lima y tarjetas UI alrededor.
  - **38,7–45 s:** cierre: logo, «Join the Waitlist», captura del dashboard, URL y botón «Join Now».
- **Técnicas clave:**
  - **frase que se desplaza** con palabra resaltada en caja y palabra variable;
  - lluvia 3D de íconos con profundidad de campo;
  - terreno granulado;
  - **órbita de avatares**;
  - tarjetas de UI flotando en capas;
  - emojis que rebotan;
  - tarjeta de precio con tachón;
  - cursor que hace clic.
- **Letra:**
  - **Familia:** sans geométrica (tipo Satoshi o Poppins) Medium, ~70 px, en negro o blanco.
  - **Titulares:** SemiBold de ~90 px con contorno o sombra lima.
  - **«FREE!!»:** Bold de ~160 px.
  - **Entradas:** por palabra o con el desplazamiento; no se ven desenfoques.
- **Color y fondo:** blanco, lima #a6f23a, verde medio #2f8a2a y verde bosque #0d3a12, con manchas lima desenfocadas (radiales). Alterna claro y oscuro.
- **Ritmo y transiciones:** algo cambia cada 0,5–1 s. El desplazamiento de texto hace de transición continua (no hay cortes en los primeros 5 s), y las tarjetas nunca se quedan quietas.
- **Receta de código:**
  - **Capas en orden:**
    1. fondo con manchas radiales;
    2. tarjetas o íconos de fondo, desenfocados;
    3. línea de texto en un «mundo»;
    4. caja;
    5. cursor;
    6. tarjetas de primer plano.
  - **Frase que se desplaza:**
    - todas las palabras se colocan en una sola línea virtual;
    - la cámara x(t) sale de fotogramas clave por palabra, interpolados con Hermite y frenado (el `zAt()` del túnel);
    - ~0,6 s por palabra.
  - **Caja de la palabra:**
    - `roundRect` con relleno rgba(neural, .22) y trazo de 2 px neural;
    - el ancho crece de 0 a w (wipe desde la izquierda) en 8 cuadros con `eo` cuando la cámara llega;
    - si cambia la palabra: el ancho interpola entre las dos medidas en 10 cuadros, la palabra vieja sale hacia arriba (y −30, alfa) y la nueva entra desde abajo;
    - el cursor es una barra de 6×1,1·fs que parpadea a 2 Hz.
  - **Lluvia 3D:**
    - 20 objetos con semilla (x, y, z);
    - y = y0 + v·t, con módulo para que se repitan;
    - escala k = P/(P + z) y desenfoque |z − z_foco|·0,02 px;
    - rotación fija de −20°.
  - **Órbita:**
    - ángulo a_i = ω·t + i·2π/N, con ω = 0,4 rad/s, sobre una elipse (R; 0,85R);
    - los avatares entran con `eb` en 9 cuadros, stagger de 3;
    - el anillo usa `setLineDash([6,10])` con offset −t·20.
  - **Tarjetas en capas:** 3 profundidades (desenfoque 8/3/0 px, escala 0,7/0,85/1) que derivan en y a −20/−40/−70 px/s (paralaje).
  - **API:** Canvas 2D.

  ```js
  function fraseDesliza(ctx, t, {palabras, kf, y = 960, fs = 72}) {   // palabras: [{txt, caja?, t0}]; kf: [[t, k]] palabra centrada
    ctx.font = `500 ${fs}px SFM`; const esp = fs * .3; let x = 0;
    const P = palabras.map(p => { const w = ctx.measureText(p.txt).width, o = {x, w}; x += w + esp; return o; });
    const j = kf.findLastIndex(q => t >= q[0]), a = kf[Math.max(0, j - 1)][1], b = kf[j][1], u = eio((t - kf[j][0]) / .45);
    const cam = lerp(P[a].x + P[a].w / 2, P[b].x + P[b].w / 2, u);
    palabras.forEach((p, i) => { const px = 540 - cam + P[i].x;
      if (p.caja) { const q = eo((t - p.t0) / .27); ctx.fillStyle = "rgba(0,229,203,.22)"; ctx.strokeStyle = "#00E5CB"; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.roundRect(px - 14, y - fs * .75, (P[i].w + 28) * q, fs * 1.5, 14); ctx.fill(); ctx.stroke(); }
      ctx.fillStyle = "#0A0A1A"; ctx.textBaseline = "middle"; ctx.fillText(p.txt, px, y); });
  }
  ```
- **Qué necesitaría de afuera:**
  - capturas de un panel o CRM (o UI dibujada en código);
  - emojis con licencia libre (Twemoji CC-BY o Noto Emoji OFL; los de Apple no);
  - avatares (o `personita()`).
- **¿Ya lo tenemos?:** en parte:
  - tarjetas de vidrio;
  - notificaciones Apple;
  - `personita()` y `orbe()`;
  - «Post con likes y corazones que suben» (iteria-v11), pariente de los emojis.
  - La **frase que se desplaza con caja**, la **órbita** y la **lluvia 3D de íconos** no existen.
- **Dificultad 3 · Utilidad 5.** CRM y datos: «¿Dónde está mi plata?», facturas que llueven y «tu negocio en un panel».

---

### 1149684611160345748 · «Péndulo que barre el texto» (12,0 s · vertical)

- **Qué pasa:**
  - **Todo el video:**
    - fondo violeta (#4b1fd1 al centro → #2a0d7a en los bordes, viñeta radial);
    - logo pequeño arriba;
    - pie «CONTENT · MARKETING · GROWTH / DIGIEXPO.AE»;
    - un **tile oscuro con el isotipo blanco cuelga de un hilo** que sale por arriba del cuadro y **oscila como péndulo** a la altura del texto, de ~10 % a ~95 % del ancho;
    - el tile tiene desenfoque de movimiento cuando pasa por el centro (1,0 s y 6,0 s).
  - **El hilo es la frontera de un barrido:**
    - **a la izquierda** del hilo se lee la pregunta, en violeta oscuro (bajo contraste): «NEED BRANDING?», «NEED MAKETING?» (así, con el error del original), «NEED GRAPHICS?», «NEED CONTENT?», «NEED SEO HELP?»;
    - **a la derecha** se lee «WE GOT YOU», en blanco;
    - con el péndulo en el extremo derecho solo se ve la pregunta (2,0 s, 4,0 s, 7,0 s y 9,0 s);
    - de regreso hacia la izquierda va destapando «WE GOT YOU» (5,0 s: «GR|WE GOT YOU»);
    - en el extremo izquierdo solo queda la respuesta (3,0 s y 8,0 s);
    - en la siguiente pasada hacia la derecha, destapa **la pregunta siguiente** por la izquierda.
  - **Periodo:** con 1 cuadro/s no se puede medir. Las posiciones sugieren una pasada (de lado a lado) de ~1–1,5 s, con frenado en los extremos.
- **Técnicas clave:** péndulo (oscilación senoidal), **barrido con frontera inclinada que sigue el hilo** (`clip` por semiplano), texto de dos estados, desenfoque de movimiento del tile por copias.
- **Letra:** sans grotesca Black en mayúsculas (tipo SF Pro Black o Inter Black), 2 líneas centradas, ~120 px e interlineado ~0,9. No entra ni sale: el péndulo la revela. Logo y pie diminutos (~20 px).
- **Color y fondo:** violeta eléctrico con viñeta, violeta oscuro para la pregunta y blanco para la respuesta. Para Iteria: fondo synapsis → cosmos, pregunta en cosmos al 70 %, respuesta en blanco y tile cosmos con el isotipo en neural.
- **Ritmo y transiciones:** una frase nueva en cada vaivén; es un bucle perfecto, sin cortes.
- **Receta de código:**
  - **Capas en orden:**
    1. fondo radial;
    2. pregunta recortada al semiplano izquierdo del hilo;
    3. respuesta recortada al derecho;
    4. hilo;
    5. tile, con 5 copias de estela;
    6. logo y pie.
  - **Péndulo:**
    - θ(t) = θmax·cos(2π·t/P), con θmax ≈ 0,56 rad (32°) y P ≈ 2,4 s (ida y vuelta; estimado);
    - pivote en (540, −700) y largo L ≈ 1750, para que el tile pase a la altura del texto (y ≈ 1000);
    - el tile rota θ.
  - **Índice de la pregunta:** cambia en el extremo izquierdo (cuando está oculta): k = floor(t/P + 0,5).
  - **Desenfoque de movimiento:** 5 copias en θ(t − i/180) con alfa 0,15.
  - **API:** Canvas 2D (`clip` con polígono).

  ```js
  function penduloBarrido(ctx, t, {preguntas, respuesta, P = 2.4, amp = .56, pv = [540, -700], L = 1750, titular, tile}) {
    const th = amp * Math.cos(2 * Math.PI * t / P), k = Math.floor(t / P + .5) % preguntas.length;
    const dx = Math.sin(th), dy = Math.cos(th), bx = pv[0] + dx * 4000, by = pv[1] + dy * 4000;
    const lado = (s, txt, col) => { ctx.save(); ctx.beginPath(); ctx.moveTo(pv[0], pv[1]); ctx.lineTo(bx, by);
      ctx.lineTo(s * 6000, by); ctx.lineTo(s * 6000, pv[1]); ctx.closePath(); ctx.clip(); titular(ctx, txt, col); ctx.restore(); };
    lado(-1, preguntas[k], "rgba(10,10,26,.75)"); lado(1, respuesta, "#fff");
    ctx.strokeStyle = "rgba(10,10,26,.8)"; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(pv[0], pv[1]); ctx.lineTo(pv[0] + dx * L, pv[1] + dy * L); ctx.stroke();
    for (let i = 5; i >= 0; i--) { const a = amp * Math.cos(2 * Math.PI * (t - i / 180) / P);
      tile(ctx, pv[0] + Math.sin(a) * L, pv[1] + Math.cos(a) * L, a, i ? .15 : 1); }    // tile(ctx, x, y, rot, alfa)
  }
  ```
- **Qué necesitaría de afuera:** el isotipo de Iteria (ya está: `iteria.png`) y una sans Black (SF Pro Black o Heavy, si está en la carpeta de fuentes; si no, SF Pro Bold).
- **¿Ya lo tenemos?:** no. Lo más parecido es `E.linea` de `split.js`, que es una línea vertical fija.
- **Dificultad 2 · Utilidad 5.** Gancho de problema → solución en bucle:
  - «¿PIERDES CLIENTES DE NOCHE?» / «¿CONTESTAS TARDE?» / «¿OLVIDAS SEGUIMIENTOS?»
  - → «LO HACE TU AGENTE».

---

### 305541155992049329 · «Una palabra por toma: sans contra caligrafía» (6,7 s · vertical, 24 fps)

- **Qué pasa** (hoja de 0,56 s; sin cuadros densos, así que no se ve si las palabras entran con fundido o con corte):
  - **0–0,56 s:** toma cenital de un escritorio con teclado. «never», en sans redondeada muy pesada y blanca, al centro.
  - **0,56–1,1 s:** palabra en **caligrafía** blanca grande, con lazos; parece «Late», no es seguro.
  - **1,1 s:** sin palabra.
  - **1,7 s:** corte a un parque con cerezo: «listen» en sans pesada **detrás de la persona** (el hombre de pie tapa letras).
  - **2,2 s:** «people», detrás de la persona.
  - **2,8 s:** «pu…», detrás.
  - **3,35 s:** «be…» en caligrafía, detrás.
  - **3,9 s:** corte a una toma interior en picado (hombre en silla), sin palabra.
  - **4,5–5,0 s:** «them» en caligrafía grande, a la altura de la cabeza.
  - **5,6–6,1 s:** hombre de pie en un jardín, con «You» en caligrafía enorme **detrás**: la cabeza tapa el centro.
- **Técnicas clave:** texto detrás de la persona (máscara de silueta), alternancia de 2 voces (sans redondeada black y caligrafía script) y una palabra por golpe.
- **Letra:**
  - **Sans redondeada Black** (tipo SF Pro Rounded Heavy) en minúsculas, ajustada a ~80 % del ancho.
  - **Script caligráfica** (tipo Pinyon Script o Great Vibes) a ~90 % del ancho.
  - Blanco puro con sombra suave. Cada palabra dura ~0,5 s.
- **Color y fondo:** el del video (graduado cinematográfico cálido, verdes saturados); solo texto blanco.
- **Ritmo y transiciones:** una palabra cada ~0,5 s y cortes de toma cada ~1,5–2 s. Las palabras cambian a corte o a mitad de toma.
- **Receta de código:**
  - **Capas en orden:**
    1. video;
    2. palabra;
    3. persona recortada encima (MODNet), como la receta `BH`.
  - **Palabra** (entrada propuesta; la real no se distingue):
    - opacidad de 0 a 1 y escala de 1,04 a 1 en 3 cuadros con `eo`;
    - salida con corte seco;
    - posición: a la altura de la cabeza o el pecho, para que la silueta tape el centro.
  - **API:** Canvas 2D.

  ```js
  function palabraSola(ctx, t, {txt, voz, t0, t1, y, persona}) { if (t < t0 || t >= t1) return;
    ctx.font = voz === "script" ? `300px "Pinyon Script"` : `900 230px "SF Pro Rounded"`;
    const k = Math.min(1, (voz === "script" ? 970 : 860) / ctx.measureText(txt).width), u = eo((t - t0) / .1), s = k * (1.04 - .04 * u);
    ctx.save(); ctx.translate(540, y); ctx.scale(s, s); ctx.globalAlpha = u; ctx.fillStyle = "#fff";
    ctx.shadowColor = "rgba(0,0,0,.35)"; ctx.shadowBlur = 20; ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(txt, 0, 0); ctx.restore();
    if (persona) ctx.drawImage(persona, 0, 0);          // recorte MODNet del mismo cuadro, encima
  }
  ```
- **Qué necesitaría de afuera:** una fuente script OFL (Pinyon Script, Great Vibes o Allura). Para mantener la marca es mejor **Instrument Serif Italic**, la voz emocional ya elegida (06, §4.4). Además, el video de Juan y sus máscaras.
- **¿Ya lo tenemos?:** sí: «Texto detrás de la cabeza» (`BH` en `esc.js` + `mates.py`). Solo falta la segunda familia.
- **Dificultad 1 · Utilidad 4.** Gancho de 3 s, una palabra por golpe: «nunca» / *pierdas* / «otro» / *cliente*.

---

### 333759022406800725 · «Agencia de diseño: anillos verdes y flores» (47,3 s · horizontal 736×414)

- **Qué pasa** (hoja de ~2 s, sin cuadros densos: los micro-movimientos y las entradas no se ven):
  - **0 s:** verde bosque oscuro con un anillo lima difuso abajo a la izquierda: «Everything starts with a», más un punto y un cursor (flecha).
  - **2,0 s:** **círculos finos lima que se cruzan** (arcos), con «Ide(a)» escribiéndose dentro del cruce.
  - **3,9 s:** «Sketch» lima sobre un arco.
  - **5,9 s:** «Question», con un destello o flor amarilla brillante tapando la Q.
  - **7,9 s:** tarjeta de vidrio cuadrada con un ícono de flor lima, inclinada: «What if this could *grow*?» («grow» en lima).
  - **9,9–11,8 s:** video real de una persona frente al computador, con UI en pantalla: «Turning Ideas into…», con palabras resaltadas.
  - **13,8 s:** fondo menta claro con una flor pequeña.
  - **15,8 s:** «GROWTH» lima grande con **copias fantasma** detrás.
  - **17,8 s:** «clarity» **sobre un anillo grueso que gira**, con copias desvanecidas.
  - **19,7–21,7 s:** foto de una mujer con laptop **dentro de un anillo grueso verde** que la rodea parcialmente: pasa por delante de un lado y por detrás del otro. Flores pequeñas.
  - **23,7 s:** puntos de carga (4) sobre un anillo.
  - **25,6 s:** maqueta isométrica de un dashboard (tarjetas UI verdes en perspectiva).
  - **27,6 s:** «Design shapes» con una **red de puntos conectados**.
  - **29,6 s:** tarjeta de UI de vidrio verde al centro.
  - **31,6 s:** tarjeta tipo tiquete inclinada dentro de un anillo de luz.
  - **33,5 s:** «Clear actio(n)» escribiéndose dentro de un **camino o tubería lima que conecta cuadritos** (diagrama de flujo).
  - **35,5–37,5 s:** «All cra(ft)…», con flores lima flotando.
  - **39,4 s:** «Because / great / des(ign)» en 3 líneas a la izquierda, con una barra lima.
  - **41,4–45,4 s:** fondo claro con manchas lima y un trazo: «Ready to grow?» con flor.
- **Técnicas clave:**
  - anillos y arcos que se dibujan y giran;
  - tecleo con cursor;
  - palabra acento en lima;
  - texto sobre anillo;
  - **eco de texto**;
  - **foto atravesada por un anillo** (falso 3D);
  - UI isométrica;
  - constelación de puntos;
  - **camino de nodos que se enciende**;
  - ícono de flor que gira;
  - orbes de luz desenfocados.
- **Letra:** sans geométrica (tipo Poppins o General Sans) Medium, blanca, de ~40 px (a 1080 de ancho, ~70 px). La palabra clave va en lima Bold; «GROWTH», en mayúsculas grandes.
- **Color y fondo:** verde bosque (#0b3d2a → #0f5a3c), lima (#c6f53d), menta claro (#eaf7e3) y blanco. Orbes y anillos desenfocados en todo momento.
- **Ritmo y transiciones:** escena cada ~2 s. Con esta hoja no se ve cómo pasan de una a otra (posiblemente zoom a través de los anillos).
- **Receta de código:**
  - **Anillo que se dibuja:**
    - `arc(cx, cy, R, a0, a0 + 2π·p)`, lineWidth 40, extremos redondos, gradiente neural → synapsis;
    - p = `eo` en 18 cuadros;
    - después gira a 0,6 rad/s.
  - **Foto atravesada:**
    - el anillo es una elipse inclinada;
    - la mitad trasera se dibuja **antes** de la foto (con `clip` redondeado) y la mitad delantera **después**.
  - **Eco:** N = 5 copias en y + i·22 con alfa 0,45·0,6^i, cada una con 2 cuadros de retraso, abriéndose en 9 cuadros con `eo`.
  - **Camino de nodos:**
    - polilínea con esquinas redondeadas (`arcTo` r = 30);
    - progreso con `setLineDash([L·p, L])`;
    - cada nodo se enciende (escala de 0,8 a 1 con `eb` y relleno neural) cuando p pasa por su largo acumulado.
  - **Constelación:** 12 puntos con semilla que flotan con un seno; línea entre pares con distancia < 260 y alfa proporcional a 1 − dist/260.
  - **API:** Canvas 2D.

  ```js
  function fotoAnillo(ctx, t, img, {cx, cy, w, h, R, t0, grad}) { const p = eo((t - t0) / .6), rot = .6 * t;
    const arco = (a0, a1) => { ctx.beginPath(); ctx.ellipse(cx, cy, R, R * .45, -.3, a0, a1); ctx.stroke(); };
    ctx.lineWidth = 46; ctx.lineCap = "round"; ctx.strokeStyle = grad;
    arco(Math.PI + rot, Math.PI + rot + Math.PI * p);                                   // mitad trasera
    ctx.save(); ctx.beginPath(); ctx.roundRect(cx - w / 2, cy - h / 2, w, h, 28); ctx.clip();
    ctx.drawImage(img, cx - w / 2, cy - h / 2, w, h); ctx.restore();
    arco(rot, rot + Math.PI * p);                                                       // mitad delantera
  }
  function eco(ctx, txt, x, y, t, t0, n = 5, dy = 22) { for (let i = n; i >= 0; i--) { const u = eo((t - t0 - i * .066) / .3);
    ctx.globalAlpha = (i ? .45 * Math.pow(.6, i) : 1) * u; ctx.fillText(txt, x, y + i * dy * u); } ctx.globalAlpha = 1; }
  ```
- **Qué necesitaría de afuera:** fotos o video (de Juan o de clientes) y un ícono de flor (en Iteria, el isotipo).
- **¿Ya lo tenemos?:** en parte: «Ruta A → B con un orbe», «Capas isométricas 3D» y «Matriz de puntos». El anillo que atraviesa la foto, el eco y el camino de nodos no existen.
- **Dificultad 3 · Utilidad 4.** El **camino de nodos que se enciende** es el diagrama de una automatización: «llega el chat → CRM → cita → recordatorio».

---

### 333759022407379108 · «Flowz: herramientas sueltas → un sistema» (39,9 s · horizontal 736×414)

- **Qué pasa** (cuadros densos de 0,83 s):
  - **0,0 s:** el isotipo «F» lima (una cinta) **se dibuja como trazo**.
  - **0,8 s:** a su derecha, el wordmark «Flowz» en itálica bold blanca.
  - **1,7 s:** «We turn messy *tools*» («tools» en lima) al centro, con **logos de apps regados** alrededor (Slack, Notion, Drive, Google, Dropbox, ClickUp, YouTube) flotando hacia el centro.
  - **2,5–3,3 s:** **anillo grueso lima brillante** con ondas concéntricas tenues hacia afuera. Dentro, la palabra cambia: «one» → «system».
  - **4,2–6,7 s:** fondo blanco y lima con un foco de luz, y un **carrusel 3D de tarjetas de vidrio verde** con íconos 3D (Support, Sales, Projects, Finance). La del centro va al frente y las laterales detrás y cortadas; avanza cada ~0,8 s.
  - **7,5 s:** «One ● Place»: un **orbe lima brillante entre las dos palabras**.
  - **8,3–10,8 s:** **cinta de íconos de apps** (círculos) que pasa de izquierda a derecha, con una **píldora lima al centro**: «Automate handoffs» → «every KPI in real time». Los íconos pasan por detrás de la píldora y se desvanecen en los bordes.
  - **11,6–13,3 s:** tecleo «Flowz» → «Flowz suggests next best *actions*», con la última palabra en lima. La frase se re-centra mientras crece.
  - **14,1–17,5 s:** «Sends [ícono] Invoices», «Routes [ícono] Tickets», «Update [ícono] Team»: un **ícono cae entre dos palabras abriendo hueco**. A los 17,5 s: «Update team automatically» con un check lima en círculo.
  - **18,3 s:** **candado verde que se abre** (el arco sube).
  - **19,1 s:** documento con candado y anillos concéntricos girando.
  - **20,0–20,8 s:** una **línea que se ramifica en 3** (curvas de árbol), con puntos que viajan y terminan en carpetas lima.
  - **21,6 s:** «…th *compounds*», la palabra lima con **4–5 copias en eco** hacia abajo.
  - **22,4 s:** avatar ilustrado en un círculo oscuro.
  - **23,3 s:** trazo grueso verde oscuro que se curva (lazo).
  - **24,1 s:** el trazo termina en una **moneda lima «$»** que cuelga de él.
  - **24,9–25,8 s:** tecleo «Everything just… *flows*» (lima y luego cursiva).
  - **26,6–27,4 s:** píldora verde oscura con ícono, con texto tecleado «Confident|», que se borra y se reescribe «Reli|»; el ícono cambia.
  - **28,3–29,1 s:** tarjeta redondeada con **barras escalonadas que crecen**.
  - **29,9–31,6 s:** tarjeta lima con una **sparkline que se dibuja**, que luego queda entre «tracking» e «impact» (otra vez palabra–objeto–palabra).
  - **32,4–34,1 s:** «Choose the platform» → la frase larga «…platform that makes *work* feel *effortless*» se desplaza a la izquierda mientras **crece** (zoom + paneo).
  - **34,9–39,9 s:** cierre con logo y «Flowz» sobre blanco y lima; el lema «Turn complexity into flow» se teclea debajo.
- **Técnicas clave:**
  - logo que se dibuja (trazo);
  - logos que convergen;
  - anillo con ondas;
  - carrusel 3D de vidrio;
  - **cinta de íconos detrás de una píldora** (marquesina);
  - tecleo con palabra acento y re-centrado;
  - **palabra–ícono–palabra con hueco**;
  - candado que se abre;
  - árbol de líneas con puntos que viajan;
  - eco de texto;
  - trazo que termina en un objeto;
  - píldora con texto que se reescribe;
  - barras que crecen y sparkline;
  - frase que se desplaza con zoom.
- **Letra:** sans geométrica redondeada (tipo Satoshi o Plus Jakarta Sans) Medium, ~4 % del alto, en blanco o verde oscuro; acento lima. El logo va en itálica bold. Casi todo entra **tecleado** o por desplazamiento; no se ven desenfoques.
- **Color y fondo:** verde negro (#0c1f12 → #173b22), lima (#9df04a), menta pálido (#e6fbe4) y blanco. **Alterna escena oscura y clara cada 1–2 s**: el contraste marca el ritmo.
- **Ritmo y transiciones:** algo cambia cada ~0,8 s, con cortes duros entre escenas oscuras y claras. Dentro de cada escena todo es continuo (tecleo y desplazamiento).
- **Receta de código:**
  - **Cinta de íconos** (ver código):
    - N = 14 íconos con separación de 120 px; x = (i·sep + v·t) mod L;
    - escala 1 − 0,3·d y alfa cl(1,4 − 1,4·d), con d = |x − 540|/540;
    - la píldora va encima, con `shadowBlur` 30 en neural;
    - el ancho interpola entre los textos en 10 cuadros con `eio`; el texto nuevo entra desde y + 16 con alfa.
  - **Palabra–ícono–palabra:**
    - hueco g = 150·`eb`, 10 cuadros;
    - A alineada a la derecha en 540 − g/2 y B a la izquierda en 540 + g/2;
    - el ícono cae desde y − 220 con escala de 0,6 a 1 (`eb`) y rotación de −20° a 0°, con 2 cuadros de retraso.
  - **Tecleo con re-centrado:** n = floor((t − t0)·18); x = 540 − ancho(sub(n))/2; la última palabra va en neural y el cursor parpadea a 2 Hz.
  - **Anillo con ondas:** radio 120, lineWidth 26 y `shadowBlur` 40 en neural; 3 ondas con r = 120 + 400·frac(t/1,6 + i/3) y alfa 0,25·(1 − frac).
  - **Logo que se dibuja:** Path2D del isotipo con `setLineDash([L, L])` y `lineDashOffset = L·(1 − p)`, en 18 cuadros con `eio`; luego el relleno aparece en 5 cuadros.
  - **Candado:** el arco (ruta en U) sube 40 px y gira −15° sobre su pata derecha, en 8 cuadros con `eb`.
  - **API:** Canvas 2D; el carrusel de tarjetas, en CSS 3D.

  ```js
  function cintaIconos(ctx, t, {y = 960, iconos, vel = 140, sep = 120, textos, fs = 40}) {   // textos: [{t, txt}]
    const L = iconos.length * sep;
    iconos.forEach((img, i) => { const x = ((i * sep + vel * t) % L + L) % L - (L - 1080) / 2, d = Math.abs(x - 540) / 540, s = 1 - .3 * d;
      ctx.globalAlpha = cl(1.4 - 1.4 * d); ctx.drawImage(img, x - 34 * s, y - 34 * s, 68 * s, 68 * s); });
    ctx.globalAlpha = 1; const k = Math.max(0, textos.findLastIndex(q => t >= q.t)), u = eio((t - textos[k].t) / .35);
    ctx.font = `600 ${fs}px SFB`; const w = lerp(ctx.measureText(textos[Math.max(0, k - 1)].txt).width, ctx.measureText(textos[k].txt).width, u) + fs * 1.4, h = fs * 2;
    ctx.shadowColor = "#00E5CB"; ctx.shadowBlur = 30; ctx.fillStyle = "#00E5CB"; ctx.beginPath(); ctx.roundRect(540 - w / 2, y - h / 2, w, h, h / 2); ctx.fill();
    ctx.shadowBlur = 0; ctx.fillStyle = "#0A0A1A"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    ctx.globalAlpha = u; ctx.fillText(textos[k].txt, 540, y + 16 * (1 - u)); ctx.globalAlpha = 1;
  }
  function palabraIcono(ctx, t, {a, b, icono, t0, y = 960, fs = 72, hueco = 150}) { const g = hueco * eb((t - t0) / .35);
    ctx.font = `600 ${fs}px SFB`; ctx.textBaseline = "middle";
    ctx.textAlign = "right"; ctx.fillText(a, 540 - g / 2 - 10, y); ctx.textAlign = "left"; ctx.fillText(b, 540 + g / 2 + 10, y);
    const u = cl((t - t0 - .07) / .4); if (u <= 0) return; const s = .6 + .4 * eb(u);
    ctx.save(); ctx.translate(540, y - 220 * (1 - eo(u))); ctx.rotate(-.35 * (1 - eb(u))); ctx.scale(s, s);
    ctx.drawImage(icono, -60, -60, 120, 120); ctx.restore(); }
  ```
- **Qué necesitaría de afuera:** logos de apps (WhatsApp, Gmail, HubSpot, Sheets, Calendar…), que van tal cual y **más chicos que Iteria**, e íconos (planos en código o en 3D como imagen).
- **¿Ya lo tenemos?:** en parte:
  - `orbe()` (el «One ● Place»);
  - el checklist con check;
  - el carrusel 3D de tarjetas;
  - las barras (iteria-v08);
  - el barrido de luz en el logo.
  - La **cinta de íconos con píldora**, la **palabra–ícono–palabra**, el candado y el árbol con puntos no existen.
- **Dificultad 3 · Utilidad 5.** Es literalmente el discurso de Iteria: «tus herramientas sueltas → un agente que las conecta».

---

### 333759022407379112 · «Bleap: serif cursiva + grilla bento + explosión de letras» (29,2 s · horizontal 736×414)

- **Qué pasa** (cuadros densos de 0,61 s):
  - **0,6 s:** «Everything *evolved*»: «Everything» en sans regular blanca y «evolved» en **serif condensada cursiva**.
  - **1,2 s:** entre las dos palabras aparece un punto azul pequeño.
  - **1,8 s:** el punto se **transforma en un rombo lima** (crece y gira 45°).
  - **3,0 s:** negro.
  - **3,7 → 4,3 s:** «*Money* didn't», que pasa de gris a blanco; abajo asoma un resplandor azul.
  - **4,9 s:** el resplandor **sube y llena el cuadro**: una mancha azul, cian y violeta enorme y muy desenfocada (aurora).
  - **5,5 s:** «So we      it.» enorme, **desenfocada** y gris sobre la luz; falta la palabra del medio.
  - **6,1 s:** «So we rebuilt it.» desenfocada, en azul oscuro.
  - **6,7 s:** ya **nítida**, más chica y gris, con «*rebuilt*» en serif cursiva (es un *rack focus*: de grande y borroso a chico y nítido).
  - **7,3 s:** «So *rebuilt*.»: las palabras sobrantes se van.
  - **7,9 s:** empieza un trazo blanco «(».
  - **8,5–9,1 s:** el isotipo completo, dibujado.
  - **9,7–10,3 s:** corte a blanco con una tarjeta UI pequeña «Spend» y el logo azul.
  - **10,9 s:** **zoom out duro a negro**: una **grilla bento** de líneas finas grises, con celdas que tienen fotos, íconos y objetos 3D; «Spend» grande en una celda.
  - **12,2 s:** la grilla se desplaza y aparece la cifra «$787,539.00» en serif azul.
  - **12,8–13,4 s:** «Earn» en otra celda; una cruz azul 3D gira.
  - **14,0 s:** flash blanco.
  - **14,6 s:** «Trade» azul gigante y desenfocado.
  - **15,2 s:** «Trade &», chico y nítido (se aleja).
  - **15,8 s:** «Trade & withdraw».
  - **16,4 s:** las palabras se separan y se desenfocan.
  - **17,0–17,6 s:** «• Spend *crypto* / *Get* cash back.» en 2 líneas que mezclan sans y serif cursiva. La viñeta azul **baja** de la línea 1 a la 2.
  - **18,3–18,9 s:** negro con la misma frase arriba a la izquierda, una línea vertical azul con punto (línea de tiempo) y «2% cashback». **Tarjetas 3D turquesa caen en diagonal**.
  - **19,5–20,7 s:** **explosión**: tarjetas, objetos 3D (esferas rayadas, gotas, cruces), fotos pequeñas y **letras sueltas** («b», «e», «y», «o», «n», «d», «m») vuelan en profundidad. A los 20,7 s las letras **convergen** en «beyond money».
  - **21,3–23,1 s:** «beyond / money» pequeño, en 2 líneas casi encimadas, mientras los objetos se alejan en profundidad.
  - **23,7–24,3 s:** el isotipo se dibuja.
  - **24,3–24,9 s:** el wordmark «Bleap» **aparece letra por letra**.
  - **27,4–28,6 s:** «*Download Now!*» en serif cursiva, que sale con fundido.
  - **Fondo:** negro con una **aurora azul, violeta y blanca abajo que respira** casi todo el tiempo.
- **Técnicas clave:**
  - **mezcla de sans y serif cursiva en la misma línea**;
  - transformación de punto en rombo;
  - **rack focus de frase** (escala y desenfoque);
  - aurora que sube;
  - logo que se dibuja;
  - **zoom out a grilla bento** y paneo por celdas;
  - flash blanco;
  - palabra gigante que se aleja;
  - viñeta que salta de línea;
  - **explosión 3D cuyas letras convergen en la frase**;
  - wordmark letra a letra.
- **Letra:**
  - **Sans:** neo-grotesca regular (tipo Inter o Neue Montreal).
  - **Serif:** condensada cursiva (tipo Instrument Serif Italic o PP Editorial New Italic), unos 12 % más grande para igualar la altura de x.
  - **Tamaños:** frases a ~6 % del alto; «Trade» gigante a ~60 % del ancho.
  - **Entradas:** desenfoque fuerte → nítido con escala que baja.
  - **Salidas:** separación con desenfoque, o fundido.
- **Color y fondo:** negro, blanco, azul eléctrico #3d5bff, violeta y cian en la aurora, rombo lima y tarjetas turquesa. Para Iteria: aurora synapsis + neural sobre negro y rombo neural.
- **Ritmo y transiciones:**
  - un cambio cada ~0,6 s;
  - transiciones: *rack focus*, flash blanco, zoom out, explosión;
  - negro entre ideas, para que respire.
- **Receta de código:**
  - **Frase de dos voces:**
    - cada palabra es un objeto {txt, voz, t0};
    - se miden con su fuente y el espacio es 0,28·fs;
    - la línea se centra con las palabras visibles, y el ancho se interpola en 9 cuadros con `eio` cuando entra una nueva;
    - entrada de cada palabra: desenfoque de 24 a 0 px, escala de 1,6 a 1 y color de #6b7080 a blanco, en 11 cuadros con `eo`.
  - **Punto → rombo:** `roundRect` cuadrado con radio de s/2 a 0,12s, s de 10 a 22 px, rotación de 0 a 45° y color de azul a neural, en 9 cuadros con `eb`.
  - **Aurora:** 3 elipses de 2W × 0,9H en un lienzo de 1/4, con `radialGradient`; y = H·(1,05 − 0,35·eo(u)) + 20·sin(t) y mezcla `screen`.
  - **Bento:**
    - grilla de 4×3 con líneas de 1 px en rgba(255,255,255,.18);
    - zoom out desde la celda «Spend», de 3 a 1 en 12 cuadros con easeOutExpo;
    - el contenido de cada celda entra recortado (alto de 0 a 100 %) con stagger de 2 cuadros;
    - paneo de una celda cada 1,2 s.
  - **Explosión que converge:**
    - 40 objetos con z de 2400 a 120 (vienen hacia la cámara), proyección k = P/z y desenfoque |z − 700|·0,006;
    - las letras vuelan desde una posición dispersa a su sitio en la frase, en 21 cuadros con `eio` y stagger de 1 cuadro.
  - **API:** Canvas 2D (`filter` blur por palabra y por objeto).

  ```js
  function fraseDosVoces(ctx, t, {palabras, y = 960, fs = 88, dolly = 1.6, b0 = 24}) {   // palabras: [{txt, voz, t0, col}]
    const font = p => p.voz === "serif" ? `italic ${fs * 1.12}px "Instrument Serif"` : `500 ${fs}px SFM`;
    const vis = palabras.filter(p => t >= p.t0), ws = vis.map(p => (ctx.font = font(p), ctx.measureText(p.txt).width)), esp = fs * .28;
    let x = 540 - (ws.reduce((a, b) => a + b, 0) + esp * (vis.length - 1)) / 2;        // re-centrado: interpolar este ancho 0,3 s
    vis.forEach((p, i) => { const u = eo((t - p.t0) / .35), s = lerp(dolly, 1, u); ctx.save(); ctx.font = font(p);
      ctx.filter = `blur(${(b0 * (1 - u)).toFixed(1)}px)`; ctx.globalAlpha = .3 + .7 * u; ctx.fillStyle = p.col || "#fff";
      ctx.translate(x + ws[i] / 2, y); ctx.scale(s, s); ctx.textAlign = "center"; ctx.fillText(p.txt, 0, 0); ctx.restore(); x += ws[i] + esp; });
  }
  function explosionFrase(ctx, t, {letras, objetos, t0, P = 900}) {      // letras: [{c, x, y}] destino; objetos: [{img, w, h}]
    const u = t - t0; if (u < 0) return;
    objetos.forEach((o, i) => { const z = lerp(2400, 120, eo(cl((u - R(i) * .2) / 1.6))), k = P / z;
      const x = 540 + (R(i * 3) - .5) * 2600 * k, y = 960 + (R(i * 5) - .5) * 3800 * k;
      ctx.filter = `blur(${(Math.abs(z - 700) * .006).toFixed(1)}px)`; ctx.drawImage(o.img, x - o.w * k / 2, y - o.h * k / 2, o.w * k, o.h * k); });
    letras.forEach((l, i) => { const q = eio(cl((u - .3 - i * .03) / .7)), sx = 540 + (R(i * 7) - .5) * 1400, sy = 960 + (R(i * 11) - .5) * 2000;
      ctx.filter = `blur(${((1 - q) * 10).toFixed(1)}px)`; ctx.globalAlpha = q; ctx.fillText(l.c, lerp(sx, l.x, q), lerp(sy, l.y, q)); });
    ctx.filter = "none"; ctx.globalAlpha = 1; }
  ```
- **Qué necesitaría de afuera:**
  - **Instrument Serif Italic** (OFL; ya elegida en 06, §4.4);
  - fotos para las celdas (B/N recortadas);
  - objetos 3D para la explosión: imágenes recortadas, o formas en código como esferas con rayas, cruces e íconos de apps.
- **¿Ya lo tenemos?:** en parte:
  - el estilo A del subtítulo de dos voces (06, §4.4) ya define sans + serif cursiva con entrada de desenfocado a nítido, pero a escala de subtítulo y sin *dolly*;
  - el barrido de luz en el logo.
  - El rack focus de frase grande, el bento y la explosión que converge no existen.
- **Dificultad 4 · Utilidad 5.** Es la tipografía que le gusta: «Todo evolucionó. *Tu WhatsApp* no.» → la aurora sube → «Así que lo *reconstruimos*.».

---

## Patrones del lote

- **Luz difusa como fondo:**
  - casi todos usan manchas desenfocadas que derivan (aurora, bokeh, malla, orbes) en 1–2 colores sobre negro o blanco;
  - en código es barato: un lienzo de 1/4 de resolución escalado da el desenfoque gratis;
  - para Iteria va en cosmos + synapsis/neural, siempre detrás de algo y nunca como protagonista.
- **Jerarquía extrema:**
  - subtítulo pequeño (3–4 % del alto) que cambia con corte seco cada ~1 s;
  - una palabra gigante (25–60 % del ancho) de golpe cada 3–5 s (serie azul 1102…, Bleap, Flowz).
- **Dos voces tipográficas:**
  - sans + serif cursiva o caligrafía en la misma frase (Bleap, 305541, «Share *this post*»);
  - una sola palabra con acento de color (Flowz en lima, Bleap en azul).
  - Confirma el estilo A de 06, §4.4.
- **La píldora como contenedor universal:** botones, stickers, buscador, chips y etiquetas. Todo es un `roundRect` con r = h/2, más gradiente, brillo y sombra. Entra con *pop* (`eb`), y su texto se teclea o se reemplaza animando el ancho.
- **Profundidad 2D falsa:**
  - desenfoque por distancia al foco;
  - escala por z (k = P/z);
  - desenfoque de movimiento con copias;
  - mitades delante/detrás (anillo que atraviesa una foto).
  - Lo 3D «de verdad» de la serie azul son renders: no se copia, se reemplaza por objetos recortados en B/N.
- **Procesos = líneas que avanzan y encienden nodos:**
  - camino discontinuo entre tarjetas;
  - árbol con puntos que viajan;
  - tubería entre cuadritos;
  - flecha en bucle;
  - sparkline.
  - Encaja con el discurso de agentes y automatizaciones.
- **Hold vivo y bucles:** el péndulo, la flecha que se dibuja y se borra, el *wiggle* de los stickers, la cinta de íconos y las ondas del anillo. Así una pantalla quieta de 3–6 s nunca se ve muerta.
- **Ritmo por contraste:** se alternan escena oscura y escena clara (Flowz), flash blanco (Bleap) y esfera o lente que cruza (cripto) en vez de cortes «planos». Algo cambia cada 0,5–1,2 s.

## Top 5 para construir primero como componentes reutilizables

1. **`penduloBarrido(ctx, t, {preguntas, respuesta, periodo = 2.4, amp = 0.56, pivote = [540, -700], largo = 1750, isotipo, colPregunta = "#0A0A1A", colRespuesta = "#fff", fs = 120})`**
   - De 1149684611160345748. Es un gancho de dolor → solución en bucle, con el isotipo de Iteria colgando.
   - Dificultad 2. No existe nada parecido.
2. **`cintaIconos(ctx, t, {y, iconos, vel = 140, sep = 120, textos: [{t, txt}], fondo = "#00E5CB", tinta = "#0A0A1A"})`** + **`palabraIcono(ctx, t, {a, b, icono, t0, y, fs, hueco = 150})`**
   - De Flowz.
   - Para «tus apps sueltas → un agente» y para frases como «Responde [WhatsApp] clientes», «Agenda [calendario] citas».
   - Va sobre blanco con cuadrícula fina, como le gusta.
3. **`caminoTarjetas(ctx, t, {tarjetas: [{num, titulo, lineas, x, y}], paradas: [t…], camino: Path2D, dof = 6, zoomFinal})`**
   - De 1007961960381619778. Muestra los pasos del agente con cámara que viaja, profundidad de campo y zoom out final.
   - Reutiliza `vidrio()`.
4. **`fraseDosVoces(ctx, t, {palabras: [{txt, voz: "sans"|"serif", t0, col}], y, fs, dolly = 1.6, blur0 = 24, recentrar = 0.3})`**
   - De Bleap. Es el estilo A llevado a titular: entra grande y borroso, queda chico y nítido, y la línea se re-centra al crecer.
   - Opcional: `explosionFrase` para el cierre.
5. **`stickersTitular(ctx, t, {lineas: ["Agentes", "WhatsApp"], chips: [{txt, x, y, rot, t0, tono}], wiggle = 5, flecha: {x0, x1, y, per = 2.4}, salida})`**
   - De 1093741459784944914. Titular pesado con stickers que pegan, se mecen e implosionan al salir.

**Siguientes en la fila:** `fraseDesliza` (frase con caja y palabra variable, de finqube), `carruselVertical` (píldoras con profundidad de campo), `textoArco` + `ojo` y `fotoAnillo`.

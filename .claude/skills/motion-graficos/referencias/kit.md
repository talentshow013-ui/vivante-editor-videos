# El kit de gráficos: cada función, su firma y dónde vive

**En corto:**
- La verdad es el código: `~/EditorVideosPro/herramientas/motion_kit/componentes/`. Esta hoja es el índice (verificada con grep el 30-nov).
- `ensamblar.py` carga solo: `notificaciones_capas.js`, `recetas_pinterest.js`, `recetas_113.js`, `recetas_140.js`, `recetas_constructora.js`, `animaciones.js`, `recetas_nov29.js`, `recetas_camara.js`, todo `componentes/biblioteca/*.js`, `telefono.js` y `split.js`.
- `efectos_v3.js` NO se carga solo: se copia a `piezas/extra.js` del video.
- Todas son funciones puras de `t` (sirven en `todo60`) y pintan en 1080×1920.
- Ejemplos de uso real: `motion_kit/biblioteca/sl-torre3/piezas/pintar.js` (V8 aprobada) y `biblioteca/sl-segundo/piezas/pintar.js` (segundo video).

## 1 · Capas: cómo se pone algo detrás, al lado o delante

| Qué | Cómo | Dónde |
|---|---|---|
| Detrás de la persona | se pinta primero y después se pone a la persona encima | `_encima113(g, persona, mate, clave)` (kit) · `personaEncima(g)` (proyecto) |
| Mitad detrás, mitad delante | se llama dos veces: una antes y otra después de la persona | `anillosOrbita` → persona → `iconosOrbita` · `dceOrbita` con `capa: "detras"` y `"delante"` · `anilloTejido` (lo hace solo) |
| Pegado a la toma | crece y se mueve con la cámara | `enPlano(g, fn)` |
| Pegado a una foto que llega con zoom | lo que se dibuja dentro hereda el zoom y el giro | `T = fotoTraga(…)` → `enFoto(g, T, fn)` |
| Pegado a la pantalla | widgets de lectura (píldoras, checklist, perfil, llamada) | se llaman sin `enPlano` |
| Cara del cuadro actual | `window.__G.f = [x, y, alto]` | la usan `focoCara` y `pildoraHablando` (`avatarVivo`) |

El mate se saca con `mates.py a-b` solo en los tramos donde algo va detrás. Si el mate arrastra lámparas o techo sobre lo de atrás, recorta la persona por debajo de la cabeza (en el segundo video: `persona(yc)`).

## 2 · Vidrio: los tres materiales

| Material | Función | Receta | Para |
|---|---|---|---|
| **Vidrio oscuro** (Glow) | `_glVidrio(g, F, x, y, w, h, r)` con `F = _glFondo()` | fondo desenfocado 18 px × brillo 0,62 + degradé azul noche + borde blanco al 18 % + brillo interior arriba + sombra 50 px | widgets: píldoras, checklist, perfil, tarjetas de persona y de plano (la constructora, V8) |
| **Vidrio claro** | dentro de `llamadaClara` · `ddhPildora` · `notiNov` (blanca) | fondo desenfocado 16 px × brillo 1,06 + blanco al 16 % + borde especular | lo que Juan llama «glass»: notificación iOS, burbujas de chat, llamada |
| **Vidrio transparente iOS** | `vidrioIOS(g, src, x, y, w, h, r, {tinte, br, blur, al})` | lo de atrás casi nítido (≈ 9 px) y desaturado, lente en el borde ×1,16, brillo arriba; tinte ≈ 0,10 sobre pared blanca y ≈ 0,40 sobre foto B/N | Iteria (28-nov: «más imponente») |

Entrada y salida comunes de los widgets Glow: `_glEntra(t, t0, dur)` (sube 40 px, desenfoque 9 → 0, aparece más rápido de lo que se mueve) y `_glWidget(g, t, t0, t1, fn)` (entra en 0,35 s; sale en 0,2 s).

## 3 · Funciones por archivo

### `recetas_camara.js` (skill comprada reconstruida + segundo video + lote 2)

| Función | Firma `o = {…}` | Entra | Sale |
|---|---|---|---|
| `abanicoGlow` | `cartas: [{im, fx, fy, zoom, ilus}], w, h, tag, nombre, t0, t1, stagger, modo, arco: {px, py, R, angs}, cascada: {x, y, lado}` | una por una (0,09 s), sube 40 px con desenfoque; en arco el radio va de 50 a 100 % | fundido 0,3 s (el arco se recoge 35 %) |
| `cartaPersona` | `im, x, y, w, h, etiqueta, lado (−1 izq · 1 der), t0, t1, junta` | desde su lado, 640 px en 0,30 s, con estela | a su lado acelerando, 0,24 s |
| `fotoVidrio` | `im, x, y, w, h, lado, t0, t1, volteo` | como la carta, o volteando en Y con rebote | a su lado, 0,24 s |
| `tarjetaGira` | `items: [{im, txt, t}], x, y, w, h, t1` | nace chica y borrosa (0,7 → 1 en 3 c); un giro completo en Y de 10 c por ítem | fundido 0,15 s |
| `perfilSeguir` | `x, y, w, t0, t1, click, nombre, sub, avatar, boton, pulsado, solido` | widget; el cursor llega después de que aterriza | widget |
| `pildoraHablando` | `y, t0, t1, nombre, etiqueta, avatar, avatarVivo, avatarK` | widget | widget |
| `checklistGlow` | `x, y, w, filas: [[texto, tTick]], t0, t1, paso` | una fila cada 0,2 s; el ✓ hace pop 1,35 → 1 | widget |
| `llamadaClara` | `x, y, w, h, t0, t1, nombre, sub, avatar` | crece desde el centro 10 → 100 % en 13 c; los botones saltan al final | fundido 4 c |
| `telefonoSuena` | `x, y, r, t0, t1` | pop + vibra a ráfagas + ondas | fundido 0,2 s |
| `cursorClic` | `x, y, click, viaje, queda, desde: [dx, dy], dedo` | viaja al punto, se hunde 0,84 y suelta una onda | se apaga 0,15 s |
| `focoCara` | `t0, t1, escala` | las esquinas se cierran en 0,5 s; lo demás −22 % | 0,25 s |
| `resaltarGlow` | `t0, t1, box, desde, pin, etiqueta, etqDer, src` | foco −28 %, resplandor solo en paredes blancas, esquinas, flecha punteada que se dibuja, pin que late | 0,25 s |
| `capsulasColor` | `y, h, items: [{txt, ico, t}], t1` | sobreimpulso 0,45 → 1,08 → 1, ícono que rebota, chispas, barrido | sube 80 px y se desvanece 0,22 s |
| `capsulasIcono` | `y, h, items: [{txt, ico, t}], t1, tinte` | por la derecha en 0,34 s; el círculo crece y el ícono se dibuja | la empuja la siguiente, a la izquierda |
| `pildoraTipos` | `y, w, h, t0, t1, n, txt, cambios: [t…], tinte` | widget; el número rueda 1 → N; un punto por ítem | widget |
| `icoDibuja` + `ICO_SL` | `(g, clave, cx, cy, tam, col, q, ancho)` · claves: pin, edificio, terraza, bbq, piscina, gimnasio, acabados, apartamento, balcon, telefono, check | `q < 1` = el trazo se va dibujando | — |
| `anillosOrbita` / `iconosOrbita` | `cx, cy, r1, r2, t0, t1, giro, items: [{im \| ico, anillo, ang, tam, num}]` | los anillos se dibujan en 0,33 s; cada ícono nace en 0,25 y salta a 1,14 (6 c), 1 c de diferencia | se encogen 0,13 s |
| `selloVerificado` | `x, y, r, t0, t1` | aterriza girando −28° → 0 con chispas; el ✓ se dibuja | fundido 0,2 s |
| `corazonesSuben` | `x, y, ancho, t0, n, dur` | nacen de la palabra con pop y suben ondulando | se desvanecen |
| `fuegosFinAno` | `estallidos: [{x, y, t, r, n}], dur` | estallido con chispas, gravedad y titileo | — |
| `fotoPantalla` | `im, t0, t1, z0, z1, dx, filtro` | corte + destello blanco de 3 c; avance lento | corte |
| `fotoTraga` + `enFoto` | `im, t0, dur, cx, cy, empuje` → devuelve `{z, rot, cx, cy, p}` | llega de 3,4× y −24° a 1× y 0° en 8 c, con desenfoque radial y destello | corte |
| `planoOscuro` | `items: [{im, txt, t}], y, w, h, t1` | inclinada, desde la derecha en 0,3 s | a la izquierda, 0,25 s |
| `planoRevela` | `im, t0, t1, cx, cy, s, dur, lavado` | lavado + cuadrícula; la línea de escaneo revela el plano; destello al completar | fundido 0,18 s |
| `loteFantasma` | `lote: [4 pts], base: [4 pts], nadir, pisos, k, t0, tT, t1, lavado` | el contorno punteado se dibuja en 0,35 s; la torre sube piso a piso en 0,5 s | fundido 0,15 s |
| `objetoCae` | `im, x, y, w, t0, t1, vueltas` | cae con rebote, gira 1,5 vueltas en Y, péndulo que se apaga, destello | sube 260 px y se apaga 0,25 s |
| `stickerSalta` | `im, x, y, w, t0, t1` | 0 → 1,25 → 0,92 → 1 con giro que rebota; flota | se encoge 0,2 s |

### `recetas_nov29.js`

| Función | Firma `o = {…}` | Qué hace |
|---|---|---|
| `enPlano` | `(g, fn)` | dibuja en las coordenadas de la toma |
| `comentarioEsfera` | `tipo: "fb" \| "wa", x, y, w, nombre, texto, hace, reacciones, ini, colAv, lado, tScroll, v, yc, R, tinte, br, src, t0, t1` | comentario en vidrio oscuro: llega de un lado, rueda como en una esfera y sale por el otro (el de la V8) |
| `comentarioVidrio` · `comentarioRed` | igual, sin el rodar | comentario que se abre girando en Y (90 → 0° en 5 c) |
| `notiNov` | `x, y, w, app, titulo, texto, icono, t0, t1` | notificación iOS blanca que llega desde la derecha (`iconoHuella` es un ícono listo) |
| `tarjetaFoto` | `im, x, y, w, h, t0, t1, r, etiqueta, rot` | tarjeta redondeada con foto que sube detrás de la palabra; lleva rótulo |
| `fotoPixela` | `im, x, y, w, h, t0, t1, rot, etiqueta` | foto real que se arma por bloques en 8 c y sale al revés |
| `iconoPop` | `im, x, y, w, t0, t1, rot0, flota` | objeto que aparece al lado: 0,45 → 1,07 → 1 con desenfoque; flota; sale encogiéndose |
| `stickerPop` · `stickerLado` | lo mismo + `borde` · `desde (−1 \| 1)` | con borde de papel; `stickerLado` entra por un lado con estela |
| `pelotaRebota` | `im, t0, t1, x0, y0, x1, y1, s0, s1, saltos` | pelota que rebota desde el fondo hasta la palabra |
| `perroCorre` · `huellitas` | `im, t0, dur, y, w, dir` · `t0, x0, y0, x1, y1, n, paso, tam, col` | cruza de lado a lado · huellas una por una |
| `confeti` | `(g, t, t0, cx, cy, o)` | revienta desde un punto |
| `trazoMano` | `x, y, rx, ry, t0, ancho, col, glow` | elipse a mano que se dibuja en 5 c |

### `recetas_140.js`, `recetas_113.js`, `recetas_constructora.js`, `recetas_pinterest.js`

| Función | Firma `o = {…}` | Qué hace |
|---|---|---|
| `notiTransforma` | `x, y, w, t0, tc, t1, a: {app, titulo, txt, col, ini}, b` | notificación que se pellizca y renace como el resultado (corregir: el pellizco medido dura 12–13 c, el kit tiene 10) |
| `caosOrden` | `fondo, persona, mate, mensajes, t0, tPila, tOrden, n, destino` | lluvia de mensajes detrás y delante → pila → se ordenan en el sistema |
| `anilloTejido` | `fondo, persona, mate, cx, cy, rx, ry, t0, dur, ancho, colA, colB, logos, vel` | anillo mitad detrás y mitad delante, con logos en órbita |
| `fotoDetras` | `(g, im, t, t0, t1, {zoom, br})` | foto a pantalla completa detrás de la persona, con empuje lento |
| `posterObjeto` | `fondo, oscuro, palabra, colPal, obj, etiqueta, sobre, t0, acento, fuente, yObj, hObj` | palabra gigante detrás, objeto recortado delante, píldora |
| `antesDespues` | `antes, despues, fondo, t0, etiquetas, cta, palabraCta, acento` | vitrina en dos tarjetas-teléfono |
| `chatPantalla` | `fondo, nombre, mensajes: [{yo, txt, t0, dur}], notis, acento` | chat a pantalla completa con la persona detrás |
| `marcaMano` | `tipo, x, y, w, h, x2, y2, t0, dur, col, grosor, semilla` | círculo, subrayado, flecha, tachón o check a mano |
| `fichaLey` · `galeriaLampara` | `fondo, numero, ley, titulo, texto, resaltar, t0…` · `pared, foto, t0, anio, leyenda…` | documento-prueba · foto bajo un cono de luz (abogado) |
| `pilaTarjetas` | `items: [{titulo, valor}], t0, paso, total, fondo, tema, acento, titulo` | tarjetas que caen y se apilan + un total que cuenta |
| `pantallaCuarto` | `fondo, esquinas: {si, sd, id, ii}, contenido, luz, t0, wC, hC` | contenido en la pantalla del portátil, con perspectiva y luz |
| `_homografia113` + `_tri113` | `(src, dst)` | pega una imagen a 4 esquinas medidas |
| `pinMinutos` | `x, y (punta), t0, lugar, min, fondo, lado` | pin que cae + etiqueta de minutos en vidrio |
| `anilloAvance` | `cx, cy, r, pct, t0, t1, rotulo, dur` | anillo de avance de obra |
| `antesDespuesSL` · `parpadeoDiaNoche` | `antes, despues, rotA, rotD, t0, fondo, titulo` · `dia, noche, t0, ciclos, cada` | dos tarjetas sincronizadas · fachada que alterna día y noche |
| `ctaComentaSL` | `palabra, t0, fondo, logo, tLogo, whatsapp, nombre` | cierre con tarjeta de vidrio de WhatsApp + logo |
| `listaVidrio3D` · `rankingRevela` · `marcoHUD` | `filas: [{nombre, rol, estado, color}]` · `items: [{nombre, tag, tono}]` | lista que llega desde la cámara · ranking que se enfoca · visor fijo para series |

### `notificaciones_capas.js`, `telefono.js`, `efectos_v3.js`

| Función | Firma | Qué hace |
|---|---|---|
| `pintarNotis` · `notificacion` | `(t, E, uiB)` · `(x, y, w, app, titulo, txt, q, k)` | notificaciones Apple en DOM (datos `NOTI` en `esc.js`) · versión en canvas |
| `capaIso` | `(cx, cy, s, col, k, al)` | lámina isométrica de la vista explotada (datos `CAPAS`) |
| `telefono` | `(cx, cy, s, st, al)` con `st.ry`, `st.rx`, `st.rot`, `st.app`, `st.acento` | iPhone 3D real en CSS; `st.app` pinta una app propia en la pantalla |
| `chat` · `tecladoIOS` | `(guion, t, extra)` · `(g, X, Y, SW, SH, st, AC, kbH)` | estado del chat según el guion · teclado con teclas que se hunden |
| `broll` (v3) | `(n, t0, t, {vel, desde})` | pinta los cuadros de `comp/broll/<clip>/` (4 s, 30 cps, máx. 120 cuadros) |
| `objeto` · `gente` (v3) | `(im, cx, cy, w, rot, al, sombra)` · `(t, t0, yTop, al)` | objeto B/N del banco con sombra · multitud con celulares que se encienden |
| `adsManager` · `bannerIOS` (v3) | `(t, t0, y0, al)` · `(y, tit, txt, q, al)` | Meta Ads Manager con cursor · banner iOS oscuro que cae |

### `componentes/biblioteca/<ref>.js` (medidas cuadro a cuadro de sus refs)

| Función | Firma `o = {…}` | Qué hace | Ref |
|---|---|---|---|
| `dklCapsulas` | `x, y, w, h, empuje, t1, items: [{txt, t}]` | cápsula que nace de una gota (6 → 42 % del ancho en 5 c); la nueva empuja a la anterior (4 c), que queda asomada | Ddkl1qDIlCH C04 |
| `dklLlamada` | `x, y, w, h, t0, t1, nombre, sub, ini` | llamada de vidrio oscuro que crece desde el pecho (10 → 75 % en 13 c) | Ddkl1qDIlCH C06 |
| `dwzNoti` | `x, y, w, h, dx, t0, t1, nombre, texto, ini, colAv` | notificación que nace de un punto detrás de la cabeza (ancho 3 → 65 % en 6 c) y se corre a un lado | DewTzCzxR9q C05 |
| `dwzPildora` | `x, y, w, h, txt, t0, t1, col` | aro → se llena → respira → se estira → el texto sale del centro (16 c); sale al revés (12 c) | DewTzCzxR9q C06 |
| `dwzBurbujas` | `burbujas: [{x, y, txt, t, rot}], t1, etiqueta` | burbujas de chat que llueven alternando lados, inclinadas ±8–12° | DewTzCzxR9q C07 |
| `dwzBarra` | `x, base, alto, ancho, col, t0, t1` | barra vertical que crece desde abajo en 15 c | DewTzCzxR9q C08 |
| `ddhIconoNeon` | `path, x, y, tam, col, palabra, t0, t1, pops` | ícono de neón: brillo en el suelo → el trazo sube → escala 0,7 → 1 → su palabra | DdHguJfhYSU C05 |
| `ddhPildora` | `x, y, w, h, txt, t0, t1` | píldora de vidrio claro que sube 6 % en 5 c | DdHguJfhYSU C06 |
| `dceOrbita` | `ims, cx, cy, rx, ry, w, t0, t1, capa` | 8 tarjetas que nacen detrás de la cabeza, se abren en abanico y orbitan (≈ 15°/s) | Dc_EqJhRPKx C08 |
| `df5FotosCaen` | `ims, x, y, w, t0, t1, paso, dx, dy, borde` | fotos que caen y se apilan, una cada 4–5 c | Df-5A1_x_MS C09 |
| `dfiFicha` | `x, y, w, h, t0, t1, titulo, valor: {de, a, dur, fmt}, col` | ficha de vidrio que cae dando vueltas, con contador (la tarjeta de precio) | DfIP1uKu9xO C08 |
| `dfmRanuras` | `x, y, w, h, paso, t1, colNum, ranuras: [{n, t0, palabras}]` | ranuras 01/02/03 que se llenan con la voz y salen cayendo | Dfmt5VSOqjb C02 |
| `dsbAnillo` | `x, y, r, grosor, c1, c2, t0, t1, tv, dur, hasta` | anillo que se dibuja alrededor de la cabeza y se vacía como un reloj | DeSBBMIuNv5 C08 |
| `dgnkBanderin` | `x, y, w, h, col, t0, t1` | banderín que entra de la derecha en 3 c, detrás del titular | DgNKZn8MxvC C06 |

Fotos y números de cada código: `.claude/skills/efectos-texto/biblioteca/videos/<ref>/FICHA.md`.

## 4 · No usar

| Función | Por qué |
|---|---|
| `nodosGlow` | la línea 1-2-3: Juan, V7: «se ve muy feo» |
| `planosTipos` | 4 planos de 215 px: no se ven |
| `planosReales` | tarjeta blanca inclinada; Juan, v3: «mejor estaba el otro, tipo oscurito» |
| `abanicoFotos` · `resaltarZona` · `blinkSilueta` | versiones del 30-nov por la tarde, hechas «a ojo»; las reemplazan `abanicoGlow`, `resaltarGlow` y el destello doble (de `camara-after-effects`) |
| `semitono` | las refs lo usan fijo; aquí nada de semitono permanente |
| `aurora` | la malla de degradado sola es el cliché «IA» que él castiga |

## 5 · Piezas que aún salen con fundido en su sitio

La regla 6 de la skill pide salida con movimiento. Estas salen con un fundido corto porque así sale el widget en el motor de la skill comprada (0,2 s) o porque se hicieron de afán:

`tarjetaGira` (0,15 s) · `planoRevela` (0,18 s) · `loteFantasma` (0,15 s) · `selloVerificado` (0,2 s) · `telefonoSuena` (0,2 s) · `llamadaClara` (4 c) · `abanicoGlow` (0,3 s) · y todo lo que usa `_glWidget`: `pildoraHablando`, `checklistGlow`, `perfilSeguir`, `pildoraTipos`.

Mientras no se cambien: haz que su `t1` caiga en el corte, o en el cuadro en que entra lo siguiente.

## 6 · Pendiente: vive en un proyecto (no en `componentes/`)

Se copian del `piezas/extra.js` indicado. El más completo es `biblioteca/sl-torre3/piezas/extra.js`: arrastra todo lo de Iteria desde el VIDEO 2.

| Función | Qué hace | Proyecto |
|---|---|---|
| `personaEncima(g, al)` · `luego(fn)` · `elm(id)` | la persona encima de lo pintado · turno de pintado · elemento por id | sl-torre3, sl-segundo, iteria-v19 |
| `ventanaWeb` · `abanicoWebs` | web real en ventana de Safari · abanico de 5 webs, una por golpe de voz | iteria-v14 en adelante |
| `googleSERP` · `buscaGoogle` | Google en código: «tu negocio» sube al #1 | iteria-v14 / v15 en adelante |
| `appChatGPT` · `gmailApp11` · `appBloqueo` | apps dentro del iPhone 3D (`st.app`): ChatGPT, Gmail, pantalla de bloqueo con notificaciones | iteria-v14 / v18 / v15 |
| `appEcosistema` | app con interruptores iOS que un cursor prende, métrica viva y anillo | iteria-v15 |
| `icoApp` · `redEco` · `orbitaLogos` | ícono de app REAL · red que conecta apps con el agente · órbita 3D de logos alrededor de él | iteria-v15 / v16 |
| `liston` | listón de descuentos que cruza la pantalla | iteria-v15 |
| `tarjetaCanal` · `bannerApp` | tarjeta de Gmail, WhatsApp o Messenger · banner con el ícono real | iteria-v15 |
| `persRecorte` | él recortado delante de cualquier fondo | iteria-v15, abogado-* |
| `imagenFoco` | imagen B/N que entra en foco en 3 c y empuja lento | iteria-v19 |
| `capasAgente` · `vueloRasante` | el agente abierto en capas 3D · UI acostada con vuelo rasante | iteria-v19 |
| `carta3D` · `quadV` · `quadH` | capa 3D en 3 ejes · plano vertical u horizontal en perspectiva | iteria-v15 / v19, abogado-c1060 |
| `vidrioLiquido` | el vidrio líquido del VIDEO 12 (ya subido al kit como `vidrioIOS`) | iteria-v19 |
| `mapa3D` · `fotoCiudad` · `pin3D` | mapa DANE 3D aprobado (VIDEO 2 v2) | solo iteria-v14 |
| `escenaMapa3D` · `remarco` | maqueta OSM de la ciudad con ruta y etiquetas · barrido que vuelve la torre un plano de líneas y la devuelve a la realidad | sl-colina (`comp/colina2.html`, `comp/colina.html`) |
| `comentarioSL` · `pildoraSL` · `broteSL` · `portalSL` · `fotoFullSL` · `pelotaSL` · `brollF` · `finCierre` | piezas de Torre 3: comentario, píldora con check, brote de tarjetas, portal detrás de ella, foto con latigazo, pelota como punto de la «i», B-roll real encima, cierre | sl-torre3 |
| `cuadroPila3D` | cuadros apilados en perspectiva | abogado-c1060 |
| `tarjetaJoya` · `objOro` · `carruselJoyas` | tarjeta de joya, formas de oro que orbitan, carrusel 3D de productos | SOLO en `~/EditorVideosPro/cache/joyeria-argollas/piezas/extra.js` (sin archivar en la biblioteca) |

## 7 · Pendiente: falta construir

Recetas con números en `catalogo.md`. Orden sugerido por lo que Juan marcó el 30-nov:

1. Tarjeta de perfil de Instagram que voltea en 3D (el giro ya está en `tarjetaGira`; falta el contenido de perfil).
2. Mapa con puntos que brillan detrás de la persona.
3. Mosaico de tarjetas de video detrás de ella.
4. Ícono 3D tipo app que salta a su lado (hoy: `iconoPop` con una imagen).
5. Tarjeta de neón con calendario · cronómetro sobre el portátil.
6. `naceRaya` (Dynamic Island) · `naceDe` (boca, pecho, mano, celular) · `porDetras` · `morphForma` · `vidrioVivo` · `cajaEscribe`.
7. `documentoReal` (hoja + censura) · portal de B-roll en el kit · doble exposición.
8. `carruselPaso` · `tarjetaPuerta` · `edificioSeConstruye` · `recorteEscenario` · orbe de three.js (ver `tres_d.md`).

## Agregadas el 1-dic (segundo video de la constructora v8, tramo en estudio blanco)

| Pieza | Qué hace | Función | Cuándo |
|---|---|---|---|
| Estudio blanco | fondo blanco cálido con degradé, cuadrícula tenue y viñeta; tapa la toma entera | `fondoEstudio(g, al)` | tramo tipo After Effects cuando la toma es oscura o la persona no debe salir |
| Toma o foto en tarjeta | la toma (`#cv`) se ENCOGE a una tarjeta, o una foto llega volando de un lado; flota y se va | `tomaEnTarjeta(g, t, {src, ent: "encoge"/"izq"/"der", sal, x, y, w, h, cx, cy, zoom, filtro})` | mostrar la toma o una foto del cliente sobre el estudio |
| Del plano al render | hoja con cuadrícula: el plano en líneas (sacado del render con detección de bordes) se dibuja con un lápiz rojo; en «planos» el render real lo llena con un escaneo | `planoARender(g, t, {lineas, foto, x, y, w, t0, tDib, durDib, tF, t1, etiqueta})` | «sobre planos», «lo que viene», obra que aún no existe — con el RENDER OFICIAL |

Líneas del render: `ffmpeg … -vf "scale=1100:-2,format=gray,gblur=sigma=1.1,edgedetect=low=0.10:high=0.26,format=rgba,geq=r=24:g=28:b=40:a='min(255\,1.7*r(X\,Y))'"` (en `geq` no existe `lum`: usa `r`).


# Referencias Pinterest (11-nov) · Lote A: 10 videos

> **Fuente:** solo las hojas de cuadros de `hojas_refs/`. Ningún mp4 se abrió.
> - Hojas normales: un cuadro cada 1,7–3,9 s, según la duración.
> - Hojas densas de 24 cuadros (`<id>_n24.jpg`): 1133147, 1006273, 1134555…313823 y 1037164.
> - Lo que pasa entre cuadros no se ve. Cuando algo se deduce, se dice.
>
> **Convenciones:**
> - `c` = cuadros a 30 fps.
> - Curvas del motor: `eo` (ease-out), `eb` (ease-out con rebote), `eio` (ease-in-out).
> - Coordenadas sobre un lienzo de 1080×1920.
> - «Persona» = cuadro de `vivo/` + mate MODNet.
> - Todos los videos son verticales 9:16, de 720×1280.

---

### 1006273110516064525 · «Raw file vs Final Video, naranja» (22,97 s · 9:16 · 60 fps)

- **Qué pasa:**
  - **0,0:** el marco ya está armado y no se ve entrada.
    - Fondo: degradado vertical de durazno a naranja.
    - Tarjeta «Raw file» pequeña a la izquierda, en B/N.
    - Tarjeta «Final Video» grande a la derecha, a color, con el subtítulo «I think the **biggest** *challenge*».
  - **0,96–2,87:** inserto dentro de la Final.
    - Página blanca que se vuelve naranja, con el título «Aussie creators / finding community».
    - Un avatar circular al centro con aro.
    - Tres avatares pequeños giran sobre un anillo fino: en 1,9 y 2,9 s están en posiciones distintas.
  - **3,8–4,8:** vuelve la persona, con palabras sueltas blancas pequeñas («Because», «like»).
  - **5,74:** la tarjeta se llena de rayas verticales finas, un barrido de líneas.
  - **6,7:** dos barras naranjas, «4 years» y «5 years», con la cifra grande adentro. La segunda es más alta.
  - **7,66–10,5:** una tarjeta de comentario entra desde la izquierda.
    - En 7,66 todavía está desenfocada y a medio camino.
    - Lleva un avatar memoji y el texto «so far there's been no spaces…», que se escribe.
    - Tiene un botón naranja. En 9,57 un cursor naranja hace clic.
  - **11,5–12,4:** cambia de hablante: «It's really **frustrating** *because*».
  - **13,4–15,3:** interior negro.
    - Avatares circulares con aro de color (azul, blanco, violeta) caen dejando una estela naranja brillante, como cometas.
    - Manchas naranjas desenfocadas en los bordes.
  - **17,2:** «questions» dorado, con copias de contorno difusas encima (eco).
  - **19,1–22,0:** «I think tall **poppy syndrome** is really big here» y luego «In Australia».
  - La Raw siempre muestra el mismo instante que la Final, sin grado ni texto, y cambia de toma junto con ella.
- **Técnicas clave:**
  - vitrina antes/después en dos tarjetas con sombra;
  - UI animada **dentro** de la tarjeta: órbita de avatares, barras que suben, comentario que se escribe con cursor y avatares que caen con estela de luz;
  - subtítulo de dos voces con degradado dorado;
  - crudo desaturado.
- **Letra:**
  - Sans geométrica (tipo Inter o SF) en minúsculas.
    - Normal: blanca, de unos 28 px.
    - Palabra clave: negrita con degradado dorado→naranja, unas 2,5 veces más grande.
    - Complemento: serif cursiva pequeña debajo («challenge», «because»).
  - Las etiquetas son pastillas naranjas sólidas con texto blanco de unos 22 px, montadas sobre el borde superior de cada tarjeta.
  - Las entradas no se distinguen a esta cadencia. Las copias de contorno sobre «questions» sugieren una entrada con eco.
- **Color y fondo:**
  - degradado de #F9C9B0 aproximado a #F06A1E;
  - tarjetas con sombra fuerte hacia abajo a la derecha;
  - insertos en blanco con el naranja entrando por la esquina inferior derecha;
  - solo naranja, blanco y negro.
- **Transiciones y ritmo:**
  - el marco nunca se mueve: todo cambia **dentro** de la tarjeta Final;
  - un inserto cada 2–3 s en los primeros 11 s; después, el cambio de hablante marca el corte cada 2–5 s;
  - los insertos ilustran lo que se dice («Aussie creators» → comunidad en órbita);
  - cortes secos dentro de la tarjeta y un barrido de rayas en 5,7 s.
- **Cómo construirlo en nuestro motor:**
  - **Marco:**
    - tarjeta chica en (80, 790, 330×590), radio 28; tarjeta grande en (400, 430, 590×1040), radio 34. La grande pisa unos 10 px de la chica;
    - sombra `shadowBlur 50`, desplazamiento (18, 28), `rgba(0,0,0,.35)`;
    - etiquetas con `pastilla()` de fs 26, centradas en el borde superior.
    - En Iteria: fondo Synapsis→Cosmos o blanco con cuadrícula, pastillas Neural con texto Cosmos.
  - **Tarjeta chica:** el cuadro de `vivo/` del mismo `n`, sin subtítulos ni insertos, con `ctx.filter = "grayscale(1) contrast(1.1) brightness(.95)"` y recorte `roundRect`.
  - **Tarjeta grande, en dos pases:**
    1. se renderiza el reel normal;
    2. una página «vitrina» dibuja en cada cuadro el cuadro `n` del reel, escalado dentro de la tarjeta, y el `vivo/` en B/N en la chica.

    Cuesta dos `drawImage` por cuadro. Sin el segundo pase, los subtítulos DOM no caben en la tarjeta.
  - **Órbita:**
    - anillo de radio 150, trazo blanco al 40 % de 2 px;
    - tres avatares de 32 px de radio en el ángulo `θ0 + 2πi/3 + 0,6·t` (rad/s);
    - cada uno entra con `eb` de 0 a 1 en 9 c, escalonados 4 c.
  - **Barras:**
    - alto = `H·eo((t−t0)/0,5)`; la segunda arranca 6 c después;
    - la cifra con odómetro (receta 17).
  - **Comentario:**
    - entra con `vidrio` blanco de x −300 a 0 en 10 c `eo`, con blur de 12 a 0;
    - el texto se escribe a una letra cada 2 c;
    - el cursor llega con `eio` en 12 c; el clic escala 1 → 0,85 → 1 en 6 c, más `anillos`.
  - **Caída con estela:**
    - `y = y0 + 900·eio(u)`;
    - estela: degradado lineal Neural→transparente de 140 px por encima del avatar, en `lighter`;
    - manchas: degradados radiales Neural al 40 % que derivan en los bordes.
  - **Barrido de rayas:** 40 líneas verticales de 2 px. Cada una crece de 0 al 100 % del alto con 1 c de retraso (0,45 s en total).
  - **Subtítulo:** el `#` del motor con degradado Neural→blanco (`background-clip:text`) y el `~` serif debajo.
  - No necesita imágenes IA: solo la grabación del cliente y avatares genéricos.
- **¿Ya lo tenemos?:** en parte.
  - Sí: persona en tarjeta (`RECT.der`), `pastilla`, subtítulo de dos voces (`~`), `anillos` y odómetro.
  - No: la vitrina de dos tarjetas (pendiente §2.4), la órbita, las barras con caída con estela y el barrido de rayas.
- **Dificultad 3 · Utilidad 5.**

---

### 1037164989210560971 · «Sem/Com Modress: prensa, grados y fugas de luz» (20,24 s · 9:16 · 25 fps)

- **Qué pasa:**
  - **0–1,7:** vitrina «SEM MODRESS» (chica, izquierda) y «COM MODRESS» (grande, derecha).
    - Fondo casi negro con un haz violeta diagonal desde arriba a la derecha y una interfaz de editor desenfocada detrás.
    - Logo «studio_modress» arriba al centro.
    - Subtítulos blancos pequeños, palabra por palabra, a la altura del pecho («pega», «números», «brasileira»).
  - **1,7–2,5:** la tarjeta grande pasa a blanco. En 1,69 se asoma un texto por la izquierda: la página entra deslizando.
  - **2,5–5,1:** recorte de periódico digital.
    - Etiqueta roja con la fecha.
    - Titular serif negro: «Brasil tem 94 milhões de dependentes de bolsas do governo.».
    - Un **resaltador amarillo avanza** sobre el titular: en 3,4 cubre poco y en 4,2 la línea entera.
    - Párrafo gris y una polaroid inclinada unos 8° con el pie «Presidente do Brasil».
    - La página se acerca despacio (escala de ~1,0 a ~1,25 entre 3,4 y 5,1 s).
    - En 5,06 la foto se tiñe de amarillo y gira.
  - **6,7:** «ganha um **salário** *mínimo.*»: «salário» grande, blanco y con brillo naranja; «mínimo.» rojo y en cursiva.
  - **7,6–8,4:** interior negro: «Eu não **sobrevivo** com um salário *mínimo.*».
    - «sobrevivo» entra desenfocado: en 7,59 es un fantasma gris y en 8,43 ya está nítido.
    - «mínimo.» en serif cursiva gris.
  - **8,4** (hoja normal): una fuga de luz naranja-blanca quema la tarjeta, con «Se você».
  - **9,3–11,0:** la persona en B/N con una palabra en rojo; en 10,96 pasa a un duotono ámbar.
  - **12,6–14,3:** «eu não **invisto**» y «ainda estou **devendo** sei lá quanto»: palabra clave grande con brillo blanco y palabras chicas alrededor.
  - **15,2–16,0:** clip de película (El lobo de Wall Street); la cifra pasa de «35%» verde-amarillo a «40%» rojo.
  - **16,9–18,6:** toma de calle en contrapicado (otro clip de terceros).
  - **18,5–19,4:** fuga de luz naranja y luego las **dos** tarjetas muestran «Flow», en script blanca, sobre una escena de bar.
- **Técnicas clave:**
  - vitrina antes/después;
  - recorte de prensa con resaltador animado y polaroid;
  - corte a negro tipográfico;
  - cambio de grado como énfasis (B/N, duotono ámbar);
  - fuga de luz como transición;
  - cifra que cambia de color.
- **Letra:**
  - Subtítulos en sans bold pequeña, en minúsculas, de unos 30 px.
  - Palabra clave en sans black, unas 3 veces más grande y con resplandor.
  - Acento en serif cursiva roja o gris.
  - Prensa en serif de periódico negrita (tipo Tiempos o Georgia).
  - Las palabras entran por desenfoque: se ve en «sobrevivo».
- **Color y fondo:**
  - negro #050508 con un haz violeta (≈#5B2BE0) y UI desenfocada;
  - tarjetas con borde blanco fino de 2 px y radio de unos 24;
  - etiquetas en pastilla blanca con texto negro;
  - acentos rojo, amarillo y naranja.
- **Transiciones y ritmo:**
  - el más rápido de las vitrinas: un inserto o un tratamiento nuevo cada 1,7–2,5 s;
  - el inserto cae sobre la palabra (el titular sale cuando dice «94 milhões»);
  - transiciones: corte, deslizamiento lateral de la página y fuga de luz.
- **Cómo construirlo en nuestro motor:**
  - **Fondo:**
    - `fondoOscuro` (Cosmos);
    - haz: degradado lineal a 35°, 0 → `rgba(123,94,167,.55)` → 0, de 500 px de ancho, en `screen`;
    - detrás, la NLE propia (`nle`) con `blur(18px)` al 25 %.
  - **Tarjetas:** como la vitrina de 1006273, con borde `rgba(255,255,255,.6)` de 2 px.
  - **Prensa:**
    - `div` blanco recortado a la tarjeta, con el titular en serif;
    - resaltador: un rect Neural al 45 % detrás de cada línea, con ancho = `ancho_línea·eio((t−t0)/0,35)`; la línea 2 arranca cuando termina la 1;
    - polaroid: imagen B/N con marco blanco de 14 px, de −8° a −4°, cae con `eb` en 10 c;
    - zoom de la página de 1,0 a 1,2 en 2,5 s.
  - **Corte a negro:**
    - la tarjeta se llena de #000;
    - la palabra entra con blur de 18 a 0 y opacidad de 0 a 1 en 8 c, y sale con blur de 0 a 14 en 6 c.
  - **Grado de énfasis:**
    - B/N: `grayscale(1) contrast(1.15)` mientras dura la palabra;
    - duotono: la persona en grises más un rect Neural o Synapsis en `color` o `multiply` (el mismo truco del tinte turquesa de `split.js`).
  - **Fuga de luz:** 2 o 3 degradados radiales Neural→blanco que cruzan la tarjeta en 10–12 c en `screen`, con el pico de brillo en el corte.
  - **Clips de películas:** **no** (derechos). Se cambian por imágenes B/N de Higgsfield con deriva, o por la UI propia.
- **¿Ya lo tenemos?:** en parte.
  - Sí: `nle`, `fondoOscuro`, el tinte de `split.js`, `vidrio` y el contador.
  - No: la prensa con resaltador (pendiente §7.5 «Periódico editorial»), la fuga de luz y la vitrina.
- **Dificultad 3 · Utilidad 4.**

---

### 1081426929296439527 · «Before/After UNFOLD 2025, violeta editorial» (67,4 s · 9:16 · 30 fps · hoja cada 2,1 s)

- **Qué pasa:**
  - **El marco es fijo todo el video:**
    - fondo violeta degradado (≈#4A2A8F → #170D35);
    - «Before» chica a la izquierda y «After» grande a la derecha, con la etiqueta en pastilla lavanda **por encima** de la tarjeta, sin tocarla;
    - texto vertical «UNFOLD 2025» en el borde izquierdo y marcas pequeñas (11, 12, 21 y flechas) en los dos bordes, como folio de revista;
    - una tarjeta de perfil de Instagram (avatar 3D, «joosalgado_» y bio) bajo la Before;
    - «@joosalgado_» abajo al centro.
  - **0,0:** «*Geração* zero»: serif cursiva gruesa blanca con «zero» en sans pequeña.
  - **2,1:** dentro de After, una página oscura con textura y una «G» caligráfica roja gigante, con un logo pequeño arriba y un código de barras abajo (estructura de póster).
  - **4,2:** fuga de luz rojo-naranja en la parte alta de la tarjeta, con «Estão falando».
  - **6,3 y 10,5:** «se o chefe *Direciona*» y «o menino *não faz*».
  - **12,6–14,7:** póster blanco con **regla** en los dos bordes (marcas y números del 04 al 12).
    - «95» en serif roja y «dos jo…» en cursiva negra, entrando letra a letra (está incompleto en el cuadro).
    - Luego «já do» en rojo.
  - **16,8–23:** solo subtítulos pequeños («ou simplesmente», «e vazou.», «onde», este último arriba, junto a la cabeza).
  - **25,3:** **barras negras** arriba y abajo dentro de After (letterbox), con «foi construída».
  - **27,4:** «e redes sociais / por jogos»: la cabeza tapa parte de «sociais», es texto **detrás de la persona**.
  - **33,7:** After partida en horizontal: arriba, B-roll de una tablet con un menú de comida y una mano tocando; abajo, la persona.
  - **35,8:** póster blanco con regla y letras rojas cursivas que **siguen una curva**, cada una girada (texto en trayectoria), junto a «transtor…».
  - **46,3:** punch-in de unos 1,3× («aonde»).
  - **44,2, 56,9 y 1:05,3:** «e se você *quer vender*», «essa geração *Será grande*» y «já sabem jogar *Novo jogo.*», este con **subrayado rojo a mano**.
  - Before muestra la misma toma sin grado.
- **Técnicas clave:**
  - vitrina antes/después con decoración editorial (folio, regla, código de barras, perfil de IG);
  - póster suizo;
  - texto en trayectoria;
  - letterbox;
  - pantalla partida dentro de la tarjeta;
  - texto detrás de la persona;
  - subrayado a mano;
  - punch-in.
- **Letra:** es **nuestro estilo A** casi exacto.
  - Sans regular blanca pequeña (26–30 px) para lo normal.
  - Serif cursiva negrita (tipo Playfair Display Bold Italic), unas 2 veces más grande, para la palabra fuerte, con mayúscula inicial («Direciona», «Novo jogo.»).
  - Pósters: serif roja y cursiva negra.
  - La entrada no se ve a 2,1 s; «dos jo» incompleto indica que entra letra a letra.
- **Color y fondo:**
  - violeta cercano a Synapsis #7B5EA7, pero más saturado;
  - lavanda en las pastillas;
  - rojo como acento puntual;
  - blanco en los pósters.
- **Transiciones y ritmo:**
  - una sola toma fija de la persona sentada en plano general;
  - el subtítulo cambia cada 0,6–1 s;
  - un inserto cada 8–10 s (2,1 · 4,2 · 12,6 · 25,3 · 33,7 · 35,8);
  - el más lento del lote: sostiene con la tipografía.
- **Cómo construirlo en nuestro motor:**
  - **Marco:**
    - Before en (64, 500, 320×730), After en (385, 365, 620×1135), con la pastilla «After» en y = 290;
    - folio: `texto()` rotado −90° con «ITERIA 2026» en x = 30, marcas de 10 px y números SF de 18 px gris al 50 %;
    - perfil: `vidrio` pequeño con avatar, «@iteria.ai» y 3 barras grises.
  - **Póster suizo:**
    - rect blanco;
    - regla: un tick de 12 px cada 80 px, con número de 14 px;
    - código de barras: 40 rects con ancho determinista `R(i)`;
    - letras rojas: opacidad de 0 a 1 y `translateY` de 20 a 0 en 4 c, escalonadas 2 c.
  - **Texto en trayectoria:**
    - curva Bezier o seno P(s);
    - para la letra i: `s_i = s0 + avance acumulado`, luego `translate(P(s_i))`, `rotate(atan2(P'(s_i)))` y `fillText`;
    - se anima s0, para que la palabra «corra», o se revela letra por letra.
  - **Letterbox:** dos rects negros que crecen de 0 al 22 % del alto de la tarjeta en 8 c `eio`.
  - **Pantalla partida en la tarjeta:**
    - recorte arriba con imagen B/N y deriva, o `E.menu` de v11 en lugar del B-roll de la tablet;
    - línea blanca de 2 px al 60 %.
  - **Texto detrás:** `BH` más `mates.py` del tramo.
  - **Subrayado:** `trazo()` Neural o rojo de 6 px en 0,3 s.
- **¿Ya lo tenemos?:** en parte.
  - Sí: subtítulo estilo A (`~`), `BH`, `trazo` y `E.menu`.
  - No: la vitrina, el póster con regla, el texto en trayectoria y el letterbox.
- **Dificultad 3 · Utilidad 5.**

---

### 1086774953833649800 · «DM de Instagram con karaoke» (126,3 s · 9:16 · 23,976 fps · hoja cada ~3,9 s, faltan momentos)

- **Qué pasa:**
  - **0,0:** la persona en un set oscuro y cálido (mesa de madera, lámpara). Una notificación oscura de Instagram flota a la izquierda, a la altura del pecho: «Devin Jatho started following you».
  - **3,9–11,0:** **DM de Instagram a pantalla completa.**
    - Encabezado «New Follower» con avatar, flecha e íconos.
    - Va encima del video de la persona, oscurecido al ~75 % y desenfocado.
    - Burbujas azules (≈#3797F0) que se escriben.
    - **La palabra que está leyendo lleva un recuadro amarillo** («video **to**», «[Name]**,**»): karaoke dentro de la burbuja.
  - **11,8:** «NOW YOU SET / THE FRAME OF»: sans extendida black en mayúsculas, blanca y con brillo, dos líneas sobre el pecho.
  - **15,8 y 23,7:** las burbujas flotan **sobre la persona**, sin pantalla completa. La de arriba está desenfocada y la nueva, nítida, con su palabra amarilla.
  - **27,6:** «Follower» en manuscrita blanca con brillo.
  - **31,6:** «**BIGGEST** / PROBLEM», con BIGGEST en amarillo.
  - **39,5:** pastilla de vidrio gris: «I want to lose weight».
  - **47,0–1:11:** de nuevo el chat a pantalla completa, con la conversación creciendo.
    - Las burbujas viejas suben, se aclaran y se desenfocan; la nueva queda nítida abajo.
    - El resaltado avanza.
    - **1:11:** «✓ QUICK SUMMARY» con una burbuja de borde amarillo (tarjeta de resumen).
  - **1:15–1:27:** más mayúsculas extendidas («THEN AFTER / YOU SEND», «EVERYONE / IS OPEN»).
  - **1:30–1:46:** burbujas y una notificación de Instagram flotando a la derecha del pecho.
  - **1:50–1:54:** «*Conversion Optimized* / **AUTOMATION**».
    - Cursiva fina blanca más mayúscula black itálica roja con brillo rojo.
    - Debajo, un abanico de tarjetas UI rojas.
    - Notificación de Stripe: «You've received $5,287 from Nicholas».
  - **1:58:** tarjeta oscura de una plataforma de cursos, «New Curriculums», con miniaturas sobre las manos.
  - **2:02:** notificación arriba: «Here you go handsome man».
- **Técnicas clave:**
  - UI de chat a pantalla completa sobre el video oscurecido;
  - **karaoke de palabra dentro de la burbuja**, sincronizado con la voz;
  - profundidad de campo según la antigüedad del mensaje;
  - subtítulos en mayúscula extendida con brillo;
  - notificaciones flotantes;
  - abanico de tarjetas UI.
- **Letra:**
  - Subtítulo en sans extendida black (tipo Druk Wide o Monument Extended), en mayúsculas, con interlineado de ~0,9. Blanca con resplandor suave y la palabra clave en amarillo.
  - Acentos: manuscrita («Follower») y cursiva fina («Conversion Optimized»).
  - La UI usa la sans de sistema.
  - La entrada no se distingue a esta cadencia.
- **Color y fondo:**
  - set real oscuro y cálido;
  - azul de Instagram, amarillo del resaltado y rojo en el bloque de automatización.
- **Transiciones y ritmo:**
  - alterna bloques: persona con mayúsculas (4–8 s) y chat a pantalla completa (8–25 s);
  - dentro del chat algo cambia en cada palabra (el resaltado);
  - el chat entra cuando la frase lo nombra («you send…»).
- **Cómo construirlo en nuestro motor:**
  - **Fondo:** la persona `full` con `ctx.filter = "blur(14px) brightness(.35)"` en los tramos de chat, con una transición de 8 c `eio`.
  - **Chat:**
    - el guion y las burbujas de `chat(guion, t)` de `telefono.js`, pero sin iPhone, en el lienzo completo;
    - encabezado: avatar de 56 px, nombre SFB 34 y «en línea»;
    - burbujas de radio 34, SF 34 px;
    - colores Iteria: las propias en Neural con texto Cosmos y las ajenas en #1E1E2E con texto blanco.
  - **Karaoke:**
    - cada burbuja guarda sus palabras con su `inicio_s` (las mismas `PAL` del motor);
    - en cada cuadro se busca la palabra activa y se dibuja un `roundRect` de radio 6 detrás, en Synapsis al 70 % o blanco al 25 %;
    - su x y su ancho se interpolan de la palabra anterior a la actual en 3 c `eo`, para que el recuadro **viaje**.
  - **Profundidad:**
    - para el mensaje de edad k (0 = el más nuevo): blur = `min(8, 3k)` px y alpha = `1 − 0,22k`;
    - cuando llega uno nuevo, todos suben su alto con `eb` en 10 c.
  - **Resumen:** `vidrio` con borde Neural de 3 px y `check()` dibujado en 8 c.
  - **Abanico:**
    - 5 `vidrio` de −12° a +12°, con origen abajo;
    - se abren escalonadas 3 c con `eb`;
    - encima, `pintarNotis` («Iteria · Nuevo cliente agendado»).
  - **Mayúsculas extendidas:** no son su letra. Se mantiene el estilo A y solo se copia el brillo (`shadowBlur 24` blanco al 45 %).
  - No necesita IA.
- **¿Ya lo tenemos?:** en parte.
  - Sí: `chat()` (WhatsApp dentro del iPhone), `pintarNotis`, `vidrio` y `check`.
  - No: el chat a pantalla completa con karaoke y con desenfoque por antigüedad.
- **Dificultad 2 · Utilidad 5.** Iteria vende agentes de WhatsApp: es su producto en pantalla.

---

### 1086986060093505821 · «El grito: galería con lámparas» (42,17 s · 9:16 · 30 fps · hoja cada 2,0 s)

> Es la segunda vez que guarda esta referencia: ya estaba en §2.1 como receta pendiente.

- **Qué pasa:**
  - **0,0:** óleo o imagen IA de Munch pintando junto a una ventana. Título: «What if / *Fear* / could be», con «Fear» en serif didona cursiva roja gigante y las palabras chicas en sans blanca.
  - **2,0:** pared de paneles de madera con una lámpara de cuadro encendida (cono cálido).
    - «189» blanco con bisel y un «2» fantasma que está entrando: el año se escribe dígito a dígito.
    - Barra roja debajo.
  - **4,0:** retrato de Munch de pie en un paisaje noruego con bandera, y una **etiqueta de cinta amarilla** inclinada: «EDVARD MUNCH».
  - **6,0:** el cuadro con marco dorado cuelga inclinado unos 15° bajo la lámpara (se balancea), con «THE SCREAM» en sans redondeada black con bisel sobre la pared.
  - **8,0:** plano abierto del pasillo: el cuadro pequeño, con «Oil», «Pastel» y «Paper» alrededor. La cámara se alejó.
  - **10,0:** collage B/N de fotos inclinadas y superpuestas, con un texto rojo al centro que no se lee.
  - **12–16:** la cámara **rodea** el cuadro (giro 3D de unos 25° hasta quedar de frente) y se acerca. En 16 aparecen «Fear» e «Isolation» sobre el cuadro.
  - **18,1:** pared roja oscura con cuadrícula y un cono de luz desde arriba, con una sola palabra: «*a*».
  - **20–24:** pared blanca con 4 versiones del cuadro en 2×2. La cámara se desplaza; aparecen «*Paint*» y «*Pastel*» en serif cursiva negra.
  - **26,1:** una **lupa en cápsula** de vidrio con borde rojo brillante revela una inscripción a lápiz sobre el cuadro.
  - **28,1:** tapete de corte verde con cuadrícula; el cuadro entra girado desde abajo, en un barrido rápido.
  - **30,1:** el cuadro centrado sobre el tapete. Arriba, «Could only have been painted by a Madman», con cada palabra a una altura distinta.
  - **32,1:** fondo azul petróleo con un cono cenital y el cuadro pequeño.
  - **34,1:** negro con grano y **palabras sueltas en posiciones dispersas**: «it», «a», «became», «symbol», «of».
  - **36,1:** «EDITORS» girado unos 15° en 3D.
  - **38–40:** plano cenital de 4 manos con tarjetas del ícono de After Effects; «EDITORS» al centro y luego una barra de búsqueda de vidrio con «EarnEdits.com» (CTA).
- **Técnicas clave:**
  - espacio 3D continuo (pared, lámparas, cámara que viaja);
  - conos de luz;
  - marco 3D con sombra y balanceo;
  - año que se escribe;
  - cinta adhesiva;
  - lupa en cápsula;
  - collage;
  - tapete de corte con cuadrícula;
  - palabras dispersas;
  - CTA con barra de búsqueda.
- **Letra:** tres familias.
  - Serif didona cursiva: «Fear», «Paint», «Pastel», «a».
  - Sans redondeada black con bisel, en mayúsculas: «THE SCREAM», «EDITORS», «1892».
  - Sans neutra pequeña: «Oil», «it», «became».
  - Entran palabra por palabra.
- **Color y fondo:**
  - marrón cálido con luz ámbar, luego blanco, verde tapete, azul petróleo y negro con grano;
  - el rojo es el acento constante (Fear, barra, lupa).
- **Transiciones y ritmo:**
  - una idea cada ~2 s;
  - casi no hay cortes: la cámara se mueve dentro del mismo espacio;
  - hay cortes de fondo en 18, 20, 28, 32 y 34 s.
- **Cómo construirlo en nuestro motor:**
  - **Pared:** imagen de Higgsfield (pared de paneles vacía, 2K) como plano de fondo con parallax, o pared por código (degradado más rects de moldura con sombra interior).
  - **Lámpara y cono:**
    - degradado radial elíptico (`ctx.scale(1, 2.2)`) desde la lámpara, de blanco cálido a 0, en `screen` al 60 %;
    - en Iteria: blanco frío o Neural tenue.
  - **Cuadro:**
    - DOM con la imagen (obra, UI del cliente o imagen IA) y su marco;
    - `perspective(1400px) rotateY(θ) rotateX(φ)`, con θ de 25° a 0° en 3 s `eio`;
    - `drop-shadow(30px 40px 40px rgba(0,0,0,.5))`;
    - balanceo: `rotateZ = 4°·sin(2π·0,6t)·e^(−t)`.
  - **Cámara:** un contenedor «mundo» con traslación y escala por fotogramas clave Hermite (`zAt()` del túnel, receta 2: el punto repetido es una pausa).
  - **Año:**
    - odómetro (receta 17), o dígitos que entran con blur de 10 a 0, uno cada 5 c;
    - la barra crece de 0 al 100 % en 10 c.
  - **Cinta:**
    - polígono Neural con bordes en zigzag (dientes de 4 px), girado −6°, con texto SFB 34 en Cosmos;
    - entra con escala de 1,2 a 1 en 5 c, con sombra.
  - **Lupa en cápsula:** `lupa` de v07 cambiada a un `roundRect` de 260×90, con borde rojo de `shadowBlur 30` y la segunda imagen (lo oculto) recortada adentro.
  - **Palabras dispersas:** posiciones fijas a mano; cada palabra en su `inicio_s`, con blur→nítido en 6 c.
  - **CTA:** `vidrio` en pastilla con «iteria.ai» que se escribe y una lupa.
  - Los óleos y las fotos de época se cambian por las 5 imágenes B/N de Higgsfield, enmarcadas.
- **¿Ya lo tenemos?:** no (§2.1 sigue pendiente). Piezas sueltas sí: la cámara Hermite del túnel, el odómetro, `lupa` y `vidrio`.
- **Dificultad 4 · Utilidad 4.** Ideal para historias de marca o casos de cliente; no para el formato diario a cámara.

---

### 1102537552557610649 · «Rovix: 5$ Edit vs Our Work, claro con cuadrícula» (19,87 s · 9:16 · 30 fps · hoja cada 1,66 s)

- **Qué pasa:**
  - **El marco es fijo:**
    - fondo gris muy claro con **sombra de hojas o ventana** (gobo) arriba a la izquierda;
    - **cuadrícula técnica fina**: líneas grises de 1 px con cruces «+» en las intersecciones;
    - una **banda verde oscura diagonal** que pasa por detrás de las tarjetas de borde a borde;
    - logo negro de Rovix Studios arriba;
    - etiquetas «5$ Edit» (izquierda) y «Our Work» (derecha) en sans negrita cursiva gris oscuro;
    - «DM for work» y «@rovix.studios» debajo.
  - La chica muestra la toma cruda de una agente inmobiliaria en una cocina. La grande, la misma toma editada y más cerrada, con texto.
  - **0,0:** «Most **Agents**», con «Agents» grande en violeta oscuro.
  - **3,3:** «how I / **Work**», en verde azulado con brillo.
  - **5,0:** «when I / **Take** a / **Listing**»: «Take» **gigante en gris translúcido detrás** y «Listing» en verde lima con brillo.
  - **6,6:** «doing professional *Photos*» y una **pila de fotos de la casa** que aparece.
  - **8,3:** «3D tours» en violeta, con miniaturas que saltan abajo.
  - **11,6:** «targeted / social media / *ADS*», en verde, gris y amarillo.
  - **13,2:** la tarjeta grande corta a la agente sentada en un taburete con portátil.
  - **14,9:** «waiting your **MLS**»: «waiting» grande en gris translúcido y «MLS» en turquesa.
  - **16,6 y 18,2:** «your listing» e «in front of the right».
- **Técnicas clave:**
  - vitrina antes/después sobre fondo claro con cuadrícula y gobo;
  - **tipografía en capas**: palabra gigante translúcida detrás y palabra de color encima;
  - pila de fotos que aparece.
- **Letra:**
  - Sans black (tipo Inter Black o Montserrat) en mezcla de tamaños, casi todo en minúsculas.
  - Cada palabra fuerte va en un color distinto, con brillo suave.
  - La palabra «fantasma» va en gris al ~50 % y unas 2,5 veces más grande.
  - Etiquetas en sans bold cursiva.
  - La animación no se distingue.
- **Color y fondo:**
  - gris claro (≈#E9E9E9) con sombra de hojas y verde botella;
  - demasiados colores en el texto: en Iteria se reduce a Neural, Synapsis y blanco o negro.
- **Transiciones y ritmo:**
  - una frase nueva cada ~1,6 s (todos los cuadros de la hoja tienen otra);
  - la tarjeta grande corta de plano cada ~5 s;
  - el inserto de fotos va entre 6 y 8 s.
- **Cómo construirlo en nuestro motor:**
  - **Fondo:**
    - rect #EEF0F2;
    - cuadrícula cada 120 px en `rgba(10,10,26,.07)` de 1 px, con cruces de 14 px en intersecciones elegidas;
    - gobo: PNG de sombra de hojas (una imagen de Higgsfield, o elipses con `blur(40px)`) en `multiply` al 18 %, derivando 20 px en todo el video.
  - **Banda:** polígono Cosmos o Synapsis de 90 px, a −8°, en una capa entre el fondo y las tarjetas.
  - **Tarjetas:** vitrina como en 1006273, con sombra más suave (blur 40, alpha 0,18) por el fondo claro.
  - **Texto en capas:**
    - fantasma: SFB de 220 px, `letter-spacing −0,05em`, en `rgba(10,10,26,.18)`, con escala de 1,04 a 1 en 0,6 s;
    - encima: SFB o serif cursiva de 110 px en Neural, con `shadowBlur 20` del mismo color al 50 %.
  - **Pila de fotos:**
    - 5 imágenes de 260×180 con radio 14;
    - escala de 0,6 a 1 y giro determinista de ±10°, con `eb` en 8 c, escalonadas 3 c.
- **¿Ya lo tenemos?:** no. La vitrina está pendiente; el gobo y la cuadrícula no son receta todavía; la pila se parece a `DEST`.
- **Dificultad 2 · Utilidad 4.**

---

### 1129840625297201275 · «McDonald's es inmobiliaria (Signal 55)» (115,3 s · 9:16 · 30 fps · hoja cada 3,6 s)

- **Qué pasa:**
  - **0,0:** la persona en un estudio verde oscuro (estanterías, lámpara cálida).
    - Arriba a la izquierda, el **logo de McDonald's en neón amarillo**.
    - «que o / **Mc Donald's**» en verde neón con brillo.
  - **3,6:** subtítulo pequeño, blanco y condensado.
  - **7,2:** **mapamundi B/N en perspectiva**, como un plano inclinado, con líneas rojas radiales y la M en neón al centro: «do mercado / *imobiliário* / do **mundo**».
  - **10,8:** foto de una hamburguesa en bandeja (archivo).
  - **14,4:** plano cenital B/N de un cruce con **solo las cebras amarillas a color** (color selectivo): «o **produto** que eles *vendem* pro mercado **financeiro**», en verde neón y blanco con contorno.
  - **21,6–25,2:** fotos de archivo B/N (Harry Sonneborn, Ray Kroc) con una **etiqueta de nombre** en verde neón cursiva y el cargo pequeño en gris («diretor financeiro», «empresário»). La palabra clave del subtítulo va en mayúscula más grande («pela **EXPANSÃO**»).
  - **28,8:** cuadro **blanco completo** (destello de transición).
  - **32–43:** la persona: «**TRÁFEGO** urbano».
  - **46,8–50,4:** imágenes IA a color con **textura de semitono o impresión**: un hombre estresado con cajas frente a un McDonald's, y Ronald con bolsas de dinero.
  - **57,6:** «maior» en una pastilla de vidrio blanca con brillo, al lado de la persona.
  - **1:04,9:** foto del local con la M gigante y una flecha de carretera.
  - **1:22,9–1:26,5:** imágenes IA dentro de una **tarjeta curva** (bordes de arriba y abajo arqueados, como una pantalla curva) sobre gris oscuro.
  - **1:48–1:51:** cierre: logo «signal55» con **separación RGB / glitch** sobre un degradado verde con líneas diagonales; después queda nítido.
- **Técnicas clave:**
  - neón (texto y logo);
  - B/N con color selectivo;
  - foto de archivo con etiqueta de nombre;
  - semitono;
  - tarjeta curva (warp cilíndrico);
  - destello blanco;
  - logo con glitch RGB.
- **Letra:**
  - Subtítulo en sans condensada semibold (tipo Barlow Condensed u Oswald), blanca y pequeña, con sombra. La palabra clave va en MAYÚSCULA condensada bold, ~1,4 veces más grande.
  - Gancho y etiquetas: redondeada neón y cursiva verde.
- **Color y fondo:**
  - set verde oscuro (verde de la marca Signal) y amarillo de McDonald's;
  - archivo en B/N;
  - verde neón (≈#3CFF7A) como único acento gráfico.
- **Transiciones y ritmo:**
  - gancho rápido, con insertos en 7, 11 y 14 s;
  - el cuerpo es lento: la persona de 4 a 20 s y luego insertos de 2–4 s;
  - cada inserto sale sobre el nombre que se dice (Sonneborn → su foto).
- **Cómo construirlo en nuestro motor:**
  - **Neón:**
    - el texto se dibuja 3 veces: `shadowBlur 40` en Neural al 80 %, `shadowBlur 12` y un relleno #B8FFF4 (el «tubo»);
    - encendido: opacidad de 0 a 1 con dos caídas al 0,3 en los cuadros 3 y 6.
  - **Color selectivo en Iteria = B/N + Neural:**
    - las imágenes de Higgsfield ya vienen en B/N; los elementos Neural (cebras, flechas, contornos, pin) se pintan por código encima;
    - si hace falta conservar un color real, se hace `colorhold` de ffmpeg dentro del contenedor, sin red.
  - **Etiqueta de nombre:** serif cursiva Neural de 46 px más el cargo en SF 24 gris; entra con la «escritura de luz» de `split.js` o con blur→nítido en 8 c.
  - **Mapa:**
    - imagen B/N con `perspective(1200px) rotateX(48°)` y `rotateZ` de 0 a 8° en todo el inserto;
    - líneas radiales con `trazo()` desde el pin.
  - **Semitono:**
    - se calcula una vez y se cachea en un lienzo;
    - rejilla de 9 px; en cada celda, radio = `4,5·√(1−lum)`;
    - círculos Cosmos en `multiply` al 35 % sobre la imagen.
  - **Tarjeta curva:**
    - la imagen se dibuja en 120 columnas: para la columna i, `u = 2i/119 − 1` y alto `h·(1 + 0,07u²)`, centrada;
    - el borde de arriba y de abajo es un path con `quadraticCurveTo` que sigue la misma curva, más la sombra.
  - **Destello blanco:** rect blanco con opacidad 0 → 1 → 0 en 2 + 4 c, sobre el corte.
  - **Logo:** `glitch` más el barrido de luz de `sLogo`.
  - El archivo de McDonald's (derechos) se cambia por imágenes de Higgsfield «black and white archival photo» o por fotos de prensa del cliente.
- **¿Ya lo tenemos?:** en parte.
  - Sí: `glitch`, `sLogo` y `flashCam`.
  - No: el neón, el color selectivo, el semitono, la tarjeta curva y la etiqueta de nombre.
- **Dificultad 3 · Utilidad 4.**

---

### 1133147956248441577 · «Creativity: manifiesto tipográfico con objetos» (23,7 s · 9:16 · 30 fps · hoja densa cada ~1 s)

- **Qué pasa:**
  - **0,0:** fondo negro.
    - **Íconos de apps (Ai, Ps, Ae) flotando a distintas profundidades con desenfoque**: los cercanos, grandes y borrosos.
    - Un cerebro 3D al centro con «creativity» en blanco.
    - Detrás, una palabra gigante oscura casi invisible que no se lee.
  - **1,0:** la cámara se aleja: el cerebro y «creativity» se desenfocan y suben. Debajo, «isn't about p rf c»: **las letras de «perfect» aparecen en desorden**.
  - **2,0:** corte a **blanco con viñeta gris** radial y «it's about» negra y pequeña.
  - **3,0:** «it's about / **courage**»: «courage» negra black grande, **atravesada por una línea azul** horizontal que sobresale a los dos lados.
  - **4,0:** sobre blanco, una tarjeta vertical con una foto B/N de una persona de espaldas **cuya cabeza se deshace en partículas**, con líneas de velocidad, y «its **start** / with» encima.
  - **4,9:** negro con **brasas naranjas** flotando y «spark».
  - **5,9:** una reina de ajedrez de mármol blanco en 3D, con corona dorada, y «a simple idea» en rojo con contorno blanco cruzando por delante.
  - **6,9:** una **banda blanca horizontal** cruza la pantalla con «and» en gris (barrido).
  - **7,9–10,9:** macro de manos pintando, piano y mano escribiendo; «every stroke / note / word» en blanco degradado a gris, en el centro.
  - **11,9:** **barras de color SMPTE** en perspectiva leve, con «so pickup».
  - **12,8–14,8:** **una tarjeta de papel blanca al centro con un objeto recortado que cambia cada ~1 s**: pinceles, lápiz, cámara.
    - Detrás, palabras gigantes en serif de **solo contorno fino**.
    - Las barras pasan a gris.
  - **15,8:** render 3D de un monje de blanco sentado en una roca flotante, con destellos prismáticos (arcoíris) y escombros flotando.
  - **16,8–17,8:** «your / **MASTERPIECES** / is» arriba, apilado a la izquierda, y «waiting» grande abajo, en gris degradado.
  - **18,8–19,8:** «JUST CREATE.» en blanca condensada pequeña bajo el monje. La cámara se aleja.
  - **20,7–22,7:** fundido a blanco con viñeta. El cierre queda vacío: no se ve logo.
- **Técnicas clave:**
  - kinetic type de manifiesto;
  - objetos 3D recortados (cerebro, reina, monje);
  - íconos en profundidad con desenfoque;
  - revelado de letras en desorden;
  - línea que atraviesa la palabra;
  - brasas;
  - barras SMPTE;
  - tarjeta de objeto que cambia, con palabra en contorno detrás;
  - texto con degradado;
  - barrido con banda;
  - desintegración en partículas.
- **Letra:**
  - Sans neo-grotesca (tipo Helvetica Now o Inter) en minúsculas, medium o bold, con espaciado cerrado.
  - Una o dos palabras por pantalla, de 90–140 px a 1080.
  - MAYÚSCULAS condensadas solo al final.
  - Serif de contorno para las palabras gigantes del fondo.
  - Color: blanco, o blanco degradado a gris. Acentos azul y rojo.
- **Color y fondo:** alterna **negro y blanco con viñeta**, con un solo acento por escena (azul, rojo, naranja de brasas, barras).
- **Transiciones y ritmo:**
  - una idea cada ~1 s; el fondo cambia casi con cada palabra;
  - cortes secos y alejamientos de cámara;
  - sonido que sugiere: golpe grave en cada corte a blanco, crepitar en «spark», ruido de TV en las barras y un pad etéreo con el monje.
- **Cómo construirlo en nuestro motor:**
  - **Íconos en profundidad:**
    - 8 logos (WhatsApp, Gmail, Sheets, Instagram…) con z ∈ [0,1];
    - escala `0,5 + 1,2z`, `blur = 14·|z − 0,5|` px y deriva `y += 12·sin(0,4t + i)`;
    - al alejarse, a todos se les resta 0,3 de z en 15 c `eio`.
  - **Letras en desorden:**
    - orden de aparición = permutación determinista con `R(i)`;
    - una letra cada 2 c, con opacidad de 0 a 1 y blur de 8 a 0 en 3 c.
  - **Línea:**
    - rect Neural de 8 px a la altura de la x;
    - ancho de 0 hasta el ancho de la palabra + 80 px, en 8 c `eo`;
    - dibujada **detrás** de la palabra.
  - **Brasas:**
    - 60 partículas: `x = x0 + 30·sin(0,8t + i)` e `y = y0 − 80·v_i·t` (en módulo del alto);
    - radio de 1,5 a 3, en `lighter`, con parpadeo por seno;
    - color Neural o blanco en lugar de naranja.
  - **Banda:** rect blanco de 120 px que cruza de −1080 a 1080 en 8 c, con texto adentro, como transición.
  - **Tarjeta de objeto:**
    - rect blanco de 360×460 con sombra;
    - PNG B/N recortado;
    - cambio en el pulso: el que sale va de escala 1 a 0,9 y de blur 0 a 10 en 3 c; el que entra va de 1,1 a 1 en 4 c;
    - detrás, una palabra serif de 400 px con `strokeText` de 1,5 px blanco al 25 %, desplazándose −40 px/s.
  - **Barras:** 7 rects en `perspective rotateY(8°)` más `estatica` al 15 %. En Iteria: bandas Cosmos, Neural, Synapsis y blanco, o grises.
  - **Objetos:**
    - el cerebro, la reina y el monje salen de Higgsfield («Black and white photo, high contrast monochrome…»), recortados con `remove_background`;
    - parallax con escala de 1 a 1,06 y deriva lenta;
    - el prisma: degradado cónico Neural/Synapsis al 30 % en `screen`.
  - **Desintegración:**
    - la imagen se muestrea en celdas de 6 px por encima de una línea que avanza;
    - cada celda se desplaza `(+dx·u², −dy·u)` con alpha 1−u.
  - **Cierre:** blanco con viñeta y `sLogo` en negro.
- **¿Ya lo tenemos?:** no como receta. Piezas: `estatica`, `sLogo` y el blur de los subtítulos.
- **Dificultad 3 · Utilidad 5.** El blanco con viñeta y los objetos B/N es justo su gusto; sirve de gancho o de video de marca.

---

### 1134555331144313823 · «Why you don't have clients: fuego y brillo» (15,57 s · 9:16 · 30 fps · hoja densa cada ~0,65 s)

- **Qué pasa:**
  - **0,0–0,65:** «WHY YOU DON'T HAVE» (chico) y «CLIENTS» (gigante) pasan de transparente a sólido, por encima de la cabeza.
  - **0,65–1,95:** «CLIENTS» en sans condensada black mayúscula, con **degradado vertical rojo→naranja→amarillo** y resplandor rojo; se queda quieta 1,3 s. La gorra roza la parte baja del texto: no queda claro si está detrás.
  - **2,6:** «maybe **you**», en blanco con brillo.
  - **3,2:** «posting» gris translúcido y desenfocado (entrando).
  - **3,9–4,5:** un panel arriba (degradado de blanco a oscuro) con dos clips en marco de celular, «BEFORE» y «AFTER». **La cabeza queda delante del panel**: es un panel detrás de la persona.
  - **5,2–6,5:** **corte a negro**: «videos» → «showcasing» → «showcasing / your / *skills.*», con «skills.» en sans black cursiva roja con brillo rojo.
  - **7,1:** «but if you / *prefer*», en blanca black cursiva con brillo.
  - **7,8:** «sending / **COLD DMS**», condensada con degradado de fuego y brillo; en la hoja normal se ve un ícono 3D de Gmail debajo.
  - **9,1–9,7:** pantalla **partida horizontal**: arriba la persona, abajo un B-roll azul oscuro de manos con un celular, y una línea divisoria blanca que brilla. El subtítulo va arriba de la cabeza.
  - **10,4–12,3:** «I made a / **message** / *template.*» y «**copy** / and / *use*».
  - **13,6:** **destello rojo-naranja** que baña toda la imagen («just»).
  - **14,3–14,9:** «cold» gigante con degradado de fuego, **detrás de la cabeza** (la gorra tapa la parte baja), pasando de transparente a sólido.
- **Técnicas clave:**
  - título con degradado y resplandor;
  - texto detrás de la cabeza;
  - subtítulos con bloom;
  - mezcla de regular, negrita y cursiva;
  - panel antes/después detrás de la persona;
  - corte a negro tipográfico;
  - pantalla partida horizontal con B-roll;
  - destello de color.
- **Letra:**
  - Subtítulo en sans neo-grotesca: la normal en medium de unos 40 px y la fuerte en black de unos 110 px.
  - El énfasis es **sans cursiva black** (oblicua, no serif).
  - Títulos en condensada black (tipo Anton) en mayúscula, con degradado.
  - Entrada por fundido y desenfoque («posting» y «cold» aparecen semitransparentes).
- **Color y fondo:** set cálido naranja, luz de borde roja sobre la persona y el turquesa del micrófono. El acento gráfico es rojo-naranja.
- **Transiciones y ritmo:**
  - algo nuevo cada ~0,6 s: casi todos los cuadros densos cambian;
  - insertos de 0,6–1,3 s;
  - el corte a negro dura ~1,3 s.
- **Cómo construirlo en nuestro motor:**
  - **Título:**
    - degradado vertical de Neural a blanco, o de Synapsis a Neural;
    - antes, la misma palabra con `shadowBlur 50` en Neural al 70 %;
    - entrada: opacidad de 0 a 1, blur de 16 a 0 y escala de 1,08 a 1 en 10 c.
  - **Texto detrás de la cabeza:** `BH` más `mates.py`.
  - **Bloom en el subtítulo:**
    - en `pintarSubs`, `filter: drop-shadow(0 0 18px rgba(255,255,255,.45))` sobre `#` y `~`;
    - por la trampa §1.18, nunca con `text-shadow` si lleva `background-clip`.
  - **Panel detrás:** un rect con degradado y dos mini clips (antes y después) de 220×390, dibujados **antes** de la capa de la persona (`pctx`), para que la cabeza los tape.
  - **Corte a negro:** escena sin persona, de 1,0 a 1,5 s, con la frase de 2 o 3 palabras apilándose.
  - **Pantalla partida horizontal:**
    - la persona recortada a y ∈ [0, 960] y una imagen B/N o un B-roll en [960, 1920];
    - línea blanca de 3 px con `shadowBlur 20`;
    - la mitad de abajo sube en 8 c `eo`.
  - **Destello:** rect Synapsis o Neural en `screen`, con alpha 0 → 0,55 → 0 en 2 + 6 c.
  - **Logos de terceros:** Gmail y similares tal cual, con sombra y flotación de ±8 px.
- **¿Ya lo tenemos?:** en buena parte.
  - Sí: `BH`, el subtítulo de dos voces, los destellos y `split.js` (vertical).
  - No: el degradado con bloom, el panel detrás de la cabeza (pendiente §7.12) y el split horizontal.
- **Dificultad 2 · Utilidad 4.**

---

### 1134555331144316446 · «Precio contra resultados: subtítulo mínimo» (22,97 s · 9:16 · 30 fps · hoja cada 1,9 s)

- **Qué pasa:**
  - Una sola toma: hombre con gafas y polo verde, en plano medio, en un set con velas y lámparas cálidas. Mueve mucho las manos.
  - Subtítulo de **una palabra blanca por vez** en el centro del pecho («if you», «would», «people», «help», «clients», «price», «selling», «this.»).
  - **19,1:** remate en dos niveles: arriba, en pequeño, «If you're comparing my price»; debajo, grande, «I **lose.**», con «lose.» en gris semitransparente (entrando).
  - **21,1:** «If you're comparing my results» / «**I win**». Parece que los dedos pasan por delante de «win», pero no se confirma con estos cuadros.
  - En los cuadros no hay insertos, zooms ni cambios de plano.
- **Técnicas clave:**
  - subtítulo de una palabra;
  - **remate de contraste en paralelo**: frase pequeña más golpe grande, dos veces con la misma estructura;
  - posible texto detrás de las manos.
- **Letra:** sans bold blanca en minúsculas, de unos 44 px; el remate va a unos 120 px. Sin color de acento. La palabra del remate entra con fundido.
- **Color y fondo:** real y cálido; nada gráfico.
- **Transiciones y ritmo:** una palabra cada 0,4–0,6 s; cada remate se queda unos 2 s.
- **Cómo construirlo en nuestro motor:**
  - ya se hace con `pintarSubs`: frase de una palabra, y el remate como `_` pequeñas más `#` grande;
  - lo único nuevo es la plantilla «remate de contraste»: dos frases paralelas con la palabra final a 3 veces el tamaño, con fundido de 8 c;
  - opcional: un mate de **manos** (no solo de cabeza) para que la mano tape la palabra.
- **¿Ya lo tenemos?:** sí (los subtítulos del motor).
- **Dificultad 1 · Utilidad 2.** Sirve como recurso de guion: «si comparas mi precio, pierdo; si comparas mis resultados, gano».

---

## Patrones del lote

- **Vitrina antes/después en dos tarjetas: 4 de 10** (1006273, 1037164, 1081426, 1102537), más el panel BEFORE/AFTER de 1134555…313823.
  - La chica (~30 % del ancho) va a la izquierda y más abajo, en B/N o sin grado; la grande (~55 %) va a la derecha, a color.
  - Las etiquetas van arriba de cada una. El marco **no se mueve en todo el video**: todo pasa dentro de la grande.
  - Es el formato con el que las agencias venden edición.
- **Subtítulo de dos voces en todos los videos con persona:**
  - palabra normal de 25–40 px y palabra fuerte de 2,5 a 3 veces, en negrita, cursiva (serif o sans) o color con brillo;
  - siempre sobre el pecho, nunca abajo;
  - coincide con nuestro estilo A; lo nuevo es el **bloom** y el **degradado** en la palabra fuerte.
- **Corte a negro (o a blanco) tipográfico de 1–1,5 s** (1134555…313823, 1037164, 1133147, 1086986): la persona desaparece y queda la frase clave, que entra por desenfoque. Es respiro y golpe a la vez.
- **El énfasis cambia el tratamiento, no el plano:** B/N, duotono, destello de color, letterbox, fuga de luz, punch-in (1037164, 1081426, 1134555…313823, 1129840).
- **Ritmo:**
  - en el gancho (0–10 s) algo cambia cada 0,6–2 s; después, 2–4 s con insertos;
  - el subtítulo palabra por palabra mantiene el movimiento entre insertos;
  - los insertos caen sobre la palabra que nombran.
- **Fondos claros con textura técnica en los más elegantes** (cuadrícula con cruces, tapete de corte, sombra de hojas, viñeta blanca: 1102537, 1086986, 1133147). Encaja con su gusto de B/N sobre blanco con cuadrícula.
- **Ninguna imagen queda suelta ni quieta:** va enmarcada (polaroid, cuadro con lámpara, tarjeta curva, tarjeta de papel), con su etiqueta (nombre, cinta, pie de foto) y un tratamiento (semitono, color selectivo, B/N, zoom lento).
- **Sonido que sugiere lo visual** (no se escuchó, es inferido):
  - golpe grave en cada inserto y en cada corte a negro o a blanco;
  - whoosh corto en los barridos (banda, fuga de luz, página que entra);
  - clics de tecla en el chat y en el texto que se escribe;
  - crepitar con las partículas;
  - glitch en el logo final.

## Top 5 para construir

1. **Vitrina antes/después** (1006273 + 1081426 + 1102537 + 1037164).
   - 4 de 10 la usan, y vende el servicio de edición de Iteria con material propio.
   - Reutiliza la persona, los subtítulos y los insertos que ya tenemos, más un segundo pase de render barato.
   - Incluye los insertos de UI viva de 1006273: órbita de avatares, barras, comentario con cursor, avatares que caen con estela.
   - Dos fondos: Synapsis→Cosmos (como 1081426) o claro con cuadrícula y sombra de hojas (como 1102537).
   - **Dificultad 3.**
2. **Chat a pantalla completa con karaoke** (1086774).
   - Iteria vende agentes de WhatsApp: ver la conversación, con la palabra que se lee resaltada y el historial desenfocándose, explica el producto sin decirlo.
   - Se monta sobre `chat()` y las palabras con tiempo que ya existen.
   - **Dificultad 2.**
3. **Manifiesto tipográfico con objetos B/N** (1133147).
   - Para ganchos o el video de marca.
   - Blanco con viñeta, objetos recortados en B/N y palabra de contorno detrás: es su gusto exacto.
   - Deja 5 recetas sueltas reutilizables: íconos en profundidad, letras en desorden, tarjeta de objeto que cambia, brasas y banda de barrido.
   - **Dificultad 3.**
4. **B/N + Neural selectivo, neón y etiqueta de nombre** (1129840).
   - Encaja con las 5 imágenes B/N de Higgsfield por video: un solo acento Neural pintado encima, la etiqueta de nombre para personas o empresas, la tarjeta curva y el semitono para variar.
   - **Dificultad 3.**
5. **Galería con lámpara y cámara en espacio 3D** (1086986).
   - Es la segunda vez que guarda «El grito» (ya estaba en §2.1): le gusta de verdad.
   - Sirve para casos de cliente e historia de marca: cuadros con marco, conos de luz, año que se escribe, cinta, lupa en cápsula y CTA de búsqueda.
   - Reutiliza la cámara Hermite del túnel.
   - **Dificultad 4.**

**Se quedó cerca:** el título con degradado y bloom detrás de la cabeza, más el panel detrás de la persona (1134555…313823). Es barato (dificultad 2) porque `BH` ya existe; conviene sumarlo como variante del subtítulo.

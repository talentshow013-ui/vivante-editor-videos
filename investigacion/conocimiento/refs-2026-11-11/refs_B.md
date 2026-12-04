# Referencias de Pinterest (11-nov) · Lote B: 9 videos

**Método.**
- Hojas cada 2 s (`hojas_refs/<id>.jpg`), recortadas y ampliadas para leer detalles.
- 4 hojas densas: `984106956079596842_n36` (1,0 s), `984106956076960638_n24` (1,0 s), `348606827427218848_n60` (1,0 s) y `692358142757858672_n24` (0,8 s).
- Todos los videos son 720×1280. Las medidas de abajo ya están pasadas a **1080×1920** (×1,5), y los cuadros son a **30 fps**.

**Límites.**
- No se escucha nada: el sonido se infiere de lo visual.
- Las entradas de menos de 0,3 s casi nunca se alcanzan a ver, así que las curvas de esas entradas son propuesta, no medición.
- El texto en persa está traducido de forma aproximada.
- Cuatro videos (270414, 902036, 025732 y 977281) comparten el mismo sistema de diseño: acento lima, tarjeta «QUESTION» y CTA «کامنت کن». Parece el mismo estudio de edición.

---

### 292593307067270414 · Ranking «Great / Good / Bad» de herramientas IA (37,0 s, 720×1280 a 29,97 fps)

**Qué pasa**
- **0,0 s:** plano medio del presentador detrás de una mesa, en una sala cálida (lámpara naranja, planta).
  - Arriba hay 3 rótulos: «Great» en lima, «Good» en blanco y «Bad» en rojo coral.
  - Debajo de cada rótulo, una ficha cuadrada blanca redondeada con el logo de una app.
  - La ficha de «Great» se ve lima; no distingo si es un resaltado o el color del logo. Las otras dos están muy desenfocadas.
- **1,9 s:** se enfocan Kling AI y Gemini.
- **3,9–5,8 s:** cambia la pregunta («para video IA en persa»). Las 3 fichas vuelven a estar desenfocadas mientras habla.
- **7,8 s:** se ven nítidas ElevenLabs, HeyGen y Google Veo 3.
- **Ciclo:** cada 4–6 s entra una pregunta nueva (9,7 · 13,6 · 19,5 · 23,4 · 29,2 s), y siempre se repite «fichas borrosas → se enfocan una a una».
- **El orden de revelado no es fijo:** en 25,3 s aparece primero «Bad» (Wikipedia) y en 27,3 s las otras dos.
- **23,4 s:** toda la composición (video + rótulos + tarjeta) está ~1,15× más grande, con los rótulos cortados arriba. Es un zoom de la compo completa en el cambio de pregunta.
- **33,1–35,1 s:** cierre con CTA.
  - «TOOLS» lima gigante, a todo el ancho, arriba de la cabeza.
  - «کامنت کن» («comenta») pequeño en blanco.
  - Un destello de 4 puntas arriba a la izquierda que gira: se ve como «+» y luego como «×».

**Técnicas clave**
- Ranking en 3 columnas.
- Revelado de desenfocado a nítido.
- Tarjeta de pregunta de 2 niveles (tipo *lower third*) a la altura del pecho.
- Zoom de la composición completa.
- CTA de «comenta la palabra».

**Letra**
- **Familia:** sans geométrica tipo Poppins o Gilroy.
- **Rótulos:** «Great / Good / Bad» en medium, unos 33 px.
- **Tarjeta de pregunta:**
  - «QUESTION» en mayúsculas lima, unos 13 px;
  - línea 1 en blanco, unos 20 px;
  - línea 2 en lima bold, ~2× la línea 1.
- **CTA:** «TOOLS» en sans black mayúscula, ~1000 px de ancho y ~200 px de alto.
- **Entradas:** a 2 s no se ven; solo se ven los estados borroso y nítido.

**Color y fondo**
- Set real cálido y oscuro (pared café, lámpara naranja, planta verde).
- Gráficos con un solo acento lima (~#D4FF2A), blanco, y rojo coral solo en «Bad».
- Tarjeta de pregunta oscura translúcida con borde lima fino. Un arco lima fino decora la esquina superior derecha.

**Transiciones y ritmo**
- Es un solo plano: no hay cortes, salvo el zoom de 23,4 s.
- El ritmo lo dan la pregunta (cada 4–6 s) y los 3 revelados por pregunta, separados ~0,5–1 s. El revelado cae cuando nombra la app.

**Cómo construirlo en nuestro motor**
- **Capas:** video de Juan a pantalla completa → lienzo `#fx` con la fila de fichas → tarjeta de pregunta.
- **Fila de fichas:**
  - 3 fichas de 190×190, r=28, separadas 30 px, centradas en x = 335 / 540 / 745 y con y = 230;
  - rótulos a y = 170, en SF Medium 34.
  - Relleno blanco, borde exterior de 3 px Neural al 60 % y logo PNG de `MATERIAL/4_LOGOS/`.
  - Rótulos para Iteria: «Top / Sirve / Evítala», en Neural, blanco y rojo #FF2B3A.
- **Estado oculto:** la ficha se pinta en un lienzo auxiliar y se compone con `ctx.filter='blur(14px)'` al 85 % de opacidad.
  - **Revelado** (8 cuadros, easeOutCubic): blur de 14 a 0 y escala de 0,92 a 1.
  - El borde da un destello: Neural 100 % → 60 % en 10 cuadros.
  - La ficha «Top» queda rellena de Neural con `shadowBlur 40`.
- **Cambio de pregunta:**
  - las 3 fichas pasan a blur 14 en 6 cuadros (easeInQuad) y el logo se cambia con el blur al máximo;
  - la tarjeta vieja sale con blur y fundido en 6 cuadros;
  - la nueva entra al estilo A del 06: blur a nítido subiendo 10 px en 4 cuadros.
- **Tarjeta de pregunta:**
  - `vidrio()` de `efectos_extra.js` en `rgba(10,10,26,.72)`, borde de 2 px Neural, r=22, ancho según el texto;
  - «PREGUNTA» en SF Bold 18 Neural con tracking +2;
  - línea 1 en SF Medium 28 blanca;
  - línea 2 en SF Bold 46 Neural, o Instrument Serif Italic si es la palabra con emoción;
  - centro en y ≈ 1150, dentro de la franja 300–1400.
- **Zoom de compo:** escala del contenedor raíz de 1 a 1,12 en 6 cuadros (easeOutQuart) al cambiar de bloque.
- **CTA:**
  - palabra en SF Bold 260 px Neural, tracking −4, en y ≈ 330;
  - entra de escala 1,25 a 1 y de blur 20 a 0 en 7 cuadros;
  - «Comenta» en SF Medium 40 blanco;
  - destello de 4 puntas que gira 90° por segundo (lineal).
- **Material:** solo logos; no hace falta IA.

**¿Ya lo tenemos?** No como ranking. Se reutilizan `vidrio()`, `texto()`, el subtítulo estilo A y la cámara viva / zoom por frase.

**Dificultad 2 · Utilidad 5**: Iteria habla de herramientas de IA, y este formato invita a comentar.

---

### 292593307067902036 · «3 trucos ocultos» con numeral gigante e iPhone 3D (42,4 s, 720×1280 a 30 fps)

**Qué pasa**
- **0,0 s:** plano abierto. Está sentado en un sillón con las piernas cruzadas, en una sala oscura con una lámpara cálida y otra roja.
  - **Arriba a la derecha:** un «3» gigante con degradado de lima a verde oscuro y un título de 3 niveles (chico blanco, «ترفند مخفی» = «truco oculto» en grande, chico).
  - **Junto a la cabeza flotan 2 fichas de app en 3D, giradas ±15°:**
    - a la izquierda, el ícono de Direct (cuadro oscuro con borde lima);
    - a la derecha, una tarjeta de vidrio «Messages» de Instagram con globo rojo de notificación, que parece pasar detrás de la cabeza (no se confirma a esta resolución).
  - En la esquina superior izquierda hay un trazo de luz lima desenfocado.
- **2,0 s:** acercamiento lento (~1,15×); los gráficos crecen con el video.
- **4,0 s:** corte a primer plano (~2×). Aparece «سیوش کن» («guárdalo») con el ícono de marcador y una barra vertical lima: es un CTA de guardar en etiqueta lateral.
- **6,1 s:** indicador «1—2—3» arriba: círculos unidos por líneas, con el activo relleno de lima y el número en negro. Debajo, el «1» gigante y el título.
- **8,1 s:** a la derecha entra una píldora vertical lima «Trick» con un ícono (ojo tachado).
- **10,1–14,1 s:** grabación de pantalla dentro de un iPhone 3D.
  - El iPhone tiene bisel fino y borde claro tipo titanio.
  - Está sobre negro, con un resplandor verde que entra en diagonal desde una esquina distinta en cada plano. Arriba va una línea blanca con lo que dice.
  - Entre planos cambia la inclinación (rotateY ±8–12°, rotateX ~5°).
  - Un marco redondeado lima marca la parte de la interfaz de la que habla: en 12,1 s la fila «Privacy & safety», en 14,1 s los dos interruptores y en 18,2 s el campo de texto.
- **16,2 s:** paso «2» con la píldora «Trick» (ícono de imagen).
- **18–24 s:** en el teléfono escribe «@meta AI /imagine» y en 24,2 s llega la imagen (un gato en un carro).
- **26,3 s:** paso «3», «Secret chat».
- **28–34 s:** chat en el teléfono.
- **36,4 s:** la pantalla queda gris clara, como el destello de una captura.
- **38,4 s:** el teléfono está más grande y el contenido se encoge: es la miniatura de captura de iOS.
- **40,4 s:** CTA de seguir. Texto lima con 3 rayitas de énfasis dibujadas y un chip de perfil (avatar + «alimarel») a la altura del pecho.

**Técnicas clave**
- Numeral gigante con degradado.
- Indicador de pasos 1-2-3.
- Fichas de app flotando en 3D (parallax 2.5D), posiblemente detrás de la cabeza.
- iPhone 3D con grabación de pantalla.
- Marco de resaltado en la interfaz.
- Acercamiento lento.
- CTA de guardar y de seguir.

**Letra**
- Sans geométrica bold (en persa, del tipo Yekan Bakh; «Trick» en latín, sans medium).
- **Numeral:** ~300 px de alto. El degradado lo «hunde» abajo.
- **Título en 3 niveles:** 0,35× / 1× / 0,35×.
- **Texto de los insertos:** una línea blanca bold de ~40 px centrada arriba.

**Color y fondo**
- Negro con un solo acento lima (~#CCFF33). La lámpara roja del set suma rojo.
- En los insertos: negro con un radial verde oscuro (~#3B6B1F) desde una esquina.

**Transiciones y ritmo**
- Planos de ~2 s, con cortes secos entre él y el teléfono; a 2 s no se ve ninguna transición animada.
- Cada paso abre con el indicador y el numeral.
- Dentro de un mismo inserto, el teléfono cambia de inclinación en cada frase (~2 s).

**Cómo construirlo en nuestro motor**
- **Escena «paso»:**
  - video con acercamiento de 1 a 1,12 durante toda la escena (easeInOutSine);
  - numeral en SF Bold 420 px con relleno de `createLinearGradient` vertical: Neural arriba, #0A0A1A con alfa 0 abajo;
  - el numeral entra desde y+60 con blur de 16 a 0 en 8 cuadros (easeOutExpo);
  - título: SF Medium 30 / SF Bold 64 Neural (o Instrument Serif Italic) / SF Medium 30.
- **Indicador 1—2—3:**
  - círculos de r=26 unidos por líneas de 60 px;
  - el activo se llena de Neural con escala 0,6 → 1,15 → 1 (10 cuadros, easeOutBack);
  - la línea al siguiente paso se dibuja de forma progresiva en 8 cuadros.
- **Píldora «Truco»:** 110×190, r=55, Neural opaca con ícono de línea Cosmos. Entra con escala de 0 a 1 y rebote en 12 cuadros.
- **Fichas 3D:**
  - lienzos chicos con `perspective(1200px) rotateY(±18°) rotateX(6°)`;
  - flotación de ±8 px con senos desfasados (§5.2 del 06);
  - la que va junto a la cabeza se pinta en la capa `BH` (detrás de la silueta; necesita `mates.py` en ese tramo).
- **Insertos de teléfono:**
  - `telefono()` de `telefono.js` con la captura o grabación de Juan dentro, o con la interfaz dibujada (`chat()`);
  - fondo Cosmos con radial Neural al 25 % desde una esquina distinta en cada frase;
  - la inclinación objetivo cambia por frase y se interpola en 10 cuadros (easeInOutCubic), sin corte.
- **Marco de resaltado:** rect redondeado con borde de 4 px Neural y glow. Se dibuja recorriendo el perímetro (`setLineDash` + `lineDashOffset`) en 10 cuadros y luego pulsa entre alfa 0,7 y 1 a 1,5 Hz.
- **Flash de captura:** la pantalla del teléfono en blanco al 80 % durante 3 cuadros, y luego la miniatura que se encoge a la esquina (escala 1 → 0,3 en 8 cuadros).
- **CTA de guardar:** barra Neural de 4×120, ícono de marcador, «Guárdalo» en SF Bold 54 Neural y «para después» en SF Medium 30. Va en el corte a primer plano.
- **Material:** las grabaciones de pantalla las hace Juan o se dibuja la interfaz. No hace falta IA.

**¿Ya lo tenemos?** En parte: el iPhone 3D (`telefono.js`) y los ordinales gigantes (`iteria-v06 #ord`). Falta el indicador 1-2-3, el marco de resaltado y las fichas 3D junto a la cabeza (que salen de `BH` + §5.2).

**Dificultad 3 · Utilidad 5**: el formato «3 trucos» con el celular encaja directo.

---

### 292593307068025732 · «3 reglas del prompt»: NO.1 / NO.2 con mano recortada (49,5 s, 720×1280 a 29,97 fps)

**Qué pasa**
- **0,0–2,0 s:**
  - arriba, el título lima «۳ تا قانون» («3 reglas») con un subtítulo blanco;
  - 3 íconos (persona+, documento, cubo) con círculos lima numerados 1-2-3 y etiqueta debajo;
  - una flecha dibujada a mano.
- **4,0 s:** 4 pósters verticales con borde lima y pestañas lima «BEFORE / AFTER» arriba, escalonados en altura sobre la cabeza.
- **5,9 s:**
  - arriba a la derecha, «NO.1» en lima condensada;
  - una píldora lima con la regla en texto oscuro;
  - un chip con ícono.
- **7,9–11,9 s:** debajo se arma un panel con el prompt.
  - Es un panel de vidrio oscuro con una pestaña «PROMPT». En 9,9 s está vacío y en 11,9 s lleno: el texto se escribe.
  - A la izquierda hay un mock de teléfono con un póster IA y, encima, una tarjeta chica con borde lima (el resultado).
  - **Al mismo tiempo, el video de él se reencuadra más abajo y más chico** para dejarles el tercio de arriba a los gráficos (comparar 5,9 s con 7,9 s).
- **13,9 s:** B-roll real de unas manos con un celular: poca profundidad de campo, bokeh cálido y texto blanco arriba.
- **15,8 s:** inserto a pantalla completa.
  - Una mano recortada hace la «V» con un **contorno lima fino** tipo sticker, sobre negro con un resplandor verde abajo a la derecha.
  - Al lado, «NO.» pequeño y un «2» lima gigante condensado.
- **17,8–21,8 s:** NO.2, «Negative Prompt», con el mismo panel y los ejemplos (personaje IA con gorro lima).
- **23,8–25,7 s:** B-roll de manos.
- **27,7 s:** mano con 3 dedos y «NO. 3 · THE MOST IMPORTANT».
- **29,7–35,6 s:** NO.3, «elige bien el modelo». Fichas de ChatGPT y de un plátano (Nano Banana) que entran una a una con etiqueta.
- **37,6–41,6 s:** B-roll del celular con ChatGPT; texto lima «Create an image or sticker».
- **43,5–47,5 s:** CTA.
  - Píldora lima «¿quieres la lista de 100 prompts?» y un chip de archivo PDF.
  - Alrededor de la cabeza entran stickers girados ±12°:
    - ChatGPT en una nota adhesiva lima con clip;
    - un bombillo en una nota con la esquina doblada;
    - un as de póker.
  - **47,5 s:** «100» lima gigante con «کامنت کن». La cabeza parece tapar la base del «100» (texto detrás de la cabeza: probable, no confirmado).
- La marca de agua «ALIMAREL», espaciada, va en el pecho todo el video.

**Técnicas clave**
- Sistema de interfaz propio: píldoras lima, chips de ícono y paneles con pestaña.
- **Reencuadre dinámico del video.**
- Prompt que se escribe.
- Mano recortada con contorno tipo sticker y número gigante.
- B-roll de manos.
- Stickers de notas adhesivas.
- Número del CTA detrás de la cabeza.

**Letra**
- «NO.1» y los numerales en sans condensada bold (tipo Bebas u Oswald). En los insertos de mano, el numeral ocupa ~45 % del alto.
- «THE MOST IMPORTANT» en condensada mayúscula chica.
- Prompt en sans de ~18 px, blanca.
- Las reglas, en persa bold, dentro de la píldora.

**Color y fondo**
- Set oscuro con luces cálidas en bokeh y la camisa azul pizarra.
- Un solo acento lima (~#D7FF3B).
- Insertos de mano en negro puro con un radial verde (~#4A7A12).

**Transiciones y ritmo**
- Promedio de plano (ASL) de ~2–4 s.
- Cada regla abre con el inserto de la mano (corte seco a negro).
- B-roll de manos cada ~8–10 s y ejemplos que cambian cada ~2 s.

**Cómo construirlo en nuestro motor**
- **Reencuadre:** el motor dibuja el video con un rect destino animable.
  - Usa `drawImage(video, …, 0, dy, 1080·k, 1920·k)` con dy de 0 a +260 y k de 1 a 0,9 en 10 cuadros (easeInOutCubic) cuando entra el panel de arriba.
  - El hueco de arriba se rellena con el mismo cuadro ampliado 1,4× y con `blur(30px)`, para que no se vea un borde.
- **Panel PROMPT:**
  - `vidrio()` de 820×330, r=26, con una pestaña «PROMPT» en SF Bold 20 Neural;
  - texto en SF Medium 24 blanco que se escribe a ~40 caracteres/s con cursor (el tecleo de `telefono.js`, sin teclado);
  - un clic suave cada 2–3 letras, no en cada letra (§4.3).
- **Mano con número:**
  - Imagen B/N de Higgsfield («Black and white photo, high contrast monochrome, hand showing two fingers…»), recortada con MODNet o `remove_background`. Cuenta dentro del cupo de 5 imágenes por video.
  - **Contorno:** la silueta se dibuja 8 veces desplazada 4 px en círculo y teñida de Neural (`source-in` en un lienzo auxiliar). Encima va la mano.
  - **Número:** SF Bold 700 px Neural *detrás* de la mano (§5.1); «N.º» en SF Bold 80.
  - **Entrada:** la mano sube desde y+300 en 9 cuadros (easeOutBack 1,2) y el número entra con blur de 20 a 0 en 6 cuadros, 2 cuadros después. Luego flota ±6 px.
  - **Fondo:** Cosmos con un radial Neural al 20 % abajo a la derecha.
- **Stickers:**
  - notas cuadradas Neural de 180 px con `shadowBlur 30`, `offsetY 12` y sombra `rgba(0,0,0,.35)`;
  - ícono de línea Cosmos y rotación de −12° a +14°;
  - entran con escala 0 → 1,1 → 1 en 9 cuadros, escalonados cada 4 cuadros.
- **«100» detrás de la cabeza:** capa `BH` + `mates.py` en ese tramo.
- **B-roll de manos:** se cambia por el iPhone 3D sobre un fondo cálido desenfocado, o por un plano que grabe Juan (solo manos y con su visto bueno; nunca video IA con su cara).

**¿Ya lo tenemos?** En parte: ordinales gigantes (`iteria-v06 #ord`), `BH`, iPhone 3D y tecleo. Falta el reencuadre dinámico, el panel con pestaña, la mano-sticker con contorno y las notas adhesivas.

**Dificultad 3 · Utilidad 5.**

---

### 348606827427218848 · Tour de lujo en Miami con tipografía cinética de 3 voces (61,0 s, 720×1280 a 30 fps)

**Qué pasa** (hoja de 1 s)
- **0,0 s:** la anfitriona camina hacia cámara por la cocina (gimbal). Texto apilado: «Most / HOMES / make you / CHOOSE». «CHOOSE» va en pincel manuscrito azul grisáceo translúcido.
- **1,0 s y 2,0 s:** «BUT» y luego «ALL», gigantes, en bold mayúscula **rellena de textura**: las letras dejan ver una imagen azul grisácea con sombra suave.
- **3,0 s:** plano en **B/N** con «PRIVACY» en rojo bold mayúscula.
- **4,1–5,1 s:** «AND» manuscrita blanca y «waterfront» en sans.
- **6–11 s:** aéreos de dron. En 9,1 s hay un barrido borroso (látigo); en 10,2 y 11,2 s, «With» y «exposure», palabra por palabra.
- **12,2–13,2 s:** «THE» manuscrita, «backyard», «captures» chiquita y «SUNLIGHT» en bold mayúscula, apiladas. Todavía se ve «exposure» desvaneciéndose (fantasma).
- **14–22 s:** 9 planos de interiores de ~1 s, sin texto.
- **23,4 s:** aéreo con «WITH / 90 feet / OF / WAT…», apilado mezclando bold y manuscrita.
- **24,4–25,4 s:** «LEAVE» y luego «From / your private / DOCK», gigantes, rellenas de textura gris.
  - El lado derecho de cada palabra es más claro: es un barrido de degradado.
  - Quedan pegadas a la cabeza de la anfitriona; no se distingue si pasan detrás.
- **26,4 s:** «To» manuscrita y «BISCAYNE BAY» en bold.
- **28,5–29,5 s:** la cámara gira al techo y a la claraboya: es una transición hecha con la cámara.
- **30,5–34,5 s:** pasillo de ~4 s, el plano más largo. Una palabra por segundo: «light», «skylights», «west-facing», «capture», «golden».
- **35,6–40,6 s:** baño; en 36,6 s, empuje contra la puerta del clóset (otra transición con la cámara); luego habitaciones.
- **41,7–46,7 s:** «the newest», «this home», «peace of», «additional», «footage» y «FOR» manuscrita.
- **47,8 s:** «STEPS / away from / SUNSET (pincel azul violeta) / HARBOUR».
- **48,8 s:** «YOU» manuscrita y «HAVE» gigante blanca.
- **49,8–51,8 s:** tres planos en **B/N** con texto de color:
  - «Local» manuscrita negra y «WORLD-CLASS RESTAURANTS», que pasa de azul petróleo a rojo letra a letra;
  - «FITNESS STUDIOS» en rojo;
  - «A WATERFRONT PARK» en rojo, con fundido cruzado entre palabras.
- **52,8 s:** «AND private PADDLE».
- **56,9–57,9 s:** «For more» y «contact».
- **58,9–60 s:** aéreo final con un reflejo de luz diagonal.

**Técnicas clave**
- Kinetic type de 3 voces: manuscrita + bold mayúscula + sans regular, apiladas.
- Palabras gigantes rellenas de textura con barrido de degradado.
- **Desaturación selectiva:** plano B/N + palabra en color para las amenidades.
- Transiciones hechas con la cámara: látigo, giro al techo, empuje contra una puerta.
- Subtítulo palabra por palabra.
- Montaje rápido a la música.

**Letra**
- **Manuscrita / pincel** (tipo marcador, en mayúsculas), blanca o de color, para los conectores: AND, THE, To, FOR, YOU, CHOOSE.
- **Sans bold mayúscula** (tipo Inter o Helvetica Black, tracking cerrado) para los sustantivos clave: HOMES, SUNLIGHT, BISCAYNE BAY, STEPS. Las gigantes (BUT, ALL, LEAVE, DOCK) ocupan ~85 % del ancho.
- **Sans medium minúscula** a ~65 px, con sombra suave, una palabra por vez.
- **Chiquita** (~⅓) para «make you», «captures», «away from» y «your private».
- **Animación:**
  - la entrada es un fundido corto (a 1 s no se resuelve más);
  - la salida es un fundido que deja fantasma (12,2 / 22,4 / 24,4 s);
  - las gigantes llevan el barrido de degradado horizontal.

**Color y fondo**
- Video natural y luminoso: blancos, madera, turquesa de piscina y verde.
- Texto blanco. Sobre los planos B/N, rojo ladrillo (~#C0392B) y azul petróleo (~#1F4E5A).

**Transiciones y ritmo**
- ~45 planos en 61 s: **ASL ≈ 1,35 s** (B-roll ~1 s; planos con la anfitriona, 2–4 s).
- Corta al pulso de la música y la voz en off pone ~1 palabra por segundo.
- Hay una transición hecha con la cámara cada ~10 s.

**Cómo construirlo en nuestro motor**
- **Material:** necesita video real (gimbal y dron).
  - Para clientes inmobiliarios (la constructora) se usa su material.
  - Para Iteria se cambia por imágenes B/N de Higgsfield, cada una con un zoom lento de 1 a 1,08, y cortes cada ~1 s.
- **Texto de 3 voces:** 3 estilos en `fr.js`, apilados al centro con interlineado −1 y tamaños 1 / 0,35 / 1,6:
  - `m` manuscrita: una fuente con licencia libre (por ejemplo Caveat Brush, OFL; registrarla en `deps/INVENTARIO.md`). Mientras tanto, Instrument Serif Italic;
  - `B` SF Bold mayúscula con tracking −2;
  - `r` SF Medium minúscula.
- **Palabra gigante con textura:**
  - se pinta en un lienzo auxiliar (SF Bold 360 px, tracking −10);
  - `globalCompositeOperation='source-in'`, y encima el mismo cuadro de video (o una foto B/N) ampliado 1,3× y corrido: así las letras quedan como ventana;
  - barrido: gradiente horizontal de blanco 0 → 60 % → 0 que cruza en 12 cuadros con `source-atop`;
  - sombra `shadowBlur 30` en `rgba(0,0,0,.35)`.
- **B/N selectivo:**
  - la saturación del plano baja de 1 a 0 en 4 cuadros (`ctx.filter='grayscale(1)'` o el modo `saturation` de `split.js`);
  - la palabra va en SF Bold 120 px, y el color pasa de Synapsis a Neural (o a rojo #FF2B3A) letra a letra, un cuadro por letra.
  - En Iteria esto ya es su estilo (B/N + acento).
- **Látigo:** la escena se desplaza de 0 a −400 px en 5 cuadros, dibujada 6 veces con alfa 0,18 a lo largo del recorrido (desenfoque de movimiento por acumulación). La escena siguiente entra simétrica.

**¿Ya lo tenemos?** En parte: el subtítulo estilo A (2 voces) y el zoom. Falta la tercera voz manuscrita, la palabra con textura y el B/N selectivo por plano.

**Dificultad 2** (solo la tipografía) o **4** (con material real) · **Utilidad 3** para Iteria (la tipografía de 3 voces y el B/N con color sí sirven) · **5** para clientes inmobiliarios.

---

### 692358142757858672 · «BEFORE / AFTER · DM NOW» del editor (19,8 s, 720×1280 a 30 fps)

**Qué pasa** (hoja de 0,8 s)
- **Todo el video es una sola composición fija:**
  - fondo azul marino a petróleo con franjas diagonales de luz difusa, como la sombra de una persiana;
  - tarjeta chica «BEFORE» a la izquierda (~27 % del ancho);
  - tarjeta grande «AFTER» a la derecha (~40 % del ancho), más arriba y superpuesta;
  - «"DM NOW"» en blanco abajo.
- **BEFORE** es la toma cruda: más abierta y de colores fríos y verdosos. **AFTER** es la misma toma editada: gradación cálida de atardecer, acercamientos, subtítulos y gráficos. Las dos van sincronizadas.
- **Dentro de AFTER:**
  - **0,0–0,8 s:** llaves en círculos de vidrio que aparecen de una en una (2 → 3) y «PATIENCE IS THE KEY» en amarillo.
  - **1,65 s:** inserto crema con una casa 3D sobre monedas y una etiqueta.
  - **3,3–4,1 s:** «DON'T SET UP» en rojo rosado con desenfoque de movimiento al entrar.
  - **4,95 s:** acercamiento fuerte a la cara, que queda desenfocada, con una tarjeta blanca «Expectations Level» encima: cifra roja 8,3/10 (en la hoja de 2 s se ve 9,8/10, así que la cifra sube) y una barra de degradado de rojo a verde con marcador.
  - **9,9–12,4 s:** tarjeta blanca «You really have to set» que se escribe; luego aparecen casillas verdes con ✓: «real expectations» y «real goals».
  - **14–19 s:** subtítulos de 3 niveles: chico blanco / **BOLD MAYÚSCULA amarilla** / chico blanco («just because / YOU THINK / you deserve»), que entran palabra por palabra.

**Técnicas clave**
- Antes / después en tarjetas sincronizadas.
- Dentro del «después»:
  - subtítulo de 3 niveles con color;
  - tarjetas de interfaz blancas (calificación con barra, checklist);
  - acercamiento con el fondo desenfocado;
  - inserto de objeto 3D.

**Letra**
- «BEFORE / AFTER» en sans black itálica mayúscula blanca (tipo Montserrat Black Italic); AFTER ~1,3× BEFORE.
- «"DM NOW"» en sans medium mayúscula con comillas, unos 60 px.
- Subtítulos de AFTER en sans extrabold mayúscula: la línea clave en amarillo (~#F5D90A) o rojo (~#FF4060), y las chicas en blanco a ~40 % del tamaño.

**Color y fondo**
- Degradado de ~#071A33 a ~#0E5560, con franjas diagonales a −35° (~#1B7F8A al 30 %, muy desenfocadas).
- Tarjetas con radio de ~16 px y sin borde.
- Interfaz blanca con sombra suave.

**Transiciones y ritmo**
- La composición nunca corta en 20 s.
- El ritmo vive dentro del AFTER: algo cambia cada ~0,8–1,6 s (subtítulo, tarjeta o acercamiento).

**Cómo construirlo en nuestro motor**
- **Fondo:**
  - degradado de Cosmos #0A0A1A a Synapsis #7B5EA7 al 35 %;
  - 5 franjas a −35°: rectángulos de 140 px de ancho, blanco al 6 %, con `filter: blur(40px)`;
  - las franjas derivan 20 px/s para que nada quede quieto.
- **Tarjeta ANTES:**
  - el clip crudo (antes de `prep.py`) en un rect de 300×533 en (70, 520), r=24;
  - en B/N con `grayscale(1)`, como el antes/después del §4.2;
  - etiqueta «ANTES» en SF Bold 48 con cursiva falsa (`setTransform` con skew de −0,18).
- **Tarjeta DESPUÉS:**
  - el máster renderizado (o el motor pintando la escena a escala 0,42) en un rect de 450×800 en (440, 400), r=28;
  - sombra `0 30px 60px rgba(0,0,0,.5)`;
  - etiqueta en SF Bold 64.
- **Sincronía:** mismo t para las dos. El crudo se lee con el mapa de cortes inverso de `prep.py`, para que la boca coincida en cada corte.
- **CTA:** «"ESCRÍBEME"» en SF Medium 64, tracking +4, con un pulso de escala de 1 a 1,03 a 1 Hz.
- **Entrada:** el video arranca ya armado, así que esto es propuesta. Las tarjetas giran de `rotateY 25°` a 0 en 12 cuadros (easeOutQuart), y ANTES entra 4 cuadros después.
- **Interfaz interna:**
  - **calificación:** barra de degradado de rojo a amarillo a verde (400×16, r=8), con un marcador que viaja 20 cuadros (easeOutCubic) y una cifra que cuenta con el odómetro;
  - **checklist:** la Lista Apple del motor (`lista`, `pintarLista`) en variante blanca.
- **Material:** el crudo y el máster de cualquier video de Iteria. No hace falta IA.

**¿Ya lo tenemos?** No: está pendiente en el 06 (§2.4 y §4.2). Las piezas internas sí existen: Lista Apple con ✓, contador u odómetro y acercamiento.

**Dificultad 2 · Utilidad 5**: vende el servicio de edición de Iteria; es un anuncio de 20 s.

---

### 871868809127609271 · «Bruto / Editado» dorado de una agencia (32,2 s, 720×1280 a 30 fps)

**Qué pasa**
- **Composición fija durante 32 s:**
  - fondo negro con un halo dorado cálido arriba a la izquierda (spot radial) y, abajo, un fondo oscuro desenfocado;
  - **«Bruto»:** tarjeta chica a la izquierda, detrás, con píldora naranja dorada;
  - debajo de «Bruto», una **tarjeta de perfil de Instagram** de la agencia (avatar, cifras, bio) con borde dorado;
  - **«Editado»:** tarjeta grande a la derecha, encima, con borde dorado fino (~2 px) y una píldora con degradado de naranja a dorado en cursiva bold;
  - abajo, una **píldora con la URL** de la agencia y un cursor de mano.
- **Dentro de «Editado»:**
  - **0,0 s:** «será que é / normal», con «normal» en serif itálica gigante y lo demás en sans chica.
  - **2,0 s:** «por muitos / anos?».
  - **4,0 s:** pantalla partida horizontal: arriba el B-roll (una mujer cepillándose los dientes), abajo la doctora.
  - **6,0 s:** inserto blanco con barridos azules en las esquinas, un cronómetro 3D y «geralmente / o tratamento» en serif itálica azul.
  - **8–14 s:** chips de vidrio numerados que se van sumando: «3 pilares» → «1 Complexidade do caso», «2 Colaboração do paciente», «3 planejamento profissional».
  - **16–28 s:** subtítulos chicos en sans minúscula y, de vez en cuando, uno grande en serif («e troca de / ortodontista»).
  - **30,2 s:** cierre con una tarjeta azul marino y el logo del cliente (clínica dental). La tarjeta «Bruto» queda en negro.

**Técnicas clave**
- Antes / después (como el 692) con identidad dorada.
- Prueba social: el perfil de Instagram.
- URL clicable.
- Dentro: serif itálica display + sans chica, pantalla partida horizontal B-roll / persona, chips de vidrio numerados e inserto blanco con objeto 3D.

**Letra**
- Píldoras en sans bold itálica blanca.
- Subtítulos:
  - la palabra fuerte en serif itálica de alto contraste (tipo Playfair Display Italic Bold), en minúscula, ~2,5× la línea chica;
  - el resto en sans regular chica.
- Chips en sans medium blanca.

**Color y fondo**
- Negro con dorado (~#C8922A) y naranja (~#F09A2A) en bordes y píldoras.
- Azul marino del uniforme; el inserto es blanco con azul rey.

**Transiciones y ritmo**
- Composición fija.
- Dentro de «Editado», un cambio por frase (~2 s) y un chip cada ~1–2 s.

**Cómo construirlo en nuestro motor:** la misma base del 692, con estos cambios:
- **Paleta Iteria:** borde y píldora de «Bruto» en Synapsis, los de «Editado» en Neural. Radial Neural al 18 % arriba a la izquierda, sobre Cosmos.
- **Perfil de Instagram de Iteria:** `vidrio()` de 300×200 con el logo, los seguidores y la bio, armado con `texto()`.
- **Píldora de URL:**
  - `vidrio()` de 420×64, r=32, con el dominio en SF Medium 30 y un cursor de mano (SVG);
  - cada 3 s el cursor hace clic: escala 0,9 en 3 cuadros y una onda circular de 20 cuadros.
- **Chips numerados:**
  - `vidrio()` r=18 con un círculo blanco y el número en Cosmos;
  - entran desde x−40 con blur de 10 a 0 en 6 cuadros, uno por palabra.
- **Pantalla partida horizontal:** dos rects de 450×400 con el B-roll arriba (imagen B/N de Higgsfield con zoom lento) y la persona abajo.
- **Fin:** «Editado» se llena de Cosmos y entra el logo con barrido de luz (`sLogo`).

**¿Ya lo tenemos?** No el formato. Sí existen `vidrio()`, Lista, el barrido de logo y el subtítulo estilo A con serif itálica.

**Dificultad 2 · Utilidad 5**: el mismo uso que el 692. Es mejor para clientes de salud o servicios, porque muestra el perfil del cliente.

---

### 977281187918008765 · Preguntas y respuestas rápidas con barra de progreso y signos dibujados (48,7 s, 720×1280 a 29,97 fps)

**Qué pasa**
- **0,0 s:** plano medio detrás de una mesa, con el celular en la mano, sobre un fondo café oscuro con una planta. Hay 4 elementos fijos:
  - **arriba:** el título entre paréntesis lima «( اگه میخوای پیجت رشد کنه )» («si quieres que tu página crezca»);
  - **debajo del título:** una barra de progreso fina con «Q&A» a la izquierda y el número de pregunta a la derecha (01…08, aprox.). El relleno lima avanza con cada pregunta: ~12 % en la 01, ~50 % en la 04 (24 s) y ~60 % en la 06 (34 s);
  - **junto a la cabeza:** **signos de interrogación dibujados a mano** (solo contorno blanco), uno grande a la derecha y uno chico a la izquierda, algo girados;
  - **en el pecho:** la tarjeta de pregunta del mismo sistema que el 270414 (oscura, borde lima, línea blanca + línea lima bold, y «QUESTION» abajo). Encima, el subtítulo hablado, muy chico y en blanco.
- **2,0 / 10,1 / 12,2 / 26,4 / 34,5 s…:** alterna entre plano abierto y acercamiento (~1,25×) en cada frase. **Los gráficos crecen junto con el video** (zoom de la compo completa).
- **4,1–6,1 s:** inserto lateral.
  - A la izquierda de la cabeza, la miniatura de un post con borde lima, inclinada.
  - Una etiqueta resaltada en lima («هوک قوی» = «gancho fuerte») y debajo «یا سوال جذاب» («o pregunta atractiva»).
  - Una flecha curva dibujada a mano apunta a la miniatura.
- **20,3–22,3 s:** captura de estadísticas de retención en un teléfono, con etiqueta lima.
- **24,3 s:** el texto de la tarjeta está desenfocado: es la transición con blur entre preguntas.
- **30,4 s:** CTA: «کامنت کن» con un globo de chat, una palabra lima gigante («اکیپ») y una flecha dibujada.
- **44,6–46,7 s:** logo de Instagram en neón lima con una captura «NEW UPDATE».

**Técnicas clave**
- Ráfaga de preguntas y respuestas.
- Barra de progreso de episodio.
- Garabatos a mano: signos y flechas.
- Insertos laterales con etiqueta resaltada.
- Acercamientos alternos de toda la composición.
- Cambio de texto con desenfoque.

**Letra**
- El mismo sistema que el 270414: sans bold persa, y «Q&A» / «QUESTION» en sans latina bold chica.
- La etiqueta resaltada es una caja lima con el texto oscuro.

**Color y fondo:** café oscuro cálido, lima como acento único y blanco.

**Transiciones y ritmo**
- 8 preguntas en 48 s (una cada ~4–8 s).
- Acercamiento o alejamiento en cada frase (~2 s), y un inserto lateral cada ~15 s.

**Cómo construirlo en nuestro motor**
- **Barra de progreso:**
  - título en SF Bold 44 blanco, con los paréntesis en Neural;
  - barra de 520×6, r=3, sobre blanco al 20 %;
  - el relleno Neural llega al nuevo valor en 14 cuadros (easeInOutCubic) cuando entra cada pregunta;
  - «P&R» y «04/08» en SF Bold 18.
- **Signos dibujados:**
  - `Path2D` del «?» con `lineWidth 5` en blanco al 85 %, trazado con `lineDashOffset` en 12 cuadros;
  - temblor de ±1 px por cuadro y balanceo lento de ±4°;
  - se reutiliza el garabato a mano del §5.3 del 06, que ya trae el temblor.
- **Flecha dibujada:** Bézier con punta, trazada en 10 cuadros, en Neural o rojo #FF2B3A.
- **Etiqueta resaltada:** un rect Neural que crece de 0 a 100 % de ancho en 6 cuadros (easeOutCubic); después aparece el texto en SF Bold 40 Cosmos, como un resaltador.
- **Miniatura del post:** captura de un post propio de Iteria, con borde de 4 px Neural, `rotate(-4°)` y flotación de ±6 px.
- **Tarjeta de pregunta:** igual que en el 270414. Cambio de pregunta: el texto viejo se va a blur 12 con alfa 0 en 5 cuadros, y el nuevo llega de blur 12 a 0 en 5 cuadros.
- **Acercamiento alterno:** ya existe (zoom por frase). Aquí conviene aplicarlo solo al video; se lee mejor que escalando los gráficos como hace la referencia.

**¿Ya lo tenemos?** En parte: zoom por frase, garabato a mano (§5.3) y encuesta de Instagram (`iteria-v09 E.encuesta`) para el CTA. Falta la barra de progreso y la tarjeta de pregunta.

**Dificultad 2 · Utilidad 4**: es barato de producir y se puede repetir, por ejemplo «8 preguntas sobre agentes de IA».

---

### 984106956076960638 · «Blueprint» violeta: subtítulo Poppins con insertos blancos y oscuros (24,4 s, 720×1280 a 30 fps)

**Qué pasa** (hoja de 1 s)
- **0,0 s:** primer plano muy cerrado (la cara cortada) en un estudio azul violeta. «And I know this» en blanco, con un **subrayado de luz violeta** que se desvanece en las puntas.
- **2,0 s:** el video está teñido de violeta (duotono). Texto «to spend all of / my time» y una **barra de reproducción** blanca con perilla.
- **3,1 s:** corte a fondo blanco.
  - Una tarjeta de canal de YouTube: avatar, nombre y «32.8k Subscribers».
  - Debajo, **su propio video dentro de un rect redondeado**.
  - Texto «Watching **Videos**», con «Videos» en violeta bold.
- **4,1 s:** «Looking for an **answer**» con una barra de degradado (violeta → negro → violeta), como de carga.
- **5,1 s:** la escena blanca **sale a la izquierda con desenfoque de movimiento** y por la derecha entra la tarjeta de video: es un empuje horizontal.
- **6,1 s:** la tarjeta **crece a pantalla completa**, desenfocada.
- **7,1 s:** «help / **Skip** ⏭».
- **8,1 s:** «all of the / **Mis**takes», con «Mis» en violeta y «takes» todavía blanco: el color avanza por la palabra. Debajo, una lista con 3 íconos de cubo violeta «Mistake», y fugas de luz (raya violeta y mancha blanca) en la esquina de abajo a la izquierda.
- **9,2 s:** fondo blanco con dos cuadrados lavanda que crecen.
- **10,2 s:** formulario «1. Question» (barra lavanda y caja con líneas punteadas), con el texto «and get right to the answers…»; al fondo, un arco lavanda gigante.
- **13,2 s:** transición con un degradado de blanco a violeta y el texto fantasma.
- **14,2–16,3 s:** inserto oscuro.
  - Fondo casi negro con **cuadrícula fina**, una mancha violeta arriba a la izquierda y una blanca abajo a la derecha, ambas desenfocadas.
  - Una tarjeta blanca «Blueprint» cuyos ítems entran uno a uno (Content → Distribution → Sales); el nuevo se escribe.
  - La tarjeta lleva una «f» manuscrita de marca de agua y **se desliza de derecha a izquierda**.
- **17,3 s:** un panel inferior con degradado azul y las palabras manuscritas blancas en escalera «Content / Distribution / Sales».
- **20,3–21,4 s:** un **ícono en círculo blanco viaja por una curva punteada**; texto «in hot **distribution** is».
- **22,4–23,4 s:** «welcome to» → «**The Attention Economy**» en degradado violeta, y abajo una **marquesina gigante** gris («…ention Econ…») que se desplaza, con una banda violeta detrás.

**Técnicas clave**
- Subtítulo de 2 niveles con la palabra clave en degradado y **barrido de color**.
- Insertos que alternan fondo blanco y oscuro.
- Video que se encoge a tarjeta y luego vuelve a pantalla completa.
- Empuje con desenfoque de movimiento.
- Tarjeta-lista que se construye.
- Ícono sobre un trayecto punteado.
- Marquesina tipográfica.
- Fugas de luz y duotono.

**Letra**
- Poppins (geométrica) en todo el video.
- Línea chica en medium blanca, ~40 px.
- Palabra clave en semibold, ~1,4×, con degradado de ~#7B3FE4 a ~#B79CFF y el color avanzando de izquierda a derecha (tipo karaoke).
- Entra palabra por palabra con fundido (en 18,3 s, «into» va a medio aparecer).
- El panel de 17,3 s usa una manuscrita blanca.

**Color y fondo**
- Violeta y azul eléctrico, blanco puro, casi negro con cuadrícula y lavanda claro.
- Está muy cerca de Synapsis #7B5EA7.

**Transiciones y ritmo**
- En los primeros 17 s, un plano o inserto cada ~1–2 s; después, ~2 s.
- Cada inserto ilustra la palabra que dice: Videos, answer, Question, Blueprint.

**Cómo construirlo en nuestro motor**
- **Barrido de color en la palabra:**
  - la palabra se pinta en blanco y encima la misma con degradado de Synapsis a Neural, recortada por un rect cuyo ancho es el progreso de la palabra (sus tiempos en `fr.js`);
  - dura 6–10 cuadros.
- **Subrayado de luz:**
  - línea de 4 px con gradiente horizontal transparente → Synapsis → transparente;
  - crece desde el centro en 8 cuadros, con `shadowBlur 20`.
- **Video a tarjeta y de vuelta:**
  - se interpola el rect de la persona (como en el §6 del 06, 0,32 s) de pantalla completa a 700×520, r=28, sobre blanco con cuadrícula fina gris al 4 %;
  - el fondo pasa de video a blanco por alfa;
  - al volver, la tarjeta crece a pantalla completa con blur 0 → 18 → 0 en 10 cuadros.
- **Empuje lateral:**
  - escena A de x 0 a −1080 y escena B de 1080 a 0, en 8 cuadros (easeInOutQuart);
  - desenfoque de movimiento con 5 copias desplazadas al 20 %;
  - un whoosh corto.
- **Tarjeta Blueprint:**
  - `vidrio()` blanca de 420×520, r=32, sobre Cosmos con cuadrícula (líneas de 1 px blanco al 5 % cada 60 px);
  - manchas: círculos de 300 px en Synapsis y blanco con `blur(60px)` que derivan;
  - ítems con ícono de cubo Neural, uno por palabra;
  - la tarjeta deriva −60 px en toda la escena y las manchas se mueven 1,6× más (parallax).
- **Ícono en trayecto:**
  - Bézier punteada (`setLineDash([10,12])`) con `lineDashOffset` animado;
  - círculo blanco de 120 px con el ícono, que avanza por la curva en 30 cuadros (easeInOutSine).
- **Marquesina:**
  - palabra en SF Bold 240 px, blanca al 35 %, que se desplaza −180 px/s;
  - una banda Synapsis al 60 % detrás de una parte;
  - se pinta en `BH` (detrás de la persona) para dar profundidad.
- **Fugas de luz:** 2 radiales (Synapsis y blanco) en `screen`, con alfa entre 0,3 y 0,6 y deriva sinusoidal.
- **Material:** no hace falta IA. La «f» de marca de agua se cambia por el isotipo de Iteria.

**¿Ya lo tenemos?** En parte: el estilo A, `vidrio()` y la interpolación del rect de la persona (v06). Falta el barrido de color en la palabra, la marquesina, el ícono en trayecto y el empuje con desenfoque.

**Dificultad 3 · Utilidad 5**: los colores son casi los de Iteria, y el inserto blanco con cuadrícula es justo lo que él pidió.

---

### 984106956079596842 · «Equipo de contenido»: serif editorial sobre durazno (37,3 s, 720×1280 a 30 fps)

**Qué pasa** (hoja de 1 s)
- **0,0–1,0 s:** podcast. Una mujer sentada con micrófono, sobre un fondo cálido naranja desenfocado (cortina, estantería, lámpara).
  - Texto «An in-house / **content team**», con la segunda línea en lima pálido.
  - Una **píldora blanca que crece** desde un rectángulo delgado y luego muestra 3 avatares superpuestos y «content os / team».
- **2,1 s:** tarjeta de perfil blanca: avatar, nombre y publicaciones / seguidores / seguidos.
- **4,1 s:** cuadro con **desenfoque de zoom**: es el cambio a un encuadre más cerrado.
- **5,2–10,4 s:** una frase por segundo:
  - «And as an agency / **owner**», con «owner» en serif gigante;
  - «it's probably not / great for me»;
  - «to say that.»;
  - «But if you do / the math»;
  - «it's not / cheap»;
  - «A good / videographer».
- **11,4–16,6 s:** inserto sobre fondo durazno y crema con **tarjetas blancas que se multiplican**.
  - Primero 1 tarjeta (ícono de cámara, «videographer», «$80,000»), luego 2 (editor), 3 y 4, en cuadrícula de 2×2.
  - Cada vez que entra una, las demás **se reacomodan y se encogen**.
- **17,6 s:** «And unless you're doing / all these roles».
- **18,6 s:** **escuadras de enfoque** (4 esquinas finas blancas) alrededor de la cara, con «yourself».
- **19,7 s:** «it's going to add up / very quickly».
- **20,7–24,8 s:** inserto durazno.
  - **Reloj de bolsillo** fotográfico recortado, con sombra suave.
  - Un texto en sans chica se escribe palabra por palabra: «But it's also the time cost that comes with».
  - Aparecen 3 **etiquetas blancas** con ícono alrededor del reloj: «the hiring», «the training», «the managing of those people».
  - El reloj se desplaza y se encoge hacia la izquierda.
- **26,9 s:** el logo blanco de la marca (un ave) aparece sobre el pecho; arriba se ve una forma blanca que no se distingue.
- **27,9–33,1 s:**
  - «So you can get a full / **content team**», en lima con brillo;
  - «purposely built / for making»;
  - «high quality / content»;
  - «for a fraction of / the cost», que sale con fundido.
- **34,2 s:** «So if you want to / **learn more**», en lima.
- **35,2–36,2 s:** una **barra de búsqueda** blanca.
  - Se escribe «content» letra por letra.
  - El botón circular naranja rojizo con flecha se presiona (se ve una onda).
  - Debajo: «and we'll show you how it works».

**Técnicas clave**
- Subtítulo editorial en serif de 2 niveles que entra palabra por palabra con fundido y desenfoque.
- Insertos claros con un objeto fotográfico recortado y etiquetas flotantes.
- Tarjetas que se multiplican y se reacomodan.
- Interfaz realista: perfil y buscador con tecleo.
- Marco de enfoque de cámara sobre la cara.
- Transición con desenfoque de zoom entre encuadres.

**Letra**
- **Familia:** serif display de alto contraste, estrecha y en minúscula (parecida a Gloock, Editorial New o Ivy Presto; no la puedo identificar).
- **Tamaños:** línea 1 de ~45 px y línea 2 de ~95 px (≈2,1×), con tracking cerrado.
- **Palabra clave:** lima pálido (~#E3F27A) con un brillo suave.
- **Entrada:** palabra por palabra, con fundido y desenfoque (~0,15 s cada una). **Salida:** fundido.
- **En los insertos:** sans chica (tipo Inter) para las frases y serif para los precios.

**Color y fondo**
- Set naranja y durazno cálido.
- Insertos con degradado de durazno (~#F9E3D6) a crema (~#FDF4EE).
- Un solo acento (lima pálido) y íconos de línea grises.

**Transiciones y ritmo**
- Una frase por segundo: el subtítulo marca el ritmo.
- Dos insertos largos (5 s y 4 s) que se van construyendo por dentro.
- Cambio de encuadre cada ~4–6 s, con desenfoque de zoom.

**Cómo construirlo en nuestro motor**
- **Subtítulo:**
  - Instrument Serif. El kit tiene la Italic; para esta referencia conviene agregar la Regular (OFL) a `comp/` y registrarla en `deps/INVENTARIO.md`;
  - línea 1 en Instrument Serif 44 blanca al 85 %; línea 2 en Instrument Serif 100;
  - tracking −2 e interlineado −1, que es su regla;
  - palabra clave en Neural con `shadowBlur 24` Neural al 50 %.
- **Entrada palabra por palabra:** cada palabra va de alfa 0 a 1, blur de 8 a 0 y de y+8 a 0, en 5 cuadros (easeOutCubic), al tiempo de esa palabra. El bloque sale con alfa y blur 6 en 6 cuadros.
- **Insertos «Clarity»:**
  - **fondo:** blanco con cuadrícula fina gris al 5 % (su preferencia) en lugar del durazno;
  - **objeto:** en vez del reloj, uno B/N de Higgsfield Seedream (reloj de arena, calendario, servidor…), recortado, con sombra elíptica suave y flotación de ±6 px;
  - **etiquetas:** `vidrio()` blancas, r=14, con un punto Neural, que salen del objeto con una línea conectora de 1,5 px (callout). Van escalonadas cada 8 cuadros y entran con escala de 0,8 a 1 y blur de 6 a 0 en 6 cuadros.
- **Tarjetas que se multiplican:**
  - el layout se calcula por n (1, 2, 3, 4 → rejilla);
  - cada tarjeta interpola su rect al nuevo destino en 9 cuadros (easeInOutCubic);
  - la nueva entra con escala de 0,85 a 1 y alfa en 8 cuadros;
  - íconos de línea grises y cifra en Instrument Serif 56 (por ejemplo «$4.000.000 COP»).
  - Al final, un contador con la suma. Versión Iteria: «lo que cuesta un equipo vs. un agente».
- **Escuadras de enfoque:**
  - 4 esquinas de 40 px y 3 px, blancas, sobre la caja de la cara que da `caras.py`;
  - llegan desde un rect 1,3× más grande hasta el tamaño de la cara en 8 cuadros (easeOutQuart) y parpadean 2 veces.
- **Barra de búsqueda:**
  - `vidrio()` blanca de 620×90, r=45, con tecleo letra por letra (el de `telefono.js`, sin teclado);
  - botón circular Neural con flecha;
  - al terminar: escala 0,9 en 3 cuadros y una onda circular de 0 a 120 px en 15 cuadros.
- **Píldora que crece:** un rect blanco de 10×60 se ensancha a 420 en 8 cuadros (easeOutQuart); después aparecen con fundido los avatares, superpuestos −16 px.
- **Transición de encuadre:** zoom de 1 a 1,15 con 4 copias escaladas al 25 % (desenfoque de zoom) en 4 cuadros.

**¿Ya lo tenemos?** En parte:
- el subtítulo estilo A (con serif itálica) y `vidrio()`;
- las «tarjetas de vidrio con conteo» (`iteria-v11 E.costos`), parecidas a las que se multiplican;
- los objetos recortados con texto (§5).

Falta la entrada con blur *por palabra* (hoy se anima la frase entera), los callouts con conector, las escuadras de enfoque y la barra de búsqueda.

**Dificultad 2 · Utilidad 5**: es el estilo menos «IA» del lote y el más cercano a su gusto (serif + objetos recortados sobre fondo claro).

---

## Patrones del lote

- **Estructura:**
  - 7 de 9 son persona a cámara con una capa de interfaz propia encima, y 2 son composición fija de antes / después;
  - los insertos ilustran **literalmente** la palabra que se dice (canal → tarjeta de YouTube, reloj → «time cost», 2 → mano en V);
  - las listas siempre van numeradas (1-2-3, NO.1, 01/08) para retener.
- **Un solo acento por video, sobre fondo real oscuro y cálido:**
  - lima en los 4 persas, violeta en el 638, dorado en el 871, lima pálido en el 842, y amarillo / rojo en el 672;
  - en Iteria: **Neural como único acento**, Synapsis de segundo nivel y rojo solo para alertas.
- **Texto en 2–3 niveles**, centrado en el pecho:
  - línea chica de contexto y palabra clave grande (2–2,5×);
  - la palabra clave cambia de *familia* (serif o manuscrita) o de *color*, no solo de tamaño;
  - nunca frases largas.
- **Ritmo:**
  - algo cambia cada 0,8–2 s;
  - hay pocos cortes de cámara: el «corte» es el acercamiento o alejamiento por frase, o un inserto;
  - solo el inmobiliario tiene montaje rápido de verdad (ASL ≈ 1,35 s).
- **El desenfoque es la transición universal:**
  - fichas que se enfocan, texto que cambia con blur, tarjetas que crecen desenfocadas y empujes con desenfoque de movimiento;
  - el rebote se guarda para íconos, stickers y píldoras; el texto entra sin rebote.
- **Interfaz realista en lugar de cajas genéricas:** perfil de Instagram, buscador con botón, calificación con barra, checklist con ✓, chips de vidrio numerados, píldoras con pestaña y URL con cursor.
- **CTA de interacción explícito:** «comenta TOOLS / 100 / اکیپ», guardar, seguir, «DM NOW». Siempre con la palabra gigante en el color de acento.
- **Sonido que sugiere lo visual** (no se escucha):
  - golpe grave al entrar un numeral o una mano;
  - clic suave por ficha revelada o por ✓;
  - tecleo en el prompt y en el buscador (un clic cada 2–3 letras);
  - whoosh corto solo en los empujes con desenfoque y en el látigo;
  - en el inmobiliario, los cortes van al pulso de la música (~1 s).

## Top 5 para construir

1. **Ranking que se revela con desenfoque + tarjeta de pregunta** (270414 + 977281).
   - Uso: «Top / Sirve / Evítala» de herramientas IA o «8 preguntas sobre agentes».
   - Es solo lienzo + logos, sin IA, rápido de hacer en serie, y su formato pide comentarios.
   - La tarjeta de pregunta y la barra de progreso sirven para cualquier video de preguntas y respuestas. *Dificultad 2.*
2. **Antes / después sincronizado** (692358 + 871868).
   - Vende directamente el servicio de edición de Iteria y estaba pendiente en el 06 (§2.4).
   - Ya tenemos el crudo y el máster de cada video: solo falta la composición (fondo con franjas de luz, etiquetas, píldora de URL, perfil). *Dificultad 2.*
3. **Subtítulo editorial en serif palabra por palabra + insertos claros con objeto B/N recortado, callouts y tarjetas que se multiplican** (984106956079596842).
   - Es lo más cercano a su gusto (serif + objeto recortado sobre blanco con cuadrícula) y lo menos «plantilla IA» del lote.
   - Las tarjetas que se multiplican cuentan «lo que cuesta un equipo vs. un agente» en COP. *Dificultad 2–3.*
4. **Numeral / «N.º» gigante con mano B/N recortada tipo sticker + indicador 1-2-3 + reencuadre dinámico del video** (292593307068025732 + 292593307067902036).
   - Es la columna de los videos de lista («3 reglas», «3 trucos»).
   - La mano B/N con contorno Neural es su estilo de objetos recortados, ahora con número detrás.
   - El reencuadre resuelve el choque entre los gráficos y la cabeza. *Dificultad 3.*
5. **Insertos que alternan blanco y oscuro, video que se encoge a tarjeta, barrido de color en la palabra clave y marquesina detrás de la persona** (984106956076960638).
   - Su paleta es casi la de Iteria.
   - Las transiciones video ↔ tarjeta y el empuje con desenfoque suben el nivel de cualquier video sin material nuevo. *Dificultad 3.*

*Mención:* el **B/N selectivo con palabra de color** y la **tipografía de 3 voces** del 348606 son baratos y combinan con su estilo B/N. Conviene sumarlos al estilo de subtítulo cuando se haga el punto 3.

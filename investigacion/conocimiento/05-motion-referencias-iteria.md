# 05 · Motion de las referencias de Iteria: cómo componen y cómo lo adaptamos

> **Estado:** estudio terminado (2026-10-04). Los 11 analizados: 9 cuadro a cuadro en sus transiciones (01, 02, 03, 04, 07,
> 08, 09, 10, 11) y los de subtítulos (05, 06) con ráfagas de 6 cuadros por segundo.
>
> **Fuente:** las 11 referencias de `Drive/ENTRENAR AGENTE ITERIA` (solo estilo: nunca se reutilizan sus tomas, su
> música ni sus marcas). Medidas en `cache/estudio-iteria/metricas.json`; tiras de transiciones en
> `cache/estudio-iteria/tiras_NN.png`.

## 1. Lo que dicen los números

| Medida | Videos «motion» (02, 03, 04, 07, 09) | Nuestro video 01 (v3) |
|---|---|---|
| Algo cambia en pantalla | **cada 1,5–2,1 s** (28–41 cambios/min) | cada 2,4 s (25 cambios/min): cerca, pero los cambios son siempre del mismo tipo |
| Cortes duros (ASL) | 1,6–4 s | 1 plano largo |
| Música de fondo | **siempre**: el piso del audio nunca baja de −22 a −31 dB | no tiene (solo voz y ruido de sala) |
| Efectos de sonido en los cambios | 25–33 % de los cambios llevan un transitorio audible | ninguno |

**Regla:** si en 2 segundos no cambia nada, el video se siente plano. Cambiar no es cortar: puede entrar una tarjeta,
cambiar el layout, hacer zoom o escribirse una palabra.

## 2. Tres estilos distintos (no son uno solo)

### A. «Escritorio de papel» (02 y 07, el mismo creador)

- **Escenario:** fondo de papel cuadriculado claro arriba (~60 %) y un «piso» oscuro abajo. Las tarjetas se apoyan en
  la línea del piso con sombra: se siente como un escenario 3D, no como una plantilla plana.
- **El titular ES el subtítulo** en las partes de motion: se construye **palabra por palabra al ritmo de la voz** y
  en grande. Ejemplo: «Más» → «Más o» → «Más **menos.**». Hay dos voces tipográficas: una serif de display
  para lo normal y una **itálica gruesa de acento** para la palabra clave, con el color de acento.
- **La persona solo sale al principio y al final**, a pantalla completa. El centro es todo motion con la voz en off.
- **Transiciones:** las escenas no se cortan, **se desplazan con desenfoque de movimiento fuerte** (barrido vertical u
  horizontal, efecto tragamonedas). Los elementos entran desde abajo con desenfoque y un poco de rebote al frenar.
- **Interfaces creíbles:**
  - apps oscuras con barra de título;
  - inputs que **se escriben letra por letra con cursor**;
  - toggles que se encienden, checklists, facturas con sello «ENVIADA»;
  - un cursor que hace clic.
- **Decoración con intención:** un círculo punteado que orbita, destellos y un sol alrededor de lo importante, un
  personaje mascota y números gigantes en serif negra con una etiqueta de acento.
- **Cierre:** «Comenta X», donde la palabra se escribe en un input y se pulsa «Publicar». Luego aparece la lista de
  notificaciones, todo se oscurece y entra el logo de Instagram.

### B. «Pantalla y cabeza parlante» (09)

- Alterna **pantalla completa de interfaz** (fondo claro, tarjeta grande centrada) con la **cabeza parlante a
  pantalla completa**. A veces la tarjeta de interfaz aparece flotando sobre el pecho de la persona.
- **Capítulos:** una insignia arriba a la izquierda («05 SIGN IN WITH CHATGPT»). El espectador sabe en qué parte va.
- **Subtítulos:** 2–3 palabras en MAYÚSCULAS gruesas, con las palabras clave en el color de acento.

### C. «Cinematográfico de objetos» (03, MOTIONS 6)

- **Transiciones por objeto (match cut):** un avión de juguete en la mano pasa a la pantalla, luego a un avión real
  en el cielo y luego al interior del avión con la persona. El objeto es el puente entre escenas.
- Movimiento de cámara continuo y B-roll generado o grabado que **cubre toda la pantalla**.
- Tipografía cinética de acento (roja) que interactúa con los objetos, y subtítulos de 1–2 palabras.


### D. Hallazgos de 01, 04 y 10 (segunda ronda, 2026-10-04)

- **Texto DETRÁS del sujeto (01, MOTIONS 4):** una palabra gigante («hacer», «directamente en chatgpt») queda
  *detrás* del carro o de la persona y delante del fondo. Es la jugada más «After Effects» de todas.
  - El editor ya recorta la silueta (fase 4, `--detras-de-persona`): hay que usarlo en motion.
- **Zoom con desenfoque de destello (01):** el paso entre escenas es un acercamiento rápido que se quema a blanco y
  desenfocado, y aterriza en la escena nueva. Más **rampas de velocidad** sobre el B-roll.
- **Formato A clásico (01, 04):** la grabación de pantalla oscura arriba y la persona abajo, con los subtítulos en
  medio, sobre la línea que los separa.
- **Plano de interfaz inclinado en 3D (04):** la interfaz se ve en **perspectiva** (inclinada, como una hoja sobre una
  mesa) y la cámara viaja por ella mientras se lee. Da profundidad sin ser un render 3D.
- **Antes / después apilado (04):** dos tarjetas una encima de la otra, con su etiqueta («Original» / «Agent One»).
  Comparar en vez de explicar.
- **Golpe con palabras chicas (04):** «pero por» pequeño encima de **SUERTE** enorme en rojo, y la palabra siguiente
  («esto tiene solución») se monta encima mientras la anterior se va. El texto se apila, no se reemplaza.
- **Insignias de datos (10):** tarjetitas arriba a la izquierda (`24/7`, `128 GB`, `2 TB`) que aparecen con el dato
  que se dice. Encima, **insertos macro** rapidísimos del objeto (0,5–1 s) intercalados con la persona.
- **Unboxing / objeto real (10):** la persona manipula el producto y las inserciones de detalle cortan al ritmo de la
  voz.


### E. Hallazgos de 08 y 11 (tercera ronda)

- **Capítulos a pantalla completa (11):** tarjeta «01 · ACTIVIDAD DE INSTAGRAM» con el número gigante, el ícono y una
  mini interfaz, sobre papel claro.
  - El número **rueda como un contador** («01» sube y entra «02»).
  - Entre capítulos, **una cortina de color de la marca barre la pantalla** de izquierda a derecha.
  - El video se siente ordenado: cada idea tiene su número.
- **Calcomanías inclinadas (08):** cintas como «SEMANAS DENTRO» o «HEARTBEAT» pegadas en ángulo, con un borde
  tipo sello.
- **Inserto de teléfono a pantalla completa (08):** la pantalla de inicio del iPhone, el ícono que se toca y la app
  que se abre. Colores profundos y la persona fuera de cuadro un momento.
- **Etiqueta de sección sobre la tarjeta (08):** un texto chiquito en mayúsculas encima de cada tarjeta («QUÉ ES
  DOTS», «TE PREGUNTA TUS OBJETIVOS») que dice qué es lo que se está viendo.

## 5. Plan del video 01 · versión 4 (aplicado a Iteria)

Cada 1,5–2 s pasa algo y **nunca se repite el mismo recurso dos veces seguidas**. Las escenas se alternan así:

| Tramo | Layout | Recurso nuevo |
|---|---|---|
| 0–2 s gancho | Tú a pantalla completa | **ORGULLO detrás de ti** (texto detrás de la persona) + zoom |
| pymes | **Motion a pantalla completa** con tu voz | Escenario Cosmos con piso; 4 negocios en tarjetas apoyadas en el piso; cursor que hace clic y los «enciende» |
| competitivos / los mejores | Tú en tarjeta abajo | Podio en **perspectiva 3D**, con círculo que orbita al #1 |
| un gran error | Tú a pantalla completa | **Zoom con destello** + ERROR detrás de ti con desfase de color |
| cobra su fee… hasta ahí | **Motion a pantalla completa** | La factura se escribe letra por letra, el sello «PAGADO» cae, luego la tarjeta se apaga y cae del piso |
| un cliente compra 1-2-3-4 | Capítulo: **cortina Neural** | Números que **ruedan** como contador + bolsas que caen en el piso |
| te sigue comprando | Interfaz **sobre tu pecho** | La gráfica crece y una calcomanía inclinada dice «+ VENTAS» |
| seguimiento (chat) | **Motion a pantalla completa** | Teléfono: el ícono de WhatsApp se toca, el chat se abre y los mensajes se **escriben con «escribiendo…»** |
| tiempo de más / fee mensual | Tú en tarjeta | Reloj con aguja y la etiqueta de sección «MENSUALIDAD» |
| reuniones semanales | **Motion a pantalla completa** | Calendario en perspectiva; las automatizaciones #1, #2 y #3 se apilan **en 3D** |
| escríbenos | Tú a pantalla completa | ESCRÍBENOS gigante **detrás de ti** + zoom |
| te ayudamos / cuello de botella | Antes / después apilado | «Antes: cuello de botella» vs «Con Iteria: fluye» |
| cierre | Motion | «Comenta AUTOMATIZAR»: se escribe en un input, se pulsa Publicar y entra el logo de Iteria |

**Sonido:**
- **música de fondo** con licencia, a −22 dB debajo de la voz con ducking;
- **efectos** en cada transición: whoosh en el barrido, clic en el cursor, golpe en el sello, tecleo al escribir.

## 3. Qué le faltaba a nuestro video 01 (v3)

1. **Variedad de layout.** Siempre era lo mismo: tarjeta abajo y panel oscuro arriba. Las referencias rotan entre:
   - persona a pantalla completa;
   - persona en tarjeta;
   - **motion a pantalla completa** (sin persona, con voz en off);
   - **texto detrás de la persona**;
   - interfaz sobre el pecho.
2. **Transiciones con desenfoque de movimiento** entre escenas, en lugar de que las cosas aparezcan y desaparezcan.
3. **Interfaces vivas:** escribir letra por letra, el cursor que hace clic, toggles que se encienden. Las nuestras eran
   estáticas.
4. **El titular construido palabra por palabra** en las partes de motion, con dos voces tipográficas (normal +
   acento).
5. **Profundidad:** el «piso» con sombras, las tarjetas apoyadas, círculos que orbitan.
6. **Música de fondo y efectos de sonido** en cada cambio.

## 4. Adaptación a Iteria (sin copiar a nadie)

- **Escenario de marca:** en vez del papel claro, un **escenario Cosmos** (#0A0A1A) con una rejilla tenue y un «piso»
  Void con un reflejo sutil. Así se conserva la profundidad con la paleta oscura de Iteria.
- **Dos voces tipográficas:** SF (la de los subtítulos) para lo normal y **Geist Black** para el acento, en Neural o
  Synapsis, como en el logo («AI» turquesa y el punto morado).
- **El ritmo de 1,5–2 s** como regla verificable: el verificador puede medirlo con el mismo método de este estudio.
- **Música y efectos:** el usuario pasa su paquete de sonidos (o se generan en el equipo). El editor solo usa audio
  con licencia.

## 6. Comparación: nuestra v4 contra motions 1, motions 2, MOTIONS 5 y MOTIONS MÁS TEXTO (2026-10-04)

**Ritmo (algo cambia en pantalla):**

| Video | Cada cuánto cambia algo |
|---|---|
| Nuestra v4 | **1,88 s** |
| motions 1 | 3,96 s |
| motions 2 | 2,06 s |
| MOTIONS 5 | 1,53 s |
| MOTIONS MÁS TEXTO | 16 s (es de subtítulos y tarjetas, no de cambios) |

**El ritmo ya está.**

**Lo que todavía nos separa:**

1. **Material real.**
   - Lo de ellos: capturas y grabaciones de pantalla de productos reales (ChatGPT, Notion, Google, Premiere) y fotos y tomas reales en las tarjetas.
   - Lo nuestro: interfaces vectoriales inventadas, que se sienten genéricas.
   - **Lo que hace falta**: material real de Iteria (flujos de n8n o Make, el bot de WhatsApp respondiendo, dashboards, resultados) y logos de clientes, siempre con su permiso.
2. **Un solo tono.**
   - Lo de ellos: alternan escenas claras (papel) con oscuras.
   - Lo nuestro: todo es azul noche.
   - **Lo que hace falta**: escenas Clarity (blancas) de vez en cuando, para que haya contraste.
3. **Tipografía con más personalidad.** MOTIONS 5 usa una serif con una itálica gruesa de acento que tiene carácter.
   Nosotros usamos sans (SF y Geist): se ve limpio pero plano. Se puede probar una serif de display libre (Instrument
   Serif, OFL) solo para las palabras de acento.
4. **Gancho.**
   - Lo de ellos: abren con una promesa y curiosidad en el cuadro 0 («15 herramientas», «CONFIDENCIAL», «25 novedades»).
   - Lo nuestro: abre con «Hoy en día nos llena de orgullo…».
   - Esto es de **guion y edición**: puede ir un titular gancho en el cuadro 0, o reordenar empezando por «hay un gran
     error…».
5. **Estructura visible**: motions 2 deja una insignia de capítulo fija («05 · SIGN IN WITH CHATGPT»). Nosotros no
   tenemos una guía fija.
6. **Grabación**: la luz, el fondo y el set de ellos (fondo oscuro con profundidad, luz principal, micrófono). Nuestro
   video tiene una pared blanca, una cortina azul y luz plana. Eso no se arregla editando: va en las **recomendaciones
   de grabación** para el usuario.
7. **Color**: ellos tienen un look cinematográfico cálido; el LUT lo pone el usuario en CapCut.
8. **Sonido**: ellos llevan música y efectos; nosotros todavía nada (esperando los sonidos del usuario).

## 7. Catálogo de motions adaptados a Iteria (v5, 2026-10-04)

Estudio de ráfagas a 15 cuadros/s de motions 1, motions 2, MOTIONS 5 y MOTIONS MÁS TEXTO
(`cache/estudio-iteria/rafagas/r_NN.png`, script `rafagas.py`). Cada receta es una función del motor
(`cache/motion-iteria/motion5.fuente.html`) y siempre se amarra a una palabra con `w(palabra, segundo)`.

| # | Receta (función) | De dónde sale | Cómo se mueve en la referencia | Versión Iteria |
|---|---|---|---|---|
| 1 | Barrido vertical con desenfoque real (`latigoV`) | MOTIONS 5 | La escena sube y la nueva llega de abajo en 2–3 cuadros, con desenfoque vertical fuerte | 0,18 s, curva `latigo`, filtro SVG `feGaussianBlur 0 80` solo en el eje del movimiento |
| 2 | Escena clara de papel (`.papel` + `.claro`) | MOTIONS 5 | Papel cuadriculado claro arriba y un piso oscuro abajo; las tarjetas oscuras se apoyan en el piso | Clarity #F2F2F5 con rejilla Cosmos al 7 % y piso Cosmos desde y=1300 (allí van los subtítulos); el acento en el papel es **Synapsis** (Neural no contrasta sobre blanco) |
| 3 | Titular palabra por palabra (`titular`) | MOTIONS 5 | Cada palabra entra con la voz, desde abajo y con desenfoque | SF 650 (normal) + Geist 900 (acento) |
| 4 | Contador tragamonedas (`.rueda` + `rafaga`) | MOTIONS 5 «+10 más» | Los números ruedan con desenfoque vertical | «01 → 04» en serif, con el 0 en Synapsis |
| 5 | Las cosas vuelan a su casilla (`.pieza` → `.casilla`) | MOTIONS 5 (colores que vuelan a la paleta) | Elementos que salen de la fuente y caen en su ranura, de uno en uno | Cada compra («uno, dos, tres, cuatro») cae en una casilla del carrito del cliente; la casilla se ilumina en Neural y la pieza da un rebote pequeño |
| 6 | Número gigante + etiqueta (`#num16` + `.et16`) | MOTIONS 5 «2 segunda» | El número entra grande al centro, se encoge a un lado y aparece la etiqueta | Source Serif 4 Black (OFL, ya en `recursos/`) **solo para números**; etiqueta «otra / segunda» en SF + Geist Synapsis |
| 7 | El ícono se convierte en la ventana (`#morfo`) | MOTIONS 5 (la pastilla del logo se vuelve la pestaña) | Un elemento compartido se estira hasta ser la pantalla nueva | El ícono del chat crece hasta llenar el teléfono y se abre la conversación |
| 8 | Escáner con etiqueta (`.scan`) | MOTIONS 5 «LEYENDO TU MARCA» | Una línea de color barre la pantalla con una etiqueta negra | Línea Neural con «AUDITANDO TU EMPRESA…»; cada fila se marca OK o MANUAL justo cuando la línea la cruza |
| 9 | Comenta + subrayado + rayitos + clic (`#c20 #a20 #r20 #rayos`) | MOTIONS 5 | «Comenta» crece, el subrayado se dibuja, la palabra se escribe en el input, el acento estalla y el cursor publica | «Comenta AUTOMATIZAR» en papel, con rayitos Neural/Synapsis |
| 10 | Insignia fija de capítulo (`insignia`) | motions 2 «05 SIGN IN WITH CHATGPT» | Insignia arriba a la izquierda: el número cambia y el nombre se barre | 01 EL ERROR · 02 TU CLIENTE · 03 SEGUIMIENTO · 04 REUNIONES · 05 COMIENZA; el número rueda con desenfoque |
| 11 | Capítulo grande que vuela a la insignia (`capituloGrande`) | motions 2 (tarjeta de vidrio «5 SUSCRIPCIÓN») | Tarjeta grande sobre el pecho que luego se encoge arriba | Vidrio sobre el pecho, número serif Neural; vuela a la insignia en 0,35 s |
| 12 | Rejilla que se llena con contador (`#g16`) | motions 2 «25 NOVEDADES» | Las casillas se llenan en orden mientras sube el contador | «Semana a semana»: S1…S16 se encienden y «N REUNIONES» cuenta |
| 13 | Tarjeta de vidrio (`.vidrio`) | motions 2 | Tarjeta translúcida sobre la persona | `backdrop-filter: blur(26px) saturate(1.4)` |
| 14 | La tarjeta nace de una línea (`nace`) | motions 1 | Primero una línea vertical y luego se abre la tarjeta | Línea Neural con brillo → `clip-path` que se abre en 0,42 s |
| 15 | Apps conectadas (`#red2`) | motions 1 «4 APPS CONECTADAS» | Íconos de apps unidos por líneas, encima de la cabeza | Chat → IA → hoja → correo; las líneas se dibujan con la voz y luego viajan puntos (el flujo) |
| 16 | Carrusel que resalta (`#apr`) | motions 1 «TE PREGUNTA TUS OBJETIVOS» | El resaltado pasa de un ícono al siguiente | COMPRA → VUELVE → CRECE |
| 17 | Calcomanía que golpea (`golpe`) | motions 1 «SEMANAS DENTRO» | Entra a escala ~1,6 y queda en su tamaño en 1–2 cuadros | 0,1 s + una sacudida de 6 px de la escena; **dentro de la zona segura** |
| 18 | Tarjeta que empuja a la anterior (`#rel14 → #fee14`) | MOTIONS MÁS TEXTO | Una captura nueva entra de lado y saca a la anterior | El reloj sale a la izquierda y entra «Fee mensual» con desenfoque horizontal |
| 19 | Cierre oscurecido con logo (`#oscuro` + `#marca`) | MOTIONS MÁS TEXTO | Todo se oscurece, el texto gigante queda atrás y el logo entra encima | Lo de atrás se apaga al 22 % y se aleja; entra ITERIA AI TECH. |
| 20 | Palabra clave del subtítulo en color (`CLAVE`) | motions 1 y 2 | La palabra importante del subtítulo va en el color de acento | Sigue siendo de 1–2 palabras en SF Medium; solo la palabra clave va en Neural |

**Reglas que salieron del estudio** (las aplica el ojo, `revisar.py`):

- Un barrido o un empujón dura **menos de 0,2 s**: así ningún texto queda fuera de la zona segura en dos muestras
  seguidas, y es lo que miden las referencias (2–3 cuadros).
- Lo que espera fuera de cuadro está **oculto** (`opacity 0`) hasta que entra, y se oculta en cuanto sale.
- Una caja de texto mide lo que mide su texto (`inline-block`). Un bloque de ancho completo engaña al ajuste de ancho y a
  la zona segura.
- Si un texto pasa por encima de otro a propósito (el escáner), los dos son parte de la misma tarjeta (el mismo grupo).
- En papel claro, los subtítulos blancos van sobre el piso oscuro (`sy = 1500`), nunca sobre el papel.

## 8. Por qué MAS MOTIONS 3 y 4 «no se ven IA» (2026-10-05)

Lo dijo el usuario: «eso sí es motion muy chimba, que no se ve IA».

La v6 se veía «demasiado IA» por:
- las interfaces inventadas;
- el neón y el vidrio en todo;
- la misma energía en todos los cambios.

**Lo que hacen ellos:**

1. **Marcas reales** (MAS MOTIONS 3):
   - el logo de NVIDIA, OpenAI, Claude o Cursor a pantalla completa, sobre el **color oficial** de cada marca (Claude en naranja);
   - el logo flotando junto a la persona cuando lo nombra («desde NVIDIA»).
2. **Capturas reales** de la página del producto, con un cursor real que hace clic en el botón real («Get API Key»), y la persona recortada debajo.
3. **Objeto 3D con sentido**: una llave «API key» renderizada que gira. No es un ícono plano.
4. **Personajes / mascotas** (MAS MOTIONS 4):
   - Dots (OpenAI), **Muse (Meta)** y Grok Bot, como figuras 3D;
   - cada uno con su color, y aparecen en tarjetas, comparaciones y diagramas;
   - es lo que el usuario llama «los muñequitos».
5. **Fotografía real** de gente usando el producto, dentro de tarjetas.
6. **Diseño editorial**:
   - fondo blanco o papel, mucho aire;
   - serif clásica con la palabra clave en itálica («They look *the same*.»);
   - tablas comparativas limpias;
   - poco brillo.
7. **Número que brilla** («+80») y un subtítulo de acento en itálica con glow amarillo, solo en 1–2 momentos.

**Cómo lo adaptamos sin copiar, y legal (constitución VI):**

- **Logos de terceros**: es **uso nominativo**, porque se nombra la herramienta de la que se habla (WhatsApp, n8n, Make, ChatGPT, Google Sheets).
  - El logo va **oficial y sin alterar**, sacado del kit de prensa de la marca.
  - Nunca puede sugerir alianza o patrocinio.
  - Requiere un ADR (pendiente: ADR-0009) y que el usuario confirme qué herramientas usa de verdad Iteria.
- **Mascotas de otras marcas** (Muse, Dots): solo cuando se habla de ese producto, como referencia. **Para Iteria: crear su PROPIA mascota** (personaje 3D original con la paleta Neural/Synapsis), generada por el usuario (usa Higgsfield) o por nosotros con su visto bueno, y animarla (flotar, parpadear, saludar).
- **Capturas reales**: las grabaciones de pantalla de los flujos reales de Iteria (n8n, el bot de WhatsApp, dashboards) **las pone el usuario**. No se inventan interfaces cuando existe la real.
- **Menos «tech»**:
  - escenas blancas editoriales como base;
  - el neón, el vidrio y el HUD solo como acento puntual;
  - el sonido más humano (clics, teclitas, pops de los Favoritos de CapCut) y menos láser.

## 9. Regla vigente (2026-11-06): los efectos «After Effects» son parte del estilo de Iteria

El usuario pidió que todo lo aprendido para la constructora (túnel, pastel, Prados) y de sus 13 referencias de Pinterest
entre en «cómo quiero la edición de mis videos».

- **Desde ahora, todo video de Iteria arranca del catálogo `06-efectos-after-effects.md`.** Las secciones 1 a 8 de este
  archivo siguen valiendo para la composición: persona dentro del diseño, texto detrás de la cabeza, gancho con zoom.
- **Ritmo:** algo nuevo en pantalla cada 0,6–1 s. Nada de holds largos.
- **Profundidad:** capas 3D, desenfoque por distancia y desenfoque de movimiento real (render a 60 y `tmix` a 30).
- **Subtítulos:** al centro, en SF Pro Bold con espaciado -1, palabra clave en Neural #00E5CB (en lugar del dorado de
  la constructora), borde oscuro, en capa aparte (ASS).
- **Paleta:** se mantiene la de Iteria (Void, Neural, Synapsis, Clarity, Cosmos). Del catálogo se toma la técnica, no los
  colores de otro cliente.
- **Recetas para probar primero en Iteria:**
  - carrusel de pósters;
  - tipografía mezclada serif + sans;
  - antes/después de edición, que sirve para vender el servicio;
  - tarjetas de interfaz flotando en un degradado con profundidad.

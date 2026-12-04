# 06 · Catálogo de efectos «After Effects»: recetas probadas y lo que gusta al usuario

> **2026-11-20:** el estudio completo de las 113 referencias (qué muestran y cómo) y sus 12 recetas construidas están en [`07-biblia-113-referencias.md`](07-biblia-113-referencias.md). Las listas de «pendientes» de §2, §10.3 y §11.3 quedan resueltas en parte allí.

> **Estado:** vivo. Abierto el 2026-10-31.
>
> **Fuentes:**
> - lo construido y aprobado o corregido por el usuario en Prados v2 (`cache/prados2/`) y en los 30 años de Santa
>   Lucía (`cache/sl30/`);
> - sus 13 referencias de Pinterest (`cache/sl30/refs_pinterest/`, hojas en `cache/sl30/tmp/refs/`);
> - 4 referencias de la carpeta de Drive «REFERENCIAS PARA IMOBILIARIAS Y CONSTRUCTORAS».
>
> De las referencias solo se toma el estilo: nunca sus tomas, su música ni sus marcas.
>
> **Regla del usuario:** «todo lo que aprendiste de esos videos quiero que lo tengas en cuenta, porque quiero tener esos
> mismos efectos en otros videos». Antes de diseñar cualquier motion, se relee este archivo junto con el 02 (anti-IA)
> y el 05 (referencias de Iteria).

## 0. Lo que el usuario premia y lo que castiga

**Premia:**
- **Ritmo:** «métele más rápido», «muéstrame más». Algo nuevo en pantalla cada 0,6–1,0 s. En el carrusel de su referencia
  la tarjeta cambia en 0,3 s y se queda 0,6 s.
- **Profundidad real:** capas en 3D, desenfoque por distancia, luz y desenfoque de movimiento.
- **Concepto con historia:** años que pasan más fotos más la voz de la jefe. «Viene y va»: las fotos llegan al centro y
  se van.
- **Subtítulos al centro**, en **SF Pro Bold con espaciado -1**, con la palabra clave en dorado o en el color de acento.
  En clientes, SF Pro va solo con su visto bueno y el riesgo a su nombre (ADR-0007).

**Castiga:**
- **Presentación de fotos con subtítulos** («parece hecho por un niño de primero»).
- **Plano:** tarjetas planas, letras planas, mapas planos.
- **Cortes secos:** de foto a video, empalmes de voz sin fundido, objetos que aparecen de golpe.
- **Lento:** holds largos, pocas fotos.
- **Sin música:** él pone la canción si no hay licencia; se le deja espacio en la mezcla.

## 1. Recetas construidas (con código que funciona)

Todas están en HTML + GSAP con línea de tiempo pausada y motor sin memoria, renderizadas en `evp-motion` sin red.

| # | Efecto | Cómo se ve | Dónde está | Parámetros clave |
|---|---|---|---|---|
| 1 | **Túnel 3D de recuerdos** | La cámara vuela por un pasillo de fotos flotando a los lados (pared izquierda y derecha) | `sl30/comp/tunel4.html` | `perspective` 1100; tarjetas 432×768 cada ~220 de z; x = ±(480–620); `rotateY` hacia el centro 14–24°; niebla y desenfoque según profundidad |
| 2 | **Cámara por fotogramas clave con frenadas** | Velocidad variable que se detiene sola en los momentos héroe | `zAt()` en `tunel4.html` | Interpolación de Hermite monótona: punto repetido = se detiene; nada de easing por tramo, que frena en cada punto |
| 3 | **Foto que cobra vida** (sin corte) | Mientras la cámara se acerca, la foto empieza a moverse como video; la cámara la atraviesa | `héroe` en `tunel3/4` | El video se dibuja en un lienzo, en el rectángulo proyectado de la tarjeta (`k = P/prof`); aparece entre prof 2600 y 1700 y se va al pasar (prof < 220). A prof 440 llena la pantalla |
| 4 | **Años gigantes que se atraviesan** | 1996…2026 en dorado con volumen; destello anamórfico al acercarse | `ANIOS` + destello | 9 capas desplazadas 2,2 px de oro oscuro a claro más la capa con degradado; visibles solo con prof < 1700. Destello: línea horizontal de 6 px y halo radial de 380 px, con intensidad `sin(π·(prof−250)/1250)` |
| 5 | **Fotos destacadas al ritmo de carrusel** | Una foto llega del costado al centro, se queda y sale por el otro lado; el túnel se oscurece | `DEST` en `tunel4.html` | Entrada 0,25 s (ease out cúbico), hold 0,45 s, salida 0,25 s; una cada 1,0 s, evitando años, palabras y héroes; oscurecimiento al 40 % |
| 6 | **Mosaico «30» de fotos** | 30 fotos vuelan desde la profundidad y forman el número | `teselas` | Mapa de bits de 5×7 por cifra (el «3» tiene 14 celdas y el «0» 16, total 30); escalonado de 0,045 s; luego un barrido de luz |
| 7 | **Logo con barrido de luz** | Brillo diagonal que recorre solo el logo | lienzo `#lc` | `source-atop` sobre el logo dibujado en lienzo. **No** usar `mask-image`: bajo `file://` falla por CORS |
| 8 | **Estelas de hiperespacio** | Líneas doradas radiales cuando la cámara va rápido | lienzo `#estelas` | Se activan con velocidad > 900 unidades/s y la longitud crece con la velocidad |
| 9 | **Desenfoque de movimiento real** | Movimientos con estela, como de cámara de cine | `renderizar.py` | Se renderiza a 60 muestras/s y se codifica con `tmix=frames=2,fps=30`. Duplica el tiempo de render |
| 10 | **Color de cine cálido + grano** | Negros con algo de azul y altas cálidas | encode | `curves=r='0/0.03 0.5/0.53 1/1':g='0/0.02 0.5/0.5 1/0.98':b='0/0.05 0.5/0.46 1/0.93'`, `noise=c0s=4:c0f=t` |
| 11 | **Polvo dorado y rayos** | Partículas finas y rayos que giran lento | lienzo `#polvo`, `#rayos` | 110 partículas deterministas (seno); `conic-gradient` dorado al 50 % |
| 12 | **Texto detrás de los árboles** | El título sale desde detrás de las copas | `prados2/comp/motion.html` | Llave de cielo por cuadro (`geq`, azul o blanco = cielo) más el recorte MODNet de la persona; el lienzo compone «frente = no cielo ∪ persona» sobre el texto |
| 13 | **Texto detrás de la persona** | Palabras gigantes tapadas por la cabeza | `prados2` (toma 3) | MODNet en una ventana recortada de 4K (mejor máscara si la persona sale chica) |
| 14 | **Mapa 3D con maqueta** | Folleto vectorizado en 3D, edificio que crece, cajas blancas que crecen en ola, rutas con cometa, contador de minutos | `prados2/comp/motion.html` | Capas de color con alfa (no máscaras CSS); `preserve-3d` en cada contenedor; vallas que miran a la cámara con `rotateZ(-rz) rotateX(-tilt)` |
| 15 | **Picada desde las nubes** | Barrido hacia el cielo, nubes reales del propio video y caída al mapa | `prados2` | Nubes recortadas por blancura y con bordes suavizados; arranque con el mapa ya llenando la pantalla |
| 16 | **Avión que pasa por encima** como transición | Silueta grande que barre la pantalla más un destello | `prados2` | 0,34 s, `power2.in`, rotación de −14 a −4° |
| 17 | **Contador odómetro** | Años o minutos que ruedan como cuentakilómetros | `sl30/comp/montaje.html` | Dígito por dígito con acarreo; mejor que salte año por año con un giro corto (`paso` al final del entero) que girar sin parar |
| 18 | **Subtítulo que aparece con golpe** | La frase aparece escalando de 0,82 a 1 en 0,12 s; palabra clave en dorado | `#sub` | Se ajusta solo al ancho (`980/offsetWidth`). El dorado con `background-clip:text` lleva `text-shadow:none` y sombra con `filter`, o la sombra lo tapa |

## 2. Recetas vistas en sus referencias (pendientes de construir)

1. **Galería con lámparas** («El grito»):
   - pared cálida con cuadros iluminados por focos y la cámara recorriéndola como en un museo;
   - el **año escrito en la pared** con luz («1892»);
   - fotos regadas sobre una mesa y collage.

   Ideal para aniversarios e historias de marca.
2. **Carrusel de pósters:**
   - tarjeta del centro nítida, las laterales más pequeñas, giradas en Y y desenfocadas;
   - cambio en 0,3 s;
   - texto mínimo arriba («ART OF 2025») y etiqueta abajo.
3. **Tipografía mezclada:** serif de revista en cursiva (tipo Didot o Playfair) más sans gruesa en la misma línea,
   por ejemplo «Plan your **Monthly** content». Para títulos de capítulo.
4. **Antes/después de edición:** la toma original pequeña al lado del resultado grande; sirve para promocionar el
   servicio de edición de Iteria.
5. **Palabras con brillo alrededor de la persona:** distintos tamaños y colores neón; una palabra por golpe.
6. **Pila de tarjetas que se voltean** con desenfoque (agencias): ideal para mostrar muchos proyectos rápido.
7. **Tarjetas de interfaz flotando** en un degradado con profundidad (fintech): para apps y SaaS.
8. **De maqueta a realidad en FPV:** de una maqueta física a la toma real sin cortes; desenfoque radial de velocidad.
9. **Cine documental** (N Group, ANE): color cálido y frío, cortes al ritmo, una palabra pequeña por corte y logo
   mínimo sobre negro al final.

## 3. Trampas técnicas (cada una ya costó una ronda)

- `mask-image` y `mask` con archivos locales **no cargan bajo `file://`** (CORS). Usa PNG con alfa ya coloreado o lienzo
  con `source-atop`.
- **GSAP:** los `keyframes` dentro de `fromTo` se quedan pegados. Usa dos tweens (`pulso`).
- Un hijo con `visibility:visible` se ve aunque el padre esté oculto: oculta con `display`.
- Todo contenedor 3D intermedio necesita `transform-style:preserve-3d`. Sin eso las caras se aplastan.
- `opacity` menor que 1 sobre un contenedor `preserve-3d` lo aplana. El volumen de los años se hace con capas 2D
  desplazadas.
- Si reutilizas un `<img>` y le cambias `src`, el `decode()` anterior se aborta con `EncodingError`. Usa `new Image()`
  por cuadro y una ficha de turno (`tok`).
- ffmpeg:
  - `-ss` sobre una imagen fija no saca cuadros;
  - `color=` es infinito: con `alphamerge` siempre pon `-frames:v`.
- **Nunca** entregues un render antes del aviso de fin de la tarea. Verifica con `ffprobe` (un MP4 sin `moov` sale
  como «no compatible»).
- Los empalmes de voz llevan fundido de 0,12 s de entrada y 0,15 s de salida.
- La transición de subtítulo con `tmix` deja un fantasma de un cuadro: es aceptable.
- **Tiempos de render** (para avisarle antes):
  - montaje 2D de 42 s: ~9 min;
  - túnel 3D a 30 cps: ~15 min;
  - túnel 3D a 60 muestras: ~40 min.

## 4. Segunda tanda de referencias (2026-11-06): 15 de Pinterest para Iteria

> **Fuente:** `~/EditorVideosPro/cache/refs_iteria_nov/`. Grupo «generales» (8 videos más un carrusel de 6 imágenes) y
> grupo «letras» (6 videos que el usuario marcó: «me gusta mucho tanto el tipo de letra y cómo aparecen las letras»).
> Métricas en `estudio/metricas.json` y `estudio/sonido.json`. Hojas en `estudio/*/G_*.png`. Animación de letras a
> 15 cps en `estudio/det_*.png`.

### 4.1 Letras: lo que más le gusta

**A. Subtítulo de dos voces** (730849…, 1134555…, 675962…). Es el estilo que más se repite.
- Va una palabra o dos por golpe, centradas sobre el pecho o el cuello, nunca abajo del todo.
- Mezcla en la misma frase:
  - una **sans en negrita** (tipo SF Pro, Inter o Helvetica Bold) para las palabras normales;
  - una **serif en cursiva** (tipo Playfair o Instrument Serif Italic) para la palabra con emoción, en otro color (rojo o
    del color de acento).

  Ejemplos: «Essa é a sua *desculpa*», «If **scripting**», «*tempo*».
- Las palabras pequeñas («a sua», «then this», «in its whole») van en sans fina y chica, apiladas arriba o abajo de la
  palabra grande.
- **Cómo aparece** (medido cuadro a cuadro):
  - entra con **desenfoque a nítido y subiendo unos 10 px en unas 0,13 s**, sin rebote;
  - la segunda línea entra unas 0,2 s después;
  - se queda quieta mientras dura la palabra;
  - **sale con desenfoque** en unas 0,2 s, y la siguiente entra en el mismo cuadro.

  Nada de saltos ni de escalas exageradas.
- La palabra fuerte de la sección («10K», «$15,000», «content creators») va en un **bloque de color detrás del texto**,
  tipo resaltador, con sombra suave. A veces sobre un fondo blanco con cuadrícula fina, como inserto de 1–2 s.

**B. Palabras gigantes con textura** (1073123…).
- Una sans **muy pesada en minúsculas, con espaciado muy cerrado** (tipo Bricolage Grotesque o Inter Display Black).
- Ocupa el ancho de la pantalla, encima de la persona, en dos tamaños: arriba chica y abajo gigante.
- El relleno es la imagen o un degradado, con algo de transparencia. La palabra clave va en un color fuerte, rojo para
  «Fail».
- **Cómo aparece:**
  - cada línea entra de desenfocada a nítida en unas 0,2 s;
  - la palabra gigante **crece un poco mientras se queda**, más o menos del 100 al 104 %;
  - cambio de frase con un fundido rápido.
- Los insertos a pantalla completa (unos 1,5 s) son **fotos en blanco y negro recortadas con la palabra grande
  atravesándolas**, con la palabra *detrás* de la mano en «building **trust**».

**C. Documental elegante** (675962…, 1129840…559). Subtítulo en **sans fina y pequeña** o en **serif clásica**, pequeño y
centrado. Los insertos de archivo (B/N, cuadros, escenas de cine) van en marcos o tarjetas redondeadas, y el texto es
mínimo.

### 4.2 Edición

- **Ritmo** (medido):
  - en las de letras, un corte o inserto cada **1,8–4 s** (ASL);
  - en el «Plan» de 97 cortes, cada 1,8 s;
  - algo cambia en pantalla casi cada palabra, porque **el subtítulo es el que marca el ritmo**.
- **Estructura:**
  1. la persona habla a cámara;
  2. cada 3–5 s, un inserto a pantalla completa que ilustra la palabra (foto B/N recortada, objeto 3D, interfaz de
     celular, gráfico);
  3. vuelve a la persona.

  En los de documental (Semmelweis, «El grito») todo es inserto, con fotos de archivo en mesas y papeles.
- **Fondos de los insertos:** blanco o gris muy claro con **cuadrícula fina**, sombras de hojas o ventana, y papel. Se
  repiten objetos con recorte (estatua, cerebro, ojo, oreja, dinero, celular) en blanco y negro con un solo color de
  acento.
- **Antes/después** (1006273…): la toma cruda en B/N pequeña a la izquierda y la «Final Video» grande a la derecha, sobre
  un degradado del color de marca. Sirve para el servicio de edición de Iteria.
- **Showreel tipográfico** (968273…): rejilla técnica con números, mezcla de sans gruesa («MOVE», «BREAK») y serif
  cursiva («form.», «fluid.»), formas geométricas y bandas de texto en bucle. Pocos colores: negro, naranja y crema.
- **Carrusel** (924715…): sans negra en minúsculas, espaciado muy cerrado, íconos pixelados, fotos en abanico y gris
  claro.

### 4.3 Sonido

No se escucha: se midió con números.
- **Todos llevan música de fondo bajo la voz.** El piso no baja de −25 a −42 dB. La voz se mezcla a unos −14 LUFS.
- **Golpes:** 1,4–2,5 por segundo. La mayoría son **graves**: golpe tipo *boom* o *thump*, más el bombo de la música;
  se cuenta también la voz. Hay pocos agudos (*clic* o *tick*) y casi ningún *whoosh* de ruido.
- **El sonido acompaña el corte:** en 730849 y 1134555 el 88–100 % de los cortes tiene un golpe.
- **Regla para Iteria:**
  - música de fondo siempre (él la pone si no hay licencia);
  - un golpe grave suave en cada inserto o cambio de escena;
  - un clic suave solo cuando entra un bloque resaltado;
  - nada de un efecto por cada palabra (coincide con su queja del video 02).

### 4.4 Cómo se aplica en Iteria

- El subtítulo de Iteria pasa a ser el **estilo A**:
  - sans SF Pro Bold con espaciado -1 para lo normal;
  - **serif en cursiva para la palabra con emoción, en Neural #00E5CB**;
  - palabras pequeñas en sans fina;
  - entrada de desenfocado a nítido subiendo 10 px en 0,13 s y salida con desenfoque en 0,2 s.
- **La serif en cursiva es nueva** y no está en la carpeta de marca: hay que elegir una con licencia libre (OFL, por
  ejemplo Instrument Serif o Playfair Display Italic) o pedirle a él la que prefiere.
- **Insertos:**
  - fondo **Clarity blanco con cuadrícula fina** y objetos recortados en B/N con un acento Neural;
  - cifras grandes sobre un bloque resaltado;
  - antes/después para vender la edición.
- El túnel, el carrusel y la profundidad (secciones 1 y 2) se mantienen para los momentos héroe.

## 5. Imágenes con vida (Iteria 05, 2026-11-07)

**Regla del usuario:** «Las imágenes no se dejan quietas: crea cosas encima de ellas.» Toda imagen recortada que entra
en un inserto lleva por lo menos **dos** de estas recetas:

1. **Texto gigante detrás del objeto:** la palabra clave a 300–400 px, *detrás* de la imagen recortada (orden de capas,
   sin máscara). Ejemplos: «chat» detrás del celular, «iguales» detrás de los robots, «contigo» detrás de la clienta.
2. **Flotación y giro 3D:** `perspective(1400px) rotateY(±7°) rotateX(±3°)` y un `translateY` de ±10 px con senos
   desfasados.
3. **Garabato a mano en rojo:** una elipse de unas 1,14 vueltas con temblor, dibujada en unos 0,4 s. También tachado de
   textos y subrayado a mano.
4. **Escaneo que transforma:** dos imágenes superpuestas con `clip-path` complementario y una línea luminosa que baja,
   con chispas. Es el robot → busto en «humano».
5. **Clonado:** `clip-path` que se abre por pasos, uno por objeto, con destello de brillo, contador «× n» y chip
   «copiar · pegar».
6. **Caída por partes:** la misma imagen recortada en tercios con `clip-path`, y cada pieza cae con rebote escalonado
   (bloques A·B·C).
7. **Partículas temáticas:** corazones que suben del celular, burbujas que salen de la pantalla, «?» sobre la gente y
   anillos con chispas en el contacto de las manos.

Se hacen en un lienzo `#fxc` por encima de los insertos, que sigue la opacidad y el desplazamiento de entrada del
inserto. Cada receta lleva su sonido: golpe grave al caer, clic de bolígrafo al garabatear, pop al clonar y campana al
conectar.

### Limpieza de voz

Desde el 2026-11-07 se usa **DeepFilterNet3** (ADR-0011, `herramientas/dfn/limpiar.py`, atten_lim 28 dB) **antes**
de mezclar. Nada de compresor ni loudnorm dinámico sobre la voz: suben el ruido de sala. Se usa ganancia lineal hasta
unos −16 LUFS.

## 6. Estilo Apple del video 06 (2026-11-09): aprobado («me gustó mucho más»)

Pipeline en `cache/iteria-v06/`. Recetas nuevas que funcionaron:

- **Escenas con persona:** pantalla completa, tarjeta arriba (90,150,900×960) o tarjeta a la derecha (530,340,490×880) con
  barra de reproducción. Entre escenas, el rectángulo se interpola en 0,32 s.
- **Fondo oscuro:** degradado Cosmos, rejilla de piso en perspectiva que avanza y tres haces diagonales Neural.
- **Lista Apple:** filas de vidrio que entran desde la izquierda; círculo que gira 0,4 s y luego se llena con ✓ o ✕;
  tarjeta contador «k/N» con barra.
- **Ordinal gigante:** «1ª» a 430 px con sello circular rojo, sacudida y destello rojo, 0,55 s por palabra.
- **Persecución:** el agente recortado se mueve por rutas con arco, voltea según la dirección, deja estela de puntos y
  líneas de velocidad; los clientes se alejan hasta que los alcanza, y entonces llega el mensaje y aparece
  «respondió ✓» con anillos.
- **Enganche:** burbujas de mensaje vuelan en curva desde cada canal al celular de la persona, con estela; ella responde
  y aparece el chip «Cliente enganchado ✓».
- **Liberar:** figura de persona rodeada de notificaciones que tiemblan; el orbe Neural baja, las absorbe con un haz y
  aparece «Todo bajo control ✓».
- **Celular que escribe:** se superpone la pantalla de un chat en español sobre el celular generado; el texto se escribe
  letra por letra con pulsos de tecla bajo el pulgar, se envía, aparecen los puntos de «escribiendo…» y llega la
  respuesta del agente.
- **Logos con fondo negro:** se pintan sobre una copia del fondo con `lighten` dentro del mismo lienzo. `mix-blend-mode`
  no sirve dentro de un contenedor con opacidad o transformación, porque queda aislado.
- **Subtítulos:** ver la regla del interlineado −1 en la memoria `feedback_reglas_edicion_iteria`.

## 7. Referencias 3D de WhatsApp (EDITIA PRO / «/animar», 2026-11-09)
Archivos: `MATERIAL/6_REFERENCIAS/motion_3d_wpp/ref1_3d.mp4` (28 s) y `ref2_3d.mp4` (51 s). Hojas de cuadros en `~/EditorVideosPro/cache/refs_3d/tmp/`.
Recetas para construir, todas en render propio y adaptadas a la paleta Iteria (su naranja → nuestro turquesa y rojo):

1. **Video abierto en capas (vista explosionada isométrica).**
   - Cada capa es un plano con perspectiva (`rotateX ~55°`, `rotateZ ~−35°`) y separación vertical: bruto → cortes (bloques de colores) → sonido (onda) → efectos (íconos) → subtítulos (barras de texto).
   - Las capas se separan con resorte y cada una lleva una etiqueta lateral numerada (`01 Subtítulos · palabra por palabra`).
   - Bordes de color brillantes; las capas pueden volver a juntarse.
2. **Recorte sin pantalla verde.** La persona (mate MODNet) se separa del fondo en profundidad: tres planos «FONDO», «TÚ» y «TEXTO» con etiquetas, y el fondo cambia a una rejilla 3D o a un color.
3. **Revelado con matriz de puntos.** Una grilla de puntos que se encienden aleatoriamente, toman el color de la imagen y revelan la siguiente escena. Sirve de «cargando» o de transición.
4. **Notificaciones iOS apiladas** que caen con resorte («Iteria · Tu video está listo»), con desenfoque de vidrio y la hora.
5. **Periódico editorial.** Página crema con titular serif enorme, columnas, texto resaltado en color y la persona recortada adentro, como foto de portada.
6. **Página/web en 3D.** Una interfaz larga inclinada (`rotateX`) que se desplaza en perspectiva, con desenfoque de profundidad arriba.
7. **Abanico de celulares** («Una toma. Siete visuales»): varios teléfonos con versiones distintas que se abren en abanico 3D.
8. **Palabra de impacto en caja detrás de la persona** (estilo «ALTO NIVEL», «100 % HECHO CON IA»): bloque de color con texto, detrás de la cabeza.
9. **Corte explicado.** Onda de audio con los cortes marcados y contadores («13 errores y pausas», «17 cortes»); la palabra actual se resalta sobre la onda.
10. **Dos tomas, una elegida.** Dos tarjetas de toma arriba; la buena se ilumina y la otra se descarta.
11. **Checklist con marco.** Pasos que entran uno por uno dentro de un marco de color, con un ícono que salta.
12. **Panel flotante detrás de la persona.** Una interfaz (chat o editor) flotando detrás de la cabeza, con el mate.
13. **Tinta china.** Una ilustración que se pinta por manchas y un texto vertical serif.
14. **Micro-interacciones.** Interruptor que se activa, deslizador que llega a 100, burbuja de mensaje que se infla.

Ritmo observado: un recurso nuevo cada 2–4 s, siempre con su etiqueta corta (qué es + título de 2 líneas).

## 8. iPhone 3D + WhatsApp + teclado iOS + notificaciones Apple (VIDEO 5 v3, aprobado en la v2)
Código: `~/EditorVideosPro/cache/iteria-v09/piezas/telefono.js` (función `telefono` + `chat(guion, t)`) y `comp.js` (`pintarNotis`). Se reutiliza tal cual en cada video.

- **iPhone Pro:**
  - se dibuja en su propio lienzo y se gira en 3D real con CSS (`perspective` + `rotateY ≈ −17°`, `rotateX ≈ 6°`);
  - el grosor son 2 capas detrás (`translateZ −17/−34px`) con degradado de titanio;
  - lleva Dynamic Island, botones laterales, reflejo de vidrio y una sombra elíptica en el piso (`bctx`).
- **WhatsApp oscuro:** encabezado con avatar, «en línea / escribiendo…», íconos de video y llamada, burbujas con colita y ✓✓ azules, y una barra de entrada con «+», cámara y micrófono, o enviar cuando hay texto.
- **Teclado iOS oscuro:**
  - barra QuickType;
  - filas QWERTY con Ñ;
  - mayúsculas y borrar;
  - 123 / emoji / espacio / intro;
  - barra con el globo y el micrófono.
  - Cada letra sale con un **globo** (la tecla agrandada unida por un cuello) y su clic de sonido (`137_Enter_key…`, de −23 a −25 dB).
- **El guion del chat** son mensajes `{lado, txt, a}` o `{tec: [t0, t1]}` (se teclea y se envía), con `escribe: t` para los puntos de «escribiendo…».
- **Notificaciones Apple (DOM):**
  - vidrio `backdrop-filter: blur(36px) saturate(1.9)`, radio 44, ícono de app 86 px (WhatsApp blanco sobre degradado verde), título SFB 31, «ahora» gris;
  - entran desde abajo con resorte y se ordenan en **lista**: la nueva arriba y las demás bajan.

## 9. Pantalla partida IA | Humano sobre la cara (VIDEO 5 v5)
Código: `~/EditorVideosPro/cache/iteria-v09/piezas/split.js` (`splitIA(t, G)`, que se llama después de dibujar a la persona).
v4 «me gustó, pero puedes hacer algo mejor» → v5:

- **El corte:**
  - la línea sigue el centro de la cara (`X = cara.x`) y separa las dos mitades ±16 px;
  - en el corte va un láser (núcleo blanco + resplandor rojo) con chispas que saltan hacia los lados.
- **Lado IA:**
  - la imagen se desatura y se tiñe de turquesa (modos `saturation` → `color` → `multiply`);
  - encima, un **holograma de puntos**: mosaico de 90×160 ampliado sin suavizado, enmascarado con una grilla de círculos (`destination-in`) y sumado con `screen`;
  - aberración RGB con `filter` hue-rotate ±7 px, cortes de glitch horizontales, líneas de escaneo y un láser que barre la cara;
  - malla facial y HUD «ANÁLISIS IA».
- **Lado humano:** grado cálido (`soft-light`), resplandor (copia desenfocada en `screen`), destello de luz que recorre, grano de cine (`overlay`), línea de latido, corazón y partículas cálidas.
- **Títulos:** «IA» se **decodifica** (caracteres al azar que se resuelven, con glitch RGB); «Humano» se **escribe con luz** (recorte que avanza y un brillo en el borde).
- **Pulsos en las palabras clave:**
  - «agentes» → destello turquesa y más puntos;
  - «humanos» → destello cálido, corazón grande y una onda.
- **Sonido (efectos sci-fi propios del usuario):** `Short_Laser_Pulse` (corte), `Cinematic Sub Drop`, `Tiny_Glitch_Tick`, `Scan Flicker`, `Sharp_Digital_Hit` en «agentes» e `Impact Wobbler` + `Shimmer` en «humanos».

## 10. Tercera tanda de Pinterest (2026-11-11): 46 videos, «a donde quiero llegar»
**Fuentes:**
- **19 referencias** de reels editados, y **27 que él llama «puro código»**: motion de interfaz y tipografía que se hace sin cámara.
- El análisis de cada video está en [`refs-2026-11-11/`](refs-2026-11-11/README.md): qué pasa, técnica, letra, ritmo, cómo construirlo, dificultad y utilidad.
- Los videos y las hojas de cuadros están en `~/EditorVideosPro/cache/refs_pinterest_nov11/`.

### 10.1 Lo que se repite en las 46: reglas nuevas de oficio
1. **Letra en dos voces, siempre.**
   - Sans pesada y serif cursiva (la palabra con emoción) en la misma frase. A veces se suma una tercera voz mono o técnica.
   - La palabra clave cambia de **familia o color**, no solo de tamaño (de 2 a 3 veces más grande).
   - Va sobre el pecho o en el centro, nunca abajo.
   - Confirma el estilo A de §4.1.
2. **El desenfoque es la transición universal.** El texto entra grande y borroso y queda chico y nítido; las fichas pasan de desenfocadas a enfocadas. El **rebote se guarda para íconos, stickers y píldoras**; el texto entra sin rebote.
3. **Un objeto SE VUELVE el siguiente en vez de cortar.**
   - El cursor se vuelve un destello, la píldora un ícono, el «…» una flecha, la esfera de partículas un punto.
   - Cuando el fondo cambia de color en seco, la continuidad la da el elemento que sigue en su lugar.
4. **Ninguna imagen queda suelta ni quieta.** Va enmarcada (tarjeta curva, polaroid, cuadro con lámpara), con su etiqueta y un tratamiento (semitono, B/N con un acento, zoom lento).
5. **Interfaz realista, nunca cajas genéricas:** perfil, buscador con botón, chat, checklist con ✓, píldoras con pestaña. **La cámara recorre la interfaz** con zoom, paneo o empujón; nunca se muestra una interfaz quieta.
6. **El vidrio que se ve caro es OSCURO y con borde de luz** (degradado de borde + halo `lighter`). El vidrio claro solo funciona sobre un pastel.
7. **Hay luz difusa de fondo, pero siempre detrás de algo.** La malla de degradado sola es el cliché «IA» que él castiga.
8. **Ritmo:**
   - en el gancho (0–10 s) algo cambia cada 0,6–2 s; después, cada 2–4 s con insertos;
   - los insertos caen SOBRE la palabra que nombran;
   - un corte a negro o a blanco tipográfico de 1–1,5 s sirve de respiro y de golpe.
9. **Listas numeradas siempre** (01/07, N.º 1, 1-2-3) y **un CTA de interacción explícito** («comenta AGENTE»), con la palabra gigante en el acento.
10. **Un solo acento por video.** En Iteria va Neural; Synapsis de segundo nivel; el rojo solo para alertas.
11. **La persona rompe el marco:** la cabeza sale del círculo o de la tarjeta (con el mate MODNet), y el texto vive en el espacio libre junto a ella.

### 10.2 Ya construidas en código (kit `componentes/recetas_pinterest.js`, probadas en render)
Se prueban sin video con `uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/probar.py [receta]`, que deja las hojas en `cache/demo_recetas/`. El ensamblado de la plantilla ya las incluye.

| Función | Para qué en Iteria | Ref |
|---|---|---|
| `aurora(g, t, {cols, fuerza})` | Fondo de luz que deriva (cosmos + synapsis/neural), siempre detrás de algo | 933934, 1102185… |
| `fraseDosVoces(g, t, {palabras:[{txt, voz, t0}], fs, t1})` | Titulares y frases clave: entra grande y borrosa, queda nítida, se re-centra y se ajusta al ancho | Bleap, 968273 |
| `rankingRevela(g, t, {items:[{nombre, tag, tono}]})` | «Top / Sirve / Evítala» de herramientas; fichas que se enfocan y una etiqueta que hace pop | 270414, 977281 |
| `penduloBarrido(g, t, {preguntas, respuesta, img})` | Gancho dolor → solución en bucle: el hilo con el isotipo barre de la pregunta a la respuesta | 1149684 |
| `tecleoGrande(g, t, {txt, acentos})` | Ganchos y CTA: tecleo grande, la cámara sigue al cursor, el cursor se vuelve destello y al final se aleja | 72761 |
| `marcoHUD(g, t, {seccion, total, titulo, bpm})` | Series «7 cosas que hace tu agente»: visor fijo con capítulos 01/07 que late con la música | 968273 |
| `listaVidrio3D(g, t, {filas:[{nombre, rol, estado}]})` | CRM, leads del día y clientes que respondió el agente: filas de vidrio que llegan desde la cámara | 937452 |

### 10.3 En fila para construir (por utilidad)
1. **Vitrina antes/después en dos tarjetas** (4 de las 19 la usan).
   - La chica en B/N a la izquierda y la grande a color a la derecha; todo pasa dentro de la grande.
   - Vende la edición de Iteria. Pide un segundo pase de render. Ref 1006273, 1081426, 1102537 y 692358.
2. **Chat a pantalla completa con karaoke:** la palabra que se lee se resalta y el historial se desenfoca. Va sobre `chat()`. Ref 1086774.
3. **Manifiesto tipográfico con objetos B/N** sobre blanco con viñeta, con letras que aparecen en desorden y una tarjeta cuyo objeto cambia cada segundo. Ref 1133147.
4. **Numeral gigante con mano B/N tipo sticker** + indicador 1-2-3 + reencuadre del video. Ref 292593…025732.
5. **Enjambre de íconos de vidrio** que se colapsa en «…» y luego en «enviar» («todos tus canales en un agente»). Ref 704250.
6. **Cinta de íconos** detrás de una píldora y un ícono que cae entre dos palabras («tus apps sueltas → un agente»). Ref Flowz 333759…108.
7. **Camino de tarjetas de vidrio** con cámara que viaja, profundidad de campo y alejamiento final (pasos del agente). Ref 1007961.
8. **Tarjeta-persona que gira** y cambia de color, con la persona saliendo del círculo («el agente de la clínica / la inmobiliaria»). Ref 463800.
9. **Galería con lámparas** y cámara en espacio 3D («El grito»: la guardó dos veces). Ref 1086986 y §2.1.
10. **Stickers sobre titular**, píldora de input → «Activar agente», rueda de tarjetas y carpeta de vidrio.

**No usar:** la malla de degradado como protagonista y las «personitas» de vidrio (se leen como la mascota que vetó).

## 11. Estudio a fondo de todas sus referencias (2026-11-18): lo que nos faltaba para no verse «básico»

Juan pidió: «tú me estás haciendo algo todavía más básico, ve más al fondo». Dos estudios cuadro a cuadro, uno de las 46 de Pinterest y otro de Instagram (las 14 de Iteria, los 15 reels del abogado y los 4 de Manhattan Towers). Las hojas nuevas están en `~/EditorVideosPro/cache/estudio_abogado_1118/`.

### 11.1 Reglas medidas
- **Letra: 3 voces como máximo por reel.**
  - Unión: chica, en itálica o sans media, de 44–60 px.
  - Clave: Inter Black de 150–300 px, con espaciado −0,05 a −0,07 em, interlineado 0,85, ≤ 960 px de ancho y brillo del mismo color (desenfoque ~36 px al 35–45 %).
  - Emoción: serif cursiva (Instrument Serif / Playfair Italic) en otro color, una cada ~10 s.
  - La clave es 2–2,5 veces la chica. **Nuestra clave era 1,5 veces más chica que la de ellas.**
- **Monumental o condensada** para lugares e instituciones: Bebas Neue o Anton, ocupando el 55–70 % del ancho.
  - Bebas Neue (OFL) NO trae «Í»: cualquier palabra con Í va en Inter Black.
  - El recorte de la animación «sube desde la ranura» debe dejar sitio para las tildes, y `measureText` ya incluye el `letterSpacing` (no sumarlo dos veces).
- **Mayúsculas finas MUY espaciadas** (0,6–0,8 em) para capítulos y lugares: «C E N T R O A M É R I C A».
- **Entrada del texto:** pasa de desenfocado a nítido y sube 10 px en 0,13–0,2 s, sin rebote. El rebote se reserva para íconos y stickers. La salida es con desenfoque en 0,2 s.
- **Ritmo:** algo nuevo cada 0,6–2 s en el gancho y luego cada 2–4 s. Corte a negro tipográfico de 1,3–1,6 s como golpe.
- **Lo que delata «plantilla»:**
  - el stock sin tratar o repetido;
  - planos quietos de 4–10 s;
  - subtítulos que saltan de lugar o tapan el emblema;
  - claves fantasma a medio fundido.

### 11.2 Recetas construidas en el C1050 del abogado (`cache/abogado-c1050/piezas/extra.js`, sección C1050)
- **`lugar()` + `nombreGigante()`:** SU foto en el lugar con el NOMBRE DETRÁS DE ÉL (foto → texto → su silueta MODNet encima). Las siluetas se sacan con `ciudades.py`. Va con paralaje (el texto se mueve al 55 % de la foto) y grado azul.
- **`mapael abogado()`:** mapa DANE 3D en azul marino y oro.
  - Los departamentos se levantan cuando los nombra.
  - Lleva `polaroid()`: sus fotos clavadas con un pin de oro y unidas por un hilo de oro (el «tablero de evidencias» de la ref 1147643).
  - Rayos de oro desde Neiva y arcos punteados que salen del país.
- **`appIG()`:** SU Instagram real en el iPhone 3D, con miniaturas de sus reels y su logo del cierre. Sin cifras inventadas.
- **`appVideo()` y `audiencia()`:** videollamada y audiencia virtual, sin caras ni datos (solo «Cliente · ciudad» y las partes procesales).
- **`fugaLuz()`:** 3 manchas doradas que cruzan en 0,35 s justo en el corte.
- **B/N + barrido de oro en la palabra** («PERSONAL»): el video pasa a blanco y negro en 0,13 s y la palabra se llena de oro en 0,25 s.
- **Corte a negro tipográfico:** cada palabra más grande y la última en oro con brillo.
- **Bloque justificado detrás de la cabeza:** «ABOGADO» en Inter 800 espaciado sobre «PENALISTA» en Bebas.

### 11.3 Pendientes con mucho impacto (no construidas aún)
- Galería con lámparas (foto en marco bajo un cono de luz; ref 1086986).
- Placa de oro que crece con el tecleo.
- Palabra gigante rellena con la toma (`source-in`).
- Haz de luz volumétrico detrás de él con el mate.
- Pantalla partida horizontal con línea de luz.
- Palabras que convergen.

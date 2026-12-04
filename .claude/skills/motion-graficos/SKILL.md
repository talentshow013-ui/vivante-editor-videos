---
name: motion-graficos
description: Todo lo que NO es texto y se pone sobre la toma para MOSTRAR lo que se dice en los reels de Juan (la constructora, Iteria, abogado, joyería) - objetos y stickers, tarjetas y widgets de vidrio (fotos, listados, perfil, llamada, notificación, chat), íconos, cápsulas y píldoras, fotos e insertos de B-roll, planos, mapas y obra, interfaces reales (WhatsApp, Instagram, Ads), imágenes IA de Higgsfield y objetos 3D, y cómo se integran con la persona (detrás, al lado, delante; alternando lados). Usar al decidir qué gráfico lleva cada frase y cuando Juan diga «¿dónde están los motions?», «muestra lo que digo», «pon imágenes», «se ve vacío», «más motion graphics», «tipo glass», «un iconito», «una tarjeta», «el plano», «¿por qué solo una imagen de Higgsfield?», «¿dónde están los logos?», «3D», «el iPhone» o «¿estamos en Hawái?».
---

# motion-graficos: lo que se VE (y no es texto) mientras la persona habla

## 1 · Qué manda esta skill

- Manda en QUÉ gráfico lleva cada frase y CÓMO se integra con la persona: objetos, tarjetas y widgets, íconos y cápsulas, fotos e insertos, planos y obra, interfaces reales, imágenes IA y objetos 3D.
- El código es la verdad: `~/EditorVideosPro/herramientas/motion_kit/componentes/` (firmas en `referencias/kit.md`). Ejemplo aprobado: `motion_kit/biblioteca/sl-torre3/piezas/pintar.js` (Torre 3 V8).
- Si dos fuentes chocan: video APROBADO > corrección de Juan más reciente > sus palabras > mis estudios.

| NO es de aquí | Va en |
|---|---|
| Qué texto va, con qué letra, dónde y cuándo | `subtitulos` |
| Cómo se mueve y se ve el TEXTO (palabra grande, cifra, letras de vidrio, texto acostado en el piso) | `efectos-texto` |
| Zooms, cámara, transiciones entre tomas, apagón, luz, color | `camara-after-effects` |
| Qué suena cuando entra cada gráfico | `sonido` |
| Proceso, ficha del cliente (colores, video base), formatos de reel y rodaje | `motion-pro` |

## 2 · Reglas que no se discuten

1. **Lo que nombra, se muestra LITERAL: un motion por cada sustantivo que dice** (30-nov, Torre 3 v3). Su lista de correcciones es el mínimo, no el alcance (30-nov noche).
2. **Solo imágenes PROPIAS del cliente cuando se vende su proyecto** (1-dic): edificios, interiores, amenidades, maquetas o escenas de venta salen de SU material (Drive, renders oficiales). Rechazado: fotos IA de otro proyecto o de gente genérica («es un proyecto que no es de nosotros… no podemos utilizar otras imágenes que no sean las de nosotros»). IA solo si él la pide o la crea él.
2. **Material real primero:** fotos y videos del cliente, buscados en su Drive antes que la toma floja (30-nov: «tenía otras más llamativas») → banco ya hecho → UIs, webs y logos reales → imágenes libres → IA (orden en `referencias/fuentes.md`).
3. **Vidrio = estilo de EDICIÓN, no de los objetos** (30-nov). El «glass» que le gusta es la notificación iOS y las burbujas de chat; los widgets van en vidrio oscuro (en Iteria, transparente: ver §6); los objetos son reales, fotorrealistas, «que den ganas».
4. **Integrado, no pegado** (30-nov): sale de detrás de la cabeza o del cuerpo (mate), vive en una tarjeta dentro de la escena, o aparece a su lado mientras la cámara se acerca. Lo grande va DETRÁS de la persona de cuerpo entero (27-nov); lo chico, delante. Nada sobre la cara ni sobre el producto que muestra con la mano (28-nov).
5. **Alternar lados:** izquierda, luego derecha, luego arriba (30-nov noche: «se vuelve como interactivo»). No todo al centro.
6. **Los gráficos LLEGAN y SE VAN con movimiento** (30-nov noche: «el efecto es de dónde sale la imagen… que viene de un lado, que lo hace rapidito»). Nunca aparecen en el sitio ni se funden quietos.
7. **Completo y legible:** todo dentro del cuadro (x 108–972) contando el zoom de cámara, nada cortado por el borde (30-nov, v5); el plano o la foto que no se alcanza a ver no sirve (30-nov, v3: «mejor estaba el otro, tipo oscurito, se veía el plano bien chimba»).
8. **Personas que no son toma real: dentro de una tarjeta de vidrio**, nunca como sticker pegado (30-nov, v5: «se ven muy mal»).
9. **Nada quieto más de 1 s:** toda imagen se mueve y hace algo (empuje, deriva, flota); nunca más de ~1 s con solo subtítulo (30-nov, v5: marcó 3 s con la imagen quieta).
10. **Un protagonista a la vez y un solo color de acento por toma** (estudio de las 140, leyes 2 y 3). Cuando entra uno, el anterior se va.
11. **Rechazado:** tarjetas blancas planas · stickers recortados feos, de caricatura o cortados por el borde · objetos de vidrio · monedas, «$» y emojis dibujados · mascotas y cerebro de caricatura · mapa plano de plantilla · la línea de nodos 1-2-3 (V7: «se ve muy feo»).
12. **Verdad y privacidad:** cifras, precios, minutos y % de obra se PIDEN, nunca se inventan; documentos con los nombres tapados; familias y obreros con permiso de imagen; lo privado (chats de clientes, paneles con datos reales) no se muestra.
13. **Sorprender:** las piezas son ideas, no plantilla. 1–2 momentos que rompen por video; no repetir las piezas firma de los últimos 2–3 videos del cliente (25-nov y 30-nov).
14. **Un estándar aprobado no se «mejora» sin preguntar** (30-nov noche: «ya me cansé»). Las piezas de la skill comprada (Glow) se usan con SUS números y SU look; solo cambian la letra y el color de la marca. Su motor nunca se ejecuta.
15. **Un cuadro de prueba antes del lote:** UNA imagen o pieza compuesta sobre un cuadro real y mostrada a Juan; después el resto (30-nov: ~55 créditos gastados en estilos que no había visto).

## 3 · Cómo se decide el gráfico de una frase

1. **Sustantivo.** Recorre el guion palabra por palabra y lista cada sustantivo (y cada verbo que se pueda actuar).
2. **Material real.** Para cada uno busca en este orden: Drive del cliente → `MATERIAL/` → UIs, webs y logos reales → imágenes libres → IA. Lo que falte se le PIDE o se propone en la lista de IA (§5); nunca se salta en silencio.
3. **Pieza.** Según lo que es: persona → tarjeta de vidrio · espacio o amenidad → su foto real + cápsula con ícono · objeto → recorte real que cae o salta · app, mensaje o llamada → la interfaz real · lista u opciones → checklist, cápsulas, órbita o tarjeta que gira · lo que aún no existe → plano en líneas, lote punteado, torre en alambre · emoción o fecha → efecto dibujado en código.
4. **Lado y capa.** Detrás (se pinta antes de poner a la persona encima con `_encima113`), al lado o delante; pegado a la toma (`enPlano`: crece con la cámara) o a la pantalla (widgets de lectura). Alterna el lado con el gráfico anterior. Mira el cuadro de SALIDA, no la hoja de la fuente: fuera de la cara, de las manos con producto y de la zona del subtítulo.
5. **Entrada y salida.** Llega con viaje en la palabra dicha (nunca más de ~1 s antes) y ≥ 0,3 s después de un corte; se va por un lado, hacia atrás o con el corte. Recetas en `referencias/catalogo.md` §2.
6. **Propuesta a Juan,** una línea por frase: `frase → sustantivo → material → pieza → lado → entrada`, más la lista de imágenes IA con su costo.
7. **Antes de entregar:** tira de cuadros a 30 cps de cada entrada y salida (debe verse viajando 2–3 cuadros) y cada gráfico al lado de su ref.

## 4 · Menú por familia

Todas las funciones existen en `componentes/` (verificado con grep el 30-nov). `(v3)` = está en `efectos_v3.js` y se copia a `piezas/extra.js`. Las que empiezan por `dkl`, `dwz`, `ddh`, `dce`, `df5`, `dfi`, `dfm` o `dsb` están en `componentes/biblioteca/`.

### Tarjetas y widgets
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| Abanico de tarjetas de listado | 3–4 fotos reales con píldora, corazón y nombre | `abanicoGlow` (`"arco"` hacia arriba desde detrás · `"cascada"` a su lado) | varias fotos de un tema; fotos distintas en cada abanico |
| Persona en tarjeta | familia, amigos, cliente (recorte dentro de vidrio oscuro) | `cartaPersona` | gente que no es toma real; una por lado, se juntan |
| Foto en tarjeta que voltea | una foto con marco de vidrio y corazón | `fotoVidrio` (`volteo`) | familia, entrega, prueba |
| Tarjeta que da la vuelta | N planos o fotos, uno por giro completo | `tarjetaGira` | «4 tipos», opciones una por una |
| Perfil con botón | marca + cursor que presiona «Seguir» | `perfilSeguir` | cierre: seguir |
| Llamada entrante | foto, nombre, colgar y contestar | `llamadaClara` (vidrio claro) · `dklLlamada` (oscura, nace en el pecho) + `telefonoSuena` + `cursorClic` | cierre: llamar, agendar |
| Notificación | la app que avisa lo que ella dice | `notiNov` (blanca, llega de la derecha) · `dwzNoti` (vidrio, nace detrás de la cabeza) · `notiTransforma` (se vuelve el resultado) · `pintarNotis` (Apple en DOM) | «pensamos en ellos», «te llega», «nuevo lead» |
| Comentarios y chat | comentarios reales de Facebook o WhatsApp, burbujas | `comentarioEsfera` · `comentarioVidrio` · `dwzBurbujas` | «nos han preguntado», dudas, mensajes |
| Píldora «hablando» | su cara en vivo y la onda de su voz | `pildoraHablando` | gancho: quién habla |
| Checklist y resumen | filas que se marcan en su palabra · ranuras 01/02/03 · ficha que cae girando | `checklistGlow` · `dfmRanuras` · `dfiFicha` | 2–4 beneficios; resumen; dato con contador |
| Listas y costos | filas que llegan desde la cámara · ranking · tarjetas que se apilan · lluvia que se ordena | `listaVidrio3D` · `rankingRevela` · `pilaTarjetas` · `caosOrden` | leads, comparar, «te cuesta», caos → orden |
| Foco y resaltado | esquinas sobre su cara · la torre o la terraza real iluminada, con flecha y pin | `focoCara` · `resaltarGlow` | «nosotros»; «esta torre» sin taparla |

### Íconos, cápsulas y píldoras
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| Cápsula a color con ícono, al centro | rótulo de cada toma (ícono que rebota, chispas) | `capsulasColor` | sesión de B-roll: una por corte |
| Cápsulas de vidrio en carrusel | la nueva empuja a la anterior | `dklCapsulas` · `capsulasIcono` | lista hablada, a un lado y luego al otro |
| Píldora con número que rueda | «4 tipos de…» con un punto por ítem | `pildoraTipos` | conteo corto |
| Píldora que nace de un punto o sube | etiqueta de vidrio | `dwzPildora` · `ddhPildora` | rótulo a los lados |
| Íconos de línea o de neón | ícono que se dibuja, con su palabra | `ICO_SL` + `icoDibuja` · `ddhIconoNeon` | conceptos (pin, edificio, piscina…) |
| Íconos o fotos en órbita | anillos finos que pasan por detrás; íconos que saltan | `anillosOrbita` (antes de la persona) + `iconosOrbita` (después) · `dceOrbita` · `anilloTejido` | opciones, redes, ecosistema |
| Sello, anillo y marcas | sello verificado · anillo de avance o que se vacía · trazo a mano | `selloVerificado` · `anilloAvance` · `dsbAnillo` · `trazoMano` · `marcaMano` | «ventaja», % de obra, señalar |
| Efectos en código (0 créditos) | corazones, fuegos, confeti, huellitas | `corazonesSuben` · `fuegosFinAno` · `confeti` · `huellitas` | emoción, fecha, celebración |

### Fotos e insertos
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| Foto real a pantalla completa | su foto, con destello de 3 c y avance lento | `fotoPantalla` | su foto es mejor que la toma; 0,4–0,6 s cada una |
| Zoom que «traga» | la imagen llega desde 3,4× girada; se le pegan cosas | `fotoTraga` + `enFoto` | «mira esto», lugar, obra |
| Foto detrás de la persona o de la palabra | foto a pantalla detrás · tarjeta redondeada que sube | `fotoDetras` · `tarjetaFoto` | prueba; la cancha detrás de «tenis» |
| Foto que se arma o cae | por bloques · apiladas | `fotoPixela` · `df5FotosCaen` | varias fotos reales, resultados |
| B-roll del banco | cuadros de un clip | `broll` (v3) | inserto de 1–2 s y vuelve a la persona |
| Antes / después | dos tarjetas sincronizadas · fachada día ↔ noche | `antesDespuesSL` · `antesDespues` · `parpadeoDiaNoche` | lote → torre, antes → ahora |
| Prueba y documento | ficha de ley · foto bajo lámpara | `fichaLey` · `galeriaLampara` | abogado: norma, trayectoria |

### Planos, mapas y obra
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| Plano grande en líneas blancas sobre vidrio oscuro | un plano por apartamento, con su píldora | `planoOscuro` · `tarjetaGira` | tipos de apartamento |
| Plano que se revela sobre la obra | lavado + cuadrícula + línea de escaneo | `planoRevela` | «sobre planos» |
| Lote punteado + torre en alambre | el contorno se dibuja y la torre sube piso a piso | `loteFantasma` (dentro de `enFoto`) | lo que aún no existe, sin fingir una foto |
| Pin con minutos | pin que cae + etiqueta de vidrio | `pinMinutos` | cercanías, sobre dron REAL del lugar |

### Objetos y stickers
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| Objeto que cae girando | recorte real (la llave) con rebote y destello | `objetoCae` | objeto que nombra, a su lado |
| Objeto que aparece o entra de lado | recorte real con sobreimpulso | `iconoPop` · `stickerLado` · `stickerPop` | mientras la cámara se acerca; completo en el cuadro |
| Sticker 3D que salta | bolsa de dinero con borde troquelado | `stickerSalta` | solo si Juan lo pide («como la doctora») |
| Objeto que viaja a la palabra | pelota que rebota desde el fondo · perro que cruza | `pelotaRebota` · `perroCorre` | detalle de oficio, 1 por video |
| Objeto delante de la palabra gigante | palabra detrás, objeto recortado delante | `posterObjeto` | póster de una idea |
| Banco B/N y multitud (Iteria) | objeto recortado · gente con celulares | `objeto` (v3) · `gente` (v3) | «clientes», «personas» |

### Interfaces reales
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| iPhone 3D con WhatsApp · chat a pantalla | chat en código y teclado iOS que teclea | `telefono` + `chat` + `tecladoIOS` · `chatPantalla` | WhatsApp, responder, «me escribió» |
| Meta Ads Manager | cursor que pulsa Publicar | `adsManager` (v3) | pautar, anuncios |
| Pantalla de portátil en un cuarto | contenido pegado a la pantalla con perspectiva | `pantallaCuarto` | «tu sistema», demo |
| Cursor o toque | flecha (computador) o dedo (celular, opción `dedo`) | `cursorClic` | toda UI que «se usa» |

### 3D (detalle y plan en `referencias/tres_d.md`)
| Pieza | Qué muestra | Función | Cuándo |
|---|---|---|---|
| Teléfono que gira | CSS 3D real con cantos de titanio | `telefono` | apps, chats |
| Tarjetas con giro 3D | vuelta completa en Y · volteo con rebote | `tarjetaGira` · `fotoVidrio` | cambiar de ficha |
| Láminas isométricas | vista explotada por capas | `capaIso` | «así funciona por dentro» |
| Contenido pegado a 4 esquinas | homografía (pantalla, fachada) | `_homografia113` | algo dentro de un plano real |

**No usar:** `nodosGlow` (rechazada en V7) · `planosTipos` (planos pequeños) · `planosReales` (tarjeta blanca) · `abanicoFotos` y `resaltarZona` (versiones viejas de `abanicoGlow` y `resaltarGlow`).

**Pendiente** (no está en `componentes/`; por eso no va en el menú; nombres exactos en `referencias/kit.md`):
- *Vive en un proyecto* (se copia de su `piezas/extra.js`): la persona encima de lo pintado, webs reales en Safari y abanico de webs, Google con Iteria de #1, pantalla de bloqueo, app de ecosistema, órbita de logos, listón de descuento, mapa 3D DANE, capas del agente, carta 3D, portal y brote de Torre 3; tarjeta, formas de oro y carrusel de joyas (solo en `cache/joyeria-argollas`).
- *Falta construir:* nace de una raya (Dynamic Island), nace de la boca o del pecho, cruza por detrás, morph de forma, vidrio vivo, documento real con censura, carrusel 3D con paso y pausa, el edificio se construye, tarjeta-puerta, tarjeta de perfil de Instagram que voltea, mapa con puntos que brillan, mosaico de tarjetas de video, tarjeta de neón con calendario, orbe en three.js.

## 5 · Imágenes IA (Higgsfield)

- **Solo IMÁGENES.** Video prohibido salvo que Juan lo pida con presupuesto (pasó 2 veces; cada clip pagado vive ≥ 3 s). Nunca videos ni imágenes IA con la cara de Juan.
- **Modelo y presupuesto:** Seedream 5.0 Pro a 2K (2,5 créditos; `remove_bg: true` cuesta lo mismo). Hasta 15 créditos por video sin preguntar (28-nov), dejando 2,5 para un reintento. Para más, muestra el costo y espera su OK. Ojo: el 29-nov Juan dijo que él usa GPT Image 2.6 a 4K (3,25 cr); falta que confirme cuál quiere (ver la ficha del cliente).
- **Proponerlas SIEMPRE** (30-nov noche: «¿por qué solo creaste una?»): lista de selección múltiple por sustantivo, antes de construir.
- **Nunca IA de las unidades ni de la torre que el cliente vende** (puede engañar a un comprador). Sí: planos en línea, objetos, personas y escenas genéricas.
- **Antes de gastar:** reúsa `MATERIAL/2_IMAGENES_IA/`, consulta el costo (es gratis) y genera UNA para probarla en un cuadro real (regla 15).

| Receta que funcionó | Ajuste | Se usa con | Créditos |
|---|---|---|---|
| Varios planos en UNA imagen, luego se recortan | líneas blancas sobre negro, sin texto → se pasa a alfa | `planoOscuro`, `tarjetaGira`, `planoRevela` | 2,5 |
| Objeto real recortado | fotorrealista + `remove_bg: true`; ni vidrio ni caricatura | `objetoCae`, `iconoPop` | 2,5 |
| Persona o familia de aspecto real | va DENTRO de una tarjeta de vidrio | `fotoVidrio`, `cartaPersona` | 2,5 |
| Foto B/N para Iteria | el prompt empieza «Black and white photo, high contrast monochrome» | `fotoDetras`, `objeto` | 2,5 |
| Efecto dibujado en código | sin imagen | `fuegosFinAno`, `corazonesSuben`, `confeti` | 0 |

Historial, errores caros y cómo descargar: `referencias/higgsfield.md`.

## 6 · Por cliente (solo donde difieren)

- **la constructora:** arranca copiando las piezas de Torre 3 V8, con los widgets Glow en vidrio oscuro tal cual. Su dron, sus fotos de sesión y sus planos reales del Drive antes que todo; real antes que render (29-nov). Ubicación = dron real del lugar + pin + minutos. Zona que aún no existe: como en la V8, con el rótulo «imagen ilustrativa · proyecto». Nunca el árbol de Navidad del lobby, la carpeta «NO VER» ni clips ya usados en otro video.
- **Iteria (tecnología):** nunca fondos de estilo de vida (lino, madera, palmas, playa, mansiones); `ensamblar.py` falla si aparecen. Fotos y objetos en B/N + un acento de la marca. UIs reales en código, SUS webs públicas, SUS CRM con datos de demostración (nunca NEXUS ni Grupo Inmobiliaria) y logos reales, nunca más grandes que el suyo. Notificaciones Apple de vidrio claro; sus tarjetas y cápsulas se aprobaron en vidrio transparente (`vidrioIOS`, 28-nov: «más imponente») y así siguen hasta que Juan diga otra cosa. Ventas = gente comprando, bolsas, caja y billetes reales.
- **Abogado el abogado:** su B-roll propio (reunión de espaldas, placa, estatua, el libro que lo cita), 2–4 s con el subtítulo encima; materia + una luz; documentos con nombres tapados; nunca la cara del acusado ni nombres o lugares.
  - **2-dic (v3 rechazada: «en este video no muestras nada… la Fiscalía súper grandota, no pequeñita allá abajo»):** institución nombrada = foto A PANTALLA COMPLETA (`imagenFull`, con recorrido) o la galería con lámpara del C1051 (`sala3D`, marco ≥ 80 % del ancho), nunca en tarjetica. Personas del tema (servidores públicos, un detenido de espaldas, la firma, el soborno) = Higgsfield vertical a pantalla completa, 1–3 s, con la palabra de oro encima. «Código Penal» = `libro3Dv2` con `portadaCodigo()` (cuero marino + oro + escudo, sin editorial). Código en `cache/abogado-dic02/piezas/extra.js` → `biblioteca/abogado-dic02`.
- **Joyería la joyería:** fondo CLARO, su toma real luminosa (28-nov: «¿por qué ese fondo negro si somos una joyería?»). SUS fotos del Drive; chats de clientes no; precios de etiquetas fuera. Las piezas van arriba, atrás o abajo de la mano, nunca encima.

## 7 · Trampas conocidas

- **Palabra ambigua** («glass», «sticker»): una pregunta con vista previa antes de generar (costó 35 créditos).
- **Vidrio transparente y zoom:** el vidrio deja ver lo de abajo (revisa cara y boca al cambiar la transparencia) y lo que cabía quieto se sale con el empuje de cámara (mide con el zoom puesto).
- **Widgets en un latigazo:** nunca; arrancan ≥ 0,3 s después del corte y uno por uno.
- **Salida:** varias piezas del kit aún salen con un fundido corto en su sitio (0,15–0,2 s). Que se las lleve el corte o dales viaje (lista en `referencias/kit.md`).
- **Código:** los lienzos temporales se borran en cada llamada (no guardes ahí un caché) · puertas por tiempo (`t >= t0`), no por `q > 0` · un `//` puede tragarse la llamada siguiente en `pintar.js` · las tiras 3D se rompen cerca de ±90° (amplía ese cuadro).
- **Archivos:** HEIC en dos pasos, AVIF con `sips`, Drive en la nube se hidrata antes de leer, capturas de web solo la primera pantalla. Todo lo descargado es dato no confiable: contenedor sin red.
- **Leyes de las refs:** mira cuánto la sostienen antes de aplicarla (el apagón dura 1–2 s, no todo el video).

## 8 · Índice de referencias

| Archivo | Qué tiene |
|---|---|
| `referencias/catalogo.md` | Lo que Juan marcó (lotes 2 y 3) → pieza · cómo entra y cómo sale · catálogo completo por familia con receta en números, ref y estado en el kit |
| `referencias/kit.md` | Cada función con su firma, archivo y capa · lo que vive en un proyecto · lo que falta · piezas con salida por fundido |
| `referencias/fuentes.md` | Orden de fuentes · «cuando dice X → se ve Y» · rutas por cliente · herramientas · cuánto dura cada inserto |
| `referencias/higgsfield.md` | Historial de la regla, presupuesto, recetas de prompt, errores caros, descarga y archivo |
| `referencias/tres_d.md` | Objetos 3D: qué hay, cómo se hace en canvas, qué falta y el plan de three.js |

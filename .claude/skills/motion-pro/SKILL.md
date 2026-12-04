---
name: motion-pro
description: LA PUERTA para editar cualquier video de un cliente (la constructora, Iteria, abogado el abogado, la joyería, Vivante…). Cárgala PRIMERO, antes de tocar nada. Trae el proceso de principio a fin, la ficha de cada cliente (su video aprobado de base, colores, letra, lo que odia), el índice de las 5 skills de oficio (subtitulos, efectos-texto, motion-graficos, camara-after-effects, sonido) y el control obligatorio antes de entregar. Úsala cuando Juan diga «editemos este video», «hazme la v2», «el video de la constructora», «el del abogado», «vamos a editar un video de estética Vivante», «vamos a editar videos de la joyería», «un reel», o cuando corrija una entrega.
---

# motion-pro: la puerta

Juan juzga **el video**, no las notas. Y no debe repetir lo que ya aprobó: «no tengo que llegar a una versión 8 para que hagas bien las cosas» (30-nov).

## Las 6 skills y qué manda cada una

| Skill | Manda sobre | Nunca decide |
|---|---|---|
| **motion-pro** (esta) | El proceso, la ficha del cliente, el control de entrega | Cómo se hace un efecto |
| `subtitulos` | QUÉ texto va, con qué letra, dónde y cuándo (cobertura y sincronía) | Cómo se mueve |
| `efectos-texto` | CÓMO llega, vive y se va el texto; acabados; la librería de efectos | Qué texto va |
| `motion-graficos` | Lo que se MUESTRA: objetos, tarjetas, íconos, fotos, planos, imágenes IA | El texto |
| `camara-after-effects` | La toma: zooms, transiciones, luz, color, render | Lo que va encima |
| `sonido` | Todo lo que se oye, y sus controles | Lo visual |

Si dos skills parecen chocar, manda la dueña del tema. Si choca una skill con la **ficha del cliente**, manda la ficha (es lo que Juan aprobó para ese cliente).

## Qué manda, en orden

1. El **video aprobado** del cliente (su código es el punto de partida).
2. La **corrección más reciente** de Juan.
3. Las **palabras de Juan** sobre cualquier estudio mío.
4. La skill dueña del tema.
5. Los estudios de referencias.

## 1 · Antes de tocar nada (5 min, siempre)

1. Lee `clientes/todos.md` y la ficha del cliente en `clientes/`.
2. Abre el **código del video base aprobado** que dice la ficha y **cópialo** como arranque: su `pintar.js`, su `esc.js` y su `sonido.py`. Se cambian las palabras y las tomas; el sistema no.
   - **Nunca «mejorar» un estándar aprobado sin preguntar** (30-nov: cambié colores y subtítulos de la V8 por mi cuenta y hubo que rehacer cinco versiones).
3. Lee el acta más reciente en `docs/actas/` («Mañana se arranca por aquí»).
4. Todo en español, corto, la conclusión primero.

## 2 · Material y tiempos reales

- Material del cliente primero: busca en su Drive antes de quedarte con una toma floja (`motion-graficos`).
- Copia local con clon APFS; revisa el disco antes de extraer cuadros 4K.
- **Tiempos de palabra medidos en la voz real**, una pasada de whisper por frase (`subtitulos`). Si son estimados, todo sale tarde: texto, gráficos y sonido.
- Color del iPhone a SDR con la curva medida (`camara-after-effects`). Voz limpia y nivelada (`sonido`).
- Nunca cortar palabras suyas por criterio propio; solo silencios profundos y retomas verificadas.

## 3 · El plan, frase por frase (se propone ANTES de construir)

Una línea por frase, con estas columnas:

| Frase | Texto (`subtitulos`) | Cómo llega y se va (`efectos-texto`) | Qué se muestra (`motion-graficos`) | Cámara (`camara-after-effects`) | Sonido (`sonido`) |
|---|---|---|---|---|---|

Reglas del plan:
- **Cada sustantivo que dice, se muestra.** Recorre el guion sustantivo por sustantivo y propón objetos, fotos, planos e imágenes (lista para que Juan escoja varias).
- **Todo texto llega y se va con viaje**; ninguno aparece ni se funde en el sitio.
- **Se alternan los lados** (izquierda, derecha, arriba): el cuadro se siente interactivo.
- **1–2 momentos que rompan** por video; no la misma plantilla siempre.
- Cada efecto nuevo nombra **su referencia y su segundo**. Si Juan no está mirando, se arranca con el mejor plan y se le muestran cuadros de prueba temprano.

## 4 · Construir

- Piezas del video: `esc.js` (escenas y cámara), `fr.js`, `ui.html`, `pintar.js`, `extra.js`.
- `python3 ensamblar.py` → `renderizar.py prueba t1,t2,…` → mirar los cuadros **ampliados**.
- **Las guardias de `ensamblar.py` no se saltan.** En proyectos `sl-` hoy revisan:
  - colores y letra del cliente;
  - que toda palabra dicha esté en pantalla (línea `// COBERTURA`);
  - que ningún texto aparezca o se funda en el sitio;
  - comentarios `//` que se tragan código.
- Cada corrección de Juan deja una guardia nueva (ver §7).

## 5 · Control ANTES de entregar (obligatorio)

Detalle y órdenes en `control_entrega.md`. Sin esto no se entrega:

1. **Sincronía:** un cuadro del MP4 final en el instante en que se dice cada palabra clave; su texto ya está en pantalla.
2. **Movimiento:** tira a 30 cps de cada entrada y salida; el texto se ve viajando.
3. **Contra el video base aprobado:** hoja con el aprobado arriba y el nuevo abajo; misma letra, mismo color, mismo subtítulo, mismas piezas.
4. **Contra la referencia:** cada efecto nuevo, la referencia a la izquierda y el nuestro a la derecha (normal y en lento).
5. **Cara libre** en todos los cuadros (ojo con los recortes que fallan).
6. **Zonas seguras** de Instagram.
7. **Audio:** nivel parejo ✓, Earshot, y la voz final con todas sus palabras.
8. **Crítico independiente** que no construyó el video (`referencias/critico.md`).

Lo que no pase un control se dice en la entrega, con el número.

## 6 · Entregar

- Render completo con desenfoque de movimiento; cambios chicos con `parcial.py`.
- `MATERIAL/1_VIDEOS_ENTREGADOS/<cliente>/<NOMBRE>_vK.mp4` + créditos; la versión anterior va a `versiones_anteriores/`; las hojas de control, a `pruebas/`.
- Se abre el video y se le dice a Juan qué cambió, en una tabla corta «lo que pediste → cómo quedó».
- Se archiva el código (`motion_kit/biblioteca/archivar.py <proyecto>`): el caché se borra, la biblioteca no.
- Acta del día y memoria del proyecto.

## 7 · Cuando Juan corrige

Cada corrección se vuelve cuatro cosas, el mismo día:
1. el arreglo en el video;
2. una **guardia automática** (en `ensamblar.py` o en el control);
3. una línea en la **ficha del cliente** (o en `clientes/todos.md` si vale para todos);
4. una línea en la **skill dueña del tema**.

Si Juan dice que algo «se repite» o «va tarde», se mide (whisper por palabra en la toma, la voz y la mezcla) y se le responde con el dato.

## 8 · Estudiar referencias (lotes de 5)

1. Juan arrastra lo que le gusta a `MATERIAL/6_REFERENCIAS/favoritas_para_nuestra_skill/lote_NN_*/` y marca con pantallazos qué le gusta de cada uno.
2. Por cada cosa marcada: tira cuadro a cuadro (`tira_ref.py`), se mide cómo llega, cuánto tarda y cómo se va.
3. Se busca en el kit: si la pieza existe, se usa; si no, se construye **con los números medidos**.
4. Se prueba sobre metraje del cliente y se compara lado a lado.
5. Se anota en la skill dueña del tema (los efectos de texto, en su librería).

Lo que Juan llama «efectos» es **cómo llegan las cosas** (de dónde, qué tan rápido, con qué zoom), no los colores.

## Índice

| Archivo | Qué tiene |
|---|---|
| skill `reel-impacto` | **La receta APROBADA de un reel de persona hablando** (Vivante v4, 1-dic: «me gustó demasiado»): cámara que compone (se acerca y corre a la persona → columna de texto), letra grande, arsenal de entradas, bolitas con íconos, tarjeta que gira, UI iPhone, sonido de teclado. Úsala en TODO reel de cliente |
| `clientes/todos.md` | Cómo trabajar con Juan y las reglas que valen para cualquier cliente |
| `clientes/vivante.md` · `clientes/_plantilla.md` | Ficha de una página: video base aprobado, colores, letra, lo que siempre va, lo que odia, material, pendientes |
| `control_entrega.md` | Los 8 controles, con sus órdenes |
| `nichos/inmobiliario.md` | Las 14 leyes del reel inmobiliario, formatos de reel y lista de rodaje |
| `referencias/leyes_oficio.md` | Las 14 leyes del estudio de las 140 refs, con lo que cambió después |
| `referencias/critico.md` | Cómo correr el crítico independiente |
| `referencias/trampas.md` | Trampas técnicas del motor (render, comentarios, recortes, contenedor) |

Kit: `~/EditorVideosPro/herramientas/motion_kit/` (motor, `componentes/`, `biblioteca/` con el código de cada video entregado). Control: `~/EditorVideosPro/herramientas/control_entrega/`.

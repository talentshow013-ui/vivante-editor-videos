# DgP3JQRyANn · «Boca Raton vs. Delray Beach» (duelo de dos realtors)

- **Video:** 62,3 s, vertical. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DgP3JQRyANn.mp4`.
- **Qué vende:** la ZONA. Dos asesores debaten caminando hacia la cámara; entre ellos va B-roll y dron de los lugares que nombran.
- **Nota de Juan:** «me gustó los efectos de sonidos, revisa si los podemos extraer».
- **Números:** medidos cuadro a cuadro, con máscara de color el 28-nov y con lupas a 30 cps el 29-nov. El análisis completo está en `cache/estudio_nov29/analisis/grupo_3/DgP3JQRyANn.md`.
- **Código:** `motion_kit/componentes/biblioteca/DgP3JQRyANn.js`. Lo carga `ensamblar.py` solo.

## El look (no se improvisa)

| Capa | Regla |
|---|---|
| **Palabras gigantes** | 50–85 % del ancho, tracking muy apretado y líneas que se pisan un 25–30 %. Van casi siempre en el cielo, DETRÁS de la cabeza: la cabeza tapa 1–2 letras. Nunca quietas: derivan 0,2–0,5 % del ancho por cuadro en el sentido en que llegaron. |
| **Sub chico** | 1 palabra a la vez con corte seco, sin animación, centrado en y ≈ 52 % (pecho o mitad del B-roll). Solo las palabras de DATO y de LUJO llevan sonido. |
| **Bloque de 2 líneas** | La chica arriba y la grande abajo, montadas un 30 %. La segunda línea entra 2 cuadros después. |
| **Ritmo** | En el gancho (0–6 s), un golpe de texto gigante cada 0,6 s. Después, palabra gigante solo en cambios de turno o preguntas retóricas, cada 6–20 s. |
| **Cámara** | Gimbal real (la persona camina hacia el lente). Lo digital es poco y fuerte: un látigo, un destello de exposición y un latigazo. Sin punch-in en las palabras: el golpe lo pone el texto. |
| **Sonido** | Cada efecto tiene un motivo visible (89 %). La paleta es corta: pop suave, golpe seco, tic, whoosh que crece, boom grave, un scratch y un ding. Los efectos van a la IMAGEN, no al beat. |
| **Traducción a la constructora** | Grotesca Black → SF Pro Bold #3 (blanco) o Heavy Italic #8 (color). La palabra chica de encima → Ultralight Italic #4. Cian/naranja → rojo #F70C43 + blanco. |

## Códigos de la librería

Así se pide: «**DgP3·C01 en "zonas sociales"**». Las fotos `img/Cxx.jpg` muestran 3 cuadros de la ref (antes, pico y después). Las `img/Cxx_vs.jpg` ponen la REF arriba y NUESTRO abajo.

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Tren con frenada** (la firma) | 0,00 · 1,27 · 37,70 · 59,27 | Entra de lado y le falta × 0,78 por cuadro. Recorre el 40 % del ancho y sube el 9 % en diagonal. Desenfoque X: 170/90/60/40/25/15/0 px. Opacidad 100 % desde f0 | `entrada: "dgp3Tren"` (desde la izquierda) o `"dgp3TrenDer"`, `vida: "deriva"` · bloque: `dgp3Bloque(g, t, {…})` | Golpe o pop en el ATERRIZAJE (f5–f6), no en f0 | Nombre de lugar, gancho, palabra que se repite al cierre |
| **C02** | **Estirón vertical desde abajo** | 2,07 · 5,63 · 38,53 | f0: escala Y ×1,57 (glitch). Sube 13,5 % del alto con ≈ 0,8 por cuadro. Sin fundido | `entrada: "dgp3Estiron"` · pila: `dgp3Pila(g, t, {filas})` | Ninguno en las palabras puente | Pila de 3–4 palabras que entran golpe a golpe |
| **C03** | **Estrobo** (entrada o salida) | 1,83 · 3,23 · 51,30 | On/off por cuadro: entrada [1,1,1,0,1,0,1], salida [1,1,1,0,1,0]. Sin moverse | `entrada: "dgp3Estrobo"` / `salida: "dgp3Estrobo"` | Un tic agudo por cada apagón | Palabra que «parpadea» (RIGHT, now!) o el cambio de bloque |
| **C04** | **Zoom-pop con estirón horizontal** | 5,30 | Escala X 0,53 → 1,25 → 0,97 → 1, en 17 cuadros. Escala Y 0,64 → 1,09 → 1. Desenfoque X 30 px en f1–f3 | `entrada: "dgp3ZoomPop"` | Pop en el pico (f4–f5) | La palabra clave de la pila |
| **C05** | **Texto montado en el látigo** | 4,17–4,50 | Sale con ease-in hacia arriba-izquierda y desenfoque 0 → 300 px en 5 cuadros. Llega en 6 cuadros con desenfoque 60/35/20/8/0 | pendiente (transición nueva) | Whoosh que crece 1 s, más impacto al aterrizar | Cambio de persona o de lugar en el gancho |
| **C06** | **La chica resbala sobre la grande** (paralaje) | 4,53–6,40 | La chica deriva +0,4 % por cuadro y la grande −0,2 % por cuadro, en sentidos opuestos | dos `animaTexto` con `vida: "deriva"` y `dir` opuesto | — | Bloque de 2 líneas que se queda más de 1 s |
| **C07** | **Implosión en remolino** (salida) | 11,37–11,43 | Gira 60–90°, el tono rota +150° y se encoge al 35 % hacia la cabeza en 3 cuadros | pendiente | Whoosh + golpe + boom grave (3 capas en 0,2 s) | Fin de una pregunta retórica |
| **C08** | **Barrido de píxeles hacia la derecha** (salida) | 38,40 · 52,13 | El borde derecho queda fijo y el izquierdo se lo come en 4–8 cuadros (ease-in), con pixelado de 12 px | pendiente | — | Salida de una palabra de color |
| **C09** | **Se evapora hacia arriba** (salida) | 40,93 | Escala Y 1 → 2, anclada abajo, con desenfoque, en 4 cuadros | `salida: "dgp3Evapora"` | — | Palabra de reacción («Okay…») |
| **C10** | **Tijera** (cierre) | 60,77 | Cada línea sale hacia donde derivaba: paso 2,5 % × 1,35 por cuadro durante 8 cuadros, con desenfoque X creciente | `salida: "dgp3Tijera"` (con `lado`) | Golpe del CTA justo después | Salida del bloque de 2 líneas |
| **C11** | **Fundido corto** | 17,27 | De 100 a 0 en 5 cuadros, quieto | `salida: "dgp3Fundido"` | — | Salida tranquila de una sola palabra |
| **C12** | **Sub chico palabra a palabra** | todo el video | Corte seco cada 3–9 cuadros, en y ≈ 52 % | `subFijo` (ya lo usamos) | Solo en DATO o LUJO | Siempre |
| **C13** | **Destello de exposición en el corte** | 10,63 · 39,93 | La toma entra a +1 EV y vuelve en 7 cuadros (ease-out) | `dgp3Destello(g, t, tCorte)` | Swell o ding | Corte a la palabra de reacción |
| **C14** | **Latigazo con píxeles estirados** | 33,87–34,10 | En 7 cuadros: el desenfoque horizontal crece 30 → 80 px, los píxeles se estiran y llega con 60 → 0 px | pendiente | Golpe en el cuadro más borroso, y otro golpe 9 cuadros después en el número | De la calle al mar, al dato «number ONE» |
| **C15** | **Cortinilla natural** (un objeto cruza) | 56,57–56,87 | Un carro tapa todo el cuadro y en ese tapado se corta | se hace en el rodaje (`rodaje.md`) | El whoosh del paso | Paso entre dos planos de la misma persona |
| **C16** | **Pila pegada en dos profundidades** (lo que hace ver diferente al video) | 2,30 · 4,60 · 5,87 · 59,50 · los 13 pantallazos de Juan | Cada línea monta un 30 % (25–35 %) sobre la anterior, con letras casi tocándose. Tamaños alternos: la chica mide 40–60 % de la grande. Color alterno: la grande en color, la chica en blanco. Las líneas a la altura de la cabeza van DETRÁS y las del pecho DELANTE. La chica se alinea a un lado (escalera). Un glifo gigante («vs», «?») detrás en duelos o preguntas | `pilaPegada(g, t, {ancla, anclaY, capa: "detras"\|"delante", lineas})`, llamada 2 veces (antes y después de `personaEncima`); el bloque cabe solo en 860 px; **guardia de cara**: si una línea de adelante cae sobre su cara, baja hasta debajo del mentón (con `window.__G.f`) | El de la palabra que entra (C01/C02/C04) | Siempre que haya 2–4 palabras grandes seguidas: reemplaza a los bloques separados |

## Reglas de sonido (S1–S12)

Los WAV de la ref (`cache/sonido/sfx_refs/DgP3JQRyANn/`) llevan voz y música debajo y no tienen licencia: son solo el molde. En nuestros videos van los equivalentes con licencia: el paquete Glow comprado (ADR-0014) o CC0.

| Código | Regla | Con qué sonido lo hacemos |
|---|---|---|
| S1 | Cuadro 0: golpe grave + agudo | `g/click_big` + THUD |
| S2 | Palabra que entra en tren: golpe o pop en su ATERRIZAJE (f5–f6) | `g/click_big` o pop CC0 |
| S3 | Estrobo: un tic agudo por cada apagón | `g/tap_01` |
| S4 | Corte de la persona a B-roll: golpe 1–3 cuadros después. Al volver a la persona: nada, manda la voz | `g/click_01` |
| S5 | Enumeración de un dato o de lugares: un pop por palabra clave cada ≈ 0,5 s, el último más fuerte | pop CC0 o `g/tap_02` |
| S6 | Palabra de lujo o adjetivo de venta: pop suave | pop CC0 |
| S7 | Palabra polémica: scratch (una sola vez por video) | scratch CC0 |
| S8 | Látigo o palabra de reacción: whoosh que CRECE 1 s y estalla en el corte | `g/whoosh_deep` con `pico` en el corte |
| S9 | Implosión de texto: whoosh + golpe + boom grave de cola | `g/whoosh_smooth` + `g/click_big` + SUBD |
| S10 | Cambio de sección: la música calla 0,35–0,45 s antes | `HUECOS` en `sonido.py` |
| S11 | Jump-cut: un pop que lo tapa | pop CC0 |
| S12 | CTA final: golpe sobre el gesto | `g/click_big` |

## Validado contra la referencia (piloto, 30-nov)

Se aplicó en el gancho de Torre 3, en una copia temporal.

| Código | Resultado | Foto |
|---|---|---|
| C01 tren con frenada | Igual: estela, frenada y «muchas / personas» montado detrás de ella | `img/C01_vs.jpg` |
| C02 estirón + C04 zoom-pop en la pila | Igual: «sociales» se estira a lo ancho como «clearly» y la pila se arma golpe a golpe | `img/C02_vs.jpg`, `img/C04_vs.jpg` |
| C10 tijera · C03 estrobo | Iguales en tiempo y dirección | `img/C10_vs.jpg`, `img/C03_vs.jpg` |
| C16 pila pegada | Igual de compacta, en 3 letras: SF Pro, Montserrat Black (la más parecida a la ref) y la mezcla | `img/C16_vs.jpg` |

**Pendientes de programar:** C05, C07, C08 y C14 (transiciones y salidas con píxeles).

## Letra (Juan, 30-nov: «me gusta ese tipo de letra… y la SF Pro, ¿se pueden unir?»)

La ref usa una geométrica Black. La más parecida que tenemos con licencia libre es **Montserrat Black** (OFL), que ya es una letra «viral» de Iteria: está en `motion_kit/biblioteca/fuentes` y en el motor se llama `MONB`. Las opciones probadas son: (1) todo SF Pro, (2) todo Montserrat Black, como la ref, y (3) Montserrat Black en las grandes + SF Pro en las chicas.

## No copiar

- La letra (grotesca Black) y los colores (cian/naranja) de la ref: en cada cliente van los suyos.
- Los subs blancos sobre torres blancas (43,42 s): no se leen.

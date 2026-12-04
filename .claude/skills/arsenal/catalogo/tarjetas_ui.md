# Tarjetas, UI y vidrio

104 técnicas: 31 en el kit, 59 a medias, 14 por construir. Ordenadas por impacto (●●● = golpe fuerte o muy repetido en las refs). Las de «NO copiar» van al final.

Clip de cada una: `~/EditorVideosPro/herramientas/motion_kit/biblioteca/arsenal/arsenal.html` (filtra por tipo). Refs = `carpeta__video @ segundo` (las tiras están en `cache/estudio_total/tiras/`).

## UI-002 · Pila de píldoras de vidrio

●●● · a medias → `parcial: dklCapsulas (empuja las anteriores) · checklistGlow · pildoraSL · dfmRanuras · dfiFicha (falta que las anteriores suban, se apaguen y se desenfoquen)` · sirve: todos · en 8 refs

**Qué es:** Píldoras de vidrio entran una por cada cosa que nombra y se apilan junto a la persona; la nueva brilla y las anteriores suben, se apagan y se desenfocan.

**Receta:** Píldora 40–60 % W × 4,5–6 % H, radio completo, backdrop blur 14–18 px, blanco 12–22 %, borde 1 px al 30–50 %. Entra en 4–8 c: desde x +110 % con desenfoque horizontal 20 → 0, o por foco (blur 4–8 → 0, y +3 % → 0, 0,9 → 1). La pila sube un alto en 6 c; las anteriores a opacidad .4–.6, desenfoque 8–14 px y borde 2 → 1 px; la activa con borde blanco 60 % y glow 10 px del acento. Ritmo con la voz: 15–28 c entre píldoras (0,9–1,8 s en constructora). Variantes: check 0 → 1,2 → 1 en 4 c; números 01/02/03 en rodillo de 6 c; canto de 6 px que empuja la anterior.

**Sonido:** clic suave al llenarse cada píldora (nunca pop)

**Juan:** le gusta: vidrio líquido tipo iPhone; Juan lo marcó (lote 3, «tres cápsulas apiladas»). Que no parezca inflada: canto fino y sin brillo de globo

**Refs:** refs_constructora_nov28__DgBcU1Hj6P8 @ 3.67 · refs_constructora_nov28__DfPekOWy-NO @ 23.42 · refs_constructora_nov28__DfIP1uKu9xO @ 30.17 · refs_constructora_nov28__Dfmt5VSOqjb @ 7.92 · refs_pinterest_nov11__pinterest_1102185708841668584 @ 21.83 (+6)

## UI-004 · Carrusel 3D de tarjetas en arco

●●● · a medias → `parcial: tarjetaSis (carrusel 3D de iteria-v11) · ecoAnillo · ordinal · abanicoGlow (falta el cilindro que gira continuo, el paso coverflow y el giro con la mano)` · sirve: todos · en 6 refs

**Qué es:** Tarjetas sobre un cilindro o un arco que giran en 3D: la del frente clara y grande, las vecinas giradas y más oscuras. Gira sola, por pasos (coverflow) o con la mano real (estilo Vision Pro).

**Receta:** Visto 9682…593: 12 tarjetas en cilindro de radio 45 % W, rotateY(i·30° + t·90°/s), perspectiva 1400 px; la del frente (|ángulo| < 15°) blanca a ×1,1; detrás, 2 franjas con la palabra en contorno 1,5 px que corren ±2 px/c; sale con la del frente creciendo a pantalla en 3 c. Coverflow: centro ≈57 % W (3:4), vecinas a ±62 %, rotateY ±35°, escala 0,85, brillo 0,6; avanza cada 0,75–1 s en ≈10 c. Con la mano (1113…423 @4,5–5,0): la ventana se parte y recompone en 3 paneles (±35°, 85 % W) en 10 c; gira 25–40° por gesto en 6–8 c con blur 20–30 px en el pico.

**Juan:** le gusta: tarjetas que giran, 3D, detrás de él con el mate; vidrio tipo iPhone imponente; la marquesina en contorno al 20 %. La versión con la mano necesita grabar las manos

**Refs:** refs_iteria_nov__pinterest_968273988657956593 @ 6.5 · refs_iteria_nov__pinterest_968273988657956593 @ 7.83 · refs_pinterest_oct31_sl30__pinterest_627337423141930043_5428831011192500481 @ 2.0 · motion_3d_wpp__ref2_3d @ 4.25 · refs_pinterest_nov11__pinterest_333759022407379108_5476097179324057696 @ 5.0 (+6)

## UI-005 · Checklist que se marca hablando

●●● · en el kit → `checklistGlow · auditoria (spinner → ✓) · tarjetaHablante (persona en marco) — no están el relevo anticipado ni la última fila con temblor` · sirve: todos · en 6 refs

**Qué es:** Filas o tarjetas de vidrio con un círculo punteado que se vuelve check de color justo cuando la persona dice la palabra de esa fila.

**Receta:** Visto (Glow demo S4, 6,75 → 6,9): filas de vidrio oscuro 780×92 px, r 46, en x 150, y 1370 (+98 px por fila), entran con obj_in de 0,35 s y 0,2 s de desfase; círculo Ø 40 punteado 3 px blanco 80 % → bola Ø 44 con degradado de marca, resplandor 18 px y ✓ de 26 px. Ficha: check 0 → 1,2 → 1 en 5 c + texto con fundido de 4 c; salida con desenfoque 8 px en 4 c. Relevo: pendiente → spinner → ✓ cada ≈0,9 s (26/26/29 c); la fila siguiente se anticipa 2–3 c. La última puede llegar más fuerte (temblor ±6 px ×3 + brillo). Variante: la persona en un marco ≈35 % W abajo a la derecha.

**Sonido:** click_double a −11 dB en cada ✓ (motor; la diseñadora usa chime); con más de 4 filas, no en todas

**Juan:** le gusta: tarjeticas que muestran trabajo real y bolitas 1-2-3; solo si las filas son vidrio y el ícono 3D real (fila plana = tarjeta plana que odia). NO copiar el rebote back(2,6) en todo (se ve plantilla)

**Refs:** glow:plan_example (demo v16, S4) @ 6.75 · refs_pinterest_nov11__pinterest_692358142757858672 @ 9.83 · refs_pinterest_nov11__pinterest_984106956076960638_5426231658181355847 @ 14.0 · motionmaxxing/references/ui-demo.md · motion_3d_wpp__ref2_3d @ 25.25 (+4)

## UI-022 · Tarjeta de producto que entra inclinada

●●● · en el kit → `tarjetaFoto · lxProducto · tarjetaCompra · tomaEnTarjeta (la esquina libre no se elige sola con el mate)` · sirve: todos · en 5 refs

**Qué es:** Una tarjeta real de producto (foto, nombre, precio, tienda) llega deslizando inclinada y desenfocada y se asienta en la esquina donde no están la cara ni las manos.

**Receta:** Visto (De-a… nov27): tarjeta blanca, radio ≈12 px, ≈25 % W, en la esquina SIN cara ni manos (abajo-derecha x 75 %, y 80 %; arriba-izquierda si las manos ocupan abajo); entra en 5–7 c desde y +15 px, giro +4° → 0°, desenfoque 8 → 0, sin rebote; sombra 0 10 px 30 px al 25 %; vive 3–5 s. Ficha 3472…577: desde +0,35 W, +10° y desenfoque 12 → 0 en 5 c con sobrepaso de −1°, o 0,8 y −4° → 1 en 8 c; sale a la derecha con desenfoque en 4 c. Con el mate: elegir la esquina con menos píxeles de persona en 1 s.

**Sonido:** D3: «punchy impact» @2,30 al entrar.

**Juan:** le gusta si es vidrio líquido o UI real; NO tarjeta plana inventada

**Refs:** refs_instagram_nov27__De-aC_mDj7U_3 @ 2.17 · refs_instagram_nov27__De-aCxzDlVV_4 @ 2.67 · refs_instagram_nov27__De-aDr9jlWG_5 @ 13.0 · refs_pinterest_nov18__pinterest_347269821291160838_5512024797340576357 @ 7.5 · refs_instagram_nov27__De-aDOvjnqV_2

## UI-030 · Buscador que se escribe solo

●●● · en el kit → `lxBuscador · buscaGoogle · googleSERP · cajaDM` · sirve: todos · en 5 refs

**Qué es:** Una píldora de buscador (Google, ChatGPT) o barra de chat translúcida donde se teclea letra a letra lo que la persona busca o pide; a veces un cursor apunta a la lupa.

**Receta:** Ficha DdZw 0,08–2,92: píldora 60 % W × 3,5 % H, blanco 55 % + blur 20 px, lupa a la derecha, ≈25 letras/s con cursor que parpadea, 7 % H encima de la palabra grande. DgBc: barra de chat a 24 car/s, cursor cada 15 c; DfpC: barra a la altura del regazo con botón de enviar. 0050 @4,42: borde 1,5 px gris al 50 % (70 % W × 4 % H), 2 c por letra; el cursor entra desde la derecha en 8 c (ease-out back) y se posa junto a la lupa. I05 @32,08: barra con borde de brillo y la cámara retrocede hasta la página.

**Juan:** Barra REAL (Google o ChatGPT); el cursor real ampliado, nunca un cursor 3D de juguete. SL: «apartamento en Neiva con piscina» → el último toque la vuelve «Altos de la Colina»

**Refs:** refs_constructora_nov28__DdZw5XcMrx4 @ 0.08 · refs_constructora_nov28__DgBcU1Hj6P8 @ 0.5 · refs_constructora_nov28__DfpCSOvC83M @ 33.33 · refs_pinterest_oct31_sl30__pinterest_627337423141930050_5473954490247875283 @ 4.42 · refs_pinterest_nov18__pinterest_1086986060077699561 @ 32.08

## UI-039 · Etiqueta que nace de una raya

●●● · a medias → `parcial: dwzPildora, ddhPildora, segmentoPoder (falta la barra que revela una cifra recortada)` · sirve: todos · en 5 refs

**Qué es:** Una raya o caja vacía crece hasta ser una etiqueta de color y dentro se escribe la palabra o la cifra (sello de prensa, censura, dato oficial).

**Receta:** Medido I07 @7,50–7,92: caja amarilla vacía aparece y se llena de texto en ≈5–7 c, palabra a palabra cada ≈4 c, segunda línea a 0,75×. Fichas: cursor de 2 px × alto de letra 2 c → barra 0 → 100 % del texto en 12 c (ease-out cúbico) → letras cada 2 c (6546 @4,50); línea vertical de 2 px → ancho final en 10 c con la cifra recortada avanzando con el borde (I03 @42,92); barra roja 0 → 100 % en 3 c con la palabra prohibida desenfocada 2 px (I12 @4,25); cinta torcida −8° de bordes cortados que se revela en 6 c (I08 @7,42).

**Juan:** Siempre en vidrio o color del cliente; nunca papel o cinta de scrapbook en Iteria.

**Refs:** refs_pinterest_nov18__pinterest_1086986060085919809 @ 7.58 · refs_pinterest_nov18__pinterest_654640495884010181 @ 4.5 · refs_pinterest_nov18__pinterest_1063623637049085944 @ 42.92 · refs_pinterest_nov18__pinterest_1110981801843876923_5476889491243349562 @ 4.25 · refs_pinterest_nov18__pinterest_1086986060087480861 @ 7.42

## UI-006 · Una UI real por frase

●●● · a medias → `parcial: telefono · chat · camaraIOS · appBloqueo · appChatGPT · appIG · lxBuscador · buscaGoogle · googleSERP · adsManager · cursorClic (faltan Notas, Nokia, X y playlist, el morph lupa → píldora y el mapa frase → contenedor como sistema)` · sirve: todos · en 4 refs

**Qué es:** Cada frase de la voz se actúa dentro de una interfaz que todos conocen (Notas, cámara del iPhone, iMessage, X, Google, chat, mapa, playlist); juntas cuentan el viaje del cliente sin narrador.

**Receta:** 1,5–3 s por UI, corte seco o zoom de inmersión de 4 c; el texto se escribe dentro (1 letra cada 1–2 c); cámara siempre viva (deriva 0,2–0,5 %/c, empuje ×1,2–2,5 en 2 s). Medido I05 @20,83–24,92: UI de X a escala ≈0,45 → empuje ≈×2 en ≈28 c mientras se escribe → corte a macro → destello blanco de 1 c. 1086…561: la cámara entra al tablero en ≈10 c y la UI de cámara «se enciende» en ≈10 c. DemmTtTsr3l: chat 4 s → buscador 1 s (clic a 4,67) → mapa 4 s → dron 5 s → logo 1 s; lupa 48 px → píldora 420 px en 5 c.

**Juan:** le gusta: UIs reales. En Iteria siempre UI real (WhatsApp, CRM, Google, ChatGPT), nunca dibujada, y fondo tecnológico sin bodegón de madera (lifestyle). En celular, toque de dedo, no flecha de Mac

**Refs:** refs_pinterest_nov18__pinterest_1086986060077699561 @ 3.17 · refs_pinterest_nov18__pinterest_1086986060077699561 @ 18.17 · refs_pinterest_nov18__pinterest_1086986060077699561 @ 22.08 · refs_pinterest_nov18__pinterest_1086986060079822211 @ 1.58 · refs_pinterest_nov18__pinterest_536350636897698333 @ 7.75 (+6)

## UI-009 · Raya que se vuelve tarjeta

●●● · a medias → `parcial: dwzNoti · dwzPildora · dklCapsulas · pilaUI (nacen de una raya; el catálogo marca «naceRaya» general como ✗)` · sirve: todos · en 4 refs

**Qué es:** Nada aparece hecho: una raya, rendija o chispa de luz se estira a chip, ventana o tarjeta con un sobreimpulso al asentarse; si se abre otra, la vieja se va atrás.

**Receta:** Visto (984…842 @11,17–11,5): raya blanca → tarjeta con sobreimpulso ≈1,1 que asienta en ≈10 c. Ficha: ancho por cuadro 2, 9, 13, 18, 20, 32 % W (5 c, expo-out); alto 0,3 → 4 % H en 12 c; esquinas = 50 % del alto hasta 3 % H, luego 12 px; contenido desde c4 (0,6 → 1 en 2 c). Semilla de luz (2925…732): chispa de 4 puntas + escala .45, .70, .95, 1.08, 1.02, 1.00 en 6 c. Ventana: alto 2 px → H en 5 c, contenido 3 c después; la vieja a 0,92, blur 4 px y opacidad 0,7 en 6 c. Rendija: 0,10 W con bordes fijos y contenido recortado (nunca estirado), salto de +0,22 W en 1 c.

**Juan:** le gusta: nada aparece ni se funde en el sitio, todo llega o nace de algo

**Refs:** refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 11.17 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 2.0 · refs_pinterest_nov11__pinterest_292593307068025732 · refs_pinterest_nov11__pinterest_1113092864155046423 @ 2.5 · refs_pinterest_nov11__pinterest_1113092864155046423 @ 4.0 (+2)

## UI-025 · Cadena de morph entre objetos

●●● · **POR CONSTRUIR** · sirve: todos · en 4 refs

**Qué es:** Nada entra de la nada: el botón se estira en píldora, la píldora se vuelve ícono, la notificación se vuelve la siguiente píldora.

**Receta:** Interpolar el rectángulo redondeado (x, y, ancho, alto, radio, rotación, color) en 6–10 c, ease-in-out con sobreimpulso 5 %; el contenido cruza con fundido 3 c; el fondo interpola color en los mismos cuadros. Medido 925700: el botón «Open» se estira y sale inclinado ≈15° (3,42–3,58), se endereza y crece al centro (3,67) mientras el fondo pasa de negro a blanco en ≈8 c (3,75–4,08) y el texto se teclea dentro. Variantes: chip con avatares → tarjeta de perfil (37→64 % de ancho en 5 c); píldora de subtítulo → tarjeta de producto; «…» → sonrisa → flecha (3,58–4,75).

**Juan:** le gusta: transformar en vez de reemplazar (producto caro); la mascota y las gotas de tinta de 925700: NO copiar

**Refs:** refs_pinterest_nov11__pinterest_925700898419550376 @ 3.42 · refs_pinterest_nov11__pinterest_925700898419550376 @ 6.17 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 1.83 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 41.75 · refs_pinterest_nov11__pinterest_704250460527826875_5510905283144136278 @ 3.67

## UI-027 · UI real que se ensambla

●●● · a medias → `parcial: caosOrden (fase de orden) · appIG · appEcosistema · telefono (falta el ensamble de piezas que vuelan a su hueco)` · sirve: todos · en 4 refs

**Qué es:** Piezas sueltas de una UI real (ícono, nombre, botón, tarjetas, contadores) vuelan a su hueco desde distintas profundidades y encajan hasta armar la ficha o el tablero completo.

**Receta:** Visto (925700 @1,83–2,50): 8–12 elementos; cada uno arranca desplazado 60–150 px, escala 0,8 y desenfoque 8 px, y llega en 8 c ease-out, escalonados 2 c, mientras el fondo pasa de blanco a negro. 3D (3337…725): paneles suben desde y +200 px a distintas z con 2–3 c de retraso y back 3 %; grupo rotX 15° / rotY −20° con deriva 2–3°/s. Tablero (1132 @25,25): base 85 % W, cada pieza desde un borde en ≈9 c con resorte, 2–3 c entre piezas; al cerrar, cámara +1,5 %/s. Convergencia (24,92): a su sitio en 20 c y el dashboard encima en 6 c. En el teléfono: contadores de 15 c, grilla 1 cada 2,5 c.

**Refs:** refs_pinterest_nov11__pinterest_925700898419550376 @ 1.83 · refs_pinterest_nov11__pinterest_333759022406800725_5462907390894598619 @ 24.33 · refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 24.92 · refs_iteria_nov__pinterest_1008454541576181955_5484276330843412164 @ 5.0 · refs_iteria_nov__pinterest_1008454541576181955_5484276330843412164 @ 10.83 (+2)

## UI-029 · Clic que dispara el resultado

●●● · a medias → `parcial: cursorClic · check · perfilSeguir · cajaDM (falta el botón que se vuelve portal y la secuencia anillo → puntos → ✓)` · sirve: todos · en 4 refs

**Qué es:** Un cursor llega a un botón y hace clic: el botón se vuelve un portal a la escena siguiente o dispara la animación de éxito (anillo → partículas → ✓) que cambia el fondo.

**Receta:** Portal (778): tecleo en una cápsula de vidrio (1 carácter cada 2 c) que se vuelve botón; clic: botón a 0,96, onda de luz 3 → 8 % en 5 c; el botón, ya vidrio lechoso, crece 25 → 100 % W en 10 c (ease-in) con la escena siguiente dentro → corte. Pago (1132/0048 @34–36,6): el precio cuenta 8 pasos en 17–20 c (el último más lento), el cursor entra en ≈10 c y pulsa (0,9 en 3 c; botón al 60 %); éxito: punto → anillo de 6 % W en 7 c → destello radial 4 c → 12 puntos en 10 c → ✓ (≈30 c), con un aro de luz que cambia el fondo.

**Juan:** En celular el toque es un círculo de dedo, nunca flecha de Mac (catálogo §8). Sin confeti de colores: anillo en el color del cliente. NO copiar las mascotas de 778. Sirve para «agendar la cita» con la confirmación real

**Refs:** refs_pinterest_nov11__pinterest_778911698106657356_5497322574832533148 @ 3.0 · refs_pinterest_nov11__pinterest_925700898419550376 @ 5.1 · refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 34.0 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 35.0 · refs_pinterest_oct31_sl30__pinterest_627337423141930048_5506537202712129090 @ 34.67

## UI-013 · Nota de voz como gancho

●●● · a medias → `parcial: pildoraHablando (onda que sigue la voz en vidrio oscuro; falta la nota de voz con ▶/❚❚, las 40 barras que se pintan con el avance, el reloj, el chip 1× y la disolución que deja nacer la respuesta)` · sirve: todos · en 3 refs

**Qué es:** Gancho: una píldora de nota de voz (blanca o de WhatsApp oscura) arriba de la cabeza, ya visible en el cuadro 0. Su onda se pinta con el audio de la «paciente» y, al terminar, se disuelve y dentro nace la respuesta.

**Receta:** Medido. BLANCA (Df3): 540×156 px, r 78, sombra 0/6/18 negro 12 %; 40 barras de 5 px (paso 8,4, alto 15–75 px) que pasan de gris #C9CDD2 al color de marca al ritmo de la nota; en c3, ▶ → ❚❚; x 22–71 %, y 32–40 %; push-in 1,00 → 1,15 mientras suena; sale con opacidad 1 → 0 y blur 0 → 6 px en 5 c y dentro nace la respuesta. OSCURA (Deu71/De4eB): 640×130 px, r 30, #24282A, barras de 4 px, cabezal de 14 px, reloj que corre, chip «1×»; entra en 6 c easeOutCubic o cae 0,72 → 1 en 7 c; cruza los cortes sin moverse; sale en 10 c easeInCubic.

**Sonido:** Clic de −9 dB (1 cuadro) en el cuadro en que cae la nota (Deu71 0,10 y 7,37; De4eB 0,13 y 13,17). El audio de la nota es la voz de la paciente.

**Juan:** le gusta: es UI tipo iPhone en el gancho; en BIBLIA_VIVANTE es la prioridad #1

**Refs:** Df3CRfUCmc0 @ 0.0 · Deu71QAs6A3 @ 0.07 · Deu71QAs6A3 @ 7.27 · De4eBjKMrVm @ 0.0 · De4eBjKMrVm @ 13.03

## UI-014 · Perfil con «Seguir» y cursor

●●● · en el kit → `perfilSeguir + cursorClic (no está la píldora que nace de una raya)` · sirve: todos · en 3 refs

**Qué es:** Cierre: una tarjeta de perfil con avatar y botón «Seguir». Un cursor llega, hace clic y el botón pasa a «Siguiendo ✓».

**Receta:** Medido BELFORT (Ddewmw 64,47): píldora blanca 700×110 px en y 63 % que nace de una raya de 2 px con scaleY 0 → 1 en 3 c; el cursor llega 1,2 s después y el botón cambia en 1 c. HALIDA (DfjAa 33,3): avatar Ø 40 → 230 px en 5 c (easeOutBack 1,1), el cursor viaja 34 c y pulsa (95 %). GLOW: tarjeta 400×116 px, r 58, vidrio oscuro, avatar Ø 92, botón 150×48 px con degradado de marca; el cursor (flecha 58 px) sale de (+160, +220) px solo cuando la tarjeta ya aterrizó; en el clic se encoge a 0,85, anillo blanco r 20 → 70 px en 0,5 s y «Siguiendo ✓». El clic cae en «sígueme», «escríbeme» o «llama».

**Sonido:** click_double a −10 dB con select_modern encima en el clic del botón (regla de la diseñadora).

**Juan:** le gusta: es el cierre estándar (biblia #14)

**Refs:** glow:plan_example (demo v16, S4) @ 7.62 · Ddewmw8PGtf @ 64.47 · Ddewmw8PGtf @ 65.67 · DfjAaBFMh72 @ 33.3

## UI-031 · Chips de servicios en rejilla

●●● · en el kit → `gamaServicios · dwzPildora` · sirve: todos · en 3 refs

**Qué es:** Píldoras con ícono que se suman una a una en dos columnas bajo la frase para enumerar servicios; el CTA es una píldora que se abre desde una línea.

**Receta:** Ficha 3472…577 @42,92–49,5: chip ≈16–22 % W × 4 % H, radio completo, gris translúcido → blanco sólido, opacidad 40 → 100 % y +8 px → 0 en 4–8 c, sincronizado con la palabra (≈20 c entre chips); rejilla de 2 columnas en y ≈58–63 %. 579 @46,67: crecen desde un punto en 4 c (back) con 8 px de espacio. CTA: línea de 3 px y 55 % W que se abre a píldora de 80 px en 8 c ease-out. Variante: chips de vidrio con X roja (1597 @19,5).

**Juan:** odia: tarjetas planas básicas. Solo en vidrio con logo o ícono real

**Refs:** refs_pinterest_nov18__pinterest_347269821291160838_5512024797340576357 @ 43.0 · refs_pinterest_nov18__pinterest_347269821291160838_5512024797340576357 @ 49.5 · refs_pinterest_oct31_sl30__pinterest_627337423141931597_5513848361180011755 @ 19.5 · refs_pinterest_nov18__pinterest_347269821291160838_5512024797340576357 @ 42.92 · refs_pinterest_nov18__pinterest_579627414589640807 @ 46.67

## UI-034 · Captura que nace del pecho

●●● · a medias → `parcial: tarjetaVideo (gl-dic01: escala 0,6→1 en 0,3 s) · iconoPop. Falta nacer de un punto con back y el crecimiento lento posterior` · sirve: todos · en 3 refs

**Qué es:** Sobre la persona apagada, una captura real (miniatura, perfil, reel 9:16) crece desde un punto de su pecho hasta ser grande.

**Receta:** Persona en B/N al 15–25 %. La captura crece de escala 0,1→1,0 en 10–12 c, ease-out back (sobrepaso leve), hasta 45–65 % W. El reel 9:16 de DbmNy va de 8→50 % W en 15 c y sigue creciendo lento hasta 62 % en 0,8 s. Hold de 1,3 s. Encima, 16 c después, una palabra que la califica (roja → verde) y se reemplaza.

**Refs:** refs_instagram_nov22__Dbb8kfSR46_ @ 5.17 · refs_instagram_nov22__Dbb8kfSR46_ @ 64.83 · refs_instagram_nov22__DbmNyUsxv8z @ 18.58 · refs_instagram_nov22__DbrWgk0x71T @ 25.58

## UI-035 · Clip que sube del borde

●●● · a medias → `parcial: tarjetaVideo (tarjeta 9:16 sobre él oscurecido) · tarjetaIG` · sirve: Iteria, la constructora, Vivante · en 3 refs

**Qué es:** Un clip o una fila de capturas sube desde el borde inferior hasta el pecho, sin marco, mientras la mitad baja de la toma se apaga; la cara sigue arriba.

**Receta:** Tarjeta 4:3 ≈760 px de ancho, de y = 1920 + alto a y ≈1060–1540 en 17 c ease-out, sin rebote; delante de la persona y detrás del texto; con el tercio inferior apagado. Variante fila: 3 capturas ≈27 % W cada una suben escalonadas ≈5 c (primero la del centro); luego las laterales salen a los lados y la central queda sola, más grande. Variante collage escalonado (la central más baja) sube en 12 c.

**Juan:** mejor un iPhone 3D que sube con giro Y −12° → 0 que una tarjeta plana

**Refs:** refs_instagram_nov22__DalzJobx0cf @ 76.08 · refs_instagram_nov22__DawHjT0RX53 @ 46.83 · refs_instagram_nov22__DbCUtKTR-Hu @ 24.5

## UI-036 · Tarjeta de contacto de cierre

●●● · en el kit → `ctaComentaSL, llamadaClara, finalLavado` · sirve: todos · en 3 refs

**Qué es:** Cierre con una tarjeta de vidrio con foto, teléfono y botón verde de llamar junto a la cabeza; o una tarjeta final editorial de marcos finos.

**Receta:** DdHgu 23,33: tarjeta ≈45 % W (avatar, número, nombre, botón verde de llamar) que entra desde la derecha deslizando 15 % en 8 c; vidrio blur 20 px, blanco 18 %, borde 1 px al 50 %. DfPek 41,17: fondo #11162A, marco de 1,5 px blanco al 70 % abierto en una esquina, cargo 2,5 % W en color, nombre 7 % W, web +20 %, teléfono Light 4,5 % W +25 %, zoom-out 100 → 85 % en 3 s. DeSBB 34,0: CTA gigante detrás de la persona; a los 15 c el video baja a 0 en 12 c y el texto queda como tarjeta.

**Juan:** sin número si el cliente no lo dio. SL: fundir a azul marino, no a negro.

**Refs:** refs_constructora_nov28__DdHguJfhYSU @ 23.33 · refs_constructora_nov28__DfPekOWy-NO @ 41.17 · refs_constructora_nov28__DeSBBMIuNv5 @ 34.0

## UI-038 · Perfil real con cifra rodeada

●●● · en el kit → `appIG · tarjetaIG · perfilSeguir · marcaMano` · sirve: todos · en 3 refs

**Qué es:** El perfil real de Instagram ampliado en una franja, con la cifra de seguidores rodeada y subrayada a mano: es prueba, no adorno.

**Receta:** Franja negra de borde a borde (≈ 15 % H) con el perfil real ampliado; círculo de marcador a mano (2 vueltas con ruido) rodea la cifra y la subraya; la franja se desliza a la izquierda. Mini perfil IG fijo bajo la tarjeta ANTES (871). Chip con avatares que se transforma en la tarjeta de perfil (UI-009).

**Juan:** le gusta: prueba real

**Refs:** refs_pinterest_nov11__pinterest_933230354050316393 @ 2.0 · refs_pinterest_nov11__pinterest_871868809127609271 @ 0.0 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 2.0

## UI-041 · Llamado con palabra y archivo

●●● · a medias → `parcial: ctaComentaSL · capsulaComentario · cajaDM · palabraDetras (falta chipArchivo)` · sirve: todos · en 3 refs

**Qué es:** Cierre que pide comentar una palabra: píldora con la pregunta, chip de un archivo concreto (PDF con su peso) y la cifra del regalo gigante detrás de la cabeza.

**Receta:** Píldora del acento con la pregunta + chip de archivo «nombre.pdf / 1.7 MB»; cifra del regalo («100») detrás de la cabeza + «comenta»; notas 3D flotando a los lados; o la palabra gigante en el acento arriba ≈ 85 % W («TOOLS»); 3–4 s al final.

**Juan:** Iteria: conectarlo a su automatización de DM

**Refs:** refs_pinterest_nov11__pinterest_292593307068025732 @ 44.3 · refs_pinterest_nov11__pinterest_292593307067270414 @ 34.0 · refs_pinterest_nov11__pinterest_977281187918008765 @ 30.0

## UI-007 · Chips numerados con los dedos

●●● · a medias → `parcial: vvBolitas · dklCapsulas · checklistGlow · gamaServicios (falta la sincronía con el dedo y el triángulo alrededor del pecho)` · sirve: todos · en 2 refs

**Qué es:** Mientras cuenta con los dedos, aparece una píldora de vidrio numerada por cada punto, en el cuadro exacto en que levanta el dedo, alrededor del pecho.

**Receta:** Medido (871868809127609271): chip «③ pilares» anuncia la lista (10,83); ① izquierda (12,00), ② derecha (13,33; los 2 dedos a 13,58), ③ abajo al centro (15,00): 0,8–1,7 s entre ellas; quedan hasta el corte o se cierran con destello blanco (16,25). Píldora ≈25 % W: blanco 12 % + desenfoque de fondo 10 px + borde blanco 30 %, círculo numerado y texto en 2 líneas; entra con escala 0,8 → 1 + desenfoque 6 → 0 + opacidad en 6 c. Variante checklist (692): ✓ 0 → 1,10 → 1,00 en 2 c y el texto palabra por palabra 4 c después.

**Juan:** le gusta: bolitas 1-2-3 que siguen la voz; sincronizar con el gesto real (ley 8 del catálogo)

**Refs:** refs_pinterest_nov11__pinterest_871868809127609271 @ 10.83 · refs_pinterest_nov11__pinterest_871868809127609271 @ 12.0 · refs_pinterest_nov11__pinterest_871868809127609271 @ 13.33 · refs_pinterest_nov11__pinterest_871868809127609271 @ 15.0 · refs_pinterest_nov11__pinterest_871868809127609271 @ 12.5 (+1)

## UI-010 · Ventana de vidrio desde un ícono

●●● · a medias → `parcial: vidrioLiquido · dwzNoti · dwzPildora · tecladoIOS · tecleo (falta la ventana grande que nace de un ícono en 7 c y queda anclada)` · sirve: todos · en 2 refs

**Qué es:** Se toca un ícono y de ahí se despliega una ventana grande de vidrio esmerilado anclada al espacio; dentro, el pedido se escribe y sus estados cambian (lazo → opciones → resultado).

**Receta:** Medido I04 @4,17–7,33: el vidrio desenfoca la mesa ≈15 px; el contenido cambia con un barrido lateral de ≈7 c (5,42–5,67) con desenfoque horizontal ≈30 px y el rótulo entra 2 c tarde. Ficha I04 @0,58: rectángulo de radio 40 px de 60×20 px (en el ícono) a 80 % × 55 % del cuadro en 7 c (ease-out back 1,05); relleno blanco 4 %, trazo 1 px blanco 45 %; contenido 3 c después; sigue a la cámara. Ficha 1071 @2,0: panel ~60 % W × 45 % H, 1–2 s por estado, el dedo pasa delante. I16 @8,58: nodo que se expande del menú en ≈4 c.

**Juan:** le gusta: vidrio líquido transparente tipo iPhone, imponente. Que nazca detrás de Juan (mate) o desde un ícono real. La versión con la mano requiere rodaje cenital

**Refs:** refs_pinterest_nov18__pinterest_1071082723893917601 @ 0.58 · refs_pinterest_nov18__pinterest_1071082723893917601 @ 5.42 · refs_pinterest_nov18__pinterest_536350636897698333 @ 8.58 · refs_pinterest_nov18__pinterest_1071082723893917601 @ 2.0

## UI-012 · Nube de UIs con latigazo

●●● · a medias → `parcial: tarjetaPaso · pilaUI · ecoArma · tarjetaIG · ventanaWeb · abanicoWebs (falta la nube 3D y la cámara que salta entre tarjetas)` · sirve: todos · en 2 refs

**Qué es:** La interfaz real se desarma en una nube 3D de tarjetas a distintas profundidades; la cámara salta de una a otra con desenfoque y en cada una aparece su verbo-título; al final se aleja y se ven todas.

**Receta:** Medido (1132…/0048 @18,42–24,92): las órbitas explotan hacia cámara en ≈5 c y nace la nube (tarjetas blancas, radio ≈24 px, giro ±5°, desenfoque 0–8 px según z). Salto: ≈2–3 c de desenfoque direccional (19,75 / 20,92 / 22,08) y la tarjeta queda encuadrada al ≈80 % W; título: palabra 1 en 3 c, palabra 2 desde (+8 %, +4 %) que se alinea en 2–5 c, glow 15 px; ≈1,1 s por tarjeta. Retroceso ×0,5 con desenfoque (23,08–23,33); las tarjetas se alejan ≈−55 % en ≈24 c; luego convergen (ficha: cada una a su sitio en 15 c, 2 c de desfase).

**Juan:** le gusta: UIs reales en 3D y movimiento continuo, ninguna tarjeta plana quieta. NO copiar el fondo de manchas verde lima. Iteria: solo webs públicas; sirve para «todo en un solo lugar»

**Refs:** refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 18.5 · refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 19.75 · refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 20.83 · refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 22.08 · refs_pinterest_oct31_sl30__pinterest_627337423141930048_5506537202712129090 @ 23.33 (+3)

## UI-015 · Notificación que nace tras la cabeza

●●● · en el kit → `dwzNoti, dklLlamada, llamadaClara` · sirve: todos · en 2 refs

**Qué es:** Una notificación de vidrio nace chica detrás de la cabeza y se desliza a un lado creciendo; la llamada entrante nace en el pecho y queda hasta el final como CTA.

**Receta:** DewTz 5,33–9,0: tarjeta 75 % W × 7 % H, radio 30 px, vidrio gris 55 % + blur 20 px, avatar, nombre Bold y texto delgado; escala 0,4 → 1 + X 0 → −20 % desde detrás del mate en 6 c (ease-out); queda 3–4 s; sale fundido en 6 c. Ddkl 18,42: llamada entrante (avatar, nombre, número, colgar/contestar) 75 % × 6 % H, nace en el pecho 0,2 → 1 en 10 c (ease-out back leve) y no sale.

**Juan:** le gusta: esto es lo que Juan llama GLASS (lote 2).

**Refs:** refs_constructora_nov28__DewTzCzxR9q @ 5.33 · refs_constructora_nov28__Ddkl1qDIlCH @ 18.42

## UI-019 · Tarjeta iPhone que se pela

●●● · **POR CONSTRUIR** · sirve: todos · en 2 refs

**Qué es:** Una tarjeta blanca de producto o servicio tipo tienda de iPhone se revela en diagonal. Al irse «se pela» como una página doblada y el precio nace donde estaba.

**Receta:** Medido (De-aDOvjnqV: entra 3,29, se pela 8,54–8,875): tarjeta blanca 273×389 px (310×435 con foto), r 33–35, sombra 0 6 20 negro 12 %; nombre 27 px, precio 33 px en acento, tienda 26 px. Entrada en 8 c: máscara lineal a 45° de arriba-izquierda a abajo-derecha con borde suave del 40 % de la diagonal (contenido al 100 % en c4). Salida en 10 c: c1–c5 opacidad 1 → 0,1 con banda de brillo diagonal al 30 %; c5–c10 un triángulo blanco de 120 → 0 px (la página doblada) se va a la esquina. Desde c5 el precio (57 px, halo 6 px) nace donde estaba y vive 1 s. Va en la diagonal opuesta al texto.

**Sonido:** Tap de teclado iPhone a −8 dB bajo la voz (carrusel).

**Juan:** le gusta: tarjeticas tipo iPhone. Nada de menta en el precio

**Refs:** De-aDOvjnqV @ 3.29 · De-aDOvjnqV @ 8.54 · De-aDr9jlWG @ 12.96

## UI-028 · Dashboard vivo con contador y toggle

●●● · a medias → `parcial: panelVentas (UI oscura con KPI y gráfica de área) · appEcosistema (interruptores que el cursor prende) · adsManager. Catálogo «Dashboard vivo» ✗` · sirve: Iteria, la constructora, Vivante · en 2 refs

**Qué es:** Tarjetas de UI que se arman: un número grande cuenta hasta frenar, las barras crecen, un cursor prende un interruptor y entra un aviso de «completo».

**Receta:** Tarjetas de UI (borde de 1 px, radio 4 %). Contador black tabular de 12 % W con easeOutExpo (0→N en 30 c; los últimos saltos: 400 → 423 → 440 → 446 → 449 → 450, uno cada 2,5 c). Barras con escala Y 0→1 escalonadas cada 2 c, la última en color. Línea con dashoffset en 25 c + área al 15 %. El cursor (flecha) viaja en curva en 12 c; clic = escala 0,9 en 2 c; el toggle se prende en 3 c. Toast desde arriba (y −100 %→0) en 6 c ease-out.

**Juan:** le gusta: UI real con resultado medible. En vidrio líquido sobre COSMOS, con datos demo.

**Refs:** refs_iteria_nov__pinterest_968273988657956593 @ 8.0 · refs_iteria_nov__pinterest_968273988657956593 @ 8.75 · refs_pinterest_nov11__pinterest_1007961960381619778_5525507919722054983 @ 0.0

## UI-033 · Lienzo de nodos con su cara

●●● · en el kit → `canvasAgentes · redEco (no está la variante 536350 con la cara como nodo que se encoge a la esquina)` · sirve: Iteria, abogado · en 2 refs

**Qué es:** El proceso se reconstruye como un lienzo de nodos (tipo n8n) que la cámara recorre; los nodos se encienden con la voz, la cara del creador es un nodo más y un punto de luz viaja por los cables.

**Receta:** Medido (536350 @12,5–16,6): captura real arriba (≈85 % W, y 3–33 %); la cara en tarjeta redondeada (≈45 % W, y 42–83 %) unida por una línea fina con un punto de luz; para el nodo nuevo, la cara se encoge 45 → 35 % W y baja a la esquina en ≈8 c, y el nodo entra ≈5 c después. Ficha DbZU-dORSz0: nodos ≈6 % W; paneo x −15 % en 10 c + deriva 5 % en 18 c; cada nodo cambia de color en 1 c con la voz; burbuja con su cara (círculo 55 % W) en 1 c; pulso de 8 px con estela de 30 px por el cable en 12 c.

**Sonido:** Snare @13,82 en el corte al lienzo (13,75).

**Juan:** le gusta: UI real, es nuestro terreno. NO copiar la retícula de puntos del fondo («no dots»)

**Refs:** refs_pinterest_nov18__pinterest_536350636897698333 @ 12.5 · refs_pinterest_nov18__pinterest_536350636897698333 @ 15.33 · refs_instagram_nov22__DbZU-dORSz0 @ 13.75 · refs_instagram_nov22__DbZU-dORSz0 @ 15.75 · refs_instagram_nov22__DbZU-dORSz0 @ 67.5

## UI-040 · Despiece en capas 3D rotuladas

●●● · en el kit → `capaIso, capasAgente` · sirve: Iteria · en 2 refs

**Qué es:** El producto o el propio video se abre en losas o acetatos 3D separados, cada uno rotulado 01–05: «así funciona por dentro».

**Receta:** 5 losas isométricas separadas ≈ 9 % H, rótulos a la derecha con línea guía + número mono en el acento + título + bajada con dato. Acetatos (ref2_3d): apertura en ≈ 9 c (rotateY −24°, rotateX 8°, separación 110 px, escala 0,78), borde de acento 2 px con glow, íconos que saltan uno cada 8 c, cierre en ≈ 8 c.

**Juan:** un solo acento de color

**Refs:** motion_3d_wpp__ref1_3d @ 13.33 · motion_3d_wpp__ref2_3d @ 10.75

## UI-001 · Bolitas con ícono en barra

●●● · en el kit → `vvBolitas` · sirve: todos

**Qué es:** Lista acumulativa: una barra de vidrio claro fija en el pecho, a la que se suma una bolita de color con ícono blanco por cada servicio que se nombra, con su rótulo de dos voces debajo.

**Receta:** Medido (De2Bvn7inCV): barra 735×155 px, r 77, x 16–84 %, y 61–69 %; blanco 14 % + backdrop-blur 20 px + borde interior 1 px blanco 18 %, sin sombra; entra con fundido de 13 c sin moverse y queda fija aunque haya jump-cuts. Bolitas Ø 120, paso 140, pastel plano + ícono blanco de línea 3 px. Cada nueva nace bajo la anterior y viaja en arco a su ranura en 4 c (easeOutBack 1,4; 7,300 → 7,433). Rótulo: sans 46 px en el color de la bolita + serif 55 px blanco 85 % (+4–6 c), vive 1,0–1,9 s. Salida: todo junto, fundido de 10 c.

**Sonido:** Un tap suave por bolita (tap_01 a −16 dB; nada de «pop»).

**Juan:** le gusta: «bolitas 1, 2, 3 con íconos». vvBolitas v2 es la copia literal hecha después de que la v1 «se ve muy IA»

**Refs:** De2Bvn7inCV @ 3.3 · De2Bvn7inCV @ 7.3 · De2Bvn7inCV @ 11.33 · De2Bvn7inCV @ 15.57 · De2Bvn7inCV @ 19.57

## UI-003 · Notificación que se vuelve resultado

●●● · a medias → `parcial: notiTransforma (más corta que la ref: 10 c vs 12–13 c; falta el destello de 2–3 c y el haz desde el celular) · bannerIOS · notiLiquida` · sirve: todos

**Qué es:** Una notificación iOS de vidrio delante del pecho cambia a otra (seguidor nuevo → pago recibido) con un pellizco líquido o un destello solo sobre la tarjeta; a veces un haz de luz la une al celular real de la mano.

**Receta:** Medido (1086774953833649800): pellizco 115,67 → 116,08 ≈12–13 c: el centro se estrangula (40 tiras, alto h·(1 − 0,85·sin(πx)·p)), se pone blanco al 90 % en 3–4 c, se parte 1–2 c y abre como la nueva en 5–6 c. Destello (4,42–4,58): tarjeta a blanco 100 % + blur 10 px + resplandor 20 px por 2 c, luego blanco 80 → 50 → 30 → 0 % con el contenido nuevo (7 c en total). Tarjeta al 80 % W, rgba(30,30,34,.75), blur de fondo 20 px, radio 22 px; nace en 1 c con caída de 10 px. Check opcional (círculo 4 c, trazo 5 c, 8 rayitas 6 c). Vuelve al final (108–116 s).

**Juan:** le gusta: vidrio líquido tipo iPhone, objetos que nacen de algo real y causa → efecto en un solo objeto (transformar, no reemplazar)

**Refs:** refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 4.5 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 109.58 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 115.67 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 123.0 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 0.0 (+2)

## UI-008 · Abanico de tarjetas de listado

●●● · en el kit → `abanicoGlow` · sirve: Iteria, la constructora, la joyería, Vivante

**Qué es:** Cuatro tarjetas de propiedad (o producto) en abanico detrás de la persona: foto, píldora esmerilada, corazón, nombre de la empresa, puntos de carrusel y textura de pantalla. Giran en 3D y flotan.

**Receta:** Valores de glow.py: 4 tarjetas 210 × ≈275 px, r 22, foto a sangre, degradado negro 0,28 arriba y 0,62 abajo, píldora «Exclusive», corazón Ø 28, nombre 17 px, 4 puntos de carrusel. Cascada (x, y, yaw): (118, 560, −0,45), (222, 610, −0,40), (330, 650, −0,35), (448, 680, −0,30), relativa a la cabeza, a la altura del hombro y nunca sobre la cabeza; el borde lejano pierde 22 % de ancho. Entrada obj_in de 0,5 s (sube 40 px, blur 9 → 0) con 0,08–0,12 s entre tarjetas; flota ±10 px a 0,45 Hz y gira ±1,2°; sale con fundido de 0,3 s. Va detrás de la persona y empieza ≥0,3 s después de un corte.

**Sonido:** chime.wav a −15 dB cuando aparecen (motor de la skill).

**Juan:** le gusta: es la skill que Juan pagó y quiere ver aplicada. Solo fotos propias del cliente

**Refs:** glow:plan_example (demo v16, S1) @ 0.4 · glow:plan_example (demo v16, S4) @ 6.3

## UI-011 · Lo digital sale de la pantalla

●●● · **POR CONSTRUIR** · sirve: todos

**Qué es:** El objeto que genera la IA se despega de la ventana, rompe el marco, flota y en un corte invisible ya es el objeto físico en la mano.

**Receta:** Medido I04 @7,33–8,25: el vaso sube y sobresale por el borde superior de la ventana con desenfoque en ≈7 c (7,33–7,58); la ventana se disuelve en ≈15 c (7,58–8,17) y el vaso queda flotando. Ficha: escala 1 → 1,4 e y −20 % en 16 c (z por encima del borde); vuela a la mano en 4 c con desenfoque 25 px y el corte cae en la velocidad máxima a la toma real con el objeto en la misma posición y escala (+2 c de desenfoque de salida).

**Juan:** le gusta: «momento que rompe» y motion de verdad. Iteria: la notificación «Cita confirmada» sale del iPhone 3D y se vuelve el cliente real; joyería: el anillo sale de la pantalla y cae en la mano.

**Refs:** refs_pinterest_nov18__pinterest_1071082723893917601 @ 7.33 · refs_pinterest_nov18__pinterest_1071082723893917601 @ 8.33

## UI-016 · Miniatura sale de la fila

●●● · a medias → `parcial: tarjetaVideo · pilaUI (falta la fila desde el cuadro 0 y el relevo vertical)` · sirve: Iteria, la constructora, abogado, Vivante

**Qué es:** Desde el cuadro 0 hay una fila de 3 videos chicos sobre la cabeza; al nombrar uno, ese se despega, vuela al centro y crece mientras la toma cae a B/N; el siguiente lo releva y el anterior cae por abajo.

**Receta:** Medido (DbCUtKTR-Hu): fila de 3 tarjetas ≈30 % W (≈320 px) en y 2–14 %, corriendo desde el cuadro 0. Al nombrar (4,58): la toma cae a B/N ×0,5 con viñeta radial (bordes 70 % negro) en 1 c; la elegida interpola posición y escala ×2,3 al centro: ≈90 % del recorrido en 12 c y asienta hasta ≈20 c (ease-out cúbico), con su barra de título; su contenido va a color sobre el fondo B/N. Relevo (7,25): la siguiente crece desde su sitio en 10–12 c y la anterior sale con y → 130 % en 10 c ease-in (7,58–7,83).

**Juan:** le gusta: tarjeticas iPhone que crecen; la fila detrás de la cabeza (mate) y la elegida delante

**Refs:** refs_instagram_nov22__DbCUtKTR-Hu @ 0.0 · refs_instagram_nov22__DbCUtKTR-Hu @ 4.58 · refs_instagram_nov22__DbCUtKTR-Hu @ 7.25 · refs_instagram_nov22__DbCUtKTR-Hu @ 11.0

## UI-017 · El índice detrás de la persona

●●● · a medias → `parcial: rankingRevela (foco que baja por la lista) + persRecorte. Falta la cortina con franja de foco y la persona que se achica sobre la UI` · sirve: Iteria, la constructora, abogado, la agencia de detectives

**Qué es:** Una UI real con la lista completa (Notas) va detrás de la persona: su cabeza tapa los puntos que faltan, se achica para revelar el siguiente y un velo oscuro con una franja de luz marca el punto activo.

**Receta:** Medido (DbUOn5ExbXd): capa 0 = UI real (Notas) a pantalla completa, fija; capa 1 = persona con mate que TAPA los puntos futuros, con escala por bloque 1,00 (cabeza en y 15 %) → 0,90 → 0,80 (cabeza en y 33–40 %), por corte o en 8 c ease-in-out. Al decir «primero/segundo…»: velo negro al 50–55 % cuyo borde sube de y 100 → 0 % en 6–8 c ease-out (borde suave de 4 % H), dejando sin velo una franja de 3,5 % H sobre el punto activo; la persona queda en B/N con brillo −40 %. Dura 1,5–2,5 s y sale por corte seco.

**Sonido:** Whoosh en los reencuadres que revelan el punto siguiente (Earshot @15,41 y @40,48, con reencuadre en 40,42).

**Juan:** le gusta: UI real detrás de él con el mate. Versión vidrio: velo COSMOS al 70 % y franja con borde de vidrio.

**Refs:** refs_instagram_nov22__DbUOn5ExbXd @ 4.67 · refs_instagram_nov22__DbUOn5ExbXd @ 33.67 · refs_instagram_nov22__DbUOn5ExbXd @ 72.67 · refs_instagram_nov22__DbUOn5ExbXd @ 85.25

## UI-018 · Tarjeta de vidrio con anotaciones

●●● · en el kit → `vvNotaVidrio(g, t, o) en recetas_vivante.js: vidrio claro que sube en 19 c (easeOutExpo) y se queda, foto que respira, círculo a mano de 5 px desde las 12 en 8 c y rótulo de 35 px · usado en Vivante DuoAge v3 (4-dic, Juan las escogió)` · sirve: la constructora, abogado, Vivante, la agencia de detectives

**Qué es:** Una tarjeta de vidrio claro con una radiografía sube desde abajo y se queda fija sobre la tablet. Encima se dibujan, en la palabra exacta, tintes de color con brillo, círculos a mano, números, corchetes y flechas.

**Receta:** Medido (DfKmqvsiIbf): 885×385 px, r 24, blanco 12 % + backdrop 20 px + borde 1,5 px blanco 25 %. Sube de y 100 % a 55 % en ≈19 c con easeOutExpo (50 % del recorrido en 4 c), α 0 → 1 en 3 c, sin escala ni giro (18,70 → ≈19,30); capa fija de 71 s aunque haya jump-cuts. Anotaciones en la palabra: tinte de color al 60 % (8 c); tinte rojo con bloom ≈25 px (6 c); círculo a mano de 5 px y Ø ≈100 en 5–10 c desde las 12 en sentido horario (29,53–29,83); rótulos de 34–36 px (2–3 c); flechas curvas y corchetes |—|. Sale disuelta en 25 c.

**Juan:** le gusta: vidrio transparente. Para Vivante, el esquema facial; para el abogado, el expediente

**Refs:** DfKmqvsiIbf @ 18.7 · DfKmqvsiIbf @ 27.07 · DfKmqvsiIbf @ 29.53 · DfKmqvsiIbf @ 90.07

## UI-020 · Tablero de widgets de vidrio

●●● · a medias → `parcial: vidrioApple, vidrioLiquido, _glVidrio, anillosApple, checklistGlow (falta el tablero de 5 widgets cuya barra y anillo cierran el mismo cuadro y el brillo escalonado que barre todos los paneles)` · sirve: Iteria, la constructora, la joyería, Vivante

**Qué es:** Cinco widgets de vidrio esmerilado tipo iOS flotan alrededor de la cabeza (cifra grande, perfil, barra de progreso, anillo, portadas en abanico) y en la palabra la barra y el anillo cierran JUNTOS con un check y un brillo que barre todos los paneles. Vista previa revisada (previews/glass-widgets.jpg).

**Receta:** Vista previa revisada (glass-widgets): 5 widgets en 1080×1920 alrededor de la cabeza — cifra 300×282 en (65,301), perfil 628×120 en (387,293), barra 628×148 en (387,435), anillo 235×236 en (780,597), portadas 300×344 en (65,597), radios 38–46. Vidrio: degradado 165° blanco 0,30 → 0,07, backdrop blur 30 px, borde interior 1 px al 34 %, línea de luz arriba. Entrada por resorte (2,4 Hz, 0,52): 0,92 → 1 subiendo 40 px, desfases −0,04…+0,05 s. Golpe a 0,6 s: barra 62 → 100 % y anillo 55 → 100 % llegan el MISMO cuadro; check verde que salta, paneles +3,5 %, resplandor 8 → 32 px. Detrás de la persona donde cruzan la cabeza.

**Sonido:** glass-tick en el golpe (Mixkit 2936, punto de evento 0,005 s)

**Juan:** le gusta: vidrio líquido transparente tipo iPhone y tarjeticas iPhone; solo con datos reales del cliente

**Refs:** claude-video-effects/engine/kit/pack/glass.js · claude-video-effects/skills/glass-widgets/SKILL.md

## UI-021 · Tarjeta salta a pantalla completa

●●● · a medias → `parcial: portalDetalle · portalSL (portal detrás que crece) — catálogo §7 «Lo digital sale de la pantalla» marcado ✗` · sirve: Iteria, abogado, la agencia de detectives

**Qué es:** Un resultado vive pequeño dentro de una UI real (chat, app) y de golpe ocupa toda la pantalla sin reiniciar su animación.

**Receta:** Tarjeta radio 16 px al 60 % W dentro de la UI; su animación interna ya corre 0,5 s. Salto en 2–3 c (cubic-bezier .2,.9,.1,1): escala 0,6 → 1,0 y radio 16 → 0; la UI queda detrás y se corta. Medido en tira: pequeña a 8,42, pantalla completa a 8,50 (1 cuadro de tira = 2,5 c). Ritual repetido 7× en 28 s (comando → nace → salta). Con persona: la tarjeta salta DETRÁS de ella (mate).

**Juan:** le gusta: UI real que se vuelve todo el fondo detrás de él (iPhone 3D / WhatsApp → resultado)

**Refs:** motion_3d_wpp__ref1_3d @ 1.92 · motion_3d_wpp__ref1_3d @ 5.17 · motion_3d_wpp__ref1_3d @ 8.5 · motion_3d_wpp__ref1_3d @ 13.42

## UI-023 · Chat con la palabra resaltada

●●● · a medias → `parcial: chatPantalla (oscurece a brightness .42 y la ref ≈ .25; las viejas a .5 sin el blur de 6 px; la burbuja no nace de una línea) · chat` · sirve: todos

**Qué es:** Velo oscuro sobre la persona y encima la UI real del chat (IG o WhatsApp) que se escribe al ritmo de su voz; la palabra que dice se resalta en amarillo dentro de la burbuja, como karaoke.

**Receta:** Medido (1086774953833649800 @5,17–5,42): velo rgba(0,0,0,.70–.75) en 5–6 c con la persona tenue detrás (brillo ≈ .25). Cabecera 30 → 100 %, barra de escribir fija abajo. La burbuja nace de una línea de 1 % H: scaleY 0,25 → 1 en 3 c y baja 1 % en 2 c; la pila sube un alto de burbuja en 4 c (ease-out). Detrás de la palabra activa, caja del acento al 80 % (radio 3 px) que salta por corte con la transcripción; las viejas a opacidad .35 + blur 6 px en 4–6 c. Cada idea 2,5–5 s. Variantes: burbujas flotando sobre él con glow 15 px (17,08); persona → chat al 60 % → título grande (105 s).

**Juan:** le gusta: UI real tipo iPhone

**Refs:** refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 5.25 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 47.4 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 92.1 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 47.0 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 105.0

## UI-024 · Tutorial en iPhone con contorno

●●● · a medias → `parcial: telefono · tecladoIOS · resaltarZona · cursorClic (falta el contorno que se dibuja sobre el botón; resaltarZona cierra escuadras, no traza el contorno)` · sirve: todos

**Qué es:** La grabación real de la app dentro del iPhone 3D; un contorno del color de la marca se dibuja alrededor de cada botón que hay que tocar.

**Receta:** Medido (2925…036 @10,5–21,92): fondo negro con mancha difusa del acento (radial 60 % W, desenfoque 80 px) que deriva lenta, UNA luz desde una esquina; título de 1 línea arriba (y ≈7 %, 2–4 palabras) que cambia por frase con cruce desenfocado de 2 c. Contorno roundRect de 2–4 px dibujado por lineDashOffset en ≈5 c sobre el botón exacto; los interruptores reales se apagan; tecleo con teclas que se iluminan, ≈1 letra cada 2–3 c. iPhone ≈65 % W centrado en y ≈55 %, girado leve; ≈1 s por paso.

**Juan:** le gusta: UI real (WhatsApp) en el iPhone 3D aprobado en Iteria

**Refs:** refs_pinterest_nov11__pinterest_292593307067902036 @ 10.5 · refs_pinterest_nov11__pinterest_292593307067902036 @ 12.75 · refs_pinterest_nov11__pinterest_292593307067902036 @ 20.83 · refs_pinterest_nov11__pinterest_292593307067902036 @ 10.0

## UI-026 · Caos de UIs que cae

●●● · a medias → `parcial: caosOrden (más lenta que la ref: la caída dura 12 c vs ≈5 c; los avisos llueven desde arriba y en la ref entran por la derecha)` · sirve: todos

**Qué es:** Primero el dolor: íconos 3D de archivos y notificaciones reales de clientes inundan la pantalla en profundidad; luego todo cae a una pila y aparece el orden.

**Receta:** Medido 0048 @4,17–8,25: íconos XLS/Sheets 3D (8–12 % W, con grosor y sombra) y notificaciones (≈70 % W, inclinadas ≈−8°, nacen como barra o mancha gris desenfocada y quedan nítidas en 2–5 c) entran desde la derecha, una cada 2–3 c (5,25–8,0); 3 profundidades, la de adelante más rápida y desenfocada; mitad detrás del mate y mitad delante. Caída con estela vertical en ≈5 c (8,08–8,25; la ficha decía 12 c) hasta una colina con rebote ≈3 %. Después, la UI real ordenada flota alrededor de cada beneficio.

**Juan:** le gusta: el problema como caos de UIs reales. NO copiar los emojis 3D (29 s) ni el dinero con alas

**Refs:** refs_pinterest_oct31_sl30__pinterest_627337423141930048_5506537202712129090 @ 5.25 · refs_pinterest_oct31_sl30__pinterest_627337423141930048_5506537202712129090 @ 8.25 · refs_pinterest_nov11__pinterest_1132373900083525385_5506537202712129090 @ 5.5

## UI-032 · Tarjetas de costo en rejilla

●●● · a medias → `parcial: pilaTarjetas (las tarjetas caen desde arriba con rebote y en la ref nacen de una raya en 3 + 4 c; sin el colapso final)` · sirve: todos

**Qué es:** Sobre una lámina limpia (crema con luz cálida) nace una tarjeta por rol con su cifra, luego otra al lado y otra abajo, hasta una rejilla 2×2 que «pesa»; remata con el total.

**Receta:** Medido (984…842 @11,17–16,08): cada tarjeta nace como raya (ancho 0 → 100 % en 3 c) y luego el alto de 6 px → 100 % en 4 c; la cifra llega 3–4 c después (14,25 raya → 14,42 tarjeta → 14,58 precio); la anterior se corre a un lado en 6 c; orden 1 → 2 al lado → 3 abajo (15,33) → 4 (16,08); la primera vive sola ≈1,2 s; todo se aleja ×0,8 en 12 c. Tarjetas blancas 3:4 ≈30 % W, borde durazno fino, ícono de línea negro, cargo y cifra en serif; rejilla al ≈65 % W. Remate: total con odómetro, o colapsar todo en UNA tarjeta del cliente.

**Refs:** refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 11.17 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 14.25 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 15.33 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 16.08 · refs_pinterest_nov11__pinterest_984106956079596842_5435428716807239128 @ 14.0

## UI-037 · Captura real con píldora y flecha

●●● · a medias → `parcial: marcaMano (flecha) + appIG / adsManager (capturas) — falta la pieza que junte tarjeta + píldora + flecha (tarjetaPrueba)` · sirve: todos

**Qué es:** Modo explicación: una captura real (estadística, reel, post) en tarjeta con borde de acento junto a la cabeza, una píldora con la idea y una flecha a mano que la señala.

**Receta:** Tarjeta con borde del acento 2–3 px y esquinas redondeadas, ≈32 % W, arriba-izquierda (x 10–38 %, y 22–50 %), sin tapar la cara; entra y −4 % → 0 en 5 c con desenfoque vertical 4 → 0. c6: raya de 1 px → píldora con desenfoque 4 → 2 → 0 (3 c), texto negro sobre acento. c9–c15: flecha a mano trim 0 → 100 % en 6 c ease-in-out apuntando a la tarjeta. Vive 3–4 s y se la lleva el corte al plano abierto. Marco fijo: «?» dibujados a mano a los lados de la cabeza.

**Juan:** le gusta: la prueba es UI real, no texto

**Refs:** refs_pinterest_nov11__pinterest_977281187918008765 @ 5.0 · refs_pinterest_nov11__pinterest_977281187918008765 @ 20.0 · refs_pinterest_nov11__pinterest_977281187918008765 @ 44.0

## UI-052 · Abanico de celulares desde el centro

●● · a medias → `parcial: abanicoGlow · abanicoWebs · broteSL · telefono (falta el abanico que gira desde detrás del iPhone central y el muro inclinado de miniaturas: catálogo ✗)` · sirve: todos · en 2 refs

**Qué es:** Un iPhone con un anuncio o reel real al centro y varias pantallas que se abren en abanico desde detrás; puede rematar con un muro de miniaturas inclinado que sube en diagonal.

**Receta:** Visto (1008454541576181955 @3,17): 4 pantallas detrás del iPhone central giran ±15–25° desde el centro en ≈8 c y quedan en abanico; regla de medición fina en los bordes y objetos desenfocados en las esquinas. Ficha ref1_3d: el iPhone entra desde la derecha borroso (16,92) → nítido (17,00) en 2–3 c, deja una copia fantasma que se desliza con desenfoque y a 17,83 se abre un abanico de 7 celulares con giro ±20°, el central al frente; luego un muro de miniaturas a −20° sube desde abajo-derecha en diagonal (19,17–19,67) con el titular a la izquierda.

**Juan:** le gusta: tarjeticas iPhone que se abren, muchas a la vez con profundidad

**Refs:** refs_iteria_nov__pinterest_1008454541576181955_5484276330843412164 @ 3.17 · motion_3d_wpp__ref1_3d @ 16.92 · motion_3d_wpp__ref1_3d @ 17.83 · motion_3d_wpp__ref1_3d @ 19.17

## UI-055 · El dolor que se acumula

●● · en el kit → `dwzBurbujas · lluviaPreguntas · tarjetaApp · capsulasIcono` · sirve: todos · en 2 refs

**Qué es:** Al enumerar problemas aparece una pieza por cada uno (tarjeta con ícono, casilla o burbuja de mensaje sin respuesta) alrededor de la persona, sin taparle la cara; salen todas juntas.

**Receta:** Medido (Ddewmw8PGtf @9,6–14,30): tarjeta 190×190 px, r 28, negro 45 % + borde de acento discontinuo de 2 px, ícono blanco; la 1.ª sube de y 29 a 22 % en 8 c easeOut (fundido 3 c) y deriva 1 %/s; cada nueva nace +115 px a la derecha y 8 % más abajo, solapada 20 % y girada ±3°, una por palabra cada 1,0 s; etiqueta en MAYÚS con fundido de 3 c; salen juntas con fundido + subida de 3 % en 11 c. Ficha DewTz 27,25: 6 burbujas 18 % W, gris oscuro 70 %, rotación ±10°, una cada 3 c con 0,8 → 1; salen juntas en 3 c.

**Sonido:** click_01 a −14 dB por tarjeta (diseñadora: «icon or tile»)

**Juan:** odia: íconos baratos; los íconos 3D tipo arcilla rozan lo que odia: van objetos reales o en vidrio. NO copiar el «$» dibujado ni el borde punteado amarillo de Ddewmw

**Refs:** Ddewmw8PGtf @ 9.6 · Ddewmw8PGtf @ 10.17 · Ddewmw8PGtf @ 41.47 · refs_constructora_nov28__DewTzCzxR9q @ 27.25 · refs_constructora_nov28__Ddewmw8PGtf @ 9.58

## UI-065 · Clic de cursor con respuesta

●● · a medias → `parcial: cursorClic (trae onda blanca; la ref ilumina el objetivo sin onda) · perfilSeguir · comentarioVidrio · capsulaComentario` · sirve: todos · en 2 refs

**Qué es:** El cursor llega, se detiene, presiona rápido y el objetivo (botón, comentario, avatar) responde un cuadro después iluminándose o cambiando de estado, sin anillo ni destello blanco.

**Receta:** El cursor se estaciona antes de actuar; entra 2–5× más grande con el 60 % del viaje en el primer paso y se arrastra 0,5–0,9 s. Presión: cursor a 0,71–0,9 en 2 c; botón a 0,76–0,80 en ≈0,2 s; soltar más lento (≈0,32 s) o rebote a 1,055; el objetivo reacciona 0–1 c después y se ILUMINA (ej. #4C4DF5 → #7FA7F5); pulso total 23 c. Ficha 1006273 @8,0: la burbuja de comentario entra desde x +40 % en 10 c, texto a ≈25 car/s, cursor en curva de 15 c, pulsa 1 → 0,85 → 1 en 4 c; nuevo estado = relleno de color + brillo de 20 px en 2 c. En celular, toque de dedo.

**Sonido:** clic seco de una capa en el cuadro de la presión (−6 a −10 dB)

**Refs:** motionmaxxing/references/motion.md · motionmaxxing/references/ui-demo.md · refs_iteria_nov__pinterest_1006273110516064525_5509441275092346195 @ 8.0

## UI-068 · Caja de selección tipo Figma

●● · en el kit → `seleccionPalabra` · sirve: todos · en 2 refs

**Qué es:** Una caja de selección con tiradores en las esquinas se abre y dentro se escribe una palabra; la palabra variable rota («¿Eres un [___]?»: Freelancer → Solopreneur → Creator).

**Receta:** Medido (DfjAaBFMh72 @0,267): contorno de 2 px en color + 4 tiradores de 8×8 px; el ancho pasa de 20 a 300 px en 5 c; texto de 40 px a 1 letra cada 1,3 c (12 letras en 16 c); tres puntos de «escribiendo…» de Ø 22 con resplandor de 10 px en 2 c; sale con el corte (1,467). Ficha 0048 @0,83–3,42: relleno al 70 % con 2 barras de 2 px (tiradores), alto 1,3× la letra; el ancho se ajusta en 5 c; borra 1 letra/c y escribe 1 letra cada 2 c; ≈0,7 s por palabra; la línea panea ≈30 % a la izquierda en 2,5 s.

**Sonido:** typing_phone mientras escribe

**Juan:** Gancho para nichos: «¿Tienes una [clínica / inmobiliaria / tienda]?», «¿Buscas [apto / casa / lote] en Neiva?»

**Refs:** DfjAaBFMh72 @ 0.267 · refs_pinterest_oct31_sl30__pinterest_627337423141930048_5506537202712129090 @ 0.83

## UI-075 · Web inclinada con profundidad de campo

●● · a medias → `parcial: carta3D, quadV, quadH (falta el desenfoque por bandas)` · sirve: todos · en 2 refs

**Qué es:** La captura plana de la web se inclina en perspectiva con bordes desenfocados; un cursor sube al botón y un corte acerca ×2,5.

**Receta:** Rotación rotX ≈25°, rotZ ≈−10° (en 3 c o por corte); desenfoque por bandas: 0 px en el plano de foco y 10 px en los extremos; cursor 3D sube en 0,6 s; corte a ×2,5 del botón con el mismo ángulo; de ahí la lente (portal circular). Variante rasante sobre una UI rotada −20° mientras la línea del gráfico se dibuja (841668584 @19,83).

**Refs:** refs_pinterest_nov11__pinterest_1102185708842189206 @ 18.83 · refs_pinterest_nov11__pinterest_1102185708842189206 @ 20.58 · refs_pinterest_nov11__pinterest_1102185708841668584 @ 19.83

## UI-083 · La IA está generando

●● · **POR CONSTRUIR** · sirve: Iteria · en 2 refs

**Qué es:** Texto cifrado que se resuelve dentro de la burbuja y un recuadro gris de carga que da paso a la imagen generada.

**Receta:** Por carácter: glifo aleatorio que cambia cada 2 c con desenfoque 3 px; se resuelve de izquierda a derecha a 1 carácter/c; luego borde de selección 2 px y checks que se dibujan en 5 c (uno cada 2 s). Placeholder medido (23,67–24,42 s): rect #2A2A2A ≈ 0,75 s con una banda clara que barre cada 0,6 s; la imagen entra con fundido de 2–3 c (24,50).

**Refs:** refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 68.75 · refs_pinterest_nov11__pinterest_292593307067902036 @ 23.67

## UI-085 · Cursor que arrastra un valor

●● · a medias → `parcial: cursorClic, _cursor113 (falta la caja arrastrada y el campo numérico)` · sirve: Iteria · en 2 refs

**Qué es:** Un cursor de macOS agarra una caja de selección y la mueve, o arrastra un campo numérico y el número baja en vivo.

**Receta:** Ficha 9584 @28,00–32,50: caja de 1 px azul con 4 tiradores de 4 px; cursor y caja se mueven juntos en 25 c (ease-out cúbico), el cursor llega 2 c antes; el número va 0 → −50 en 12 c con saltos visibles. Ficha 0030 @11,17: cursor de mano entra en 8 c y hace clic (1 → 0,9 → 1 en 4 c).

**Juan:** En celular: toque de dedo, nunca flecha de Mac (crítico 30-nov).

**Refs:** refs_pinterest_nov18__pinterest_958422364469848570 @ 28.0 · refs_pinterest_nov18__pinterest_958422364469848570 @ 30.92 · refs_pinterest_oct31_sl30__pinterest_627337423141930030_5464341278288308794 @ 11.17

## UI-042 · Tarjeta que gira y cambia

●● · en el kit → `tarjetaGira, vvGiraAD` · sirve: todos

**Qué es:** Un panel gira en Y como una puerta y, al pasar de canto, cambia de contenido.

**Receta:** Ficha I16 @0,00–3,33: rotY −35° → +35° en 15 c (ease-in-out) con quadV; al mínimo de ancho visible se cambia la textura con desenfoque de movimiento de 20 px durante 2 c; borde 1 px y reflejo de vidrio al 10 %. Cambio cada ≈0,5–1,3 s.

**Juan:** le gusta: tarjetas que giran (aprobada en Vivante v4).

**Refs:** refs_pinterest_nov18__pinterest_536350636897698333 @ 0.5 · refs_pinterest_nov18__pinterest_536350636897698333 @ 1.5 · refs_pinterest_nov18__pinterest_536350636897698333 @ 2.83

## UI-043 · Tarjeta 3D extruida que gira

●● · a medias → `parcial: carta3D (rota en X/Y/Z con perspectiva) / tarjetaGira: falta el grosor extruido` · sirve: todos

**Qué es:** Una tarjeta gruesa, con canto 3D visible, gira sobre su eje horizontal: aparece de canto (solo se ve el grosor) y queda de frente, con avatar y texto.

**Receta:** 640×130 px, 30 px de grosor, r 12, color de marca con el canto más claro; avatar de Ø 60 + texto Bold de 35 px. Gira sobre X de canto a frente en 5 c (25,67–25,83). Vive 1,3 s y sale hacia abajo, fuera de cuadro, en 6 c.

**Juan:** le gusta: tarjetas que giran y 3D. El oliva de la ref se cambia por el color del cliente

**Refs:** DfjAaBFMh72 @ 25.67

## UI-044 · Píldora «hablando» de vidrio oscuro

●● · en el kit → `pildoraHablando` · sirve: todos

**Qué es:** Una píldora de vidrio oscuro junto a la persona con su avatar, su nombre, una onda de sonido y un botón de micrófono, mientras se presenta.

**Receta:** Glow demo S1 (0,3–1,55 s): caja 740×120 px, r 60, en x 170, y ≈1360. Vidrio oscuro DG: fondo desenfocado 18 px ×0,62 dentro de la forma + degradado 160° de rgba(30,36,52,.62) a rgba(10,12,20,.55) + borde 1 px blanco 18 % + brillo interior 1 px al 22 % + sombra 0 24 50 negro 45 %. Avatar Ø 92 con borde de 3 px; etiqueta 24 px gris #9aa4ba + nombre 36 px; onda de 12 barras de 5 px (alto 12–44 px) en degradado; botón de micrófono Ø 84 con resplandor 24 px. Entra con obj_in de 0,35 s (sube 40 px, blur 9 → 0) y sale con fundido de 0,2 s; en las palabras de presentación, al lado de la persona y nunca sobre la cara.

**Sonido:** click_tone a −14 dB (motor); la diseñadora pone camera_shutter_03 a −10 dB para las píldoras.

**Juan:** le gusta: vidrio tipo iPhone

**Refs:** glow:plan_example (demo v16, S1) @ 0.3

## UI-045 · Encuesta iPhone que se teclea

●● · en el kit → `vvEncuesta` · sirve: todos

**Qué es:** Una encuesta tipo iOS nace de una raya, sus opciones caen desde detrás de la cabecera y la respuesta se escribe letra a letra mientras el círculo se rellena.

**Receta:** Medido (DfjAaBFMh72): la cabecera nace como raya de 60 px en (x 50 %, y 55 %) y se abre al 77 % del ancho (≈830×50, r 10) en 6 c. La opción 1 (blanca) cae desde detrás (10,47) y crece del 20 al 50 % de ancho (≈520×65, r 12) en 4 c; la opción 2 a 10,70; la cabecera se encoge al 55 % (10,67). A 11,77 el círculo (24 px) se rellena en 2 c y la respuesta se escribe a 1 letra por cuadro con la caja ensanchándose; al activarse la 2.ª, la 1.ª se encoge a 0,8. Sale bajando 8 %, con corte.

**Sonido:** typing_phone por letra, solo mientras se escribe (regla de la diseñadora).

**Juan:** le gusta: tarjetica tipo iPhone + sonido de teclado

**Refs:** DfjAaBFMh72 @ 10.3 · DfjAaBFMh72 @ 11.77

## UI-046 · Ventana de app tras la cabeza

●● · en el kit → `ventanaAgente · ventanaLienzo · ventanaWeb · personaEncima (el cambio de contenido con la voz se arma en la escena)` · sirve: Iteria, abogado, la joyería, Vivante

**Qué es:** Un panel de software real (ventana de macOS) aparece detrás de la persona, sobre la pared del tercio superior, y su contenido cambia con lo que dice.

**Receta:** Ficha ref2_3d @45,25–50,3: ventana radio 14 px, sombra 0 30 px 60 px al 40 %, ancho 80 % W, centro en y ≈22 %; entra escala 0,85–0,95 → 1 + opacidad en 5–8 c (ease-out); capas: fondo → ventana → persona (la cabeza la tapa por abajo). Contenido nuevo cada 1–1,5 s (pestaña activa 47,3; tarjeta tipo terminal 48,6; miniatura de celular 50,3).

**Juan:** le gusta: UI real integrada con el mate (detrás de él)

**Refs:** motion_3d_wpp__ref2_3d @ 45.42 · motion_3d_wpp__ref2_3d @ 48.6 · motion_3d_wpp__ref2_3d @ 45.25

## UI-047 · Perfil de Instagram en la pared

●● · a medias → `parcial: perfilSeguir, fotoDetras (falta la página completa detrás con la rejilla que salta y la sombra de la persona)` · sirve: Iteria, la constructora, la joyería, Vivante

**Qué es:** La página de perfil real del cliente (nombre, bio, rejilla de 9 reels) está en la pared DETRÁS de la cabeza, las celdas saltan una a una, y bajo la barbilla una ficha de vidrio con el botón Seguir que se pulsa. Vista previa revisada (previews/profile-wall.jpg).

**Receta:** Vista previa revisada (profile-wall): página 960×1644 r46 en (60,240), fondo #0c0c0d, en la capa de atrás. Rejilla 3×3 de 318×424 desde y=366; las 9 celdas saltan entre 0,25 y 0,80 s (≈2 c entre una y otra): escala 0,5 → 1 con back(1,7) en 0,24 s, brillo 1,45 → 1. Paralaje: deriva x −14 → +14 px, rotY −1,6° → +1,6° (perspectiva 2200), escala 1 → 1,014. Sombra de la persona en la pared (34 %, 26 px). Ficha de vidrio oscuro 724×112 bajo la barbilla, entra 0,93 → 1 en 0,26 s. Botón: se hunde a 0,92 los 2 c antes del toque, se estira a «Siguiendo» en 0,2 s, onda de 160 px en 0,4 s.

**Sonido:** tile-pop solo en la primera celda (Mixkit 731) y tap en el toque (Mixkit 1120)

**Juan:** le gusta: UI real detrás de la persona con el mate; solo con el perfil REAL del cliente

**Refs:** claude-video-effects/engine/kit/pack/cutshot.js · claude-video-effects/skills/profile-wall/SKILL.md

## UI-048 · Bolitas numeradas gigantes arriba

●● · a medias → `parcial: vvBolitas (es la barra, no los 3 círculos grandes) / pildoraTipos (número que rueda): falta el borde discontinuo y el número tipo rodillo` · sirve: todos

**Qué es:** Tres círculos grandes con borde discontinuo y el número 1-2-3 que entran escalonados arriba de la cabeza. Después cada número baja al pecho junto a su concepto.

**Receta:** Medido (Ddewmw8PGtf @2,27–3,77): 3 círculos de Ø 240 px separados 300 px, en x 21/49/76 % e y 17 %; relleno negro 50 % (Vivante: beige #EADBC8 al 35 % + backdrop 16 px); borde discontinuo de 3 px (rayas 10, huecos 6) en el acento; número de ≈170 px. Desfase 2–3 c (2,27 / 2,33 / 2,43); cada círculo con fundido de 4 c y su número con desenfoque vertical tipo rodillo y escala 0,9 → 1. El grupo deriva −4 % en x durante 1,2 s y sale con fundido de 4 c tras un golpe de zoom. Luego cada número baja al pecho (0,8 → 1 en 3 c) y su palabra llega 1–2 s después (desenfoque 8 → 0 en 4 c).

**Sonido:** Tap de iPhone por bolita (propuesta del estudio).

**Juan:** le gusta (bolitas 1-2-3). Ojo: NO copiar el número en Poppins Black Italic con sombreado, que se ve de plantilla; va la letra del cliente

**Refs:** Ddewmw8PGtf @ 2.27 · Ddewmw8PGtf @ 3.77

## UI-049 · Chips de pasos pegados al fondo

●● · en el kit → `vvChip + enPlano` · sirve: todos

**Qué es:** Tres chips pastel con ícono (Valoración, Planificación, Procedimiento) aparecen alrededor de la cabeza, uno por palabra, pegados a la pared, de modo que se mueven con la cámara.

**Receta:** Medido (Df3CRfUCmc0 @14,6–17,87): píldora 330×85 px de radio completo; ícono + sans de 40 px en el tono oscuro de su pastel (lila #EBD4F7 / #9B52D3, celeste #D2E8F8 / #3B8FD8, amarillo #F2F5B5 / #8A9A1E). Golpe de 1 c en la palabra (14,567 nada → 14,600 completo, sin escala). Alrededor de la cabeza: arriba a la derecha en y 21 %, hombro izquierdo en y 60 %, pecho en y 72 %; separación de 1,2 s y 0,8 s. Anclados a la pared: escalan y se mueven con la cámara. Salen los 3 juntos con fundido de 10 c.

**Juan:** aparecer en 1 c sin viaje choca con la regla Glow («todo llega con viaje»); está pendiente que Juan decida para Vivante. Nada de menta

**Refs:** Df3CRfUCmc0 @ 14.6 · Df3CRfUCmc0 @ 15.83 · Df3CRfUCmc0 @ 16.67

## UI-050 · Placas «Visto» y «Comprado»

●● · **POR CONSTRUIR** · sirve: todos

**Qué es:** Dos placas de vidrio oscuro junto a la persona: un ojo con «Visto» y un check con «Comprado», con el nombre de la empresa debajo.

**Receta:** 2 placas de 330×90 px, r 26, en vidrio oscuro DG, en x 640, y 1010 y 1115 (paso de 105 px). Círculo de Ø 62: ojo sobre blanco 14 %, o check con degradado de marca y resplandor de 18 px. Título de 30 px + sub de 18 px en gris («empresa · ahora»). Entran con obj_in de 0,35 s a 0,95 y 1,20 (0,25 s de desfase) y salen juntas con fundido de 0,2 s a 1,55, mientras la persona dice su nombre.

**Sonido:** click_tone a −14 dB por placa (motor).

**Juan:** le gusta: vidrio oscuro tipo iPhone

**Refs:** glow:plan_example (demo v16, S1) @ 0.95

## UI-051 · Lista de vidrio con cámara macro

●● · a medias → `parcial: listaVidrio3D (las filas llegan desde cámara; falta la cámara que arranca en macro del título y retrocede ×3 → ×1)` · sirve: todos

**Qué es:** Empieza pegada al título de una tarjeta de vidrio en ángulo; la cámara se aleja y gira mientras cada fila vuela desde la cámara, grande y desenfocada, y encaja.

**Receta:** Ficha 937452478677995384: perspectiva 1400 px; tarjeta rotateY −14°, rotateX 6°; cámara ×1,8–3 → ×1 con rotZ −9…−10° → −3° en 70–75 c (expo-out), ancla (30 %, 30 %): el cuadro 0 es un macro del título. Fila i entra en c(8 + 15·i) (una cada 13–15 c): translateY +35 % H (o +40 % del alto de la tarjeta) → 0, translateZ +200–420 → 0 px (≈1,4–1,5× y 6 px de desenfoque), rotZ −5° o rotX 15° → 0; posición en 12 c, escala en 20 c, cubic-bezier(0.16,1,0.3,1). Vidrio: blanco 30–55 %, backdrop 20–24 px saturate 140 %, borde 1–1,5 px blanco 70–80 %, radio 5 %, banda de brillo a −20°.

**Juan:** le gusta: vidrio tipo iPhone

**Refs:** refs_pinterest_nov11__pinterest_937452478677995384 @ 0.0

## UI-053 · Notificación con cámara que lee

●● · a medias → `parcial: bannerIOS, notiApple, notiLiquida, pintarNotis, appBloqueo (falta el empuje de cámara que la hace legible)` · sirve: Iteria, abogado, Vivante, la agencia de detectives

**Qué es:** La notificación aparece dura fuera del recorte de la pantalla y sube con desaceleración empujando a las demás; luego la cámara empuja recto hasta que la notificación llena el 62 % del ancho para poder leerla.

**Receta:** Llegada: aparición dura (sin rampa de opacidad) + recorrido softLand de ≈14 c con estela vertical corta; hacia arriba (pantalla de bloqueo, la nueva al final) o abajo (banner). Macro: empuje recto de ≈28 c (curva glide) que deja la notificación al centro llenando el 62 % del ancho; la legibilidad viene de la cámara (texto ≈0,045 H), nunca de agrandar la letra. Dispositivo en contexto: 45–65 % del alto; ícono superelipse de 38 pt. Nunca 'filter' en un padre (mata el desenfoque de fondo). Una captura real gana siempre a una reconstrucción.

**Sonido:** notificación de vidrio corta (−12 a −16 dB)

**Juan:** le gusta: notificación Apple de vidrio claro

**Refs:** motionmaxxing/runtime/README.md · motionmaxxing/runtime/native-ui/native-ui.js · motionmaxxing/references/ui-demo.md

## UI-054 · Vidrio oscuro con borde iridiscente

●● · en el kit → `icoVidrio` · sirve: todos

**Qué es:** Íconos y tarjetas tipo squircle de vidrio negro translúcido con borde de luz que cambia de color y brillo interior arriba.

**Receta:** Rectángulo redondeado (radio 22 % del lado) relleno #0A0A1A al 85 %; borde de 1,5–2 px con degradado cónico de 3 paradas; resplandor exterior del color dominante 12 px al 50 %; reflejo superior blanco 12 %→0 en el 30 % de arriba; glifo con degradado propio.

**Juan:** le gusta: vidrio tipo iPhone que se ve imponente

**Refs:** refs_pinterest_nov11__pinterest_704250460527826875_5510905283144136278 @ 0.5 · refs_pinterest_nov11__pinterest_704250460527826875_5510905283144136278 @ 2.0

## UI-056 · Tarjeta impresa desde barra de luz

●● · en el kit → `resenaLuz (trae tJuicio para el juicio por color)` · sirve: todos

**Qué es:** Una barra de luz blanca en el pecho se abre en una tarjeta de comentario o reseña; nacen tres en cascada, se juzgan por color y la pila se aparca detrás de la cabeza.

**Receta:** Ficha 579 @35,75: barra 80 % W × 1 % H con glow 40 (destello blanco de 2 c) que se abre en tarjeta oscura en ≈4–8 c; cascada de 3 (+8 % x, +4 % y, −3 % de escala cada una); juicio: tinte rojo 0,5 s → verde en 8 c; aparcar: la pila a 0,5 de escala DETRÁS de la cabeza (y ≈27 %) como contexto.

**Refs:** refs_pinterest_nov18__pinterest_579627414589640807 @ 35.75

## UI-057 · Calendario real que se llena

●● · a medias → `parcial: vvCalendario (iPhone que pasa la hoja) · uipCalendario. Falta la rejilla horaria con bloques que crecen` · sirve: Iteria, abogado, Vivante, la agencia de detectives

**Qué es:** Un calendario oscuro real entra a pantalla completa; cada bloque crece hacia abajo y le cae su etiqueta. Más tarde vuelve sobre el pecho y la etiqueta cambia de palabra.

**Receta:** Medido (DbPSI_jRI_y): respiro con fondo #121214 vacío 14 c. La UI (≈50 % W) entra desde la derecha en 10 c ease-out y deriva 5 % en 18 c. Cada bloque (≈9 % H) se revela con máscara de alto 0 → 100 % en 8 c; su etiqueta condensada blanca entra 12–15 c después por fantasma en 4 c; brillo del color del bloque de 10 px al 50 %; un bloque cada ≈2,5 s. Reprise (39,6 s): el MISMO calendario sube de y +100 → 62 % en 6 c delante del torso con degradado negro desde abajo; los bloques sobrantes se van en 4 c y la etiqueta muta con un glitch de 2 c.

**Sonido:** Whoosh @47,51 cuando la UI desaparece por corte (47,50).

**Refs:** refs_instagram_nov22__DbPSI_jRI_y @ 24.75 · refs_instagram_nov22__DbPSI_jRI_y @ 29.67 · refs_instagram_nov22__DbPSI_jRI_y @ 39.58 · refs_instagram_nov22__DbPSI_jRI_y @ 41.33

## UI-058 · Botón que dispara opciones

●● · a medias → `parcial: broteSL, abanicoGlow (falta el descarte en rojo y el colapso a la elegida)` · sirve: Iteria

**Qué es:** Se pulsa «GENERATE» y brotan 4 tarjetas 3D en rejilla; las malas se tiñen de rojo y se juntan en la elegida.

**Receta:** Medido I16 @18,00–20,75: botón píldora ≈60 % W se encoge 1 → ≈0,8 en ≈5 c con un cursor de luz (punto amarillo, brillo 12 px); 4 tarjetas de vidrio nacen a ≈0,2 y vuelan a rejilla 2×2 con giro en Y en ≈12 c (18,25–18,75), 1 c de desfase; descarte: tinte rojo en ≈3 c (19,58–19,67) y convergen al centro en ≈7 c (19,75–19,92); la elegida queda girada ≈20° en Y y le llegan las letras «THE BEST ONE» en ≈7 c; sale con velo gris al 60 % de 3 c (20,75).

**Juan:** le gusta: tarjetas que giran y vidrio. Para «el agente redacta 4 respuestas / 4 anuncios»: con piezas reales.

**Refs:** refs_pinterest_nov18__pinterest_536350636897698333 @ 17.92 · refs_pinterest_nov18__pinterest_536350636897698333 @ 19.58

## UI-059 · El ✓ que barre las X

●● · a medias → `parcial: checklistGlow, antesDespuesSL (falta el ✓ que empuja las X)` · sirve: todos

**Qué es:** Pastillas de vidrio oscuro con una X roja («sin visitas», «sin open house») se apilan y un ✓ 3D grande entra girando y las echa del cuadro.

**Receta:** Medido 1597 @19,42–22,33: pastilla ≈50 % W, radio 50 %, negro al 40 % + desenfoque de fondo; entra desde x +10 % desenfocada en ≈5 c; la 2.ª ≈18 c después. El ✓ (≈18 % W, verde con bisel) entra desde la izquierda girando ≈−20° → 0 en ≈7 c (21,25–21,58); en el contacto las pastillas salen a la derecha en 3–5 c. El ✓ se queda ≈0,6 s y una fuga de luz cálida quema a blanco (22,17–22,33).

**Juan:** le gusta: cápsulas de vidrio. Colores de cada cliente (✓ NEURAL en Iteria, coral en SL, oro en abogado); nunca el verde chillón de la ref.

**Refs:** refs_pinterest_oct31_sl30__pinterest_627337423141931597_5513848361180011755 @ 19.42 · refs_pinterest_oct31_sl30__pinterest_627337423141931597_5513848361180011755 @ 21.25

## UI-060 · Tarjeta que se enciende en rojo

●● · a medias → `parcial: dfiFicha (ficha de vidrio con contador); falta el color que se interpola con la cifra` · sirve: la constructora, abogado, la agencia de detectives

**Qué es:** Una tarjeta de vidrio con calendario arriba de la cabeza: la cifra sube sin parar y la tarjeta pasa de vidrio blanco a rojo encendido.

**Receta:** DfIP1 33,58–37,75: entra con una salpicadura del color del ícono en 3 c; la cifra sube lineal 1.148 → 3.967 en 4 s (≈ 120 c); el fondo se interpola con la cifra de rgba(255,255,255,.18) a #E0243A al 85 % + brillo rojo 0 → 18 px; sale en el destello blanco.

**Juan:** Juan lo marcó (lote 2, «tarjeta roja de neón con calendario»). SL: en positivo (valorización) o el arriendo pagado subiendo en rojo.

**Refs:** refs_constructora_nov28__DfIP1uKu9xO @ 33.58

## UI-061 · Teléfono 3D con el «antes»

●● · en el kit → `telefono` · sirve: todos

**Qué es:** Un teléfono girado en perspectiva al lado de la cabeza muestra el problema literal mientras el fondo barre.

**Receta:** DdcobP 4,5–5,58: captura en marco de teléfono 35 % W, rotZ −12°, perspectiva Y 15°; entra con desenfoque + 0,9 → 1 en 5 c mientras el fondo hace un barrido con desenfoque de movimiento; sale con estrías verticales en 3 c.

**Juan:** Juan marcó en el lote 3 la tarjeta inclinada en 3D con desenfoque radial (✗ en el catálogo). Usar el iPhone 3D del kit.

**Refs:** refs_constructora_nov28__DdcobPXoVMY @ 4.5

## UI-062 · Pantallas de vidrio sobre la cabeza

●● · a medias → `parcial: vidrioLiquido, tarjetaVideo, iconoSobreCabeza` · sirve: Iteria, la agencia de detectives

**Qué es:** Tres o cuatro pantallas de celular de vidrio, inclinadas y brillantes, flotan cerca del techo sobre la persona.

**Receta:** Capturas reales en vidrio con perspectiva, brillo aditivo y deriva lenta; palabra detrás de la cabeza en el mismo plano.

**Juan:** le gusta el vidrio tipo iPhone

**Refs:** refs_pinterest_nov18__pinterest_680113981252587096 @ 0.5

## UI-063 · Miniaturas flotando detrás del hablante

●● · en el kit → `tarjetaVideo, broteSL, abanicoGlow` · sirve: Iteria

**Qué es:** Tarjetas de miniaturas de reels flotan detrás y a los lados de la persona junto con palabras gigantes.

**Receta:** Tarjetas a los lados de la cabeza detrás del mate, deriva lenta; cambian con cada frase.

**Refs:** refs_pinterest_nov18__pinterest_1097963584203236999 @ 1.0

## UI-064 · Logo real sobre la cabeza

●● · en el kit → `iconoSobreCabeza (Dax4M2AR2nB 0:00–0:16)` · sirve: Iteria

**Qué es:** El logo real de la herramienta de la que habla flota justo encima de su cabeza con su nombre chico debajo; cambia por corte cuando cambia de tema.

**Receta:** Logo PNG real ≈14 % W (≈150 px), centrado sobre la cabeza, y ≈5–9 %, etiqueta 18 px debajo. Entra y sale por corte, sin animación; quieto aunque él se mueva. Cambia en el mismo corte en que se actualiza el contador.

**Juan:** mejor en vidrio líquido y DETRÁS de la cabeza (el pelo tapa el borde); logos reales, nunca dibujados

**Refs:** refs_instagram_nov22__Dax4M2AR2nB @ 2.17 · refs_instagram_nov22__Dax4M2AR2nB @ 36.0 · refs_instagram_nov22__Dax4M2AR2nB @ 44.25

## UI-066 · Interruptor que cambia la toma

●● · a medias → `parcial: appEcosistema (interruptor iOS + cursor), cursorClic` · sirve: todos

**Qué es:** Aparece un interruptor con un cursor; al hacer clic la toma entera se ilumina (o cambia de estado) y el interruptor cambia de color.

**Receta:** Dfmt5 17,08–18,42: píldora 30 % × 9 % W de vidrio al 60 % con perilla blanca; el cursor llega en 6 c y hace clic (escala 0,9 por 2 c); en el cuadro del clic exposición +1 EV que baja a +0,3 en 5 c; la perilla se desliza en 3 c easeOutBack y el relleno cambia de color.

**Sonido:** clic seco

**Juan:** SL: interruptor «obra gris / entregado» o «día / noche» que dispara C1-07 o C1-03 (ids viejos de otro grupo de la fusión). En celular, toque de dedo, nunca flecha de Mac.

**Refs:** refs_constructora_nov28__Dfmt5VSOqjb @ 17.08

## UI-067 · Cascada de interruptores tras clic

●● · a medias → `parcial: appEcosistema (filas con interruptor iOS que el cursor prende), toggleDuda` · sirve: Iteria

**Qué es:** Un clic en un interruptor maestro hace que toda la lista se prenda en ola, cada fila con su propio cambio de 2 cuadros.

**Receta:** Cada interruptor: 2 cuadros (la perilla se mueve, un cuadro intermedio pálido, color completo), sin brillo, rebote ni anillo; empieza ≈1 c después del contacto. El cursor retrocede a 0,92 en 3–5 c y vuelve a 1,0 en ≈10 c. La cascada empieza ≈5 c (0,17 s) después del maestro, 2–3 c por ítem con huecos desiguales (3,2,2,2,2,2 o 3,3,2,2,2,4), 5–7 ítems, la ola entera ≤0,6 s (17 c para 7 filas). En rejilla 2D: el frente avanza desde el origen, filas centrales 3–6 c antes que las de afuera, ≈5 c por columna (frente convexo), toda la ola ≈1 s.

**Sonido:** tics escasos en 2–3 de los 5–7 ítems (−14 a −18 dB)

**Refs:** motionmaxxing/references/ui-demo.md

## UI-069 · Carrusel que frena en la elegida

●● · **POR CONSTRUIR** · sirve: la constructora, la joyería, Vivante

**Qué es:** Una fila de tarjetas corre y el lugar donde se detiene ES la elección; la elegida crece. No hace falta resaltar.

**Receta:** Tarjetas 0,26 W × 0,52 H, paso 0,27 W; la protagonista se encoge a la primera ranura (≈14 c); la fila corre ≈36 c (1,2 s) con pico ≈85 px por cuadro, estela 25 px, softInOut y SIN rebote; recorre 5 pasos (≈1,35 W) y la elegida termina cerca del centro; luego crece 1,46× en ≈23 c, empezando lento y acelerando, con 1 cuadro de 6 px de desenfoque, y termina en mitad de la curva (corte).

**Juan:** le gusta: joyas o apartamentos reales del cliente en tarjetas

**Refs:** motionmaxxing/references/ui-demo.md

## UI-070 · Rueda vertical de tarjetas

●● · a medias → `parcial: abanicoGlow (modo arco; falta la rueda con eje fuera de cuadro)` · sirve: todos

**Qué es:** Tarjetas sobre el borde de una rueda con el eje fuera de cuadro; al girar entra una por arriba y sale otra por abajo.

**Receta:** 8 tarjetas de 60 % W separadas 14° en una rueda de radio ≈1,3 H con eje en x = −60 % W; cada tarjeta rota igual a su ángulo; paso de rueda = 14° en 8–10 c, cubic-bezier(.65,0,.35,1); sostiene 2,7 s con oscilación ±1°; sombra 0 10 px 30 px al 20 %.

**Refs:** refs_pinterest_nov11__pinterest_974114594426581619 @ 1.08 · refs_pinterest_nov11__pinterest_974114594426581619 @ 4.0

## UI-071 · Escalera de precios en cinta

●● · a medias → `parcial: pilaUI (la nueva entra girando y las anteriores van atrás) · ordinal (carrusel 1.ª · 2.ª · 3.ª)` · sirve: todos

**Qué es:** Cajas con precio entran como en una cinta transportadora, cada una más cara; la fila se corre y la activa queda al centro.

**Receta:** Apagón al 20 % en 5 c. La 1.ª caja sube al pecho en 10 c ease-out. Cada caja nueva entra desde x 110 % y la fila entera se corre a la izquierda en 12 c ease-in-out; la activa queda al centro del pecho. Una cada ≈2 s, al compás de la voz (86,17 · 87,0 · 88,83 · 91,17). Relevo vertical previo: la burbuja de chat sale por arriba en 10 c mientras la caja sube por abajo.

**Sonido:** Whoosh @85,42 en el relevo.

**Juan:** le gusta en tarjetas de vidrio 3D; cifras en COP.

**Refs:** refs_instagram_nov22__DbrWgk0x71T @ 86.17 · refs_instagram_nov22__DbrWgk0x71T @ 88.83 · refs_instagram_nov22__DbrWgk0x71T @ 91.17

## UI-072 · Mazo de tarjetas que se descarta

●● · a medias → `parcial: pilaUI` · sirve: Iteria, la constructora

**Qué es:** Un mazo de tarjetas (posts, renders) donde la de encima cae cada segundo y deja ver la siguiente; la última crece y es el CTA.

**Receta:** 3 visibles desplazadas −14 px y escaladas 0,96^i; la de arriba sale hacia abajo girando 6–10° con desenfoque cada ~1 s; la última escala hasta 1080×1920; cierre con iris.

**Refs:** refs_pinterest_oct31_sl30__pinterest_627337423141930030_5464341278288308794 @ 1.0

## UI-073 · Cascada diagonal con cámara que persigue

●● · a medias → `parcial: pilaUI (falta la escalera diagonal y la cámara que persigue)` · sirve: todos

**Qué es:** Tarjetas UI se apilan en escalera hacia arriba-izquierda; las viejas se desenfocan y la cámara persigue a la última.

**Receta:** Tarjeta i en (x0 − 8 %·i, y0 − 9 %·i), entra desde +15 % abajo-derecha en 4 c; medido: una cada ≈4 c (6 tarjetas en 4,17–5,25 s); desenfoque de las anteriores = 3 px·(n − i); la cámara traslada en diagonal manteniendo la última al centro (spring). Remate: palabra gigante que entra con desenfoque 20→0 en ≈5 c (5,33–5,50) sobre un gráfico de área.

**Refs:** refs_pinterest_nov11__pinterest_1102185708841668584 @ 4.0 · refs_pinterest_nov11__pinterest_1102185708841668584 @ 5.33

## UI-074 · Nube de tarjetas delante del torso

●● · a medias → `parcial: canvasAgentes, nodosGlow (falta la nube densa delante del torso)` · sirve: Iteria

**Qué es:** Bajo la palabra de la marca aparecen ≈12 tarjetas de nodos de flujo que tapan el torso; una notificación pasa por delante.

**Receta:** Título itálica heavy al 70 % W con glow 20 px; 12 tarjetas de 18 % W en rejilla 4×3 con desorden ±6 % y giro ±4°, DELANTE del torso; entran 1 por cuadro con escala 0,8→1 y opacidad; deriva vertical ±4 px. En la tira la nube ya tapa el torso desde 112,5 s y la notificación entra encima a 114,75 s.

**Refs:** refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 112.33 · refs_pinterest_nov11__pinterest_1086774953833649800_5426829077843598039 @ 114.75

## UI-076 · Web inclinada tipo créditos

●● · a medias → `parcial: textoSuelo · textoPiso (plano en el piso para texto) · quadH (falta la textura de la web larga que corre)` · sirve: Iteria

**Qué es:** La página web entera, inclinada hacia el horizonte, sube como los créditos de Star Wars con niebla de luz arriba.

**Receta:** Captura larga como textura sobre un plano rotX ≈60° (trapecio: base 100 % → cima 25 % del ancho), cámara fija; avance lineal ≈1 sección cada 0,25 s (1 pantalla cada ≈0,6 s). Resplandor de color arriba (de color a transparente en 35 % H) + desenfoque progresivo 0 → 12 px hacia el horizonte. Entra tras la disolución de puntos.

**Juan:** le gusta para «te hacemos la página web» con nuestras webs reales

**Refs:** motion_3d_wpp__ref1_3d @ 26.33

## UI-077 · Rejilla que se abre como puerta

●● · **POR CONSTRUIR** · sirve: Iteria, la constructora, la joyería

**Qué es:** Dentro de un iPhone, una rejilla de posts se llena celda por celda; luego las columnas se abren hacia los lados y queda la frase.

**Receta:** Rejilla 2×4: cada celda entra con 0,8→1 + opacidad en 3 c, una cada 2,5 c. Luego la columna izquierda sale a x −100 % y la derecha a +100 % en ≈5–10 c ease-in (tira: 7,50→7,83), y en el hueco aparece la frase escalonada. Destellos de 4 puntas en las esquinas del teléfono.

**Refs:** refs_iteria_nov__pinterest_685462005828307885_5494232306354817232 @ 6.5 · refs_iteria_nov__pinterest_685462005828307885_5494232306354817232 @ 7.58

## UI-078 · Casos con tarjeta que muta

●● · **POR CONSTRUIR** · sirve: Iteria, la constructora, Vivante

**Qué es:** 3 casos seguidos con la misma maqueta: número arriba, clip real al centro y una tarjeta abajo que cambia de objeto y etiqueta cuando el caso gira.

**Receta:** Medido (Dbb8kfSR46_ @49,83–62,5): persona en B/N al 10 %. Número de caso arriba (5 % H, color con brillo, y 5 %) que cambia por barrido lateral de 4 c. Clip real en caja de 80 % W, y 15–60 %, con cortes internos cada 0,3–0,8 s. Tarjeta abajo (y 63–78 %): objeto 3D chico (≈18 % W) + etiqueta de color de 1,2 % H + cita bold de 2,5 % H con las palabras clave en heavy; cuando el caso gira, la tarjeta MUTA con disolvencia de 6 c (cambian objeto y etiqueta, la posición se queda). Rótulo de tiempo en itálica gris al 60 %. 3 casos en 18 s.

**Sonido:** Whoosh @68,33 en el corte que cierra el bloque.

**Refs:** refs_instagram_nov22__Dbb8kfSR46_ @ 49.83 · refs_instagram_nov22__Dbb8kfSR46_ @ 53.0 · refs_instagram_nov22__Dbb8kfSR46_ @ 62.5

## UI-079 · Panel-ancla que acumula la lista

●● · a medias → `parcial: checklistGlow (pastillas de vidrio que se marcan) · lista (motor). Falta el panel que persiste entre cortes y esquiva con el mate` · sirve: todos

**Qué es:** Un solo objeto (una libreta en la ref) vive en pantalla todo el video, acumula los ítems mientras los planos cambian por debajo y se mueve a la esquina libre.

**Receta:** Medido (Dbo2DxkRLFn): el panel sube desde y 105 % hasta su borde superior en y ≈62 % en ≈25 c (cubic .2,.8,.2,1), ≈55 % W, sombra 0 10 px 30 px al 35 %. Cada ítem se escribe en 20–25 c. Vive en una capa de pantalla y sobrevive a los cortes; se reubica a la esquina libre en 8–12 c ease-in-out con giro ±4° → 0°; nunca tapa la boca ni el objeto y se oculta en planos de objeto. Capítulo: volteo de página (scaleX 1 → 0 → −1 en 6 c). Cierre: las páginas se juntan en 12 c, el fondo cae a B/N al 15 % en 25 c y hold de 3,5 s.

**Sonido:** Earshot: «pop» o «bubble pop» en cada rótulo de ítem (@5,80 · 17,39 · 18,45 · 20,38).

**Juan:** En vidrio líquido con check NEURAL; NO papel ni libreta (lifestyle). NO copiar los pops: clic seco o tecla.

**Refs:** refs_instagram_nov22__Dbo2DxkRLFn @ 0.17 · refs_instagram_nov22__Dbo2DxkRLFn @ 16.67 · refs_instagram_nov22__Dbo2DxkRLFn @ 35.08 · refs_instagram_nov22__Dbo2DxkRLFn @ 55.33

## UI-080 · Tablero que vuelve reordenado

●● · **POR CONSTRUIR** · sirve: Iteria, abogado, la agencia de detectives

**Qué es:** Un tablero sube y se llena de notas; 90 s después vuelve y las notas cambian de columna para mostrar el plan nuevo.

**Receta:** Fondo a B/N al 25 % en 12 c. El tablero (≈88 % W) sube de y 100→40 % en 12 c ease-out. Título tecleado a ≈30 car/s. Notas: fundido de 5 c + escritura de 10 c. Reprise: el título cambia una palabra en fundido de 10–12 c sin mover el tablero, y las notas cambian de columna deslizándose ≈15–20 c, con giro ±6° que vuelve a 0°.

**Juan:** NO corcho ni papel: pipeline real (CRM) en vidrio, columnas «Manual / Automatizado».

**Refs:** refs_instagram_nov22__DbrWgk0x71T @ 4.58 · refs_instagram_nov22__DbrWgk0x71T @ 93.17 · refs_instagram_nov22__DbrWgk0x71T @ 98.17 · refs_instagram_nov22__DbrWgk0x71T @ 99.0

## UI-081 · Ranking de tarjetas que se separan

●● · en el kit → `rankingRevela · listaVidrio3D` · sirve: Iteria, la joyería

**Qué es:** Tarjetas tipo lista (#1, #2, #3, #4) suben desde abajo una tras otra, la #1 resaltada; salen separándose alternadas a izquierda y derecha.

**Receta:** Fondo azul noche. Cada tarjeta sube ≈10 % H con ease-out; desfase 4–5 c (0,75 · 0,92 · 1,08 · 1,17). La #1 con borde de acento brillante. Salida en 2 cuadros de tira (≈5 c): impares a la izquierda, pares a la derecha; luego destello gris 2 c y siguiente escena.

**Juan:** en vidrio, nunca tarjeta plana

**Refs:** refs_instagram_nov22__Da0cxGvRvw7 @ 0.75 · refs_instagram_nov22__Da0cxGvRvw7 @ 2.0

## UI-082 · Tarjetas que nacen de una losa

●● · a medias → `parcial: pilaTarjetas, tarjetaGrafica` · sirve: Iteria, la constructora

**Qué es:** Cada tarjeta de datos nace como una losa pálida y borrosa que crece y se oscurece hasta ser la tarjeta, con una prueba viva adentro.

**Receta:** Nacimiento repetible: 1 cuadro de losa pálida con 25–30 px de desenfoque horizontal que crece a 0,5 H en ≈14 c (0,47 s) mientras se oscurece al color de la tarjeta; ≈22 c (0,75 s) entre tarjetas; cada tarjeta de adelante dura ≈0,8 s y se retira a asomarse detrás (borde izq. 0,50, 0,21 W). Cada una con UNA micro-prueba viva: medidor al 77 % del arco, solo el último dígito rodando en una ranura enmascarada, onda que se dibuja de izq. a der. Rótulos arriba, no como pestañas. Cuatro paneles convincentes en menos de 4 s.

**Juan:** le gusta: tarjetas vivas, no planas

**Refs:** motionmaxxing/references/ui-demo.md

## UI-084 · Comentarios corregidos de rojo a verde

●● · a medias → `parcial: comentarioVidrio (falta el barrido de color)` · sirve: todos

**Qué es:** Los comentarios malos se pintan de rojo y se borran; un barrido verde deja comentarios buenos, sin cortar.

**Receta:** Ficha I17 @40,67–42,58: relleno plano que barre de izquierda a derecha en 2 c (rojo al 80 %), se sostiene 2 c y desaparece con su contenido; luego barrido verde 2 c que al retirarse (3 c) deja el contenido nuevo; 6–10 c de desfase entre tarjetas.

**Juan:** Antes/después dentro de la misma UI: mensajes sin responder (rojo) → respondidos por el agente (color del cliente).

**Refs:** refs_pinterest_nov18__pinterest_579627414589640807 @ 40.67

## UI-086 · Comentario real como gancho

●● · en el kit → `comentarioSL, comentarioVidrio` · sirve: todos

**Qué es:** Arriba, un comentario real que motiva el video («respondo tu comentario»), que se queda todo el video.

**Receta:** DgBc 0,17: pastilla de vidrio oscuro 75 % W con avatar circular, usuario Bold 2,5 %, texto Bold 3 %, hora en gris; entra con desliz −20 px + fundido en 5 c.

**Juan:** SL: «¿Cuánto es la cuota inicial en Prados?» (anonimizado).

**Refs:** refs_constructora_nov28__DgBcU1Hj6P8 @ 0.17

## UI-087 · Ficha del artículo de ley

●● · en el kit → `fichaLey, ficha410` · sirve: Iteria, la constructora, abogado

**Qué es:** Tarjeta blanca a todo el ancho arriba con el texto literal del artículo y, al lado de la persona, el número gigante del artículo.

**Receta:** Tarjeta #F4F5F7 en y 0–28 % con el borde inferior fundido; título en negrita, cuerpo en serif ≈ 22 px, pie «art 410 CP»; entra completa desde arriba. Número en sans negra ≈ 200 px a la izquierda a media altura (y 60–70 %). Solo texto público de la ley.

**Refs:** refs_instagram_nov12__DfVpWsmvCeT @ 6.5

## UI-088 · Métricas y embudo al lado

●● · a medias → `parcial: tarjetaAds · panelVentas · esquinas (falta listaEmbudo)` · sirve: Iteria

**Qué es:** Tarjetas blancas de métricas con esquinas de selección tipo Figma y un embudo de chips con el paso activo resaltado al lado de quien habla.

**Receta:** Fondo blanco-lavanda con retícula fina; tarjeta «churn 34 %» con esquinas de selección → 3 tarjetas de métricas con barras; embudo: chips apilados al lado de la persona (clic → página → video → registro → pago) con el paso activo resaltado; alterna persona 1,5–3 s ↔ pantalla de datos.

**Juan:** Solo datos reales del cliente

**Refs:** refs_pinterest_nov11__pinterest_933934041499199837_5508508919491792104 @ 17.2 · refs_pinterest_nov11__pinterest_933934041499199837_5508508919491792104 @ 20.1

## UI-089 · Rótulos de vidrio al lado

●● · a medias → `parcial: dklCapsulas, dwzPildora, capsulasIcono, bannerIOS, notiLiquida` · sirve: todos

**Qué es:** Familia «tier2 label» del kit herk: 73 rótulos transparentes que acompañan a la persona sin taparle la cara (callout, insignia, chip con cifra, toast de notificación, check, precio, progreso, tooltip, alerta…).

**Receta:** Cantidad y carpeta: 60 en style-library/02-kallaway/cards/tier2/t2-lb-*.html + 13 en style-library/01-vox-explainer/cards/tier2/t2-lb-*.html y t2-label.html. Fondo transparente salvo la tarjeta; 5–10 s. Medidos: callout entra x +60 px con desenfoque 14 px en 0,88 s back.out(1,4) desde 0,20 s, título sube 14 px con 8 px en 0,65 s power4 desde 0,55 s, respira sine 1,2 s ×2; toast entra x +80 px, 14 px, 0,72 s back(1,4) desde 0,18 s, el ícono escala 0,5→1 con 8 px en 0,50 s back(1,7) desde 0,52 s, textos 0,45/0,42/0,30 s escalonados; luz local que se enciende 1,0–1,3 s expo.out.

**Juan:** le gusta el vidrio al lado; NO copiar las flechas y garabatos a mano de Vox

**Refs:** herk-edit-kit/style-library/02-kallaway/cards/tier2 · herk-edit-kit/style-library/02-kallaway/cards/tier2/t2-lb-callout.html · herk-edit-kit/style-library/02-kallaway/cards/tier2/t2-lb-toast.html

## UI-094 · Definición tecleada en UI real

● · en el kit → `diccionario (gl-dic01) · paginaResaltada` · sirve: Iteria, abogado, Vivante · en 2 refs

**Qué es:** Una definición formal se escribe sola en una nota real, o en modo diccionario sobre la persona apagada.

**Receta:** Pantalla de Notas: texto SF Pro de 1,6 % H, margen del 6 %, revelado a ≈140 car/s (4–5 caracteres por c), con los términos en negrita; se sostiene 18 c y corta. Modo diccionario: negro 0→75 % en 10 c, palabra serif en minúscula de 48 % W con superíndice (fundido de 6 c), línea roja de 1 px y la definición a ≈30 car/s.

**Refs:** refs_instagram_nov22__DbUOn5ExbXd @ 63.33 · refs_instagram_nov22__DbmNyUsxv8z @ 31.0

## UI-090 · Placa de vidrio que crece detrás

● · a medias → `parcial: vidrioLiquido / vidrioApple (falta que crezca detrás del texto ya puesto)` · sirve: todos

**Qué es:** Las letras del nombre llegan primero y, 2 cuadros después, crece detrás de ellas una placa de vidrio esmerilado.

**Receta:** Primero la letra central y luego las de los lados, abriéndose en 2 c (29,53–29,60). 2 c después crece detrás una placa de ≈670×230 px, r ≈45, blanco 15–20 % + backdrop 20 px + borde interior de 1 px blanco 25–30 %, con escala 0,9 → 1 + fundido en 5 c (29,67–29,80). Queda hasta el final.

**Juan:** le gusta: vidrio líquido transparente

**Refs:** DaLdv8hx87v @ 29.5

## UI-091 · Burbuja de vidrio que se divide

● · **POR CONSTRUIR** · sirve: todos

**Qué es:** Una gota de vidrio con «Tú» se estira y se parte en tres burbujas, como una célula.

**Receta:** DfpC 21,92–24,92: metaball (3 círculos con blur 10 px + contrast 20 sobre la máscara y el relleno de vidrio encima); las laterales se separan x 0 → ±32 % en 12 c ease-out con escala 0,6 → 0,8; el ícono entra 4 c después y un punto de notificación de 8 px con rebote.

**Juan:** le gusta el vidrio líquido. SL: «la constructora» se divide en los 5 proyectos.

**Refs:** refs_constructora_nov28__DfpCSOvC83M @ 21.92

## UI-092 · Placa de nombre extruida

● · a medias → `parcial: segmentoPoder, tarjetaHablante, vidrioApple (falta la placa extruida 3D)` · sirve: abogado, la joyería, Vivante

**Qué es:** Familia «tier2 lower-third» del kit herk: 73 placas con nombre y cargo (vidrio, placa 3D extruida, marco de retrato, ficha giratoria, insignia en órbita, ubicación…).

**Receta:** Kit herk tier2 lower-third (60 kallaway + 13 vox). t2-lt-glasscard: tarjeta desde desenfoque 12 px con back.out(1,4) en 0,85 s desde 0,10 s (origen abajo a la izquierda); nombre x −20 px y 8 px en 0,65 s power4 desde 0,55 s; cargo x −14 px y 6 px en 0,60 s desde 0,72 s; respira sine 1,2 s ×3. t2-lt-nameplate3d (placa de vidrio extruida): desde y +48, rotX 32°, rotY −22°, escala 0,88 en 1,0 s back(1,4) desde 0,15 s, perspectiva 900 px con origen (30 %, 60 %); cantos de profundidad 0,6 y 0,55 s; deriva final rotX 7°, rotY −4° en 3 s.

**Juan:** la placa 3D extruida sirve en oro para el abogado

**Refs:** herk-edit-kit/style-library/02-kallaway/cards/tier2 · herk-edit-kit/style-library/02-kallaway/cards/tier2/t2-lt-glasscard.html · herk-edit-kit/style-library/02-kallaway/cards/tier2/t2-lt-nameplate3d.html

## UI-093 · Ícono que se vuelve persona real

● · **POR CONSTRUIR** · sirve: todos

**Qué es:** Tres íconos genéricos de persona hacen un flash blanco y quedan convertidos en fotos de personas reales con anillo de carga.

**Receta:** Ficha I17 @16,17–18,33: círculo 9 % W; ícono → círculo blanco al 100 % con resplandor 12 px (2 c) → foto (1 c de fundido); 4 c entre íconos; anillo punteado (guiones 3 px) que gira 90°/s. Visto 16,17–16,58: los 3 círculos entran en fila sobre el pecho, uno cada ≈3 c.

**Juan:** El ícono dura ≤1 s antes de ser foto real (Juan odia íconos dibujados).

**Refs:** refs_pinterest_nov18__pinterest_579627414589640807 @ 16.17 · refs_pinterest_nov18__pinterest_579627414589640807 @ 17.42

## UI-095 · Mensaje directo que se teclea

● · en el kit → `cajaDM (gl-dic01) · chat + tecladoIOS (telefono.js) · chatIG` · sirve: todos

**Qué es:** Una burbuja de mensaje real sube sobre la persona apagada y el texto se escribe solo.

**Receta:** Apagón al 20 % en 5 c. La burbuja real (gris oscuro, con hora) sube de y 95→50 % en 20 c. El mensaje se teclea a ≈20 car/s. Vuelve a color con la burbuja encima (su reacción) y la burbuja sale por arriba en 10 c.

**Refs:** refs_instagram_nov22__DbrWgk0x71T @ 81.42

## UI-096 · Corchetes de enfoque con cursor

● · a medias → `parcial: esquinas, focoCara (falta el cursor de bloque)` · sirve: Iteria, la agencia de detectives

**Qué es:** Cuatro esquinas encuadran la frase como un visor y el texto se escribe con un cursor de bloque blanco.

**Receta:** Ficha I10 @0,92: corchetes de 12×12 px, trazo 3 px, margen 20 px, entran desde 140 % de distancia en 4 c; cursor = rectángulo de la altura de la mayúscula +20 % que avanza 1 carácter/c; destello opcional: el cursor se estira sobre toda la frase 1 c.

**Juan:** Para «la IA detecta…» (Iteria) o «el detective detecta…» (detectives).

**Refs:** refs_pinterest_nov18__pinterest_1086986060093080346 @ 0.92 · refs_pinterest_nov18__pinterest_1086986060093080346 @ 3.83

## UI-097 · Panel de ejemplo con marco

● · **POR CONSTRUIR** · sirve: Iteria

**Qué es:** Encima de la cabeza se arma un panel: píldora con la regla, marco fino que se dibuja, pósters y el prompt escribiéndose.

**Receta:** Ocupa el 40 % superior, delante pero sin tapar la cara. Píldora 3 c → marco roundRect 1,5 px al 60 % dibujado por longitud en 6 c → 2 pósters escalonados 3 c (0,8→1) → caja de prompt que se escribe 1 línea cada 3 c (medido 6,83–7,50 s).

**Refs:** refs_pinterest_nov11__pinterest_292593307068025732 @ 6.75

## UI-098 · Tablero de pads del cierre

● · **POR CONSTRUIR** · sirve: todos

**Qué es:** La toma se encoge arriba y abajo aparecen baldosas que se encienden una por una; cierra con el sello de la marca.

**Receta:** Dfmt5 43,17–47,08: la toma se encoge a tarjeta en 3 c y sube; cuadrícula 4 × 2 de baldosas 19 % W, radio 10 px, que entran 0,6 → 1 en 4 c, una cada 2,5 c; se encienden con glow 12 px una cada 7 c; sello central 0 → 1,1 → 1 en 6 c con anillo de pulso.

**Juan:** cada baldosa con un microvideo real de la amenidad, no íconos.

**Refs:** refs_constructora_nov28__Dfmt5VSOqjb @ 43.17

## UI-099 · Fila numerada de vidrio

● · a medias → `parcial: dfmRanuras (ranuras 01/02/03) / pildoraTipos` · sirve: todos

**Qué es:** Una fila de vidrio oscuro con un cuadrito de número que brilla y el texto al lado.

**Receta:** Fila de 780×96 px, r 22, en x 150, y ≈1330. Cuadro de número de 60×60 px, r 14, con degradado de marca y resplandor de 18 px; número Bold de 30 px; texto de 36 px. Entra con obj_in de 0,35 s.

**Sonido:** click_tone a −14 dB (motor).

**Refs:** glow:library/img/E8.jpg

## UI-100 · Captura de pantalla simulada

● · **POR CONSTRUIR** · sirve: todos

**Qué es:** Flash en la pantalla del iPhone; la captura se encoge a miniatura y vuela a la esquina como en iOS.

**Receta:** Flash blanco 2 c; la captura escala 1→0,35 en 6 c (ease-out) hacia la esquina inferior izquierda, borde blanco 3 px y sombra; luego el menú contextual real.

**Refs:** refs_pinterest_nov11__pinterest_292593307067902036 @ 37.08

## UI-101 · Scroll de volumen que aterriza

● · a medias → `parcial: muroFrase (filas que corren)` · sirve: Iteria

**Qué es:** Un registro largo pasa acelerando para mostrar 'mucho trabajo' sin que se pueda leer, y frena de golpe en un bloque corto y legible que se queda quieto.

**Receta:** Arranca ya lleno y en movimiento, un solo grupo en y, sin desenfoque: ≈6 px/c al principio acelerando hasta ≈250 px/c (0,35 H por cuadro) en ≈55 c (1,84 s); los primeros 0,4 s solo recorren ≈0,07 H. Al final el visor queda VACÍO un momento; frena en ≈9 c sobre una lista corta y grande (8 líneas entre y 0,14 y 0,45) y la sostiene quieta 0,8 s (24 c). Los bloques que pasan tienen siluetas distintas (tabla, tarjeta alta roja/verde de ≈0,49 H, chips verdes) con texto de 9–14 px; UN punto de referencia fijo.

**Refs:** motionmaxxing/references/ui-demo.md · motionmaxxing/references/motion.md

## UI-102 · Línea de tiempo con nodos  ⛔ NO COPIAR

● · en el kit → `nodosGlow` · sirve: todos · en 2 refs

**Qué es:** Nodos redondos (con número o ícono) unidos por una línea que se llena de color mientras avanza cada paso; el nodo activo brilla.

**Receta:** Visto (Glow demo v16): nodos Ø 60 en y 1640 (x 240 … 840); línea de puntos Ø 4 cada 14 px; una línea llena de 4 px avanza con el reel; nodo activo con resplandor Ø 88 y blur 16. Ficha I06 @15,25: tarjeta blanca radio 24 px, sombra 30 px al 8 %; nodos de 28 px, línea de 3 px; el relleno crece en 10 c hasta cada nodo; nodo 1 → 1,15 → 1 en 6 c; texto 1 letra/c.

**Juan:** odia: NO copiar. Juan rechazó la línea de tiempo 1-2-3 en la V7 («se ve muy feo»); igual el «stepper» de las 140. Usar las bolitas 1-2-3 o el camino de tarjetas

**Refs:** glow:plan_example (demo v16) @ 0.0 · refs_pinterest_nov18__pinterest_1086986060079822211 @ 15.25

## UI-103 · Tarjetas de panorama a pantalla  ⛔ NO COPIAR

● · a medias → `parcial: gamaServicios, rejillaEmpresas, antesDespues, pinMinutos (las ideas existen sueltas; no hay un set de decks)` · sirve: Iteria, la constructora

**Qué es:** Familia «tier1 overview» del kit herk: 81 tarjetas que REEMPLAZAN la toma (decks, bento, listas numeradas, línea de tiempo, embudo, mapa con puntos, notificaciones, muro de logos, perfiles, precios, antes/después…).

**Receta:** Kit herk: 60 en 02-kallaway/cards/tier1/t1-overview-*.html (vidrio oscuro con luz) + 20 en 01-vox-explainer (collage de papel), TODAS a 1920×1080: hay que rearmarlas a 1080×1920. Kallaway: 6–8 s, escalonado 0,10–0,18 s, entradas power4.out/expo.out de 0,8 s con desenfoque que resuelve, tarjetas back.out(1,4), salida 0,5 s con escala abajo + desenfoque. Vidrio: rgba(255,255,255,.055) (oscuro rgba(16,22,34,.55)), borde 14 %, luz arriba 22 %, blur 22 px saturación 135 %, sombra 0 24 70 al 50 %, radios 28/16/40 px. Útiles: notifs, mappoints, logowall, profiles, beforeafter, journey, steps.

**Juan:** odia: NO copiar el fondo 'aurora' de degradado de color, el grano ni las tarjetas planas de deck; solo sirve el oficio de vidrio y tiempos

**Refs:** herk-edit-kit/style-library/02-kallaway/cards/tier1 · herk-edit-kit/style-library/01-vox-explainer/cards/tier1 · herk-edit-kit/style-library/02-kallaway/tokens.css

## UI-104 · Títulos de capítulo a pantalla  ⛔ NO COPIAR

● · a medias → `parcial: interludio (negro o blanco con una palabra)` · sirve: Iteria

**Qué es:** Familia «tier1 section» del kit herk: 78 tarjetas de título a pantalla completa (orbe que sube, portal, túnel, foco de cono, barrido, ondas, palabra con degradado, máquina de escribir…).

**Receta:** Cantidad y carpeta: 60 en style-library/02-kallaway/cards/tier1/t1-section-*.html + 18 en style-library/01-vox-explainer/cards/tier1/t1-section-*.html. 1920×1080, 6–8 s, ranuras kicker + titular. Kallaway: luz que florece desde abajo, entradas con desenfoque, brillo que respira con repeticiones finitas. Vox: papel, sello, máquina, recortes con trazo, movimiento a saltos steps(6) y back.out(2,2), escalonado 0,08–0,14 s.

**Juan:** odia: un capítulo con número y título es 'plantilla'; NO copiar fondos de degradado ni el papel de Vox

**Refs:** herk-edit-kit/style-library/02-kallaway/cards/tier1 · herk-edit-kit/style-library/01-vox-explainer/cards/tier1 · herk-edit-kit/style-library/01-vox-explainer/DESIGN.md

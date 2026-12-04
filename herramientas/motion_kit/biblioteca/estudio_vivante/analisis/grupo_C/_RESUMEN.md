# Grupo C — resumen (5 refs) · 1-dic

Fichas: `DeCkv81i5Fd.md` (Esencia Dental, Dra. Evelyn Bello: **el sistema de subtítulos que Juan quiere para Vivante**), `DfjAaBFMh72.md` (Halida), `Ddewmw8PGtf.md` (Belfort), `DaLdv8hx87v.md` (Claudio Rivera / AOC), `DgBkz4xs6jx.md` (305 Media Club).
Tiras a 30 cps: `~/EditorVideosPro/cache/estudio_vivante/tiras/<id>_<t>.jpg` (≈ 70 tiras). Scripts nuevos en `…/scripts/`: `tiras_lote.sh` (lote de tiras, contenedor sin red), `energia_wav.py` y `clics_wav.py` (leen solo nuestros wav, stdlib).

## 1. Reglas que se repiten (con ref@segundo)

1. **El texto entra pegado a la sílaba: de −1 a +3 cuadros respecto a la voz.** Medido: DeCk@0,20 (+2), @2,07 (−1, serif), @13,60 (0), @14,37 (+3), @28,07 (0); DaLd@8,17 (0–2 antes); Belfort@0,0 (0–1 antes); Halida@1,50 (con cada letra). Nunca 0,5 s antes.
2. **Las entradas duran 3–8 cuadros**, nunca más de 10: opacidad en 3–4 + desplazamiento en 6–7 (DeCk@0,20, @28,47), fundido + desenfoque 3 (305@0,83), vuelo 6–8 (DaLd@8,17, @27,17), tarjeta 6+3 (Halida@1,57), raya→caja 6 (Halida@10,30).
3. **Una palabra especial por frase, marcada por TAMAÑO ×1,5–3 + otra familia o color**: serif itálica (DeCk@2,1, @15,5, @28,5), degradado azul/naranja (DaLd@0,13, @12,5), amarillo #FFC400 (Belfort@1,6, @15,73), Bold Italic con resplandor (305@0,83), lima con resplandor (Halida@5,0, @14,27). El resto blanco.
4. **Tracking negativo y líneas montadas**: −1 a −2 % (DeCk, Belfort), −2 a −3 % (305), −3 a −6 % con letras tocándose (Halida@29,67, DaLd); interlínea 0,75–0,95 (montadas 15–30 %: DaLd@1,23, DeCk@28,47).
5. **Banda del subtítulo = pecho, y 52–68 %**, encima de ropa oscura (DeCk toda, Belfort y 52 %, DaLd y 57 %, Halida y 60–66 %). Lo grande que va arriba (y 12–40 %) va DETRÁS de la cabeza: DaLd@7,5 «WHY», @16,9 «can»; Belfort@5,6 «$$$»; Halida@1,5 «ZO'R», @17,3 «MIJOZGA», @31,3 eco «KELGANIDIR».
6. **Enumerar = una pieza por elemento, desfase fijo**: bolitas 2–3 cuadros (Belfort@2,27), letras AOC 4–5 cuadros (DaLd@27,17), iconos persona 5–6 cuadros (DeCk@10,10), tarjetas-icono 1 por palabra cada 1 s (Belfort@9,6), tarjetas de foto cada 0,8 s (Halida@1,57).
7. **Cada pieza gráfica nace de algo mínimo**: raya → caja (Halida@10,30 encuesta, Belfort@64,47 tarjeta Seguir), cuadrado de color → tarjeta (Halida@1,57), punto de luz → palabra (DaLd@0,13), vidrio 20 % → video + neón después (305@0,10), avatar Ø 40 → 230 (Halida@33,3).
8. **Cierre con tarjeta de perfil + cursor que pulsa «Seguir»**: Belfort@64,47 (píldora 700×110, botón pasa a degradado IG), Halida@33,3 (avatar Ø 230, «obuna» → «rahmat!»).
9. **Transición nunca es un fundido**: whip 3–5 cuadros (DaLd@2,47, Halida@20,33), golpe de zoom 1–2 cuadros (Belfort@3,53, @28,9), destello de luz roja 3–9 cuadros (305@3,57, @11,93), corte seco + punch-in 1,6× (DeCk@13,57, @20,67). Único fundido: a negro final 15 cuadros (DeCk@35,17).
10. **Tecleo / letra a letra para remates**: 1 letra cada 1–1,5 cuadros (Halida@0,27, @11,77; Belfort@22,27 orden aleatorio; DeCk no lo usa). Es donde encaja el «clic, tap» de teclado iPhone que pide Juan.
11. **Salida**: 3 de 5 refs se van con fundido EN EL SITIO de 3–5 cuadros o corte seco (DeCk@2,80, @29,33; Belfort; 305). DaLd sale con viaje (cae @1,03, sube @13,27, empujada @9,07). → Choca con nuestra regla Glow (todo texto se va con viaje): **Juan tiene que decidir** si Vivante copia a la Dra. Evelyn literal (excepción) o se le añade −15 px + desenfoque 4 px a la salida.

**Sonido:** bajo la voz no se puede aislar con fiabilidad un clic por palabra en ninguna ref (medido con `clics_wav.py`); hay picos de agudos que coinciden con letras en Halida@1,667–1,733. Los clics de teclado iPhone hay que diseñarlos nosotros: 1 tap por palabra de la capa grande y 1 clic por letra en tecleos, no en el subtítulo corrido.

## 2. Familias de letra del grupo

| familia | refs | pesos y uso | equivalente para Vivante |
|---|---|---|---|
| Sans neo-grotesca (tipo SF Pro / Inter) | DeCk (Medium 50/90/115 px + Heavy 120 px solo en «No»), Halida (Bold 110–210 px, tracking −6 %), 305 (oblicua: Light Italic 30–70 px + Bold/Heavy Italic 55–90 px con resplandor) | texto principal | **SF Pro Display** Medium / Heavy (ya aprobada por Juan) |
| Serif itálica condensada de alto contraste | DeCk («A un restaurante» 125 px, «Profesional» 160 px, «Tratamiento» 165 px) | 1 palabra-concepto por bloque, 3 veces en 36 s | **Instrument Serif Italic** |
| Geométrica (tipo Poppins) | Belfort (SemiBold 62 px base; ExtraBold Italic 85–110 px amarillo; Black Italic 150–170 px en números) | subtítulo + palabra clave + números | Poppins (alternativa si no usamos SF) |
| Geométrica Heavy con degradado | DaLd (170–310 px; azul #1E7BFF→#3FC3FF, naranja #F2701E→#FFA53A) | palabra gigante detrás de la cabeza | SF Pro Heavy con degradado borgoña #7A1F3D→#A8325A |
| Condensada display con textura grunge | Halida («MIJOZGA» 330 px, «SIZ EMAS», «BOSHLAGAN MUTAXASIS») | palabra-póster detrás de la persona | — (no encaja con estética; usar solo si Juan la pide) |

No hay script/manuscrita en este grupo.

## 3. Los 10 efectos más fuertes para Vivante (priorizados, con receta)

1. **Sistema de subtítulos Dra. Evelyn (DeCk)** — capa A corrida: SF Pro Medium 50 px blanco, tracking −1,5 %, x 540 / y 1094, 1–2 palabras, corte seco, 0–2 cuadros tras la voz. Capa B/C (gancho, 1 frase por idea): Medium 85–115 px, `alpha 0→1 en 4 cuadros`, `y +35 px→0 en 7 cuadros easeOutCubic`, `blur 5→0 en 2`; columnas con bandera izq. x 140 px / der. x 940 px alternando palabra a palabra; salida en bloque 3 cuadros. Tap de iPhone por palabra solo en B/C.
2. **Remate en serif itálica** (DeCk@15,47, @28,47): Instrument Serif Italic 125–165 px, centrada, montada 25 % bajo la línea sans; entra −1 cuadro antes de la sílaba con subida de 50–65 px en 6 cuadros; si reemplaza a la frase, fundido cruzado 3 cuadros en el mismo sitio. Ej.: «No necesitas / *Cirugía*».
3. **Bolitas 1-2-3** (Belfort@2,27): 3 círculos Ø 240 px en x 21/49/76 %, y 17 %; vidrio beige #EADBC8 35 % + desenfoque de fondo 16 px, borde borgoña discontinuo 3 px (10/6); número 170 px; desfase 2–3 cuadros; fundido 4 + escala 0,9→1 + desenfoque vertical 12→0. Tap por bolita. Luego el número baja al pecho junto a su etiqueta (1 MANCHAS).
4. **Muro de tarjetas de video alrededor de la doctora** (305@0,10): 6 tarjetas 280×340 px radio 30 en 2 columnas a sus lados; cascada por filas 1 cuadro; vidrio blanco 20 % → video en 6 cuadros; borde neón borgoña 5 px + resplandor 25 px que se enciende 8 cuadros después; ella delante (recorte). Dentro: antes/después y testimonios reales.
5. **Pila de tarjetas de foto que nacen de un cuadrado de color** (Halida@1,57): cuadrado borgoña 50 px girado +20° → tarjeta 250×300 radio 25 borde blanco 3 px en 6 cuadros (easeOutBack 1,4, giro a −5°), velo 70→0 % en 3; cada nueva +15 % abajo / −15 % izq., solapada 25 %, una por palabra.
6. **Tarjeta tipo iPhone (encuesta) que se rellena tecleando** (Halida@10,30): cabecera raya→830 px en 6 cuadros, opciones blancas 520×65 radio 12 que caen 4 cuadros c/u, respuesta tecleada 1 letra/cuadro con clic de teclado iPhone por letra; círculo de radio se rellena borgoña.
7. **Palabra gigante detrás de la cabeza** (DaLd@7,5 / Halida@1,5): 200–240 px, y 20–30 %, capas fondo → palabra → persona recortada → texto chico; entrada: fundido 10 cuadros (DaLd) o letra a letra con tinte borgoña → blanco en 3 cuadros, 2–4 cuadros entre letras (Halida).
8. **Una pieza por problema enumerado** (Belfort@9,6 / DeCk@10,10): tarjeta-icono 190×190 radio 28 (vidrio beige + borde borgoña) que sube 135 px en 8 cuadros, nueva +115 px a la derecha solapada 20 % y girada ±3°; o, en versión sobria Dra. Evelyn, iconos blancos 55–75 px en fila x 324/540/713, y 1365, desfase 5–6 cuadros, deslizan 60 px en 4 cuadros y callan el subtítulo.
9. **Letras que vuelan una por una / palabra que se arma con teclado** (DaLd@27,17 / Belfort@22,27): letras 300 px desde abajo-izq / abajo / abajo-der, 6 cuadros easeOutCubic con estela, desfase 4–5 cuadros; o letras ya en su sitio que se encienden en orden aleatorio 1,5 cuadros por letra con clic por letra. Para «HIFU», «natural».
10. **Cierre: tarjeta de perfil + cursor que pulsa «Seguir»** (Belfort@64,47 / Halida@33,3): píldora blanca 700×110 radio 55 que nace de una raya (scaleY 0→1 en 3 cuadros) con avatar de Vivante + «📍 Barranquilla»; cursor entra a los 1,2 s, pulsa, botón pasa a borgoña «Siguiendo» en 1 cuadro con clic.

Reserva (también fuertes): icono + conector + etiqueta que señala una zona del rostro (Halida@22,13); destello de luz de color en cambios de bloque (305@3,57); colapso-expansión «arrugas → firmeza» (DaLd@21,10); empuje lateral entre palabras (DaLd@9,07).

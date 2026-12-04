# DaLdv8hx87v — Claudio Rivera (estilo «AOC» de la realtor Kelsie) · 31 s · 720×1280 · 29,97 cps

**De qué va:** anuncio del curso «AOC» para videógrafos que trabajan con realtors. Dos personas hablando a cámara (ella en sofá gris de casa blanca; él en cocina, en banco, en sofá), alternando cada 2–6 s. Todo el peso está en el TEXTO: pila tipográfica de 2–5 piezas por frase (palabras chicas blancas + 1 palabra gigante a color), palabra gigante DETRÁS de la persona, y una entrada distinta en cada frase. No hay tarjetas ni iconos: es la ref de «cómo llega la letra».

Medidas: tiras a 30 cps en `~/EditorVideosPro/cache/estudio_vivante/tiras/DaLdv8hx87v_*.jpg` (2.35, 8.05, 8.95, 13.2, 16.95, 21.05, 21.95, 27.0, 29.35) + gancho `hojas/DaLdv8hx87v/g_gancho30.png`. Posiciones en % de 1080×1920 (x desde la izquierda, y desde arriba, centro del bloque). Px = px reales a 1920 de alto.

## 1. Tabla de momentos

| t (s) | qué pasa | CÓMO llega | vive | CÓMO se va | posición (x,y) | letra/color |
|---|---|---|---|---|---|---|
| 0,00 | plano ella (sofá), sin texto 1 cuadro | — | — | — | — | — |
| 0,03 | «you're» gigante | sube de y 47 % → 36 % en 6 cuadros y → 31 % a los 18 (ease-out fuerte), opacidad 0→1 en 5 cuadros, desenfoque 8→0 px | 1,0 s | cae ~12 % hacia abajo con desenfoque vertical y se apaga en 4 cuadros (1,03–1,13) | 50 %, 31 % | geométrica Heavy, naranja degradado (#F2701E izq → #FFA53A der), ~170 px, ancho 64 % |
| 0,10 | «If» chico encima / «a» chico abajo-derecha | aparecen con fundido de 3 cuadros, pegados a la palabra grande (montados 20 %) | ~1 s | con el grupo | «If» 48 %, 26 % · «a» 58 %, 36 % | blanco, ~45 px |
| 0,13 | «videographer» | DESTELLO: punto de luz cian → línea de luz horizontal (0,17: 30 % de ancho; 0,20: 45 %) y la palabra se abre desde el centro (scaleX 0→1 en 4 cuadros) con halo cian; halo se apaga en 3 cuadros más | 2,3 s | se va con la transición giratoria (2,47) | 50 %, 59 % | Heavy, azul degradado (#1E7BFF → #3FC3FF), ~95 px, ancho 78 % |
| 1,10 | parpadeo: «videographer» desaparece 1 cuadro y vuelve | — | — | — | — | acento de corte |
| 1,23 | «STOP» rojo / «SCROLLING» blanco, DETRÁS de la cabeza | «STOP» sube ~6 % con desenfoque y se aclara en 5 cuadros; «SCROLLING» entra con desenfoque HORIZONTAL (barrido) y queda nítido en 3 cuadros | 1,2 s | se lo lleva la transición | STOP 50 %, 20 % · SCROLLING 50 %, 28 % | MAYÚSCULAS Heavy; STOP rojo #E8322B ~210 px; SCROLLING blanco ~140 px, ancho 88 %; interlineado negativo (se montan ~25 %) |
| 1,30–2,40 | empuje digital lento sobre ella (zoom ≈ 100→110 %) | — | — | — | — | — |
| 2,47–2,63 | TRANSICIÓN giratoria/whip a él (cocina) | 2,47 desenfoque direccional diagonal; 2,50–2,57 imagen barrida con estrías rojo/azul del texto; 2,60 plano nuevo borroso; 2,63 nítido | 5 cuadros | — | — | el texto viaja CON la imagen |
| 2,60 | «you're» azul + «on» chico | sube de y 55 % → 45 % en 4 cuadros con desenfoque | 2 s | — | 50 %, 45 % | azul degradado; «on» blanco |
| 2,63 | «Instagram» | entra DESDE LA IZQUIERDA (fuera de cuadro) con desenfoque horizontal, 3 cuadros, ease-out | 2 s | — | 50 %, 66 % | naranja→amarillo (#FF7A1A → #FFC23A), ~120 px |
| 3,67 | «you've seen» | fundido + sube 2 %, 3 cuadros | 0,5 s | — | 62 %, 70 % | blanco ~50 px |
| 4,17 | «her face» | igual | 0,4 s | — | 62 %, 72 % | blanco Heavy ~90 px |
| 4,67 | «and that's» + «because» (detrás de la cabeza) | fundido 4 cuadros, «because» semitransparente (≈80 %) | 1,5 s | se lo lleva el whip 6,17 | 50 %, 27–33 % | blanco Heavy; because ~160 px |
| 5,33 | «She's on» chico + «camera» | «camera» entra desde la izquierda con barrido, 3–4 cuadros | 0,8 s | whip | 55 %, 55 % | naranja degradado ~130 px |
| 6,17 | whip horizontal a ella | 3 cuadros de desenfoque | — | — | — | — |
| 6,33 / 6,83 / 7,17 | «Every» / «single» / «week» — UNA palabra a la vez | corte seco a la palabra siguiente (cambio cada 0,33–0,5 s, al ritmo de la voz) | 0,3–0,5 s c/u | corte | 50 %, 57 % (pecho) | blanco Heavy ~110 px, sombra suave |
| 7,50 | «WHY» gigante DETRÁS de su cabeza | fundido lento 0→100 % en 10 cuadros (7,50–7,83) | 3,1 s | whip 10,67 | 50 %, 28 % | blanco Heavy MAYÚS ~230 px |
| 8,17 | «Realtor» | VUELA DESDE FUERA A LA IZQUIERDA: franja borrosa x 0–25 % (8,17) → 0–45 % (8,23) → palabra completa 8,33 → asentada 8,40; 8 cuadros, ease-out, estela horizontal | 0,9 s | EMPUJADA a la derecha por la palabra siguiente | 50 %, 58 % | azul degradado ~130 px; «As a» blanco chico arriba-izq |
| 8,27 | «?» encima de WHY | sube 2 % en 2 cuadros (pop corto) | 2,4 s | — | 50 %, 14 % | blanco Heavy ~110 px |
| 9,07–9,30 | «Realtor» → «I the more show up» | EMPUJE: la nueva entra por la izquierda con barrido mientras la vieja sale por la derecha con barrido, simultáneo, 6 cuadros | 0,6 s | igual (empuje) | 50 %, 58 % | «show» amarillo→naranja ~150 px; «I» blanco ~150 px; «the more» blanco ~45 px; «up» azul ~45 px |
| 9,83 | «the more business I GET» | mismo empuje desde la izquierda | 0,8 s | whip 10,67 | 50 %, 57 % | «business» naranja, «IGET» azul (MAYÚS) |
| 10,67 | whip a él | 4 cuadros | — | — | — | — |
| 10,83 | «MOST» + «videographers» (detrás de la cabeza) | fundido + baja 2 % en 4 cuadros | 1,7 s | fundido 4 cuadros mientras entra la siguiente (12,5) | 50 %, 28–31 % | MOST blanco MAYÚS ~150 px; videographers azul ~100 px, ancho 95 % |
| 11,83 / 12,17 | «chase» / «down» | corte seco | 0,33 s | corte | 50 %, 57 % | blanco Heavy ~110 px |
| 12,50 | «Random CLIENTS» | ESCALA DESDE GRANDE: 120 % → 100 % en 5 cuadros + fundido | 0,9 s | SUBE 12 % (34→22 %) con desenfoque y se apaga en 9 cuadros (13,27–13,53) | 50 %, 34 % | Random blanco ~130 px; CLIENTS naranja MAYÚS ~170 px, detrás de la cabeza |
| 13,23 / 13,40 | «or» / «a» chicos | corte | 0,17 s | corte | 50 %, 53 % | blanco ~50 px |
| 13,53 / 13,83 / 14,17 | «one» → «one time» → «one time wedding» (se van sumando) | cada palabra entra en el cuadro de su sílaba (corte seco o 2 cuadros) | 1 s | corte | 50 %, 32–40 % | «time» blanco ~200 px detrás de la cabeza |
| 14,5 / 14,67 / 14,83 | «but» / «why» / «not» | corte | 0,17 s | — | 50 %, 57 % | blanco ~110 px |
| 14,90 | «Focus» | sube desde y ~60 % con desenfoque, 5 cuadros | 2 s | se apaga y desenfoca en 2 cuadros (17,03) | 50 %, 45 % | azul degradado ~200 px, detrás de la cabeza |
| 15,17 | «on a» + «client» | «client» sube de 70 % → 57 % con desenfoque, 5 cuadros | 1,8 s | igual | 50 %, 57 % | naranja degradado ~160 px |
| 15,67 / 16,17 | «like a» / «Realtor» | fundido 2–3 cuadros bajo «client» | 1 s | — | 60 %, 62 % | blanco ~50 / ~70 px |
| 17,07 | «who CAN buy from you» | grupo entero SUBE de 62 % → 56 % en 7 cuadros con desenfoque al principio | 0,8 s | SALE HACIA ARRIBA con desenfoque vertical en 5 cuadros (17,83–18,0) | 50 %, 30–56 % | «can» blanco ~240 px detrás de cabeza; who/buy/from you blanco 60–100 px |
| 18,17 / 18,33 / 18,5 | «every» / «single» / «month» | corte seco | 0,17–0,33 s | whip 18,83 | 50 %, 57 % | blanco ~110 px |
| 18,83–19,0 | whip diagonal a él en sofá | 4 cuadros | — | — | — | — |
| 19,00 | «Let's BE REAL» | entra desde abajo-izq con desenfoque, nítido en 5 cuadros; luego DERIVA lenta (≈2 % en 20 cuadros) | 1 s | — | 55 %, 30 % | Let's blanco ~110 px; BE blanco MAYÚS ~45 px; REAL azul MAYÚS ~230 px |
| 20,00 | «Every Listing video» | SUBE de y 48 % → 32 % en 15 cuadros, desenfoque los 4 primeros, ease-out | 1 s | — | 50 %, 33 % | Listing azul ~190 px; Every/video blanco 100/70 px |
| 21,10–21,30 | «Listing» → «Branding» | COLAPSO-EXPANSIÓN: Listing se aplasta horizontal a una raya azul (scaleX 1→0) en 3 cuadros, 2 cuadros vacío, raya naranja se abre a «Branding» (scaleX 0→1) en 3 cuadros; luego cada letra rebota 3 cuadros (muelle) | 0,9 s | — | 50 %, 33 % | Branding naranja ~190 px |
| 21,97–22,43 | «is an opportunity» | HAZ DE LUZ: banda cian horizontal (alto ~6 %) barre de izquierda a derecha, la palabra se revela dentro; rayos cian difusos diagonales hacia abajo-derecha 15 cuadros | 0,8 s | la empuja por la izquierda la siguiente | 50 %, 57 % | opportunity cian #23E0FF ~120 px + resplandor |
| 22,83 | «for a Realtor like Kelsie» | empuje desde la izquierda | 1 s | empuje a la derecha | 50 %, 60 % | Realtor naranja degradado ~130 px |
| 23,83 | «to hire you» | empuje desde la izquierda (estela azul) | 1 s | — | 50 %, 62 % | hire cian ~150 px |
| 24,83 | sale todo el bloque | barrido hacia arriba-derecha con desenfoque, 3 cuadros | — | — | — | — |
| 25,00 | «if you WANT to learn / to make VIDEOS» | «want» sube 39 % → 30 % y «videos» sube 66 % → 55 %, 10 cuadros, desenfoque al principio | 1,8 s | desenfoque + fundido 4 cuadros (26,83) | 50 %, 30 % y 55 % | want naranja ~190 px; videos azul ~170 px; resto blanco 45–80 px |
| 26,0 / 26,33 / 26,5 | «just» / «like» / «this» | corte | 0,17–0,33 s | — | 65 %, 62 % | blanco ~50 px |
| 27,03 | «Comment» | sube 36 % → 25 % en 8 cuadros con desenfoque decreciente | 1,6 s | whip 28,67 | 50 %, 25 % | blanco Heavy ~125 px |
| 27,17 / 27,33 / 27,47 | «A» / «O» / «C» — letras que VUELAN una por una | A desde abajo-IZQUIERDA (x10 %,y66 % → x18 %,y34 %), O desde ABAJO (y66 % → 33 %), C desde abajo-DERECHA (x88 %,y67 % → x80 %,y36 %); cada una 6 cuadros con estela; desfase 4–5 cuadros entre letras | 1,2 s | whip 28,67 (las letras se estiran con el barrido) | 50 %, 34 % | AOC azul degradado MAYÚS ~310 px, ancho 85 % |
| 28,17 / 28,33 / 28,5 | «to» / «learn» / «how» | corte | 0,17 s | — | 50 %, 57 % | blanco ~110 px |
| 28,83 / 29,0 | «heard» / «him» (ella) | corte | 0,17–0,5 s | corte | 50 %, 57 % | blanco ~110 px |
| 29,50 | «AOC» final + VIDRIO | «O» aparece primero en el centro (29,53), A y C se abren a los lados en 2 cuadros (29,57–29,60); 2 cuadros después crece detrás una placa de vidrio esmerilado (29,67–29,80, 5 cuadros, escala 90→100 % + fundido) | hasta el final (1,2 s) | — | 50 %, 57 % | AOC cian #12B5F0 ~150 px; placa ~670×230 px, radio ~45 px, blanco 18 %, desenfoque de fondo ~20 px, borde 1 px blanco 30 % |

## 2. Sistema de subtítulos

- **Unidad:** dos sistemas alternados.
  1. **Palabra suelta al pecho** (y ≈ 57 %): UNA palabra a la vez (every / single / week / chase / down / but / why / not / to / learn / how). Corte seco palabra→palabra, cada 5–15 cuadros según la sílaba. Blanco Heavy ~110 px, sombra suave (0, 3 px, 10 px, negro 35 %). Va DELANTE de la persona.
  2. **Pila tipográfica** (2–5 palabras): 1 palabra gigante a color (170–310 px) + 1–4 palabras blancas chicas (45–80 px) montadas encima, debajo o al costado (solapadas 15–30 % de su alto). La gigante va DETRÁS de la cabeza/cuerpo (recorte de la persona); las chicas delante.
- **Cuándo:** la palabra entra 0–2 cuadros ANTES de que la diga (en la sílaba tónica). Las piezas de la pila entran en el momento en que se dicen, no todas a la vez.
- **Colores por papel:** gigante = azul degradado (#1E7BFF→#3FC3FF) para «lo nuestro/la solución» (videographer, Realtor, Focus, REAL, Listing, AOC, hire, opportunity), naranja degradado (#F2701E→#FFA53A) para «lo que duele/lo que quieres» (you're, CLIENTS, client, Branding, want, camera, show). Rojo #E8322B solo en STOP. Blanco para todo lo demás. Los degradados van de izquierda (más oscuro) a derecha (más claro).
- **MAYÚSCULAS** solo en 1 palabra por pila (STOP SCROLLING, WHY, MOST, CLIENTS, REAL, AOC, BE, IGET).
- **Zona:** gigantes en y 25–45 % (cabeza/hombros, detrás), pecho y 55–62 %. Nunca por debajo del 72 %.
- **Tracking:** −1 % a −2 %; interlineado 0,75–0,85 (líneas montadas).

## 3. Motion graphics

No hay tarjetas, iconos ni muros. Las únicas piezas gráficas son:
- **Destello de revelado** (0,13 s): punto → línea de luz cian de 8 px de alto, halo gaussiano ~30 px, que se abre a 45 % de ancho en 3 cuadros y deja la palabra. 
- **Haz de luz** (21,97 s): banda cian de ~6 % de alto con borde difuso que barre izq→der en 4 cuadros; rayos diagonales cian al 40 % que se desvanecen en 12 cuadros.
- **Placa de vidrio final** (29,67 s): rectángulo redondeado ~670×230 px, radio ~45 px, relleno blanco 15–20 %, desenfoque de fondo 20 px, borde interior blanco 25 %. Aparece 2 cuadros DESPUÉS de las letras (la letra primero, el vidrio detrás).

## 4. Cámara

- **Transición giratoria/whip** en cada cambio de persona (2,47 · 6,17 · 10,67 · 18,83 · 28,67): 4–5 cuadros, desenfoque direccional diagonal (≈45°), el texto del plano saliente se estira con la imagen. Nunca fundido.
- **Empujes digitales** lentos (100→110 % en ~1 s) dentro de un plano (1,3–2,4 s).
- Color: claro, cálido, alto brillo (casa blanca, ventana verde). Sin grano. Persona siempre en 50 % x, cabeza en y 25–35 %.

## 5. Top 5 efectos para Vivante (recetas en números)

1. **Pila con palabra gigante detrás de la cabeza** («WHY», «Focus», «can»): gigante 200–240 px, MAYÚS o minúscula Heavy, color de la marca (borgoña #7A1F3D degradado a #A8325A para Vivante); capa: fondo → gigante → persona recortada → palabras chicas blancas 45–80 px. Entrada de la gigante: fundido 10 cuadros + baja 2 %. Montadas 20 %.
2. **Letras que vuelan una por una** (AOC, 27,17): 3–5 letras de 300 px; cada una parte de (x, y+32 %) con trayectoria distinta (abajo-izq / abajo / abajo-der), recorre 6 cuadros con easeOutCubic, desenfoque de movimiento 12→0 px; desfase 4–5 cuadros. Para Vivante: «HIFU», «BOTOX», «SPA». Sonido: un tap por letra.
3. **Colapso-expansión de palabra** (Listing→Branding, 21,10): scaleX 1→0 en 3 cuadros (easeInCubic) con desenfoque horizontal 0→20 px; 2 cuadros vacío; la nueva scaleX 0→1 en 3 cuadros (easeOutBack 1,3); luego cada letra rebota ±4 px en Y con desfase 1 cuadro. Para «arrugas → firmeza», «antes → después».
4. **Empuje lateral entre palabras** (Realtor→show, 9,07): la vieja sale a x +60 % en 6 cuadros, la nueva entra de x −60 % a 0 en 6 cuadros, simultáneas, desenfoque horizontal 25 px en los 3 primeros. Para enumerar tratamientos sin cortar el ritmo.
5. **Revelado con destello de luz** (videographer, 0,13 / opportunity, 21,97): punto de luz → línea de 8 px con halo 30 px que se abre a 45 % de ancho en 3 cuadros; la palabra scaleX 0→1 desde el centro en 4 cuadros; halo baja a 0 en 3 cuadros. Color del halo = beige claro #F3E3CF para Vivante (no cian). Ideal para «resultados», «natural».

# Carrusel Esencia Dental (Neiva), Dra. Evelyn Bello: «¿Cuánto cuesta cuidar tu sonrisa durante un año?» (post De-aJrpDqQQ)

**Formato.** Carrusel de 6 láminas de video, 720×900 (4:5) a **24 cps**. Es la misma doctora hablando a cámara en una sola sesión, con 2 cámaras. Funciona como una cuenta que se va sumando:
- L1 es el gancho.
- L2 a L5 son los capítulos «1. 2. 3. 4.», cada uno con su tarjeta de producto y una barra de carrito que acumula el total.
- L6 revela el total.

**Juan quiere copiar el estilo de texto de esta ref para Vivante.**

| Lámina | id | Duración | Contenido |
|---|---|---|---|
| L1 | De-aCijjn1r | 7,45 s | Gancho: «Esto cuesta CUIDAR durante Todo un año… el que te diga que cuidarlos "es caro" te está mintiendo» |
| L2 | De-aDOvjnqV | 16,09 s | 1. Tu cepillo de dientes ($24.950) |
| L3 | De-aC_mDj7U | 10,79 s | 2. Crema dental (+$16.200 → $41.150) |
| L4 | De-aCxzDlVV | 13,81 s | 3. Seda dental (+$20.800/año → $61.950) |
| L5 | De-aDr9jlWG | 21,41 s | 4. Limpieza dental (+$340.000 → $401.950) |
| L6 | De-aDwyDpy6 | 13,60 s | Total «$401.950 /Año» + cierre |

**Unidades**
- Las posiciones van en % del cuadro 4:5.
- Los tamaños van en **px de un lienzo de 1080 de ancho** (= px de 720 × 1,5). Para 1080×1920 se conserva el ancho y la y se reubica respecto a la cara; si se mantiene la zona 4:5 centrada, y₁₉₂₀ = 285 + y% × 1350.
- Los cuadros se dan a 24 cps (c24). Para programar a 30 cps se multiplica por 1,25 (c30).

**Evidencia**
- Tiras en `~/EditorVideosPro/cache/estudio_vivante/tiras/` (`De-a*_*.jpg`, a 24 cps). Los cuadros a tamaño original son `*_z_*.jpg` y las comparaciones de letra `cmp_*.png`.
- La herramienta `scripts_grupoB/tira_zoom.py` es una copia de `tira_ref.py` con recorte y escala. Usa el mismo contenedor y corre sin red.

---

## 0. LA LETRA (pedido específico: estilo de la Dra. Evelyn Bello)

### Familias identificadas

| Voz | Familia | Peso | Tamaño | Tracking | Interlineado | Color |
|---|---|---|---|---|---|---|
| Subtítulo base | **SF Pro Display** | Semibold (≈600) | ≈ 64 px | −3 % | — | blanco #FFFFFF |
| Títulos de capítulo («1. Tu cepillo / de dientes») | SF Pro Display | Semibold | ≈ 62 px (igual que el subtítulo) | −6 % | 0,90 | blanco |
| Bloque del gancho («Esto cuesta», «Y el que te / diga que / cuidarlos») | SF Pro Display | **Medium** (≈500) | ≈ 85 px | −6 % | 0,95 | blanco cálido #FFFEF4 |
| Palabra-objeción «"es caro"» | SF Pro Display | Semibold | ≈ 119 px (1,4× el bloque) | −5 % | — | amarillo pálido #FFFF88 / #FBFF71 |
| «durante» | SF Pro Display | Semibold | ≈ 85 px | −5 % | — | blanco |
| Remate «Todo un año» | **Serif itálica condensada de alto contraste**, tipo *Instrument Serif Italic* | Regular | ≈ 120 px (cap ≈ 82 px) | −2 % | — | amarillo neón #F0FF16 |
| Frase grande «Todos los / cepillos del año» | SF Pro Display | Semibold | ≈ 81 px | −6 % (las letras se tocan) | **0,78** (la 2.ª línea toca la 1.ª) | blanco |
| Precio total «$401.950» | SF Pro Display | Semibold | ≈ 102 px | −6 % | — | blanco frío #F0F5F7 |
| Unidad «/Año» | SF Pro Display | Semibold | ≈ 64 px | — | misma línea de base que el precio | lima #DFFF04 |
| Barra: nombre del producto | SF Pro Display | Light/Regular | ≈ 57 px | −3 % | — | blanco cálido #FDEEE0 (≈ 95 %) |
| Barra: total | SF Pro Display | Semibold | ≈ 57 px | −4 % | — | #FBEFE6 |
| Barra: incremento «+$16.200» | SF Pro Display | Semibold | ≈ 47 px | — | — | menta #BDF5AD |
| Tarjeta: nombre / precio / tienda | SF Pro Text | Regular / Semibold / Regular | 27 / 33 / 26 px | — | — | #254652 / #49B2DF / #234D5A |
| Sticker «Te está / mintiendo!!» | Manuscrita redondeada gruesa (tipo Chewy o Gochi Hand), girada −12° | — | ≈ 54 px | — | — | blanco |
| Sticker «CUIDAR» | Sans condensada heavy **inflada (puffy 3D)** | — | — | — | — | letra crema #EFFAE6 en cápsula azul #0D88E1. Es un sticker PNG, no una fuente. |

### Evidencia de que la sans es SF Pro

Compara `cmp_L3_moderado.png`, `cmp_L2_todos.png` y `cmp_L6_precio.png`: el recorte de la ref arriba y las candidatas renderizadas debajo al mismo tamaño.

- **Ancho.** A igual altura de ascendente, «moderado,» mide 420 px en la ref (recorte a 2×), contra 419 px en SF Pro Medium. Montserrat SemiBold da ≈ 430 px y Filson Pro ≈ 447 px. Además, Montserrat y Filson tienen la «o» y la «e» circulares (geométricas), que la ref no tiene.
- **Glifos.** La «a» es de doble piso sin espolón (Helvetica Neue lo tiene). La «t» tiene el remate superior cortado en diagonal. El «1» tiene bandera y no tiene base, el «4» es cerrado y el «$» lleva la barra solo arriba y abajo. Todo coincide con SF Pro.
- **Peso.** El trazo de la ref queda entre SF Pro Medium y SF Pro Bold, así que es Semibold. Ese peso no está instalado como archivo: en canvas se usa `600` de `SF Pro Display` o se carga `/System/Library/Fonts/SFNS.ttf`.

### Evidencia de la serif

Ver `cmp_L1_todoun.png`. «Todo un año» es condensada, con contraste alto y x-height alta.
- Bodoni Moda Italic, New York Italic y Georgia Italic quedan más anchas y redondas.
- La instalada más parecida en proporción es **Awesome Serif Italic**, pero la ref es más gruesa.
- Lo más fiel sería *Instrument Serif Italic* (Google Fonts, licencia OFL), que no está instalada.

### Reglas de letra (con evidencia)

1. **Una sola familia sans para todo** (SF Pro). La jerarquía sale del **tamaño, el peso y el tracking**, no de mezclar sans.
2. **El tracking se cierra a medida que el texto crece.** Subtítulo −3 %, títulos −6 %, precio −6 % (en «401.950» los dígitos se tocan).
3. **El acento es UNA palabra por bloque, en otro color**, y en el gancho además en otra familia:
   - «"es caro"» (la objeción) va en sans amarilla y 1,4× más grande (L1@3,6).
   - «Todo un año» (el tiempo) va en serif itálica neón (L1@2,04).
   - «/Año» (la unidad) va en lima (L6@5,46).
   - El dinero que entra va en menta (L3@8,25).
4. **Pila pegada.**
   - La serif se monta sobre la sans: el alto de mayúscula de «Todo» toca la línea de base de «durante». La pila va alineada a la derecha y la serif sobresale 67 px (720) por la izquierda (L1@2,6).
   - «Todos los / cepillos del año» tiene interlineado 0,78 (L2@14,9).
5. **Sin sombra, sin caja y sin contorno** en el texto: blanco puro sobre la pared melocotón #CFB19D.

---

## 1. Tabla de momentos (todo el carrusel)

**Abreviaturas**
- **c24** = cuadros a 24 cps.
- **Fade-L** = fundido letra a letra de izquierda a derecha, ≈ 2 letras por cuadro; cada letra pasa de opacidad 0→1 en 3 c24 con desenfoque 4→0 px.
- **Corte** = aparece o desaparece en 0 cuadros.

### L1 — De-aCijjn1r (gancho)

| t (s) | Qué pasa | Cómo llega | Cuánto vive | Cómo se va | Posición (x, y %) | Letra / color |
|---|---|---|---|---|---|---|
| 0,00–0,08 | **Portada**: 2 c24 con el ESTADO FINAL del diseño (bloque + diente + boca + «Te está mintiendo!!»). Es la miniatura del carrusel. | Ya está | 2 c24 | Corte | — | — |
| 0,08 | Corte al plano A: 3/4, ella a la derecha (x ≈ 75 %) | Corte | 0,84 s | Corte | — | — |
| 0,21–0,33 | «Esto» | **Cae desde −50 px** (1080) + Fade-L, desenfoque 4→0, ease-out; deriva 6 c24 más | Hasta 2,46 | Fundido 1→0 en 4 c24 | x 9–28, y 31 | SF Medium 85 px, blanco |
| 0,42–0,50 | «cuesta», 2.ª línea | Igual: cae 50 px + Fade-L, 3 c24 visibles | Hasta 2,46 | Fundido 4 c24 | x 9–33, y 36 | Igual |
| 0,625–0,75 | Sticker **«CUIDAR»** | **Vuela desde abajo-izquierda**: Δx −240, Δy +75 px; rotación +20° → +5° → 0°; escala 0,85 → 1,0 → **1,05** → 1,0; 4 c24 (ease-out-back) | Hasta 2,83 | **Se desliza a la derecha y se esconde DETRÁS de su cabeza** (oclusión), 4 c24 | x 12–54, y 43–59 | Cápsula azul #0D88E1, letra crema #EFFAE6 |
| 0,625–0,75 | Círculo «$» verde | Brota de detrás de CUIDAR: escala 0,4 → 1,1 → 1,0, sube 150 px en 4 c24; luego deriva −10 px | Hasta 3,0 | Fundido 3 c24 | x 40–46, y 37–42 | #82FCA6 con «$» verde oscuro |
| 0,625 | Billete 3D rotado −20° | Pop en 2 c24 | Hasta 3,1 | Fundido | x 2–17, y 59–70 | Sticker |
| 0,92 | Corte al plano B: frontal, ella centrada. **El texto cruza el corte.** | — | — | — | — | — |
| 1,00–1,125 | Diente «CUIDAME» | Pop: escala 0,5 → 1,1 → 1,0 en 3–4 c24, **detrás de la cabeza** (la gorra tapa la «C») | Hasta 5,4 | Queda en contorno translúcido y se desvanece, 4 c24 (5,375–5,50) | Junto a la cabeza: x 50–75 (plano B) / 75–89 (plano A), y 31–50 | Diente blanco, contorno amarillo #F4E04D de 8 px, etiqueta azul |
| 1,75–1,875 | «durante» | Fade-L (7 letras en 4 c24) | Hasta 2,96 | Fundido + desenfoque, 5 c24 | x 47–80, y 58–64 | SF Semibold 85 px, blanco |
| 2,04–2,17 | «Todo un año» | **La línea entera sube 22 px** + fundido 0→1, 4 c24 | Hasta 2,96 | Fundido + desenfoque, 5 c24 | x 38–81, y 63–71 | Serif itálica 120 px, #F0FF16 |
| 2,46–2,60 | Sale «Esto cuesta» (primero lo de arriba) | — | — | Fundido 4 c24 | — | — |
| 2,79 | Corte al plano A (3/4) | — | — | — | — | — |
| 2,96–3,40 | «Y el que te / diga que / cuidarlos» | **Cada línea CAE 30–50 px** + Fade-L. Arranques: 2,96 / 3,00 / 3,25; ≈ 6 c24 por línea | Hasta 4,96 | Fundido letra a letra, 6 c24 | x 13–47, y 25–43 | SF Medium 85 px, blanco |
| 3,58–3,79 | «"es caro"» | Primero las comillas (3,58). Luego la palabra: escala 0,9→1 + cae 30 px + fundido, 5 c24 | Hasta 4,96 | Fundido 6 c24 | x 9–47, y 44–49 | SF Semibold 119 px, #FFFF88 |
| 4,375–4,46 | Boca: foto recortada con borde blanco de 10 px y menta de 6 px | **Sube desde el borde inferior**: y +15 % → 0 en 3 c24 con rebote; la boca se abre y cierra (4,4–5,4) | 1,1 s | Sale **deslizando abajo-izquierda** fuera del cuadro, 3 c24 (5,42–5,54) | x 11–41, y 77–99, girada −10° | — |
| 4,375–4,625 | «Te está / mintiendo!!» | Pop por palabra, escala 0,6→1 en 2–3 c24 | Hasta 5,0 | Fundido 5 c24 | x 40–65, y 72–81, girado −12° | Manuscrita redonda 54 px, blanco |
| 5,29 | Corte al plano C: frontal más abierto | — | — | — | — | — |
| 5,625 | Subtítulo «Desliza y» | Corte | 0,6 s | Corte | x 50, y 42 | SF Semibold 64 px |
| 6,08–6,96 | 3–4 signos «$» verdes neón 3D | **Brotan del celular**: aparecen a escala 0,5 + fundido, suben 90–135 px en ≈ 12 c24 y se amontonan en racimo | 0,9 s | Fundido 6,75–6,96 (5 c24) | x 23–40, y 69–84 | Relleno #C0FEC1, halo #4ED87A |
| 6,25 / 6,58 | «hagamos» / «cuentas.» | Corte | 0,33 / 0,42 s | Fundido de 2 c24 (7,00–7,04) | x 34, y 45 | SF Semibold 64 px |
| 7,04–7,45 | Plano limpio, sonrisa | — | 0,4 s | Fin | — | — |

### L2 — De-aDOvjnqV («1. Tu cepillo de dientes»)

| t (s) | Qué pasa | Cómo llega | Cuánto vive | Cómo se va | Posición (x, y %) | Letra / color |
|---|---|---|---|---|---|---|
| 0,125 → 2,46 | Subtítulos «Empezamos», «por lo»… | Corte | 0,33–0,67 s c/u | Corte | Centro x 23, y 43 (hueco a la izquierda de la cabeza) | SF Semibold 64 px |
| 1,17–1,63 | **Título «1. Tu cepillo / de dientes»** | Fade-L: línea 1 en 1,17–1,46 y línea 2 en 1,46–1,63 (empieza 7 c24 después) | 1,3 s | Fundido + desenfoque, 3 c24 (2,46–2,58) | x 10–37, y 41–49 | SF Semibold 62 px, −6 %, interlineado 0,9 |
| 1,375–1,50 | **Canasta (HUD)** | Fundido de 3 c24 | **Hasta el final de L5** (persistente) | — | x 11–18, y 11–16 | Ícono blanco relleno 60×60 px |
| 2,67 → 8,0 | «En el», «mercado», «podemos», «encontrar», «paquetes de», «4 cepillos», «de cerda», «suaves,», «con aprox», «un valor de» | Corte | 8–16 c24 c/u | Corte | x 23, y 43 | SF Semibold 64 px |
| 3,29–3,46 | **Tarjeta de producto** (Cepillo de dientes x4, $24.950, Farmatodo) | Primero el contenido en fantasma al 30 % (1 c24). Luego el fondo blanco se **revela en diagonal** de arriba-izquierda a abajo-derecha con borde suave de ≈ 40 % del tamaño de la tarjeta. 100 % en 5 c24. | 5,0 s, quieta | **Se pela**: 8,54–8,875 | x 64–89, y 61–90 (abajo-derecha, sobre su brazo) | Ver §3 |
| 8,50–8,79 | Barra: círculo azul «+» y «Cepillo de dientes» | Círculo: fundido 2 c24. Texto: Fade-L, ≈ 3 letras por c24 | 1,7 s | Fade-L inverso (se apaga de izquierda a derecha) en 4 c24 (10,25–10,42); el «+» se apaga después (10,46–10,54) | Barra, x 21–60 | SF Light 57 px |
| 8,54–8,875 | Salida de la tarjeta | Opacidad 1 → 0,1 en 4 c24 con un barrido de brillo diagonal; luego una **esquina blanca doblada** se retira hacia abajo-derecha en 5 c24 | — | — | — | — |
| 8,54–9,0 | «$» verde 3D + **«$24.950» que nace de la tarjeta** | El «$» sube del celular girando sobre su eje Y. El precio entra con fundido 0→1 en 4 c24 donde estaba la tarjeta. | Hasta 9,6 | Fundido 9,6–9,8 | «$» en x 5–12, y 70; precio en x 30–60, y 75 | Precio SF Semibold 57 px, #B0FFC8 con halo verde de 6 px |
| 10,63–10,92 | Barra: «$24.950» y círculo verde «$» | Total: Fade-L en 4 c24. Círculo: escala 0,6→1 + fundido, 3 c24. | Pasa a L3 | — | x 21–44 | SF Semibold 57 px + círculo #82FCA6 de 42 px |
| 14,17–14,67 | **«Todos los / cepillos del año»** | **Palabra por palabra**: desenfoque 6→0 px + fundido 0→1 + sube 8 px en 3–4 c24. Arranques: 14,17 / 14,21 / 14,29 / 14,50 / 14,58, siguiendo la voz. | 0,75 s | Fundido + desenfoque, 6 c24 (15,17–15,42) | Centro x 50, y 54–65 (pecho) | SF Semibold 81 px, −6 %, interlineado 0,78 |
| 15,0–16,09 | Plano abierto, limpio + barra | — | — | Fin | — | — |

### L3 — De-aC_mDj7U («2. Crema dental»)

| t (s) | Qué pasa | Cómo llega | Cuánto vive | Cómo se va | Posición | Letra / color |
|---|---|---|---|---|---|---|
| 0,00 | Barra heredada «$24.950 ●» (**continuidad entre láminas**) | Ya está | — | — | Barra | — |
| 1,00–1,33 | Título «2. Crema / dental» | Fade-L | 0,5 s | Fundido 3 c24 (1,5) | x 10–37, y 42–49 | Como el «1.» |
| 2,17–2,33 | Tarjeta Colgate (x3, $16.200, Farmatodo) | Revelado diagonal, 5 c24 | 3,0 s | Se pela (5,33–5,83) | x 64–89, y 61–90 | §3 |
| 5,17–5,67 | Barra: «$24.950 ●» se apaga → «+ Crema dental» | Fade-L | 1,9 s | Fade-L inverso (7,25–7,42) | Barra | SF Light |
| 5,5–6,67 | «$» 3D + «+$16.200» suben del celular | Suben ≈ 100 px + fundido | 1,0 s | Fundido 4 c24 | x 20–55, y 60–75 | Menta |
| 7,54–8,42 | **Suma en la barra**: vuelve «$24.950» (7,54–7,75); círculo verde (7,75–7,96); el viejo se apaga en 2 c24 (8,13–8,17); entra «$41.150» con Fade-L en 4 c24 mientras «+$16.200» se escribe a la derecha (8,21–8,42) | — | El incremento vive 0,6 s | El incremento se apaga 9,0–9,17 | Barra | Total blanco + incremento menta #BDF5AD |

Subtítulos: «Ahora la», «podemos», «encontrar», «un paquete», «de 3», «unidades», «Si vives», «solo y», «haces un», «consumo», «moderado,», «puedes», «cubrir parte», «del año.». Van con corte seco en x 23, y 43.

### L4 — De-aCxzDlVV («3. Seda dental»)

Usa el mismo molde que L3.
- **Título** «3. Seda / dental»: 1,0–1,33.
- **Tarjeta** (Seda dental 50 m, $2.600, Tienda D1): entra en 2,67–2,83 y se pela en 6,5–6,83.
- **Barra**: «+ Seda dental» aparece en 5,33–5,67.
- **Dinero que sube**: «$» + «+$2.600» suben del celular en 6,17–7,3.
- **Barra de vuelta a «$41.150»** en 7,33–7,5. El total no suma aún: la doctora calcula «unas 8 unidades al año, nos da un valor de…».
- **Suma anual**: «+$20.800» se escribe a la derecha (10,5–10,83) → el total pasa a «$61.950» (11,0–11,17) → el incremento se apaga (11,83).
- **Cierre**: «al año.» (12,83).

### L5 — De-aDr9jlWG («4. Limpieza dental», la más larga)

| t (s) | Qué pasa | Detalle |
|---|---|---|
| 0–10,67 | **Sin barra** (se oculta durante la explicación clínica) | Subtítulos de 1–2 palabras, centro x 33 %, y 46 %: «Tu higiene / en casa no / reemplaza / una / limpieza / profesional. / La frecuencia / depende / mucho de tu / caso / clínico y / de las / recomendaciones / del / odontólogo. / Hay / pacientes / que / requieren / controles y / limpiezas / periódicas.» |
| 10,67–10,83 | La barra reaparece | Fundido de 3 c24 con «$61.950 ●» |
| 11,83–12,17 | Título «4. Limpieza / dental» | Fade-L |
| 12,96–13,33 | El título se apaga mientras **entra la tarjeta con foto real** | La tarjeta (Limpieza dental, «Desde / $170.000», «Essencia Dental») va **arriba-izquierda**, x 12–41 %, y 31–63 %. Revelado diagonal de arriba-izquierda a abajo-derecha en 8 c24; primero la foto, después el blanco. |
| 13,5–13,83 | Barra «+ Limpieza Dental» | Fade-L |
| 13,83–14,2 | «$» 3D + «+$170.000» suben del celular | x 37–63 %, y 71–75 % |
| 15,0–15,42 | La tarjeta se va | Fundido con retirada a la derecha |
| 16,17 | Barra con «$61.950 ●» | — |
| 17,42–17,96 | «$» 3D brota del celular | Sube ≈ 150 px y gira en Y; a 17,875 se encoge y se apaga |
| 17,92–18,33 | **Suma** | «$61.950» se apaga en 2 c24 → «+$340.000» menta y «$401.950» con Fade-L en 4–6 c24 |
| 19,5–19,83 | El incremento se apaga | — |
| 20,5–21,4 | Cierre | «al año.» |

### L6 — De-aDwyDpy6 (total)

| t (s) | Qué pasa | Cómo llega | Cuánto vive | Cómo se va | Posición (x, y %) | Letra / color |
|---|---|---|---|---|---|---|
| 0,17 → 2,9 | «Entonces,» «sumando» «todo lo» «anterior» «nos da un» «aproximado» | Corte | 0,33–0,67 s | Corte | **Centro x 50, y 54–55** (pecho; ella está centrada) | SF Semibold 64 px |
| 3,29–3,46 | **«$401.950»** | Fade-L, ≈ 2 caracteres por c24, 5 c24 | 5,0 s | Fundido + desenfoque, 7 c24 (8,29–8,58) | x 18–57, y 62–69 | SF Semibold 102 px, #F0F5F7 |
| 5,46–5,75 | **«/Año»** + el precio se recoloca | «/Año» entra con Fade-L a la derecha mientras **«$401.950» se desliza 124 px a la izquierda** en 7 c24 (ease-in-out) para centrar el grupo | 2,8 s | Junto con el precio | Grupo final x 12–74 | Lima #DFFF04, 64 px |
| 6,08 → 8,25 | «¿Aún te» «parece» «costoso» «cuidar tus» «dientes?» **ENCIMA del precio** | Corte | — | Corte | x 50, y 54 | SF Semibold 64 px |
| 9,0 → 12,2 | «Entonces ni» «te imaginas» «cuánto» «cuesta» «perder uno.» | Corte | — | Corte | x 50, y 55 | Igual |
| 12,45–13,35 | **Fundido a negro**, ≈ 22 c24; el audio se corta en 12,23 | — | — | — | — | — |

---

## 2. Sistema de subtítulos

**Cuatro capas, cada una con una regla distinta:**

1. **Subtítulo base, al estilo de CapCut**
   - **Bloques:** 1–3 palabras (media 1,6).
   - **Entrada y salida:** CORTE seco, sin animación.
   - **Duración:** 8–16 c24 por bloque (0,33–0,67 s); un bloque de 1 palabra ≈ 10 c24.
   - **Sincronía:** sale 0–3 c24 ANTES de la sílaba. Medido con la envolvente de voz: «Entonces,» aparece a 0,17 y la voz arranca a 0,17 (L6); «por lo» aparece a 0,583 y la voz a 0,70, es decir 3 c24 antes (L2).
   - **Letra:** SF Pro Semibold de 64 px, blanca, tracking −3 %, sin sombra.
   - **Posición:** **nunca sobre la cara**.
     - Si ella está a un lado del cuadro: en el hueco de pared junto a la cabeza, a la altura de ojos y nariz (centro x 23–34 %, y 42–47 %).
     - Si está centrada: sobre el pecho (x 50 %, y 54–55 %) (L6).
2. **Títulos de capítulo** («1.» a «4.»): misma letra y tamaño que el subtítulo, pero en 2 líneas con interlineado 0,9 y tracking −6 %. Entran con Fade-L (0,3–0,46 s) y salen con fundido de 3 c24. Viven 0,5–1,3 s.
3. **Frase de remate o cifra** («Todos los cepillos del año» de 81 px, «$401.950» de 102 px):
   - Entra palabra por palabra o letra por letra con desenfoque 6→0 px.
   - Vive 0,75–5 s.
   - Sale con fundido y desenfoque en 6–7 c24.
   - Va centrada sobre el pecho.
   - Mientras está en pantalla, el subtítulo base **sigue cambiando ENCIMA** (L6@6,08).
4. **Gancho editorial (solo L1)**
   - Bloque de sans Medium de 85 px, alineado a la izquierda, que **cae línea a línea** (30–50 px, ≈ 6 c24 por línea).
   - La palabra-objeción va en amarillo, 1,4× más grande.
   - El remate va en serif itálica neón.
   - Hay stickers (CUIDAR, diente, boca).
   - Las piezas salen **escalonadas**: primero lo de arriba y al final lo de abajo, 2–4 c24 entre una y otra (L1@2,46–3,12).

**Palabras que cambian de letra o color, y por qué:**
- **Amarillo**: la idea de tiempo o costo que hay que rebatir («es caro», «Todo un año», «/Año»).
- **Menta**: el dinero que se suma («+$16.200», «$24.950» que sale de la tarjeta).
- **Azul**: la acción de «agregar» (el círculo «+» y el precio de la tarjeta).
- **Blanco**: todo lo demás.

---

## 3. Motion graphics (medidas en px de 1080 de ancho)

**A. Barra de carrito acumulativa (HUD)**

Es la pieza que más se repite: de L2 a L5, y pasa de lámina a lámina.
- **Ubicación:** fila en y 11–16 % que arranca en x 11 %.
- **Piezas, de izquierda a derecha:**
  - canasta blanca rellena de 60×60 px (ícono tipo Material «shopping_basket»);
  - 20 px de espacio;
  - un hueco que muestra uno de dos estados:
    - **(a) «agregando»:** círculo azul #0D98FB de Ø 52 px con «+» blanco de trazo 4 px, 15 px de espacio y el nombre del producto en SF Light de 57 px, #FDEEE0;
    - **(b) «total»:** el total en SF Semibold de 57 px #FBEFE6, 14 px de espacio, un círculo verde #82FCA6 de Ø 42 px con «$» verde oscuro (#1F6B2E aprox.), 8 px de espacio y el incremento «+$X» en SF Semibold de 47 px #BDF5AD.
- **Animación de cambio de estado (secuencia exacta, L3@7,2–8,6):**
  1. el texto viejo se apaga con Fade-L en 4 c24;
  2. el círculo viejo se apaga en 2 c24;
  3. el texto nuevo entra con Fade-L en 4–5 c24;
  4. el círculo nuevo entra (escala 0,6→1 + fundido) en 3–5 c24;
  5. el incremento se escribe con Fade-L en 4 c24;
  6. el total viejo se apaga en 2 c24 y el nuevo entra con Fade-L en 4 c24;
  7. el incremento vive 0,6 s y se apaga en 4 c24.
- **Sin caja ni fondo:** solo ícono y texto sobre la pared.

**B. Tarjeta de producto o servicio tipo iPhone (widget de tienda)**
- **Tamaño:** 273×389 px (L2–L4, producto sin fondo) o 310×435 px (L5, con foto).
- **Forma:** radio de 33–35 px, blanco #FFFFFF al 100 %, sombra casi invisible (≈ 0 6 20 rgba(0,0,0,.12)), padding de 30 px.
- **Imagen:**
  - L2–L4: producto recortado y centrado en el 45 % superior.
  - L5: foto con radio de 20 px, inset de 30 px y 225 px de alto.
- **Textos:**
  - nombre: Regular 27 px, #254652;
  - precio: Semibold 33 px, #49B2DF («Desde / $170.000»);
  - tienda: Regular 26 px, #234D5A, con canasta de 22 px.
- **Ubicación:** siempre del lado contrario al texto.
  - L2–L4: abajo-derecha, x 64–89 %, y 61–90 %, sobre el brazo de ella.
  - L5: arriba-izquierda, x 12–41 %, y 31–63 %.
- **Entrada (5–8 c24):**
  - c1: el contenido al 30 %, sin fondo;
  - c2–c5: el fondo blanco se revela con una máscara lineal a 45° que avanza de arriba-izquierda a abajo-derecha, con borde suave de ≈ 40 % de la diagonal;
  - el contenido sube al 100 % en c3–c4.
- **Salida («se pela», 8 c24):**
  - c1–c4: opacidad 1 → 0,1, con una banda de brillo blanca al 30 % que cruza en diagonal;
  - c4–c8: un triángulo blanco con degradado (la página doblada) se encoge hacia la esquina abajo-derecha;
  - desde c4, el precio en menta aparece donde estaba la tarjeta («el dinero sale de la tarjeta»).

**C. «$» 3D neón que brota del celular**
- **Tamaño y color:** ≈ 68×120 px; relleno de #C0FEC1 (centro) a #3ED46A (borde) y halo de 8–12 px #6CFF8C al 50 %.
- **Animación:**
  - nace en la pantalla del celular (y ≈ 83 %) a escala 0,5 con fundido en 3 c24;
  - sube 150 px en 12 c24 con ease-out;
  - **gira sobre Y**: el ancho pasa de 100 % → 20 % → 100 % cada ≈ 16 c24;
  - termina encogiéndose y apagándose en 3 c24.
- **Variantes:** en L1@6,08 salen 3–4 a la vez, en racimo.

**D. Sticker de palabra 3D «CUIDAR»**
- **Tamaño y forma:** 465×210 px. Cápsula inflada azul #0D88E1 con brillo interior #7FC4FF y borde blanco de 6 px; letra condensada heavy en crema.
- **Profundidad:** va **entre el fondo y la persona**, así que su cabeza la tapa.
- **Entrada y salida:** ver L1@0,625 y @2,83.

**E. Stickers de apoyo**
- Círculo «$» de 68 px.
- Billete 3D de 165×140 px rotado −20°.
- Diente «CUIDAME» de 150×250 px, contorno amarillo de 8 px, detrás de la cabeza.
- Boca (foto recortada) de 320×300 px, rotada −10°, con borde blanco de 10 px y menta de 6 px; la boca se abre y cierra.

**Composición de cada lámina como diseño gráfico (4:5)**
- Fila HUD arriba (y 11–16 %).
- Columna de texto en el tercio libre junto a la cabeza (x 6–45 %, y 25–50 %).
- La tarjeta en la diagonal opuesta.
- Las cifras grandes centradas sobre el pecho (y 54–69 %).
- El 30 % inferior queda para manos y celular: de ahí brota el dinero.
- **La portada (cuadro 0) es el estado final del diseño de L1**, para que la miniatura del carrusel se vea llena.

---

## 4. Cámara

- **Planos:** 2 cámaras fijas, frontal (B) y 3/4 desde la izquierda (A), con 3 tamaños de plano (medio, medio corto y primer plano medio).
- **Cortes:** cortes secos cada 0,9–2,5 s (L2: ≈ 10 cortes en 16 s). **Cero zoom digital animado y cero transiciones.** El ritmo lo dan los cortes y el texto.
- **El texto cruza los cortes** (L1@0,92 y @2,79).
- **Color:**
  - pared melocotón #CFB19D;
  - una lámpara práctica cálida a la izquierda que hace un halo amarillo detrás de su hombro;
  - uniforme azul cielo y labios rojos como únicos acentos fríos y saturados;
  - contraste bajo, sombras levantadas y sin viñeta marcada.
- **Cierre:** fundido a negro de ≈ 0,9 s (L6@12,45).
- **Sonido:**
  - **no hay música** (−96 dB después de la voz, L6@12,3);
  - solo voz (≈ −14 dB) y **clics o taps cortos ≈ 8 dB por debajo de la voz** en los eventos del celular y el carrito (L3@5,57, 5,67 y 5,87; L5@17,47 y 17,57). Encaja con el «sonido de teclado de iPhone» que pide Juan.

---

## 5. Top 5 efectos de esta ref para Vivante (recetas a 30 cps, 1080 de ancho)

**1. Letra que llega con fundido letra a letra (la firma de la Dra. Evelyn) — títulos y cifras**
- `txt` en SF Pro Display 600, con `letterSpacing` = −0,06 × tamaño.
- Cada letra i arranca en `t0 + i × 0,6 c30` (≈ 1,6 letras por cuadro). Cada letra pasa en **4 c30** de opacidad 0→1 y desenfoque (`filter: blur`) 4→0 px, con ease-out cúbica.
- **Variante gancho** (cada línea CAE): además, y −50 → 0 px en **8 c30** con ease-out cúbica; la siguiente línea arranca 5 c30 después.
- **Variante remate** (palabra a palabra): cada palabra pasa en 5 c30 de desenfoque 6→0, opacidad 0→1 e y +10→0, siguiendo la sílaba (±3 c30).
- **Salida:** todo junto en 5–8 c30, opacidad 1→0 y desenfoque 0→6.

**2. Gancho de 3 voces en pila pegada**
- **Bloque:** SF 500 de 85 px, blanco, alineado a la izquierda en x 12 %, interlineado 0,95, tracking −6 %.
- **Palabra-objeción:** SF 600 de 119 px (1,4×) en color de acento.
- **Remate:** serif itálica (Instrument Serif Italic) de 120 px, cuya altura de mayúscula **toca** la línea de base de la línea sans de arriba; pila alineada a la derecha y la serif sobresale 100 px por la izquierda.
- **Salida escalonada:** de arriba a abajo, 3 c30 entre piezas, cada pieza con fundido de 5 c30.
- **Para Vivante:** acento en borgoña o crema en lugar del amarillo neón (propuesta, a validar con Juan).

**3. Barra-carrito acumulativa (HUD que suma tratamientos)**
- Fila en y 11–16 %: ícono de 60 px, círculo de acción de 52 px y texto de 57 px.
- **Estado «agregando»:** nombre en SF 300.
- **Estado «total»:** total en SF 600, círculo de 42 px e incremento en SF 600 de 47 px en color secundario.
- **Cambio:** apagar con Fade-L en 5 c30, entrar con Fade-L en 5 c30, círculo con escala 0,6→1 en 4 c30, incremento que vive 0,75 s y se apaga en 5 c30.
- **Clic o tap de teclado iPhone** en cada cambio, a −8 dB de la voz.
- **Persiste entre láminas y reels** (continuidad).
- **Para Vivante:** «Botox + Ácido hialurónico + …» con total por sesión; el «📍 Barranquilla» iría en la fila de arriba (y 5–8 %) para no chocar.

**4. Tarjeta de servicio tipo iPhone: revelado diagonal, se pela y el precio nace de ella**
- **Tarjeta:** 310×435 px, radio de 35 px, blanco, padding de 30 px, foto con radio de 20 px y 225 px de alto, nombre de 27 px, precio de 33 px en color de acento y marca de 26 px.
- **Entrada (8 c30):**
  - c1: contenido al 30 %;
  - c2–c7: máscara a 45° con borde suave del 40 %;
  - contenido al 100 % en c4.
- **Salida (10 c30):**
  - c1–c5: opacidad 1→0,1 + banda de brillo diagonal al 30 % que cruza;
  - c5–c10: triángulo blanco de 120→0 px en la esquina abajo-derecha;
  - desde c5, el precio aparece en su lugar (SF 600, 57 px, halo de 6 px) y vive 1 s.
- **Ubicación:** en la diagonal opuesta al texto.

**5. Cifra protagonista que se recoloca para dejar entrar la unidad**
- «$401.950» en SF 600 de 102 px, tracking −6 %, centrado en y 62–69 %. Entra con Fade-L en 6 c30.
- A los +2 s, la unidad «/Año» (64 px, color de acento) entra con Fade-L a la derecha **mientras el número se desliza −124 px en 9 c30** (ease-in-out) para recentrar el grupo.
- El subtítulo base sigue cambiando **encima** (y 54 %).
- **Salida:** fundido y desenfoque de 9 c30.

**Extras de esta ref**
- **Palabra o sticker DETRÁS de la persona**, con entrada en vuelo: Δx −240, Δy +75, rotación +20°→0, escala 0,85→1,05→1 en 5 c30; sale deslizando detrás de la cabeza en 5 c30 (L1@0,625).
- **Objetos que brotan del celular o la mano** (L1@6,08).

**Ojo, choques con lo que Juan ya dijo:**
- El sticker **puffy 3D «CUIDAR»** y el **«$» dibujado tipo moneda o neón** son justo lo que rechazó el 27-nov («nunca puffy… ni la moneda $ dibujada»). Si se usan, hay que rehacerlos en vidrio o como objeto real.
- Los subtítulos base de esta ref **aparecen con corte**, y los títulos se funden **en el sitio** (letra a letra). Eso choca con la regla interna de efectos-texto («todo texto llega y se va con viaje»).
  - Lo único que viaja aquí es la caída de 30–50 px del gancho y la subida de 8–22 px de los remates.
  - Juan pidió copiar ESTE estilo, así que su pedido manda, pero conviene confirmarle si quiere los cortes secos tal cual.

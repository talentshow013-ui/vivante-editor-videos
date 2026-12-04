# DeCkv81i5Fd — Esencia Dental (Neiva) · Dra. Evelyn Bello · 36 s · 720×1280 · 29,97 cps

> **Dato de Juan (1-dic): este es el sistema de SUBTÍTULOS que quiere copiar para Vivante.** Por eso esta ficha va primero en letra y entradas medidas.

**De qué va:** la doctora, sentada en una cafetería (mesa de terrazo rosa, taza rosa, pared crema, cactus), explica «ir al odontólogo no es como ir a un restaurante… detrás de cada paciente hay un diagnóstico diferente… la ética profesional». Persona hablando a cámara; alterna plano medio (cabeza en y ≈ 27 %) y primer plano (punch-in ≈ 1,6×, cabeza en y ≈ 20 %); 3 s de B-roll de ella atendiendo un paciente (29,5–32,4). Carta del menú como objeto real (3,3–5,9). Cero tarjetas; gráficos mínimos (iconos blancos pequeños). Todo el texto es BLANCO, sin caja, y vive encima de su blusa azul marino (la zona oscura del cuadro), así no necesita sombra.

Medidas: tiras a 30 cps en `~/EditorVideosPro/cache/estudio_vivante/tiras/DeCkv81i5Fd_*.jpg` (0.1, 1.05, 2.0, 2.75, 6.05, 7.25, 10.1, 11.4, 13.4, 14.3, 15.0, 20.5, 21.55, 27.45, 29.3, 33.7, 34.5) + gancho `hojas/DeCkv81i5Fd/g_gancho30.png`. Voz: envolvente de energía por cuadro del wav (`scripts/energia_wav.py`, solo stdlib). Cada cuadro de la tira mide 216×384 → ×5 = px reales a 1080×1920. Precisión: ±1 cuadro, ±5 px de posición, ±10 % en tamaño de letra.

---

## 1. Las 3 familias de letra (con evidencia)

| # | familia probable | evidencia visual | tamaño (px de 1920 de alto) | tracking / interlínea | qué palabras la reciben |
|---|---|---|---|---|---|
| 1 | **Sans grotesca neutra, peso Medium (500)** → **SF Pro Display Medium** (alternativa libre: **Inter Medium**) | «g» de un solo ojo (Diagnosticar, Odontólogo), «a» de dos pisos, «t» con remate cortado en diagonal, «o» casi circular, «Y» de brazos rectos; aperturas amplias; sin remates; mismo dibujo que la UI de iOS | 3 tamaños: **chico ≈ 50 px** (subtítulo palabra a palabra: «Pero en la», «odontología», «diagnóstico»); **medio ≈ 85–95 px** (frases gancho en columnas: «Ir al / Odontólogo», «no es / como ir», «Y es ahí / cuando / empieza / la ética», «Si / No»); **grande ≈ 110–115 px** (palabra sola en primer plano: «Evaluar», «Diagnosticar», «Honestidad») | tracking −1 % a −2 % (letras casi tocándose); interlínea ≈ 0,95 del cuerpo (líneas pegadas) | TODO lo que se dice, salvo el remate |
| 2 | **Misma sans en peso Heavy/Black (800–900)** → **SF Pro Display Heavy** (alt. Inter Black) | la «N» de «No» tiene el mismo dibujo que la Medium pero con astas ~2,5× más gruesas; comparte línea base con la Medium | ≈ 120 px (un poco más grande que la Medium de su línea) | −2 % | solo la NEGACIÓN/el golpe de 1 sílaba: «**No** necesitas» (27,6 s). 1 vez en 36 s |
| 3 | **Serif itálica condensada de alto contraste, peso Regular** → **Instrument Serif Italic** (Google Fonts, gratis; alt. PP Editorial New Italic) | muy estrecha (≈ 0,36 em por letra), trazos finos/gruesos muy marcados, «f» con cola que baja de la línea base (Profesional), «a» itálica de un piso, «T» de travesaño fino (Tratamiento), «A» sin remate pesado | ≈ 125 px en plano medio («A un restaurante», ancho 735 px = 68 %); ≈ 160–170 px en primer plano («Profesional» 625 px, «Tratamiento» 685 px) | tracking 0 a −1 %; se monta ~25 % sobre la línea sans de encima (interlínea ≈ 0,75 de su cuerpo) | el CONCEPTO/remate de la frase, 1 por bloque: «A un restaurante» (2,1 s), «Profesional» (15,5 s), «Tratamiento» (28,5 s). 3 veces en 36 s |

- **Color:** 100 % blanco #FFFFFF en las 3 familias. Ninguna palabra cambia de color: la jerarquía se hace SOLO con tamaño, peso y familia.
- **Sombra:** imperceptible (≤ 10 % negro, desenfoque ~6 px). El contraste lo pone la blusa azul marino: el texto siempre cae en y 52–68 %, encima de la ropa oscura.
- **Proporción de tamaños:** chico 1 · medio 1,8 · grande 2,2 · serif 2,5–3,3 · heavy 2,4.

## 2. Cómo entra cada palabra — medido a 30 cps

Convención: c0 = primer cuadro en que se ve algo. Opacidad estimada a ojo sobre la tira; desplazamiento = posición del centro de la palabra respecto a su posición final (px de 1920, + = más abajo). Voz = inicio de energía en el wav.

### Frase 1 — gancho «Ir al / Odontólogo / no es / como ir / A un restaurante» (0,0–2,8 s, plano medio)

| palabra | voz empieza | c0 | cuadro a cuadro (opacidad · desplazamiento) | cuadros | vs. voz | posición final | letra |
|---|---|---|---|---|---|---|---|
| «Ir al» | 0,133 | 0,200 | 25 % · +10 → 60 % · +5 → 90 % · +2 → 100 % · 0 (0,300); desenfoque ~3 px solo en c0 | 4 | **+2 cuadros después** | alineado a la IZQUIERDA en x 10 %, y 56 % | sans Medium ~90 px |
| «Odontólogo» | ≈ 0,30 (sílaba tónica) | 0,300 | 30 % · +10 → 65 % · +5 → 100 % · 0 (0,400) | 3–4 | 0 | izq. x 10 %, y 59 % (debajo de «Ir al», pegado) | sans Medium ~90 px |
| «no es» | 1,033 | 1,133 | 30 % · +25 → 70 % · +20 → 100 % · +15 (1,200) → sigue subiendo lento hasta 0 en 1,467 (10 cuadros) | 3 de opacidad, 10 de subida | **+3 cuadros** | izq. x 16 %, y 63 % | sans Medium ~90 px |
| — salida de «Ir al» | — | 1,233 | 100 → 60 → 25 → 0 % (1,333), sin moverse | 4 | — | — | la línea más vieja sale primero |
| — salida de «Odontólogo» | — | 1,367 | 100 → 60 → 30 → 0 % (1,467), sin moverse | 4 | — | — | |
| «como ir» | 1,533 | 1,733 | 15 % · +15 (desenfocada) → 60 % · +10 → 90 % · +5 → 100 % · 0 (1,833) | 4 | +6 (entra en la 2.ª sílaba) | alineado a la DERECHA, borde der. en x 87 %, y 63 % — misma línea que «no es», a la otra orilla del cuerpo | sans Medium ~90 px |
| «A un restaurante» | 2,10 (tónica «res-») | 2,067 | 15 % · +50 (desenfoque ~6 px) → 50 % · +35 → 80 % · +25 → 100 % · +15 (2,167) → +5 → 0 (2,267) | 4 de opacidad, 7 de subida (easeOutCubic) | **−1 cuadro (justo con la sílaba)** | centrada x 50 %, y 67 %, ancho 68 %; empuja 15 px hacia arriba la línea «no es / como ir» | **serif itálica ~125 px** |
| — salida de todo el bloque | — | 2,800 | 100 → 50 → 15 → 0 % (2,900), sin moverse; en el mismo cuadro 2,867 entra «llegas,» al 100 % (fundido cruzado) | 3 | — | — | |

### Frase 2 — «Y es ahí / cuando / empieza / la ética → Profesional» (13,57–16,3 s, primer plano tras punch-in)

| palabra | voz empieza | c0 | cuadro a cuadro | cuadros | vs. voz | posición final | letra |
|---|---|---|---|---|---|---|---|
| (corte a primer plano) | — | 13,567 | «diferente.» del plano anterior SIGUE 2 cuadros encima del plano nuevo y se apaga 13,600–13,633 | 2 | — | — | el subtítulo cruza el corte |
| «Y es ahí» | 13,600 | 13,600 | 40 % · +15 (desenfocada) → 70 % · +8 → 100 % · 0 (13,667) | 3 | **0** | alineado IZQ., borde izq. x 13 %, y 55 % | sans Medium ~85 px |
| «cuando» | 14,267 | 14,367 | 20 % · +35 → 60 % · +20 → 85 % · +10 → 100 % · +5 (14,467) → 0 (14,533) | 4 de opacidad, 6 de subida | **+3** | alineado DER., borde der. x 87 %, y 56 % | sans Medium ~85 px |
| «empieza» | 14,700 | 14,700 | 10 % · +35 → 40 % · +25 → … → 100 % · 0 (≈ 14,80) | 4 | **0** | alineado IZQ., x 13 %, y 59 % (debajo de «Y es ahí», pegada) | sans Medium ~85 px |
| «la ética» | 14,933 | 14,967 | 30 % · +15 → 60 % · +10 (15,000) → 90 % · +5 → 100 % · 0 (15,067) | 4 | **+1** | alineado DER., borde der. x 87 %, y 60 % | sans Medium ~85 px |
| → resultado: rejilla 2×2 (izq. «Y es ahí / empieza», der. «cuando / la ética») con el hueco central sobre su cuello/mano | | | | | | | |
| «Profesional» | 15,433 | 15,467 | FUNDIDO CRUZADO: las 4 palabras bajan 100 → 60 → 20 → 0 % (15,467–15,533) mientras «Profesional» sube 20 % · +20 → 60 % · +10 → 100 % · 0 (15,533), en el MISMO sitio | 3 | **+1** | centrada x 50 %, y 59 %, ancho 58 % | **serif itálica ~160 px** |

### Frase 3 — «No / necesitas / Tratamiento» (27,53–29,5 s, plano medio tras punch-out)

| palabra | voz | c0 | cuadro a cuadro | cuadros | vs. voz | posición final | letra |
|---|---|---|---|---|---|---|---|
| (corte a plano medio) | — | 27,533 | — | — | — | — | — |
| «No» | ≈ 27,47 (pegada a «sea..») | 27,567 | 15 % · +30 → 45 % · +20 → 75 % · +10 → 100 % · +5 (27,667) → 0 (27,733) | 4 de opacidad, 6 de subida | +3 | x 17–31 % (ya en su sitio final de la línea completa), y 61 % | **sans Heavy ~120 px** |
| «necesitas» | 28,067 | 28,067 | 15 % · +40 → 45 % · +25 → 70 % · +15 → 100 % · +10 (28,167) → 0 (28,233) | 4 de opacidad, 6 de subida | **0** | x 49–81 % (completa la línea «No necesitas», centrada en 50 %), y 61 % | sans Medium ~100 px |
| «Tratamiento» | 28,500 | 28,467 | 20 % · +65 → 55 % · +30 → 90 % · +25 → 100 % · +25 (28,567) → 0 (28,633) | 4 de opacidad, 6 de subida | **−1** | centrada x 50 %, y 67 %, montada ~25 % bajo «No necesitas» | **serif itálica ~165 px** |
| — salida | — | 29,333 | todo el bloque 100 → 75 → 50 → 30 → 10 % (29,467), sin moverse; corte a B-roll 29,500 | 5 | — | — | |

**Regla que sale de las mediciones:**
- **Entrada «hero» (frases gancho, columnas, palabra grande, serif):** opacidad 0 → 100 % en 3–4 cuadros + SUBIDA de 25–40 px (sans) o 50–65 px (serif) en 6–7 cuadros con easeOutCubic + desenfoque 3–6 px solo en los 1–2 primeros cuadros. Sin escala, sin rebote, sin color.
- **Sincronía:** el texto entra **0 a +3 cuadros DESPUÉS** de que arranca la palabra (media +1,5 cuadros ≈ 50 ms); el serif entra **−1 cuadro** (pegado a la sílaba tónica). Nunca adelantado más de 1 cuadro.
- **El diseño se arma ANTES y se revela en el sitio:** «No» aparece ya en la x donde estará cuando llegue «necesitas»; las columnas izq./der. tienen su borde fijo (bandera a la izquierda en x 13 %, bandera a la derecha en x 87 %).
- **Salida:** fundido de 3–5 cuadros SIN movimiento, en bloque, cruzado con lo que entra en el mismo sitio. La línea más vieja sale primero si el bloque sigue vivo (1,233).

## 3. Sistema de subtítulos completo

| capa | cuándo se usa | palabras a la vez | entrada | salida | posición | letra |
|---|---|---|---|---|---|---|
| **A. Subtítulo corrido** | ~75 % del video (todo lo que no es gancho) | 1–2 (media 1,6): «Pero en la» → «odontología» → «no» → «funciona» → «de esta» → «manera»… | **CORTE SECO**, 100 % en 1 cuadro (medido 7,300 / 7,633 / 10,267 / 11,700); si coincide con un corte de cámara, entra en el mismo cuadro del corte | corte seco a la siguiente (cambia cada 5–15 cuadros, ~0,33 s por palabra) | centrado x 50 %, y 57 % (sobre la blusa, debajo del cuello) | sans Medium ~50 px |
| **B. Frase gancho en columnas** | 1 por bloque de idea (0,1 · 13,6 · 33,9) | 2–4 palabras que se acumulan | entrada hero (fundido 3–4 + subida 25–40 px) palabra por palabra, al decirla | fundido 3 cuadros en bloque | izq. bandera en x 10–16 % / der. bandera en x 87 %; y 55–63 % (a los lados del cuello o de las manos) | sans Medium ~85–95 px |
| **C. Palabra sola grande** | tras un punch-in, para enumerar (Evaluar / Diagnosticar / Honestidad, 20,7–24) | 1 | entrada hero (4 cuadros, subida 40–55 px) 1 cuadro después del corte | fundido cruzado 3 cuadros con la siguiente | centrada x 50 %, y 59 % | sans Medium ~110–115 px |
| **D. Remate serif** | la palabra-concepto que cierra el gancho (3 en 36 s) | 1–3 | entrada hero con subida mayor (50–65 px), −1 cuadro respecto a la voz | fundido en bloque con su frase | centrada x 50 %, y 59–67 %, debajo de la línea sans y montada 25 % | serif itálica ~125–170 px |
| **E. Palabra en la mano** | gesto con las manos («Si» mano izq., «No» mano der., 33,9 / 34,8) | 1 | entrada hero (3 cuadros, subida ~25 px) | se queda hasta el fundido a negro final | junto a cada mano: x 16 % / x 87 %, y 51 % | sans Medium ~75 px |

- Todo va DELANTE de ella (no hay texto detrás de la persona) y nunca tapa la cara: banda y 51–68 %.
- Cuando aparece un icono que «dice» la palabra (los $ de 6,23), el subtítulo A desaparece: el icono reemplaza la palabra.
- El subtítulo cruza los cortes de cámara 1–2 cuadros (13,567) para que el corte no se sienta.

## 4. Tabla de momentos (todo el video)

| t (s) | qué pasa | CÓMO llega | vive | CÓMO se va | posición (x,y) | letra/color |
|---|---|---|---|---|---|---|
| 0,00–2,80 | gancho «Ir al / Odontólogo / no es / como ir / A un restaurante» | ver frase 1 | 2,7 s | fundido 3 cuadros | columnas izq./der. y 56–67 % | B + D |
| ≈2,70 | corte a plano lateral (ella gira) | corte seco | — | — | — | — |
| 2,867–5,9 | «llegas,» «miras el» «menú,» «eliges» «lo que» «deseas y» | corte seco, cada 0,3–0,7 s | — | corte | 50 %, 57 % | A |
| 3,33 | la carta del menú entra en cuadro (objeto real, desde la izquierda) | — | 2,7 s | — | — | — |
| 6,233 / 6,367 | ICONOS «$» (2) | aparecen al 100 % en 1 cuadro, sin movimiento | 0,9 s | desaparecen con el plano | x 37 %, y 59 % / x 73 %, y 66 % | blanco, ~60 px, sans Medium |
| 7,300 | corte a plano medio + «Pero en la» → 7,633 «odontología» → «no» → «funciona» → «de esta» → «manera» → «porque» → «detrás» | corte seco | — | — | 50 %, 57 % | A |
| 10,100 / 10,267 / 10,467 | ICONOS DE PERSONA ×3 (uno por golpe de voz: «detrás / de cada / paciente») | cada uno: primero la cabeza (círculo) y al cuadro siguiente el cuerpo; nace 5–7 % a la IZQUIERDA de su sitio y se desliza a la derecha en 4 cuadros (easeOut) con fundido 2 cuadros; desfase 5–6 cuadros | 3,4 s | corte de cámara 13,567 | fila en y 71 %, x 30 / 50 / 66 % | blanco, cabeza Ø ~55 px, hombros con degradado a transparente abajo; ancho total ~90 px |
| 11,500 / 11,733 / 11,767 | ICONOS DE DOCUMENTO ×3 (central primero; luego izq. y der., 1 cuadro entre ellos) | fundido 2–3 cuadros + baja ~10 px | 2 s | corte 13,567 | fila en y 63 %, sobre cada persona | blanco, ~60×75 px; el derecho con «X» |
| 11,33–13,6 | «hay un» «diagnóstico» «completamente» «diferente.» | corte seco | — | — | 50 %, 57 % | A |
| 13,567 | PUNCH-IN (mismo plano, ≈ 1,6×) | corte seco | — | — | — | — |
| 13,600–15,533 | rejilla «Y es ahí / cuando / empieza / la ética» → «Profesional» | ver frase 2 | 2 s | fundido cruzado | izq. x 13 % / der. x 87 %, y 55–60 % | B + D |
| 16,30 | corte a plano medio + «porque no» «se trata» «de» «venderte» «el» «tratamiento» «que está» «de moda,» «sino que» «se trata» «de» | corte seco | — | — | 50 %, 57 % | A |
| 20,667 | PUNCH-IN + «Evaluar» (20,700) | entrada hero 4 cuadros, subida 55 px | 0,9 s | fundido cruzado 2–3 cuadros | 50 %, 59 % | C ~115 px |
| 21,600 | «Diagnosticar» | 15 % · +40 → 45 % · +30 → 75 % · +15 → 100 % · +10 (21,700) → 0 (21,800) | 1,2 s | fundido cruzado | 50 %, 59 %, ancho 64 % | C ~110 px |
| 22,80 | «Honestidad» | igual | 1,2 s | corte | 50 %, 59 % | C ~110 px |
| 24,0–27,5 | plano medio/primer plano: «tratamiento» «requieres,» «incluso» «cuando la» «respuesta» «sea..» | corte seco | — | — | 50 %, 57 % | A |
| 27,533–29,5 | PUNCH-OUT + «No necesitas Tratamiento» | ver frase 3 | 1,9 s | fundido 5 cuadros | y 61 / 67 % | Heavy + Medium + serif |
| 29,500–32,45 | B-ROLL: ella con lentes atendiendo a un paciente (guantes azules), luz cálida | corte seco | 3 s | corte | — | subtítulo A sigue: «Porque» «como» «profesionales» «que» «cuidan tu» «sonrisa» «significa» |
| 32,50 | vuelta al plano medio: «también» «cuando» «intervenir» | corte seco | — | — | 50 %, 57 % | A |
| 33,90 / 34,767 | «Si» junto a la mano izq. / «No» junto a la mano der. | entrada hero 3 cuadros, subida ~25 px | hasta el final | se quedan durante el fundido a negro | x 16 %, y 51 % / x 87 %, y 51 % | E ~75 px |
| 35,17–35,67 | FUNDIDO A NEGRO | opacidad del plano 100 → 0 % en 15 cuadros; el subtítulo A sale antes (35,17) | — | — | — | — |

## 5. Motion graphics (lo poco que hay, medido)

- **Iconos blancos planos «que dicen la palabra»** ($, persona, documento): blancos 100 %, sin contorno ni caja, 55–75 px, colocados en una cuadrícula de 3 columnas (x 30 / 50 / 66 %) sobre la blusa oscura. Uno por golpe de voz, desfase 5–6 cuadros. Persona = círculo Ø 55 px + hombros (semicírculo ~90 px) con degradado blanco 100 % → 0 % hacia abajo. Documento = hoja con esquina doblada, la tercera con «X». Entrada: aparece la cabeza 1 cuadro antes que el cuerpo; desliza 5–7 % de izquierda a derecha en 4 cuadros. Salida: con el corte de cámara.
- **Objeto real como gráfico:** la carta del menú (3,3–5,9) hace de «tarjeta»: ella la abre y la mira mientras el subtítulo corre.
- No hay vidrio, tarjetas, bolitas ni sonido de teclado visible; el valor está en la letra.

## 6. Cámara

- 2 encuadres del mismo plano fijo (sin movimiento de cámara): medio (mesa + taza, cabeza y ≈ 27 %) y primer plano (punch-in ≈ 1,6×, cabeza y ≈ 20 %). Cambio cada 2–6 s, en el borde de una idea (13,567 in · 16,30 out · 20,667 in · 24,0 · 27,533 out · 32,50).
- 1 B-roll de 3 s (ella trabajando) con el subtítulo corrido encima.
- Cortes secos siempre; único efecto de cámara: fundido a negro final 15 cuadros.
- Color: cálido pastel (terrazo rosa, taza rosa, pared crema, verde del cactus), piel cálida, labial rojo; luz de día suave, sin viñeta, sin grano. Muy cercano al beige + borgoña de Vivante.

## 7. Top 5 efectos para Vivante (recetas en números)

1. **Sistema de 2 capas de subtítulo (copiar tal cual):**
   - Capa A (corrido): SF Pro Display Medium 50 px, blanco, tracking −1,5 %, centrado x 540, y 1094 (57 %); 1–2 palabras; CORTE SECO entre chunks; entra 0–2 cuadros después de la voz.
   - Capa B/C/D (gancho): solo en 1 frase por idea; entrada `alpha 0→1 en 4 cuadros (lineal)`, `y +35 px → 0 en 7 cuadros (easeOutCubic)`, `blur 5→0 px en 2 cuadros`; salida `alpha 1→0 en 3 cuadros` en bloque.
   - Sonido: tap/clic de teclado iPhone SOLO en cada palabra de la capa B/C/D (no en la A, saturaría).
2. **Columnas a los lados de la cara** (13,6): columna izq. con bandera a la izquierda en x 140 px; columna der. con bandera a la derecha en x 940 px; y 1055–1150 px; Medium 85–90 px; las palabras se alternan izq./der. según se dicen (izq., der., izq., der.); el hueco central (x 380–700) queda para la cara/cuello. Para Vivante: «Tu piel / no necesita / más / producto».
3. **Remate en serif itálica que reemplaza la frase** (15,47): las 3–4 palabras sans se funden 3 cuadros mientras entra en el mismo sitio 1 palabra en Instrument Serif Italic 160 px (ancho ~60 %), subida 50–65 px en 6 cuadros. Para Vivante: «natural», «Armonía», «Confianza». Tono beige claro #F3E6D6 si Juan quiere color (la ref es blanco).
4. **Línea con palabra Heavy + Medium + serif debajo** (27,57): «**No** necesitas» (Heavy 120 + Medium 100, línea maquetada completa desde el principio, cada palabra se revela en su sitio) + «Tratamiento» serif 165 px montado 25 % debajo. Para Vivante: «**No** necesitas / *Cirugía*».
5. **Iconos blancos que reemplazan la palabra** (6,23 / 10,10): 3 iconos blancos 55–75 px en fila (x 324 / 540 / 713 px, y 1365 px), uno por golpe de voz con desfase 5–6 cuadros; nacen 60 px a la izquierda y deslizan en 4 cuadros; mientras están, el subtítulo A se calla. Para Vivante: gota, jeringa, calendario; o 3 siluetas «paciente».

### Choque con nuestras reglas (decide Juan)
La ref **se va con fundido en el sitio** (3–5 cuadros, sin moverse) y la capa A **entra y sale por corte seco**. La regla Glow vigente (`feedback_texto_llega_y_se_va`, guardia en `ensamblar.py`) prohíbe fundirse en el sitio. Si Juan confirma «copiar el sistema de la Dra. Evelyn», hace falta una excepción para Vivante (o añadir a la salida una subida de −15 px + desenfoque 4 px, que se ve casi igual).

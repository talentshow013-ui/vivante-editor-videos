# DeNdE-oi3h5 — Esencia Dental (Dra. Evelyn Bello) · «¿Hace cuánto quieres cambiar tu sonrisa?» (22 s)

**De qué va / formato:** la doctora (gafas, blusa azul marino, sostiene un instrumento dental como «micrófono») vende diseño de sonrisa con financiación: gancho con B-roll macro de una boca, tarjeta **antes/después** con chips de material, contador gigante **«36» cuotas detrás de su cabeza** y llamada a la acción («Agenda tu cita… haciendo clic en el enlace»). Persona hablando + 1 inserto B-roll + motion.
Fuente: 720×1280 a **29,97 cps** (aquí cada cuadro de la tira es un cuadro real: es la ref más fiable para contar cuadros).

---

## 0. LO PRIORITARIO (subtítulos que Juan quiere copiar)

### 0.1 Letra (3 familias + acento)
| familia | nombre probable | evidencia visible | dónde la usa | tamaño (px en 1920) | tracking / interlineado | color |
|---|---|---|---|---|---|---|
| **Sans media** | **SF Pro Display Medium** (alternativa: Inter Medium) | neo-grotesca de aperturas cerradas: terminales de «e», «a», «s» horizontales; «a» de dos pisos; «t» con corte recto y travesaño corto; «Q/C» redondas; sin remates | subtítulo base y palabras-frase blancas («Hace cuanto», «quieres cambiar», «Financiamos», «Antes», «Después», «Cuotas») | base **≈ 68–70 px**; frase héroe **≈ 110–120 px**; «Antes/Después» ≈ 93; «Cuotas» ≈ 103; «Financiamos» ≈ 82 | **−2 %**; héroe de 2 líneas con interlineado **0,85–0,92** | blanco #FFFFFF, sombra muy suave (0/2/8 px negro 25 %) |
| **Sans negra** | **SF Pro Display Black/Heavy** (alt.: Gilroy Black) | trazo muy grueso, contraformas pequeñas, «3» y «6» anchos y redondos, sin remates | solo el número gigante «36» | altura de cifra ≈ 465 px (cuerpo ≈ 640 px) | 0 % | amarillo limón **#FFE600** sólido |
| **Serif itálica condensada** | **Instrument Serif Italic** (Playfair Italic NO: Playfair es más ancha y con terminales de bola; aquí la letra es estrecha, de alto contraste, con terminales en gota) | contraste alto fino/grueso, muy condensada, «T» con asta inclinada, «a» de un piso, letras casi tocándose | **la palabra-promesa**: «*Tu sonrisa*», «*tu tratamiento*» | ≈ 120–140 px (≈ 1,5× la sans que acompaña) | **−3 a −5 %** (letras casi pegadas) | amarillo limón #FFE600 |

Regla de color: **blanco = lo que se dice; amarillo = lo que el cliente gana** («Tu sonrisa», «tu tratamiento», «36» cuotas). Una sola palabra/frase amarilla por bloque.

### 0.2 Entrada de cada palabra (medido a 29,97 cps, cuadros reales)
**Palabra héroe (sans o serif) = «desenfoque + fundido en el sitio», 4 cuadros (133 ms), sin escala ni desplazamiento:**
| cuadro | opacidad | desenfoque (px a 1080) | escala | Δy |
|---|---|---|---|---|
| 0 | ≈ 0,30 | ≈ 10 | 1,00 | 0 |
| 1 | ≈ 0,60 | ≈ 6 | 1,00 | 0 |
| 2 | ≈ 0,85 | ≈ 2 | 1,00 | 0 |
| 3 | 1,00 | 0 | 1,00 | 0 |

Medido en: «Hace» 0,300→0,400 · «cuanto» 0,433→0,533 · «quieres» 0,967→1,067 · «cambiar» 1,167→1,267 · «Tu sonrisa» 1,667→1,767 · «Financiamos» 12,500→12,600 · «tu tratamiento» 13,033→13,133. Siempre 4 cuadros.
- **Las palabras nacen ya en su sitio final** (la frase completa se maqueta antes y se revela palabra a palabra): «cuanto» entra debajo de «Hace» en su posición definitiva.
- **Separación entre palabras = la de la voz** (aquí 3–6 cuadros).
- **Salida:** el mismo perfil al revés en 3–4 cuadros, **en orden inverso** (la última que entró sale primero): «cambiar» se apaga 1,500→1,600 y «quieres» 1,600→1,667; en el mismo cuadro (1,667) ya nace «Tu sonrisa». «Hace cuanto» sale junto 0,800→0,900.
- **Cuánto vive la frase completa antes de cambiar:** 0,23–0,27 s en el gancho («Hace cuanto» completa 0,533→0,800; «quieres cambiar» 1,267→1,500; «Tu sonrisa» 1,767→2,033); 0,9 s en «Financiamos tu tratamiento» (13,133→14,033).

**Subtítulo base = corte seco** (aparece entero en 1 cuadro, se va en 1 cuadro), bloques de 1–2 palabras / ≤ 13 caracteres, cortados por tiempo y no por gramática («dientes a», «transformar tus», «clic en»). Duración 0,17–0,67 s. Sin hueco entre bloques salvo silencios.

---

## 1. Tabla de momentos

| t (s) | qué pasa | CÓMO llega | cuánto vive | CÓMO se va | posición (x,y % de 1080×1920) | letra / color |
|---|---|---|---|---|---|---|
| 0,00–0,30 | Ella ríe a cámara, sin texto (9 cuadros) | — | — | — | — | — |
| 0,30 | «Hace / cuanto» (2 líneas) | palabra a palabra, blur+fundido 4 cuadros (0,300 y 0,433) | 0,5 s | blur+fundido 4 cuadros juntas (0,800→0,900) | centrado x 50 %; líneas y 58 / 64 % (pecho, sobre el instrumento) | sans Medium ≈ 120 px blanco, interlineado 0,9 |
| 0,93 | **Corte a B-roll macro** de una boca sonriendo en penumbra | **destello de luz fría** azul-blanca que se apaga en 5 cuadros (0,933→1,100) | 1,3 s | destello frío que sube 5 cuadros (2,067→2,200) y corte 2,233 | pantalla completa | — |
| 0,97 | «quieres / cambiar» | palabra a palabra, 4 cuadros c/u (0,967; 1,167) | 0,5 s | orden inverso: «cambiar» 1,500→1,600, «quieres» 1,600→1,667 | x 50 %; y 57 / 62 % | sans Medium ≈ 110 px blanco, interlineado 0,85 |
| 1,67 | **«*Tu sonrisa*»** | blur+fundido 4 cuadros (1,667→1,767), en el cuadro en que sale «quieres» | 0,37 s | fundido 3 cuadros dentro del destello (2,033→2,133) | x 50 %, y 58 % (sobre los labios del B-roll) | Instrument Serif Italic ≈ 140 px amarillo #FFE600, tracking −4 % |
| 2,23 | Vuelve la doctora; subtítulo base | corte seco con el corte de cámara | — | — | x 50 %, y 60 % (pecho) | sans Medium ≈ 68 px blanco |
| 2,2–6,1 | Base: «pero sigues» 2,17 · «es» 2,67 · «esperando» 3,00 · «el» 3,33 · «momento» 3,50 · «perfecto,» 3,67 · «hoy» 4,67 · «puedes» 4,83 · «transformar tus» 5,00 · «dientes a» 5,67 | corte seco | 0,17–1,0 s | corte seco | x 50 %, y 60 % | igual |
| 6,13 | **Tarjeta «Antes»** (foto de sonrisa) | **crece desde el centro**: ancho 30 % → 39 % → 48 % → 50 % → 54 % → 55 % en 6 cuadros (6,133→6,300), ease-out, opacidad 1 desde el 1.er cuadro. Rótulo «Antes» blur+fundido 3 cuadros (6,167→6,233) | 0,8 s | transformación (ver 6,87) | tarjeta x 23–77 %, y 57–72 %; «Antes» encima, y 51 % | foto a color; rótulo sans Medium ≈ 93 px blanco |
| 6,87 | **Antes → Después** | 2 cuadros de **aberración cromática** (bordes cian/rojo, 6,867–6,900) → foto pasa a **blanco y negro** 5 cuadros (6,933–7,033) → fundido cruzado 2 cuadros a la foto «después» en color (7,067→7,100). «Antes» se funde 6,900→6,933; «Después» blur+fundido 7,067→7,133 | 2,8 s | — | igual | igual |
| 7,43 | Chip **«Resina»** | aparece en 1 cuadro ≈ 8 px más abajo y sube a su sitio en 1 cuadro | 2,5 s | con la tarjeta | x 27–43 %, y 74 % (bajo la tarjeta, izquierda) | píldora celeste #8FD3F4, texto azul #1E6FA8, sans Medium ≈ 30 px |
| 7,73 | Chip **«Lente cerámico»** | entra **girado ≈ +8° y desplazado (+15 px x, +15 px y)**, se endereza en 3 cuadros (7,733→7,800) | 2,2 s | con la tarjeta | x 45–73 %, y 74 % | píldora amarilla #F6E27A, texto ocre #8A6A00, resplandor suave amarillo debajo (blur ≈ 20 px, 30 %) |
| 9,9–10,0 | Se van tarjeta + chips | — | — | corte seco con el jump-cut | — | — |
| 10,17–12,3 | Base: «Y para» · «que nada» 10,33 · «te» 10,83 · «detenga» 11,17 · «en» 11,5 · «esencia» 11,67 · «dental,» 12,0 | corte seco | — | — | x 50 %, y 60 % | — |
| 12,50 | **«Financiamos / *tu tratamiento*»** | «Financiamos» blur+fundido 4 cuadros (12,500→12,600); «tu tratamiento» 4 cuadros (13,033→13,133) | 1,5 s | blur+fundido 4 cuadros juntas (14,033→14,133) | x 50 %; y 52 / 54 % — **las 2 líneas se montan** (interlineado ≈ 0,6: la serif tapa la parte baja de la sans) | «Financiamos» sans Medium ≈ 82 px blanco · «tu tratamiento» Instrument Serif Italic ≈ 122 px amarillo |
| 14,20 | **Contador gigante «24 → 36» DETRÁS de su cabeza** | opacidad 0,3→0,6→0,85→1 en 3 cuadros mientras ya cuenta; **1 número por cuadro** de 24 a 34 (14,20→14,53), luego frena: 34 dura 4 cuadros, 35 dura 3, **36 a los 14,767** (18 cuadros = 0,6 s, ease-out) | 0,77 s quieto en 36 | fundido 5 cuadros sin moverse (15,533→15,667) | x 11–88 % (≈ 835 px de ancho), y 15–39 %; **la cabeza y el pelo quedan delante** (recorte de la persona) | SF Pro Black ≈ 640 px de cuerpo, #FFE600 |
| 14,87 | «Cuotas» (base, más grande) | blur+fundido 3 cuadros (14,867→14,933) **3 cuadros después de aterrizar el 36** | 1,0 s | se funde 15,80→15,93 mientras entra «así que» | x 50 %, y 60 % | sans Medium ≈ 103 px blanco |
| 15,83–21,1 | Base: «así que» · «ya no hay» 16,17 · «excusas» 16,67 · «para» 17,17 · «seguir» 17,5 · «esperando.» 17,67 · «Agenda tu» 18,5 · «cita y» 19,0 · «valoración» 19,33 · «haciendo» 19,83 · «clic en» 20,17 · «el» 20,67 · «enlace.» 20,83 | corte seco | 0,17–0,67 s | corte seco | x 50 %, y 60 % | sans Medium ≈ 68 px blanco |
| 21,1–21,87 | Ella sonríe sin texto; fin sin logo ni fundido | — | — | — | — | — |

---

## 2. Sistema de subtítulos (resumen)
- **3 capas:** (a) base corte seco 1–2 palabras ≈ 68 px en y 60 %; (b) frase héroe blanca 2 líneas ≈ 110–120 px con blur-in 4 cuadros por palabra; (c) palabra-promesa en serif itálica amarilla ≈ 120–140 px con el mismo blur-in, a menudo montada sobre la línea sans.
- **Cuántas a la vez:** base 1–2; héroe hasta 2 líneas (2–3 palabras).
- **Antes/después de la voz:** sin audio no se puede afirmar al cuadro; por imagen, cada palabra héroe arranca en el cuadro en que la boca empieza la palabra (±1 cuadro) y en los cortes de cámara el bloque base entra en el mismo cuadro del corte. (Cruce con audio pendiente del coordinador.)
- **Respecto a la cara:** todo bajo la barbilla (y 51–64 %), centrado sobre el instrumento que sostiene; solo el «36» va arriba, **detrás** de la cabeza.

## 3. Motion graphics
- **Tarjeta antes/después:** 588 × 297 px, radio ≈ 30 px, borde 2 px blanco 35 %, sombra 0/10/30 px negro 30 %. Entrada por **escala desde el centro 0,55 → 1,0 en 6 cuadros** (ease-out; los anchos medidos 30→39→48→50→54→55 % del cuadro). Cambio antes→después: **glitch RGB 2 cuadros (desfase cian/rojo ≈ 6 px) → B/N 5 cuadros → fundido cruzado 2 cuadros a color**.
- **Chips de material:** píldoras ≈ 66 px de alto, radio completo, padding 22 px, texto sans Medium 30 px; el 1.º sube 8 px en 1 cuadro, el 2.º entra girado +8° y se endereza en 3 cuadros; resplandor del color de la píldora debajo (blur 20 px, 30 %).
- **Contador detrás de la cabeza:** cifra gigante amarilla, recorte de persona encima, conteo 24→36 con 1 número/cuadro y frenado final (últimos 2 números 4 y 3 cuadros), aterriza justo antes de que diga «Cuotas».

## 4. Cámara
- Plano fijo frontal en 2 escalas (≈ 1,0 y ≈ 1,1), **jump-cut cada 0,5–1,5 s**, cortes secos.
- **Inserto B-roll macro** (0,93–2,23) con **destello de luz fría de 5 cuadros** a la entrada y a la salida (sube exposición + tinte azul #9DB6FF, luego se asienta en la gradación cálida y oscura del B-roll).
- Color: piel cálida, fondo crema con luz de ventana, lámpara dental fría; contraste suave. B-roll: low-key, negros profundos, piel rojiza.
- Final seco sin logo.

## 5. Top 5 para Vivante (receta en números)
1. **Contador gigante detrás de la cabeza** (cuotas, % de descuento, nº de sesiones): cifra SF Pro Black cuerpo 640 px, color de acento (borgoña #7A1F35 o beige claro sobre fondo oscuro), x 50 %, y 15–39 %, **máscara de persona encima**; opacidad 0→1 en 3 cuadros; cuenta `inicio = final − 12` a 1 número/cuadro y los 2 últimos a 4 y 3 cuadros; quieto 0,75 s; sale con fundido 5 cuadros. La palabra («cuotas», «sesiones») entra 3 cuadros después del aterrizaje. Sonido: tic por número + golpe al aterrizar.
2. **Frase héroe palabra a palabra con blur-in de 4 cuadros** (opacidad .3/.6/.85/1, blur 10/6/2/0 px, sin mover): sans Medium 110–120 px blanca, 2 líneas, interlineado 0,9, maquetada antes y revelada en su sitio; sale en orden inverso en 3–4 cuadros.
3. **Palabra-promesa en Instrument Serif Italic** 1,5× la sans, tracking −4 %, en color de acento, montada sobre la línea sans (interlineado 0,6): «Financiamos / *tu tratamiento*» → «Agenda / *tu valoración*».
4. **Antes/después con glitch**: tarjeta 588×297 r 30 que crece 0,55→1 en 6 cuadros; a la palabra «después»: RGB split 2 cuadros + B/N 5 cuadros + fundido 2 cuadros a color; chips de técnica (p. ej. «Láser diodo», «3 sesiones») que entran (1.º sube 8 px, 2.º girado +8°→0 en 3 cuadros) con resplandor de su color.
5. **Gancho con B-roll macro y destello frío**: corte a plano detalle (piel/labios/zona tratada) con destello azul-blanco de 5 cuadros de entrada y de salida, frase héroe blanca encima y palabra-promesa en serif itálica de color.

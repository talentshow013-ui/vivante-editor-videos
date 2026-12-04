# Grupo A — Esencia Dental (Dra. Evelyn Bello, Neiva) · RESUMEN

Refs: Df3CRfUCmc0 (41 s, nota de voz) · DfKmqvsiIbf (110 s, radiografía) · De2Bvn7inCV (28 s, bolitas 1-2-3) · DeNdE-oi3h5 (22 s, antes/después + contador 36).
Medición: tiras a 30 cps (`tiras/<id>_<t>.jpg`, 40 tiras) + cuadros de 360×640 para la letra (`tiras/<id>_letras.jpg`). Tres refs son de 23,976 cps (precisión ±0,04 s); DeNdE es de 29,97 cps (cuadro a cuadro real: la más fiable para contar).
**Sin análisis de audio** (lo cruza el coordinador con las listas de tiempos de las fichas Df3 y DfKmq, sección 0.3).

> ⚠️ **Choque con una regla vigente — decide Juan, no el editor:** el sistema de la Dra. Bello hace llegar e irse el texto **en su sitio** (desenfoque + fundido, o golpe de 1 cuadro, y salida con fundido). La skill `efectos-texto` y la memoria «El texto LLEGA y SE VA (regla Glow)» lo prohíben («nunca aparece ni se funde en el sitio»). Juan dijo que quiere copiar **estos** subtítulos («uf, qué bacano los subtítulos»). Según CLAUDE.md manda su palabra más reciente, pero hay que **confirmarle** que para Vivante se acepta el blur-in en el sitio (y quizá la guardia de `ensamblar.py` necesite una excepción por cliente).

---

## 1. El sistema de subtítulos «Evelyn Bello» (lo que Juan quiere copiar)

Tres capas que se repiten en las 4 refs:

| capa | cuándo | entrada | vida | salida | letra / tamaño (px en 1920) | dónde |
|---|---|---|---|---|---|---|
| **A. Base** | 90 % del habla | **corte seco**, 1 cuadro, en el cuadro de inicio de la palabra; en un corte de cámara entra en el mismo cuadro del corte | 0,17–0,87 s (media ≈ 0,5 s) | corte seco, reemplazo sin hueco; se borra solo en silencios ≥ 0,15 s | **SF Pro Display Medium**, blanco, 57–70 px, tracking −2 %, sombra 0/2/6 negro 30 % | x 50 %, y 51–68 %: **justo bajo la barbilla** |
| **B. Frase héroe** | gancho y 2–4 frases clave | **palabra a palabra, cada una nace en su sitio final** (frase maquetada antes) con **desenfoque + opacidad en 4 cuadros** (α .30/.60/.85/1 · blur 10/6/2/0 px · sin escala ni movimiento); una palabra nueva cuando la dice (2–6 cuadros entre palabras) | 0,23–1,0 s completa | mismo perfil al revés en 3–4 cuadros (orden de lectura en DfKmq, orden inverso en DeNdE) o golpe de corte | SF Pro Medium 78–120 px blanca, 2 líneas, interlineado 0,85–0,92 | pecho, o al lado de la cara / en la pared vacía tras un punch-in |
| **C. Palabra-promesa** | 1 por frase héroe | igual que B, o **golpe de 1 cuadro con punch-in** (Df3) | 0,4–2,5 s | fundido 4–10 cuadros, a veces con deriva hacia arriba ≈ 75 px | **Instrument Serif Italic**, 1,2–1,5× la sans que acompaña (o 178–200 px si va sola), tracking −3/−5 %, **amarillo limón** (#F3EE2A / #FFE600) o blanco | montada sobre la línea sans (interlineado 0,6–0,85) |

Bloques de la capa A: **≤ 2 palabras / ≤ 12–13 caracteres, partidos por tiempo y no por gramática** («algo. Esa», «pierde, la», «dientes a», «clic en»). Es el patrón de subtítulo automático (estilo CapCut) dejado tal cual.

Variantes de entrada vistas:
- **Acumulativa** (voz de la paciente, Df3@0,1–5,1): la 1.ª palabra de cada línea entra seca y reemplaza la línea anterior; las siguientes se suman con blur-in de 2–4 cuadros **subiendo ≈ 12 px**; cada palabra vieja se queda hasta que la nueva ocupa su hueco.
- **Letra a letra de izquierda a derecha** con blur (De2B@5,67–6,33): 4–5 cuadros por palabra.
- **Bloque entero** blur-in 5–6 cuadros (De2B@2,13).

### Receta en código (canvas 2D, 30 cps)
```js
// perfil de entrada héroe (4 cuadros) — medido en DeNdE@0,300/0,433/1,667/12,500/13,033
const BLUR_IN = [{a:.30,b:10},{a:.60,b:6},{a:.85,b:2},{a:1,b:0}]; // b = px de blur a 1080 de ancho
// salida = BLUR_IN al revés en 3–4 cuadros; sin translate ni scale
// base: corte seco; bloques ≤2 palabras/≤12 car.; t_in = inicio de la palabra (±1 cuadro); fin = inicio del siguiente bloque
const BASE  = {font:'500 58px "SF Pro Display"', tracking:-0.02, y:0.52*1920, sombra:'0 2px 6px rgba(0,0,0,.3)'};
const HEROE = {font:'500 110px "SF Pro Display"', lh:0.9};
const PROMESA = {font:'italic 400 1.5em "Instrument Serif"', tracking:-0.04, color:ACENTO, lh:0.65};
```

---

## 2. Familias de letra del grupo

| familia | nombre probable (confianza) | evidencia | uso | tamaños medidos |
|---|---|---|---|---|
| Sans media | **SF Pro Display Medium** (media; a 720p no se separa de Inter) | neo-grotesca, aperturas cerradas, «a» de dos pisos, «t» de corte recto, «y» recta | base, héroe, preguntas, rótulos | base 57–70 · héroe 78–120 · rótulos 34–46 |
| Sans gruesa | **SF Pro Display Bold** | mismo esqueleto, trazo ≈ 1,6× | solo palabras «duras» del bloque apilado (Df3@22,87 «oficialmente», «nuestra») | 93–98 |
| Sans negra | **SF Pro Display Black/Heavy** (alt.: Gilroy Black) | contraformas mínimas, cifras anchas | número gigante (DeNdE@14,2 «36») | cuerpo ≈ 640 px |
| Serif itálica condensada | **Instrument Serif Italic** (alta: estrecha, alto contraste, gota; Playfair queda descartada por ancha y con bolas) | ver fichas | concepto y promesa: «pieza dentaria», «cambios», «espectacular», «Tiempo», «Diciembre», «Tu sonrisa», «tu tratamiento», rótulos L2 | 52–200 |
| Script de firma | tipo **Brittany Signature / Amsterdam Four** (baja) | monolineal, inclinada 20°, lazos | solo gancho De2B («especialista», «recuperar») | ≈ 1,9× la sans |

**Color por palabra:** blanco = lo que se dice · **amarillo limón = la promesa/fecha/cifra** (1 por bloque) · celeste = el deseo de la paciente (Df3@1,23 «sonrisa») · pasteles = categorías (chips, bolitas). Para Vivante: amarillo → **borgoña #7A1F35** sobre fondos claros o **beige claro #E8D5B8** sobre fondos oscuros (por confirmar con la ficha del cliente).

---

## 3. Reglas que se repiten (con ref@segundo)

1. **Cara limpia 0,2–0,7 s antes del primer texto**: DfKmq@0,23 · DeNdE@0,30 · De2B@0,67. Excepción: Df3 abre con la nota de voz ya en el cuadro 0.
2. **Subtítulo base en corte seco, 1–2 palabras, bajo la barbilla**: DfKmq@2,93 · Df3@7,20 · DeNdE@2,23.
3. **Frase héroe palabra a palabra con blur-in de 4 cuadros en su sitio**: DfKmq@1,33 · Df3@4,47 · De2B@0,67 · DeNdE@0,30 y @12,50.
4. **Mezcla sans + serif itálica en la misma frase, líneas montadas**: DfKmq@1,5 · DfKmq@13,43 · Df3@22,63 · DeNdE@12,50.
5. **Un solo color de acento (amarillo limón) para la promesa**: Df3@6,37 · Df3@18,63 · DfKmq@13,53 · DeNdE@1,67 · DeNdE@14,2.
6. **Texto fuera → objeto dentro, nunca compiten**: De2B@7,17→7,30 · DeNdE@14,13→14,20 · DeNdE@6,10→6,13 · Df3@25,10→25,27.
7. **Palabra héroe con punch-in de cámara en el mismo cuadro**: Df3@18,63 · DfKmq@13,40 · De2B@5,60.
8. **Motion fijo en pantalla aunque haya jump-cuts** (tarjeta, barra): DfKmq@18,7–90 · De2B@3,3–26,4. Excepción: chips **anclados a la pared** con tracking (Df3@14,6).
9. **Jump-cuts cada 0,5–3 s alternando 2–3 escalas, sin transiciones**: las 4 refs.
10. **Salidas con fundido 3–10 cuadros sin movimiento** (nada vuela): las 4 refs. ← choca con la regla Glow (ver aviso arriba).
11. **Objetos de motion en pastel con ícono blanco de línea, pocos colores, vidrio claro**: De2B@3,3 · Df3@14,6 · DeNdE@7,43.
12. **El motion aparece en la sílaba en que se nombra** (números, rótulos, bolitas): DfKmq@35,73 «36» · De2B@7,30 · Df3@14,60.

---

## 4. Los 10 efectos más fuertes (prioridad para Vivante) con receta

1. **Sistema de subtítulos Bello** (sección 1): base seco SF Pro Medium 58 px y 52 % + héroe blur-in 4 cuadros 110 px + promesa Instrument Serif Italic 1,5× en color de acento montada (lh 0,65). Clic de teclado en cada bloque base y en cada palabra héroe.
2. **Nota de voz de la paciente** (Df3@0–6,3): píldora 540×156 r 78 blanca, sombra 0/6/18 12 %; 40 barras 5 px / paso 8,4 px, alto 15–75 px, gris #C9CDD2 → borgoña conforme avanza el audio; ▶ gris → ❚❚ de color al arrancar; push-in de la toma 1,00→1,15; al final se disuelve (opacidad 1→0, blur 0→6 px, 5 cuadros) y dentro nace la respuesta.
3. **Lista «bolitas» en barra de vidrio** (De2B@3,3–26,4): barra 735×155 r 77, blanco 14 % + backdrop-blur 20 px + borde 1 px blanco 18 %, fundido 13 cuadros; bolitas Ø 120, paso 140, ícono blanco 3 px; cada nueva nace bajo la anterior (Δx −140, Δy +15…+160 px) y viaja en arco a su ranura en 4 cuadros `easeOutBack(1.4)`; rótulo L1 sans 46 px del color de la bolita + L2 serif 55 px blanca 85 % (+4–6 cuadros). Pop por bolita.
4. **Contador gigante detrás de la cabeza** (DeNdE@14,2–15,67): cifra SF Pro Black cuerpo 640 px, x 50 %, y 15–39 %, máscara de persona encima; α 0→1 en 3 cuadros mientras cuenta; `final−12 … final` a 1 número/cuadro, los 2 últimos 4 y 3 cuadros; quieto 0,77 s; fundido 5 cuadros; la palabra («cuotas», «sesiones») entra 3 cuadros después del aterrizaje.
5. **Voz acumulativa de la paciente** (Df3@0,1–6,1): 1.ª palabra seca, las demás blur-in 2–4 cuadros subiendo 12 px, reemplazo por hueco, 1 palabra en color + 1 en serif itálica 1,2×, salida fundido+blur 3 cuadros.
6. **Antes/después con glitch + chips** (DeNdE@6,13–9,9): tarjeta 588×297 r 30, borde 2 px blanco 35 %, crece 0,55→1,0 en 6 cuadros ease-out; en «después»: RGB split ≈ 6 px 2 cuadros → B/N 5 cuadros → fundido 2 cuadros a color; chips 66 px de alto (1.º sube 8 px en 1 cuadro; 2.º entra girado +8° → 0° en 3 cuadros) con resplandor de su color (blur 20, 30 %).
7. **Chips de pasos anclados a la escena** (Df3@14,6–17,9): 330×85 r completo, ícono + SF Medium 40 px, 3 pasteles; golpe 1 cuadro en la palabra; alrededor de la cabeza (arriba-der. y 21 %, hombro izq. y 60 %, pecho y 72 %); siguen la cámara; salen juntos fundido 10 cuadros.
8. **Tarjeta de vidrio que sube + anotaciones en la palabra** (DfKmq@18,7–90): 885×385 r 24, sube desde y 100 % a y 55 % en 19 cuadros easeOutExpo (50 % del recorrido en 4); anotaciones: tinte de acento 60 % + bloom 25 px (fundido 6–8 cuadros), círculo a mano 5 px Ø 100 write-on 5–10 cuadros desde las 12 en sentido horario, rótulos sans 34–36 px fundido 2–3 cuadros en la sílaba; sale disuelta 25 cuadros.
9. **Bloque apilado mixto + polaroids** (Df3@22,63–27,0): 4 líneas paso 81 px (se montan), serif 120 blanca / SF Bold 95 en color / SF Bold 93 blanca / serif 125 blanca, cada línea golpe 1 cuadro en su sílaba; salida fundido+blur 7 cuadros cruzada con 2 fotos 615×300 r 16 (la 2.ª girada −6° → −3° en 4 cuadros) y la palabra-fecha serif 178 px en color encima.
10. **Gancho con B-roll macro + destello frío** (DeNdE@0,93–2,23): corte a plano detalle low-key; destello azul-blanco (#9DB6FF, +exposición) que se apaga en 5 cuadros al entrar y sube 5 cuadros al salir; encima, héroe blanca 110 px blur-in y luego la promesa en serif itálica de color 140 px.

Extras útiles: **lista apilada en la pared vacía tras punch-in 1,3×** (DfKmq@13,40: 4 líneas a la izquierda en x 11 %, 86 px, paso 78, 1 palabra cada 3 cuadros) y **cierre sobreexposición a blanco 7 cuadros → logo con fundido 5 cuadros sobre degradado líquido** (DfKmq@106,37).

---

## 5. Límites del estudio
- Fuentes: identificación por forma a 720p; SF Pro vs Inter y el nombre exacto de la script no son confirmables. Instrument Serif Italic sí encaja con alta confianza (anchura y contraste).
- Tamaños en px: estimados del ancho medido de cada palabra (±10 %).
- Sincronía con la voz y clics de teclado: no medidos (sin audio); las listas de tiempos 0–10 s están en `Df3CRfUCmc0.md` y `DfKmqvsiIbf.md`, sección 0.3.
- Pantallazo propio de Vivante (`vivante_propio/`) no se revisó: no era parte del grupo A.

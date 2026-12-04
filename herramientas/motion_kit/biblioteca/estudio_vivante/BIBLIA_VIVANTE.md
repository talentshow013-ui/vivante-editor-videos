# Biblia Vivante: lo que se copia de sus refs (estudio del 1-dic-2026)

**De dónde sale:**
- 18 clips de `MATERIAL/6_REFERENCIAS/descargadas/refs_vivante_dic01/`, medidos a 30 cps por 3 analistas.
- Fichas por ref en `analisis/grupo_A|B|C/` (cada grupo con su `_RESUMEN.md`). Tiras en `tiras/`.
- La ref que manda es la **Dra. Evelyn Bello** (Esencia Dental, Neiva): grupo A completo, `grupo_B/carrusel_De-aJrpDqQQ.md` y `grupo_C/DeCkv81i5Fd.md`.
- Unidades: px sobre 1080×1920 y cuadros (c) a 30 cps.

## 1. Subtítulos «Dra. Evelyn» (lo que Juan quiere copiar)

| Capa | Cuándo | Letra | Entrada | Salida | Dónde |
|---|---|---|---|---|---|
| **A. Base** | ~90 % del habla | SF Pro Display Medium/Semibold, 58–64 px, blanca, tracking −2/−3 %, sombra 0/2/6 al 30 % | Corte seco en el cuadro de la palabra (0–2 c tras la voz). Bloques de ≤ 2 palabras y ≤ 12 caracteres, partidos por tiempo | Corte seco, reemplazo sin hueco | Bajo la barbilla, x 50 %, y 52–57 %. Nunca sobre la cara |
| **B. Frase héroe** | Gancho y 2–4 frases clave | SF Pro Medium 85–115 px, 2 líneas, interlineado 0,85–0,92 | Palabra a palabra en su sitio final: α .30/.60/.85/1 y blur 10/6/2/0 px en 4 c (DeNdE), a veces sube 25–40 px en 6–7 c (DeCk). Variantes: letra a letra (B: cada letra en 4 c, una cada 0,6 c) o columnas alternas x 140 / x 940 (DeCk) | El mismo perfil al revés, en 3–4 c | Pecho, o pared vacía junto a la cara tras un punch-in |
| **C. Palabra-promesa** | 1 por frase héroe | **Instrument Serif Italic** (`plantilla/comp/InstrumentSerif-Italic.ttf`), 1,2–1,5× la sans o 125–200 px sola, tracking −3/−5 %, en color de acento | Igual que B, o golpe de 1 c con punch-in de cámara; la serif sube 50–65 px en 6 c | Fundido 4–10 c, a veces deriva hacia arriba ~75 px | Montada sobre la línea sans (interlineado 0,6–0,85) |

- **Gruesa (SF Pro Bold/Heavy):** solo en palabras «duras» de un bloque apilado («No», «oficialmente»). **Black:** solo para el número gigante.
- **Firma script:** solo en algún gancho («especialista»); no hay nombre confirmado, así que no se usa sin probar.
- **Sonido (elegido por Juan):**
  - **#1:** un toque suelto de `typing_phone.wav` en cada palabra de las capas B y C;
  - **#2:** el tecleo seguido mientras un texto sale letra por letra;
  - en la capa A, probar un tap suave 8 dB bajo la voz (así lo hace el carrusel) y que Juan decida.
  - Recorte de los toques: `scripts/demo_sonidos.py`.
- **⚠️ Choque, decide Juan:** ella hace aparecer y desvanecer el texto EN SU SITIO, y la regla Glow (SL) lo prohíbe.
  - Mostrarle lado a lado: (a) literal, como ella; (b) igual, pero con salida −15 px + blur 4 px.
  - Hasta su respuesta, **no** se aplica a Vivante la guardia de «todo llega con viaje».

## 2. Color (Vivante = borgoña + blanco)

- **Texto:** blanco.
- **Acento (palabra-promesa, cifra):** el borgoña de Vivante, provisional **#651519** hasta su imagen oficial.
- **Probar en sus tomas:** serif borgoña con halo blanco suave vs serif blanca con la sans en borgoña. Sobre piel o fondo oscuro el borgoña puede perderse.
- **En sus refs** el acento es amarillo limón (#F0FF16 / #F3EE2A); en Maxilarte, crema o rosa. Aquí se cambia por borgoña.
- **«📍 Barranquilla»:** siempre arriba a la DERECHA (y 5–8 %). Si hay barra arriba, va por encima.

## 3. Motion graphics que se construyen (prioridad)

Las recetas en números están en el `_RESUMEN.md` indicado.

| # | Pieza | Ref @ s | Dónde está la receta |
|---|---|---|---|
| 1 | **Nota de voz de la paciente** (40 barras que se pintan con el audio y se disuelven en la respuesta). Gancho, debajo del pin | Df3@0–6,3 · Maxilarte P1@0,07 | A §4.2 (blanca) · B §3.3 (oscura) |
| 2 | **Bolitas 1-2-3**: barra de vidrio, cada bolita nace bajo la anterior y llega en arco en 4 c (easeOutBack 1,4), con un tap por bolita | De2B@3,3 · Belfort@2,27 | A §4.3 · C §3.3 |
| 3 | **Tarjeta iPhone de tratamiento**: revelado diagonal, sale «pelándose» y deja el precio | carrusel L2@3,29 | B §3.5 |
| 4 | **Barra-carrito que suma tratamientos**, con tap en cada cambio | carrusel L3@7,54 | B §3.4 |
| 5 | **Contador detrás de la cabeza** (sesiones, años, %) con máscara de la persona | DeNdE@14,2 · DekO@11,07 | A §4.4 · B §3.6 |
| 6 | **Antes/después con glitch + chips**, SOLO con fotos propias | DeNdE@6,13 · DekO@28,17 | A §4.6 · B §3.8 |
| 7 | **Chips de pasos anclados a la escena** alrededor de la cabeza | Df3@14,6 | A §4.7 |
| 8 | **Tarjeta de vidrio que sube + anotaciones en la sílaba** (círculo a mano, tinte): zonas del rostro | DfKmq@18,7 · Halida@22,13 | A §4.8 · C (reserva) |
| 9 | **Encuesta iPhone que se teclea** (sonido #2 por letra) | Halida@10,30 | C §3.6 |
| 10 | **Remate serif gigante que sube letra a letra** | DekO@31,87 | B §3.7 |
| 11 | **Muro de tarjetas de video** con borde neón borgoña, ella delante | 305@0,10 | C §3.4 |
| 12 | **Pila de fotos que nacen de un cuadrado de color** | Halida@1,57 | C §3.5 |
| 13 | **Objeto que brota de la mano** (gota, jeringa, ampolla) en vidrio u objeto real, NUNCA puffy ni «$» dibujado | DekO@7,23 | B §3.10 |
| 14 | **Cierre: tarjeta de perfil + cursor que pulsa «Seguir»** (botón borgoña, «📍 Barranquilla») + logo 1,55→1 | Belfort@64,47 · DekO@54,13 | C §3.10 · B §1.13 |

**Reglas de motion que se repiten:**
- El motion aparece en la sílaba en que se nombra.
- Texto fuera → objeto dentro: nunca compiten.
- Cada pieza nace de algo mínimo: una raya, un cuadrado o un punto.
- Enumerar = una pieza por elemento, con desfase fijo.
- Un motion fuerte cada 4–8 s.
- El gancho, en los primeros 0,3 s, con la pieza más «UI».

## 4. Cámara y ritmo

- **Cortes:** jump-cuts cada 0,5–3 s, alternando 2–3 escalas. Punch-in de cámara en el mismo cuadro de la palabra héroe.
- **Arranque:** cara limpia 0,2–0,7 s antes del primer texto.
- **Transiciones:** nunca fundido. Whip de 3–5 c, golpe de zoom de 1–2 c, destello de 3–9 c o corte + punch-in 1,6×.
- **Zoom:** sin zoom digital animado continuo. Excepción: el alejamiento del gancho, 2,2×→1 en 20 c.
- **Cierre:** sobreexposición a blanco en 7 c → logo.

## 5. Lo que NO se copia

- **Puffy 3D y «$» neón dibujado:** Juan lo rechazó el 27-nov. Se copia el movimiento con objeto de vidrio o real.
- **Fotos de otros:** solo las de Vivante.
- **Letra grunge condensada (Halida) y degradados azul/naranja:** no.

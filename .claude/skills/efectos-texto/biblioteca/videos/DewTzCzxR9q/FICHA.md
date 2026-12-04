# DewTzCzxR9q · «3 tips in under 30 seconds» (realtor sentada)

- **Video:** 35,3 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DewTzCzxR9q.mp4`.
- **Por qué importa:** es el sistema de letra más parecido al nuestro de todo el grupo (3 voces).
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/*/…DewTzCzxR9q.md`).
- **Código:** `motion_kit/componentes/biblioteca/DewTzCzxR9q.js`.

## El look

| Capa | Regla |
|---|---|
| **3 voces** | Delgada blanca para el subtítulo; Bold blanca para los conectores; cursiva de alto contraste A COLOR para la palabra que pesa (2,5× el conector). En SL: SLUI/SLR, SLB y SLHI. |
| **Firma de acabado** | La palabra clave lleva un DEGRADADO HORIZONTAL de 2 tonos del mismo color (oscuro a la izquierda → vivo a la derecha) y va DETRÁS del pelo. En SL: vino → rojo #F70C43, o azul marino → azul. |
| **Cada pieza nace distinto** | Punto → píldora; cabeza → notificación; gris → color. |
| **Ritmo** | Bloque grande cada ≈ 2,3 s, con palabras cada 3–5 c; cada cambio de bloque coincide con un reencuadre o un flash de 1–2 c. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Escalera en zigzag palabra a palabra** (la firma) | 1,70 · 2,93 · 9,43 · 18,67 · 25,25 | Cada palabra en su renglón, alternando izquierda y derecha; conector 0,4 → 1 en 3 c; la clave nace gris y se tiñe en 5 c. Sale girando ~70° en Y con un flash de +15 % (2 c); el bloque siguiente entra de la izquierda (−8 % → 0, 5 c) | `dwzEscalera(g, t, {xIzq, xDer, y, palabras, capa})` | — (por medir) | Frase-consejo de 4–6 palabras junto a la persona |
| **C02** | **La clave se desliza detrás de la cabeza** | 11,43 «questions» | Entra desde fuera (x −12 % → 0) y nunca frena del todo; opacidad 0,25 → 1; el color se llena en 5 c | `entrada: "dwzDesliza"`, `colIni`, `acabado: degradado` | — | Palabra grande detrás de la cabeza |
| **C03** | **Brillo de COLOR que recorre la clave** | 9,60 «listen» | Un tono vivo barre la palabra de izquierda a derecha en 6 c | `vida: "dwzBrillo"`, `acento` | — | Vida de la clave |
| **C04** | **Palabra 3D extruida sobre un objeto** | 4,38 «seconds,» | Cursiva con extrusión (12 % del alto de letra) apoyada sobre el portátil; escala 1,1 → 1 | `dsb3D` (DeSBB) | — | Palabra sobre una mesa, un mesón o una maqueta |
| **C05** | **Notificación de vidrio que nace detrás de la cabeza** | 5,30 · 14,42 · 27,17 | Nace de un punto: ancho 3/16/30/42/52/65 % en 6 c (ease-out) y se corre a un lado; el texto ya está dentro; vive 3,5 s | `dwzNoti(g, t, {x, y, w, nombre, texto})` | — | Título del consejo |
| **C06** | **Píldora que nace de un punto** | 21,00 «Marketing Plan» | Aro → se llena → respira (+20 %) → se estira a píldora → el texto se revela desde el centro (16 c); sale al revés (12 c) | `dwzPildora(g, t, {x, y, txt, col})` | — | Etiquetas («Subsidio», «Crédito») |
| **C07** | **Burbujas de chat que llueven** | 27,13 | Alternan lados, inclinadas ±8–12°; nacen como mancha gris desenfocada y quedan nítidas en 3 c | `dwzBurbujas(g, t, {burbujas})` | — | «Los clientes preguntan…» |
| **C08** | **Barra que es la palabra** | 6,83 «overprice» | Barra roja que crece desde abajo en 15 c; baja en 8 c | `dwzBarra(g, t, {x, base, alto})` | — | Precio que sube o baja |
| **C09** | **Subtítulo delgado que se funde** | todo el video | Fundido cruzado de 2–3 c, 6–12 c por palabra; se oculta cuando entra un bloque grande | `entrada: "dwzFunde"` | — | Subtítulo base suave |
| **C10** | **Tarjeta de perfil que voltea** | 0,08–1,75 | Tarjeta de Instagram junto a la cabeza que gira ~40° en Y y vuelve más grande | pendiente | — | Presentación del asesor |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C01 | En Torre 3: «con / qué / zonas / **sociales** / entregaremos / **torre 3**» en zigzag; las claves nacen grises, se tiñen (vino → rojo, azul marino) y van detrás de ella; sale girando con un flash suave | `img/C01_vs.jpg` |

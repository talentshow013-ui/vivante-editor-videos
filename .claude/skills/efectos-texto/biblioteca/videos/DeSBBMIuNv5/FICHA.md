# DeSBBMIuNv5 · «Miami · It's TIME to take your BRAND to the NEXT LEVEL» (vendedor caminando + ciudad)

- **Video:** 36,4 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DeSBBMIuNv5.mp4`.
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/*/…DeSBBMIuNv5.md`).
- **Código:** `motion_kit/componentes/biblioteca/DeSBBMIuNv5.js`.

## El look

| Capa | Regla |
|---|---|
| **El más rico en acabados** | Neón con resplandor, 3D extruido con brillo líquido, bandera que ondea, esquirlas, anillo que se dibuja. |
| **Subtítulo base** | Durísimo de simple: UNA palabra a la vez, Bold blanca minúscula, cambio seco, pegada al pecho. |
| **Gancho cargado** | Un bloque grande cada 0,55 s en los primeros 4 s; luego 5 s de ciudad sin texto. |
| **Paleta** | Neón y arcoíris de Miami: NO va así en la constructora (Juan rechaza colores de más). Se roba el MOVIMIENTO y el 3D, no la paleta. En SL: cara blanca + extrusión azul marino + acento rojo. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Una palabra a la vez, seca** | 9,75–33,3 | Bold blanca a ~2,4 % del alto, y 50–53 %, 3–8 c por palabra; la siguiente nace en el mismo cuadro | `subFijo` (ya existe) | Ninguno | Subtítulo base |
| **C02** | **La clave se agranda en el sitio** | 16,25 «authentic» · 17,83 «one» | 3,2× el subtítulo; opacidad 0,4 → 1, escala 0,94 → 1, desenfoque 4 → 0 en 4 c; se monta pegada a la anterior | `entrada: "dsbCrece"` | — | La palabra que pesa, dentro del subtítulo |
| **C03** | **Marquesina que frena** | 0,20 «ENTREPRENEURS» | Entra de la derecha al 100 % del ancho: rápido en f0 (desenfoque 10 px) y luego deriva lenta, ~1 %/c, en 15 c | `entrada: "dsbMarquesina"` | — | Letrero del gancho |
| **C04** | **Neón que se enciende** | 0,00 «Miami» · 9,03 | Contorno al 30 % → 50 % → 85 % con resplandor → 100 % → destello ×1,3 → 1 (6 c); vida: el resplandor late ±20 % cada ~5 c | `entrada: "dsbNeon"`, `vida: "dsbParpadeo"`, `glowCol` | — | Nombre del lugar, de noche |
| **C05** | **Golpe 3D desde atrás con brillo líquido** (la firma) | 1,67 «TIME» · 2,80 «LEVEL» | Escala 1,6/1,25/1,08/1,02/1 con franjas en f0; extrusión del 8 % hacia abajo-atrás; ondas claras que bajan por la cara; el conector entra 2 c antes | `dsb3D(g, t, {…, entrada: "dsbGolpe", colLado, cara})` | Golpe sordo + whoosh | Palabra de impacto detrás de la cabeza |
| **C06** | **Bandera que ondea** | 10,70 «IMPACT» · 11,93 «VIDEOS» | Onda senoidal por letra: amplitud ~2 % del alto, longitud ~60 % de la palabra, 1 ciclo cada 0,5 s; la cresta se aclara | `vida: "dsbOndea"`, `acento` | — | Adjetivo que «se mueve» |
| **C07** | **Salida en esquirlas** | 3,30 · 20,10 | 8 fragmentos que vuelan a la derecha y arriba girando, en 4 c | `salida: "dsbEsquirlas"` | Whoosh, o el gesto del brazo | Salida de golpe |
| **C08** | **Anillo que se dibuja + cifra que entra de lado** | 18,40–20,10 | El anillo se enciende en 5 c (0,2 → 1) alrededor de la cabeza; la cifra entra girada en Y en 3 c; luego el anillo se vacía como un reloj | `dsbAnillo(g, t, {x, y, r, tv, hasta})` + `entrada: "dsbGiroY"` | — | Avance de obra (% real, nunca inventado) |
| **C09** | **Logo que se aclara detrás** | 12,67 | Opacidad 0,25 → 1, desenfoque 6 → 0, sube 4 % en 8 c | `entrada: "dsbAclara"` | — | Logo de la marca detrás de la persona |
| **C10** | **El CTA pasa de detrás a delante** | 34,03–34,75 | Entra detrás de la persona (sube 6 %); en 8 c ella se desvanece de encima y el texto queda delante; el video baja a negro | dibujarlo antes y después de `personaEncima`, el segundo con `globalAlpha` 0 → 1 | — | Cierre |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C05 + C07 | En Torre 3: «no dejaremos de» + «SORPRENDER» en 3D (cara blanca, extrusión azul marino, brillo líquido) entra golpeando como «NEXT / LEVEL» y sale en esquirlas | `img/C05_vs.jpg` |

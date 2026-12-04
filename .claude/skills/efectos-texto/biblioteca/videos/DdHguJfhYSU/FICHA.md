# DdHguJfhYSU · «I can tell you MY VIDEOS… WORK / ALL / DAY» (camina y habla)

- **Video:** 26,7 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DdHguJfhYSU.mp4`.
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/*/…DdHguJfhYSU.md`).
- **Código:** `motion_kit/componentes/biblioteca/DdHguJfhYSU.js`.

## El look

| Capa | Regla |
|---|---|
| **Detrás de él** | Camina hacia la cámara y la palabra gigante vive DETRÁS de él, a la altura del pecho o la cabeza (y 22–40 %). |
| **Material dentro de la letra** | Vidrio que refracta la escena, acero que refleja el cielo, foto dentro de la letra. |
| **El destello es el pegamento** | La palabra nueva NACE dentro de un destello blanco de 2–3 c. |
| **Ritmo** | En el gancho, algo grande cada 0,3 s; después, cada 1–2,5 s. Destello o latigazo cada 1,5–3 s. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Pila de 3 pisos que cae en cascada** | 0,03 «I can / tell you / MY VIDEOS» · 8,9 · 13,03 · 18,2 | Piso 1 desde la izquierda-abajo (x −20 %, y +13 %, desenfoque 15 px) en 6 c; piso 2 +6 c (desenfoque 10 → 0); piso 3 +4 c (desenfoque X 20 → 0, escala 1,03); con cada piso nuevo la pila entera baja 2 % (3 c); solape −25 % | `ddhCascada(g, t, {x, y, pisos, capa})` | — (por medir) | Gancho de 3 palabras en el cielo |
| **C02** | **Palabra de material que nace del destello** (la firma) | 0,93 WORK → ALL → DAY · 13,1 · 16,3 | Nace dentro de un destello blanco (1,9 → 1 en 3 c); relleno = la escena refractada (vidrio); cambia de palabra en el mismo sitio cada 4–5 c | `entrada: "ddhDestello"`, `acabado: DDH_VIDRIO` | — | Palabra gigante detrás de la persona, con timelapse o cambio de luz |
| **C03** | **Cifra gigante que llega desde la cámara** | 3,13 «10» | Escala 6 → 5 → 4 → 3,4 → 2,6 → 2 → 1,6 (ease-in) y corte a 1,0 con destello amarillo; opacidad 0,35 → 1 | `entrada: "ddhCamara"` (= `desdeCamara`) | Subida de 0,45 s + golpe en el corte | Un número (familias, metros, pisos) |
| **C04** | **Máquina de escribir** | 3,17 «IN LESS THAN» | 2 letras por cuadro, sin fundido | `entrada: "ddhTeclea"` (ANI_L) | — | Conector en mayúscula antes de la cifra |
| **C05** | **Íconos de neón que se dibujan alrededor** | 14,77 hooks / pacing / edits | Por ícono: brillo en el suelo → el trazo sube → escala 0,7 → 1 → su palabra; 8 y 4 c entre íconos; los anteriores hacen pop (1 → 1,06 → 1); salen como rayos hacia el pecho | `ddhIconoNeon(g, t, {path, x, y, palabra, pops})` | — | Amenidades (piscina, BBQ, gimnasio) |
| **C06** | **Píldora de vidrio + contador** | 4,67 contador · 19,4 píldoras | La píldora entra desde abajo (+6 % → 0 en 5 c) y el texto 2 c después; el contador corre rápido y frena | `ddhPildora(g, t, {x, y, txt})` + `contar` de `animaTexto` | — | Datos y beneficios |
| **C07** | **Barrido lento de bloque** | 25,00 «DM ME» | x −45/−35/−22/−12/−5/0 % en 15 c (ease-out largo), de gris a color; sobrevive al corte de toma | `entrada: "ddhBarridoLento"` | — | CTA final |
| **C08** | **La palabra crece y se asienta** | 13,10 «DIDN'T» | Escala 0,82/0,88/0,94/0,98/1,02/1,0 y sube 6 %; aparece la foto dentro | `entrada: "ddhCrece"` | — | Palabra de giro en la historia |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C01 | En Torre 3: «muchas / personas / PREGUNTAN» cae en cascada en el cielo como «I can / tell you / MY VIDEOS» | `img/C01_vs.jpg` |

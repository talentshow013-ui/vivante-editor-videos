# Ddkl1qDIlCH · «The first showing of your house happens online» (realtor caminando por el pueblo)

- **Video:** 19,6 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/Ddkl1qDIlCH.mp4`.
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/*/…Ddkl1qDIlCH.md`).
- **Código:** `motion_kit/componentes/biblioteca/Ddkl1qDIlCH.js`.

## El look

| Capa | Regla |
|---|---|
| **La firma** | El título grande se planta DETRÁS de la persona y ella camina hacia la cámara «atravesándolo»: el texto queda quieto, ella crece y tapa cada vez más letras. |
| **3 voces montadas** | Script o serif chica arriba, serif grande (75–90 % del ancho), cursiva chica abajo-derecha; interlineado 0,55–0,7 (se pisan). En SL: SLUI / SLB / SLLI. |
| **Un solo acento** | Una palabra con textura y un pulso de color que la recorre. En SL: rojo #F70C43. |
| **Ritmo** | Título cada ≈ 3 s; dura 1–2,2 s. Cambio de lugar cada 2–4 s con latigazo. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Título que respira desde el fondo** (la firma) | 0,07 · 11,13 · 14,40 · 16,67 | Escala 1,15 → 1, opacidad 0,1 → 1, desenfoque 12 → 0 en 10 c (ease-out suave), las 3 líneas juntas; versión golpe en 6 c. Vida: QUIETO; el movimiento lo pone ella | `entrada: "dklRespira"` / `"dklGolpe"`, `vida: "quieta"` | — (por medir) | Título detrás de la persona que camina hacia la cámara |
| **C02** | **Golpe en cursiva delante** | 1,73 «online» | Opacidad 0,45 → 1, escala 1,10 → 1, desenfoque 6 → 0 en 4 c, DELANTE de ella (de la cadera para abajo) | `entrada: "dklCursiva"` | — | Remate del título |
| **C03** | **Subtítulo cursivo que sigue a la persona** | todo el video | Una palabra a la vez, en su pecho; si ella está a la derecha, el subtítulo va a la derecha | `subFijo` con `x: dklX()` | — | Persona que se mueve por el cuadro |
| **C04** | **Cápsulas de vidrio en carrusel** | 5,03 «Photos» → 5,87 «Videos» | Cada una nace de una gota (6 → 42 % del ancho en 5 c, el texto se revela desde el centro); la nueva EMPUJA a la anterior a la izquierda (4 c), que queda asomada | `dklCapsulas(g, t, {x, y, items})` | — | Lista de espacios o amenidades |
| **C05** | **Salida en parpadeo** | 18,53 | On/off por cuadro, 3 veces, sin fundido | `salida: "dklParpadeo"` | — | Ceder el lugar al CTA |
| **C06** | **Llamada entrante que nace en el pecho** | 18,40 | Vidrio oscuro que crece desde el centro 10 → 75 % en 13 c; botones rojo y verde 0,6 → 1 al final | `dklLlamada(g, t, {x, y, nombre, sub})` | Timbre | CTA «llámanos» |
| **C07** | **Firma que se vuelve título** | 8,87 «Truly / MATTERS» | La script con estela curva; la grande entra inclinada −8° y desenfocada y se endereza en 3 c | `entrada: "dklEndereza"` | — | Frase emotiva |
| **C08** | **Pulso de color que recorre la palabra** | 11,33 «marketing» | Un tono de color pasa letra a letra (~1,2 c por letra) y vuelve a blanco | `vida: "dklPulso"`, `acento` | — | Vida del título |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C01 + C08 | En Torre 3: «con qué / zonas sociales / entregaremos» respira desde el fondo detrás de ella, con el pulso rojo, como «The first / showing / of your house» | `img/C01_vs.jpg` |
| C04 | Cápsulas «Cancha» → «Terraza»: la nueva empuja y la anterior queda asomada, como «Photos» → «Videos» | `img/C04_vs.jpg` |

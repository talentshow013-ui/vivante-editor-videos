# DdGs8HcRd6j · «Every neighborhood has a lot that's BETTER» (realtor + FPV + dron)

- **Video:** 71,3 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DdGs8HcRd6j.mp4`.
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/grupo_A/…DdGs8HcRd6j.md` y `cache/estudio_nov29/analisis/grupo_1/DdGs8HcRd6j.md`).
- **Código:** `motion_kit/componentes/biblioteca/DdGs8HcRd6j.js`.

## El look

| Capa | Regla |
|---|---|
| **Gancho** | 11 entradas de texto en 4,6 s. Cada bloque lleva OTRA letra (Light, serif cursiva de color, Heavy detrás de la cabeza, serif mayúscula), pero todos entran igual de suaves: fundido + desenfoque en 2–6 c, ease-out, sin rebote. |
| **Pegado al plano** | Cuando la cámara hace zoom o latigazo, el texto se mueve con ella. |
| **Una palabra por cuarto** | En el tour, cada palabra va en un cuarto distinto y los muebles la tapan. |
| **Color** | Una palabra de color por bloque (lavanda, oliva, magenta); el resto blanco. Todo plano: sin sombras ni brillos. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Enfoque que sube** («Every,») | 0,00 | Sube 14 % del alto en 6 c (expo); escala 0,86 → 1; opacidad 0,25 → 1; desenfoque 10 → 0 | `entrada: "ddgSube"` (= `subeKicker`) | — | Primera palabra del gancho |
| **C02** | **Palabra gigante que aterriza recortada** | 0,13 «neighborhood,» | Entra al 120 % del ancho (cortada por los bordes) y se encoge a 1,0 en 13 c; luego la encoge el zoom out de cámara | `entrada: "ddgGigante"` + zoom out en `ZOOM_P` | — | La palabra de color del gancho |
| **C03** | **Estela horizontal** (subtítulo chico) | 0,70 «has a» | Entra en 2 c (desenfoque X 25/8/0) y sale igual en espejo | `entrada: "ddgEstela"` / `salida: "ddgEstela"` | — | Palabras puente |
| **C04** | **Bloque que se enfoca** | 1,30 «that's / BETTER / than the rest» | 1 c vacío antes; las 3 líneas a la vez: opacidad 0,25/0,6/0,9/1 y desenfoque 8/3/0 en 3 c; sale en espejo | `entrada: "ddgEnfoca"` / `salida: "ddgEnfoca"` | — | Bloque de 3 líneas con la grande detrás de la cabeza |
| **C05** | **Revelado en su sitio** | 2,40 «AND THIS / IS IT.» | Cada palabra aparece en 1 c en su lugar ya reservado, 3–6 c antes de oírse | `fraseReservada` (ya existe) | — | Frase-remate |
| **C06** | **Texto pegado al punch-in** | 3,53 | Punch-in 1 → 1,25 en 3 c y el texto crece con el plano | `enPlano` (ya existe) | — | Siempre que haya punch-in |
| **C07** | **Desliza desde la izquierda con estela** | 4,27 «from Carrigan Farms,» | x −60/−45/−30/−12/−2/0 %, desenfoque X 30/20/14/6/2/0, opacidad 0,3 → 1 en 5 c; luego sigue derivando | `entrada: "ddgDesliza"`, `vida: "deriva"` | — | Nombre del proyecto |
| **C08** | **Se lo lleva el latigazo** | 5,60 | El texto baja con la cámara 51 → 72 % y se desenfoca 0 → 40 px en 4 c | `latigazoV` + `enPlano` (ya existen) | Whoosh | Salida al dron |
| **C09** | **Una palabra por cuarto, detrás de los muebles** | 16,57–18,00 | 5 palabras en 5 planos FPV (5–13 c cada una), corte seco; la repisa, el florero y el cabecero pasan DELANTE | pendiente (necesita el recorte del mueble o una toma pensada en el rodaje) | — | Tour del apartamento modelo |
| **C10** | **Segunda línea de golpe en color + crece con el dron** | 18,08 «BUT ITS / LOCATION,» | La segunda línea entra en 1 c en magenta; luego la escala sube ×1,6 en 0,9 s con el empuje del dron | `entrada: "seco"` + `vida: "respira"` | — | Dato de ubicación sobre dron |
| **C11** | **Subtítulo de una palabra, corte seco** | 13,4 · 28–36 · 61–68 | Light blanca al 85 %, y 48 %, 6–12 c por palabra | `subFijo` (ya existe) | — | Tour mudo con voz |
| **C12** | **Píldora de vidrio que se infla + salida a blanco** | 68,53 | Escala 0,85 → 1, opacidad 0,15 → 1, desenfoque 6 → 0 en 4 c; salida: todo el cuadro a blanco en 6 c | `vidrioIOS` + `finalLavado` (ya existen) | — | CTA con el nombre del lugar |

**Pendiente:** C09 (se pide en el rodaje: tomas con muebles en primer plano).

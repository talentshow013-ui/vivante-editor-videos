# Dc_EqJhRPKx · «Five of us are hosting… EXCLUSIVE EVENT» (5 agentes en relevo)

- **Video:** 33,0 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/Dc_EqJhRPKx.mp4`.
- **Pantallazo de Juan (30-nov):** la agente en la cocina con las fotos flotando alrededor y «between».
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/grupo_A/…Dc_EqJhRPKx.md` y `cache/estudio_nov29/analisis/grupo_1/Dc_EqJhRPKx.md`).
- **Código:** `motion_kit/componentes/biblioteca/Dc_EqJhRPKx.js`.

## El look

| Capa | Regla |
|---|---|
| **Sistema** | Es el más parecido al de Juan: UNA familia grotesca en 4 pesos, más un script de acento. |
| **Clave metálica** | Heavy mayúscula metálica (oro o magenta) de borde a borde, DETRÁS de la cabeza. En SL: metal rojo (`DCE_METAL_ROJO`) o plata (`DCE_METAL_BLANCO`). |
| **Conector** | Light mayúscula blanca encima de la clave, que entra 10–12 c ANTES. |
| **Subtítulo** | Semibold blanco de ~3 % de alto en el pecho, que se escribe palabra a palabra, con halo para leerse sobre la ropa. |
| **Objetos** | Fotos en órbita alrededor de la cabeza (pantallazo de Juan). |
| **Ritmo** | Una palabra clave cada 2,5–4 s; el subtítulo cambia cada 4–8 c; cambio de agente cada ~6 s con barrido de 12 c. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Estrobo de entrada** («FIVE», gancho) | 0,03 | Opacidad por cuadro 0/0,35/0/0,7/0/1/0/1, desenfoque 4 → 0; sube 1 % | `entrada: "dceEstrobo"` | — (por medir) | El número del gancho, detrás de la cabeza |
| **C02** | **Subtítulo que se escribe** | 0,83 → 30 s | La palabra nueva llega gris (45 %) y queda blanca en 2 c. Máximo 3 palabras; al llenarse se reemplaza la línea entera; halo oscuro o claro | `dceSubEscribe(g, t, {x, y, palabras, halo})` | Ninguno | El subtítulo de base (alternativa a `subFijo`) |
| **C03** | **Conector que BAJA con enfoque** («EXCLUSIVE») | 1,27 | Baja 5 % del alto en 6 c (ease-out); opacidad 0,45 → 1; desenfoque 4 → 0 | `entrada: "dceBaja"` | — | La palabra chica encima de la clave |
| **C04** | **Clave metálica que crece desde el centro** | 1,60 «EVENT» y todas | Escala 1,08 → 1; opacidad 0,25/0,5/0,75/0,95/1; desenfoque 6 → 0, en 5 c | `entrada: "dceMetal"`, `acabado: DCE_METAL_ROJO` | — | La palabra que vende |
| **C05** | **Brillo que barre sobre el metal** | 24,30 «NEW ERA» | Franja de 15 % del ancho a 70°, cruza en 10 c, 4 c después de asentarse | `vida: "barre"` (ya existe) | — | Vida de la clave metálica |
| **C06** | **Barrido de opacidad** | 5,33 «WORTH PAYING» | De izquierda a derecha en 3 c | pendiente | — | Conector de 2 palabras |
| **C07** | **Barrido de cámara que se lleva el texto** | 6,27–6,63 | Latigazo de 12 c; el texto viaja con su toma (eco de 2 copias); el nuevo entra enfocándose | `latigazoV` / `enPlano` (ya existen) | Whoosh | Cambio de persona |
| **C08** | **Fotos en órbita** (pantallazo de Juan) | 2,77–4,70 | 8 tarjetas nacen detrás de la cabeza, una cada 2 c, abanico con giro ±20–40°; orbitan a ≈15°/s; se recogen arriba-izquierda en 5 c. Las de abajo pasan DETRÁS de ella | `dceOrbita(g, t, {ims, cx, cy, capa})` (2 llamadas) | — | Mostrar varias fotos del proyecto mientras habla |
| **C09** | **Palabra que el cuerpo revela** («teleprompter») | 17,70 | Sube 3 % y se encoge 4 % en 3 c, DETRÁS de su cuerpo y su pelo; marco de 3 piezas (2 conectores arriba + la grande) | `entrada: "dceCuerpo"` | — | Palabra en el pecho, detrás de ella |
| **C10** | **Grande + script que se escribe** | 20,90 | La script se revela de derecha a izquierda en 4 c, montada 30 % sobre la grande | pendiente (falta la letra script) | — | Matiz emocional |
| **C11** | **Heavy que baja con desenfoque** («MIAMI'S») | 13,80 | Opacidad 0,6/0,85/1, desenfoque 5/2/0, baja 1,5 % en 3 c; la siguiente entra debajo con 2 c de solape | `entrada: "dceBajaHeavy"` | — | Nombre del lugar |
| **C12** | **CTA Thin + Heavy con textura** | 31,03 | «COMMENT» en contorno fino que sube 4 % en 5 c + «"MIAMI"» Heavy con textura de foto detrás de la cabeza | `acabado: {tipo: "contorno"}` + `{tipo: "foto"}` (ya existen) | — | Cierre «Comenta PALABRA» |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C08 + C02 | En Torre 3: 8 fotos del proyecto orbitan su cabeza (las de abajo detrás de ella) y «nos han preguntado» se escribe con halo, como «between us» | `img/C08_vs.jpg` |
| C03 + C04 + C01 + C05 | «con qué» baja, «ZONAS» en metal rojo entra en estrobo y le pasa el brillo, como «FIVE» / «NEW ERA» | `img/C04_vs.jpg` |

**Pendientes:** C06 y C10.

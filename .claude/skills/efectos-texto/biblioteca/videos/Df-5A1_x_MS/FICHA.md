# Df-5A1_x_MS · «Edita Lane · the AI Editing Studio» (presentación personal)

- **Video:** 9,4 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/Df-5A1_x_MS.mp4`.
- **Pantallazos de Juan (30-nov):** «The AI / video / Editing Studio», «Right now we're hiring / CREATIVE», «@maya · Who can edit with Claude».
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/grupo_D/…Df-5A1_x_MS.md`).
- **Código:** `motion_kit/componentes/biblioteca/Df-5A1_x_MS.js`.

## El look

| Capa | Regla |
|---|---|
| **3 voces, como las de Juan** | Heavy Italic grande (la palabra), Light Italic chica (el preámbulo) y Regular fija (el CTA). En SL: SLHI #8, SLUI #4 y SLB #3. |
| **Color sacado de la escena** | Todo en UN color tomado del set (terracota sobre la pared beige). En SL: blanco sobre el cielo y rojo solo en acentos y píxeles. |
| **Composición** | La Heavy ocupa 70–80 % del ancho, a la altura de la cabeza y DETRÁS de ella (la cabeza tapa el centro). La Light se monta arriba a la izquierda (−30 % de interlineado) o abajo a la derecha. |
| **Tarjetas** | Fotos con marco del color del set y radio grande; píldoras «@nombre»; un mosaico de ícono (ondas). |
| **Ritmo** | Una palabra Heavy cada 1,2–1,8 s; se escribe en 0,2–0,45 s. Un evento nuevo cada 0,3–0,5 s. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Letra a letra con estela** (la firma) | 0,33 «Edita» · 3,40 «Editing» · 6,10 «CREATIVE» · 7,90 «Claude» | Por letra: opacidad 0,35/0,75/1, desenfoque X 25/10/0 px, x +4/+1,2/0 % de la letra, escala 1,08/1,03/1. 2–3 c entre letras; la palabra termina cuando termina de decirla | `entrada: "df5Letra"` (en `ANI_L`) | Blips digitales muy bajos | Nombre propio o palabra grande detrás de la cabeza |
| **C02** | **Píxeles que avisan** | 0,13 · 1,53 · 6,35 · 7,85 | Grupos de 3–5 cuadritos (2,5 % del ancho) en L o escalera, en la esquina del bloque, 3–6 c ANTES de la letra. La forma cambia cada cuadro; 2 tonos (100 % y 50 %) | `df5Pixeles(g, t, {x, y, t0, t1, col, lado})` | Blips | Anunciar la palabra que viene |
| **C03** | **Light que se escribe en trozos** | 0,13 «My name is» | Cada palabra: desenfoque 6 → 0 y opacidad 0,5 → 1 en 2 c; la siguiente +2/+4 c. Va 6–8 c ANTES de la Heavy | `entrada: "df5Trozo"` por palabra | — | El preámbulo chico |
| **C04** | **Salida con eco que se abre** | 1,23 | El tracking se abre de −3 % a +12 %, con una copia a +4 %, desenfoque 0 → 12 px y opacidad 1/0,45/0,25/0, en 3 c | `salida: "df5Eco"` | — | Salida de la palabra grande |
| **C05** | **Cinta de luz que sube** | 1,20–1,43 | Línea blanca curva de 8 px que sube serpenteando por el cuerpo en 6 c; la cola se borra 2 c después | pendiente | — | Transición entre bloques |
| **C06** | **Marco que se revela con semitono** | 1,47 | Anillo de puntos → marco naranja → crema con la foto → el semitono se dispersa en 4 c | pendiente | — | Revelar una foto o un render |
| **C07** | **La toma se vuelve tarjeta** | 1,83–2,17 | Escala 1 → 0,60 en 8 c (ease-in-out), con radio 0 → 24 px; entran la tarjeta B/N y la píldora | pendiente | — | Antes / después |
| **C08** | **Cambio de toma por desenfoque** | 3,0 · 4,83 · 7,33 | Desenfoque 12 → 20 px, entra la toma nueva a 12 px y queda nítida en 3 c | ya está en el motor (corte con blur) | — | Cambio dentro de la tarjeta |
| **C09** | **Fotos que caen apiladas** | 3,23–3,70 | Una cada 4–5 c, desde −8 % del alto, giro −12° → −4°, escala 1,1 → 1 en 3 c, con sombra | `df5FotosCaen(g, t, {ims, x, y, w, t0, borde})` | — | Mostrar 2–4 fotos junto a la palabra |
| **C10** | **Ícono que rebota** | 5,17 | Escala 0 → 1,15 → 0,95 → 1,0 en 5 c | `iconoPop` (ya existe) | — | Ícono junto a la frase |
| **C11** | **Color de la escena** (regla) | todo el video | Un solo color, tomado del set | regla | — | Siempre: el color sale del lugar |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C01 + C02 + C03 + C09 | En Torre 3: píxeles rojos que avisan → «con qué» en trozos → «zonas» letra a letra con estela → fotos con marco rojo que caen. Mismo orden y tiempos que «My name is / Edita» | `img/C01_vs.jpg` |

**Pendientes:** C05, C06 y C07 (son transiciones de tarjeta).

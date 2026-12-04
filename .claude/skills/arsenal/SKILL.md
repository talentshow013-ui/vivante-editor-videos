---
name: arsenal
description: EL ARSENAL de Juan (4-dic) — TODO lo que vimos en sus 222 videos de referencia, la skill comprada Glow y 4 skills de GitHub, en 577 técnicas sin repetir — motions, objetos 3D, tarjetas y vidrio, fotos, la persona con el mate, gráficos, efectos de imagen, transiciones, cámara, ritmo y sonido. Cada una trae su receta en números, la ref y el segundo, su clip en movimiento, si ya está en el kit (con el nombre de la pieza) o falta, y para qué cliente sirve. Úsala al planear cada frase («¿qué muestro aquí?»), cuando Juan diga «más motion», «sorpréndeme», «muy suave», «qué más podemos hacer», «el efecto de tal video», y ANTES de construir una pieza nueva (puede que ya exista). No toca los subtítulos ni cambia lo que el cliente ya aprobó.
---

# arsenal: todo lo que vimos, con números

**Qué es.** El inventario de oficio: 577 técnicas sacadas el 4-dic, en una última pasada con 10 analistas y 5 fusionadores.
- **Fuentes:** 230 fichas de estudio, 2.279 tiras de cuadros de 222 refs, la biblioteca Glow (comprada) y 4 skills de GitHub leídas sin ejecutar.
- **Qué no trae:** subtítulos, letra ni entradas y salidas de texto. Eso ya está resuelto en `subtitulos` y `efectos-texto`.

**Qué manda si algo choca:**
1. el video aprobado del cliente;
2. la corrección más reciente de Juan;
3. sus palabras;
4. la skill dueña del tema (`motion-graficos`, `camara-after-effects`, `sonido`…);
5. este arsenal.

El arsenal dice QUÉ existe y CÓMO se hace; no reemplaza las reglas de las 5 skills ni las fichas de cliente.

## 1 · Dónde está todo

| Qué | Dónde |
|---|---|
| Catálogo legible por tipo (12 archivos) | `catalogo/*.md` de esta skill: `tarjetas_ui`, `transiciones`, `graficos`, `fotos_imagenes`, `texto_objeto`, `objetos_3d`, `persona`, `camara`, `efectos_imagen`, `fondos_luz`, `ritmo`, `sonido` |
| Todo en datos (para buscar con grep o python) | `arsenal.json` de esta skill |
| **Página para VERLO en movimiento** (clip de ~2 s de la ref original, con su sonido; filtros por tipo, cliente y estado) | `~/EditorVideosPro/herramientas/motion_kit/biblioteca/arsenal/arsenal.html` |
| Las extracciones y notas de cada analista | `~/EditorVideosPro/herramientas/motion_kit/biblioteca/arsenal/fuentes/` |
| Índice de las 586 piezas del kit | `~/EditorVideosPro/herramientas/motion_kit/biblioteca/arsenal/indice_kit.txt` |

**Campos de cada técnica:**
- `id`: prefijo por tipo, `UI-` `LUZ-` `TR-` `CAM-` `GR-` `3D-` `FOTO-` `TXO-` `PER-` `SON-` `RIT-` `EFX-`;
- `receta`: con los números medidos en tira primero;
- `refs`: `carpeta__video @ segundo`; la tira es `cache/estudio_total/tiras/<carpeta>/tira_NN.jpg`, con `NN = floor(s·12/50)+1`;
- `en_kit`: la pieza completa, `parcial: pieza (lo que falta)` o vacío si está por construir;
- `sirve_para`, `impacto` (1–3), `veces` (en cuántas refs sale) y `no_copiar`.

## 2 · Cómo se usa (en el plan de `motion-pro` §3)
1. **Por cada frase:** toma el sustantivo o el momento y búscalo, por ejemplo `grep -i "celular\|mano" catalogo/*.md`, o filtra la página por cliente.
2. **Según el estado:**
   - **en el kit:** se usa la pieza con los números de la receta;
   - **a medias:** se completa lo que dice el paréntesis;
   - **por construir:** se construye con la receta y luego se registra (§9).
3. **En la propuesta a Juan**, cada efecto lleva su id y su ref (`TXO-001 · ref B2 @ 3,2 s`), y se le puede abrir el clip.
4. **Por video:** 1–2 técnicas de las que «rompen» (`RIT-003`) y el resto de la gramática base (§3). Nunca todas las de impacto 3 juntas.

## 3 · Lo que MÁS se repite en sus refs (la gramática, medida)
- **Palabra gigante DETRÁS de la persona:** `TXO-001`, 24 refs, la que más le gusta. Variantes:
  - con eco (`TXO-021`);
  - número 3D de capítulo que se queda unos 7 s (`TXO-002`; en el abogado, oro 3D);
  - contador detrás de la cabeza (`TXO-003`): las refs cuentan UN número por cuadro, con frenada de 4 y 3 c, entrando desde abajo con desenfoque 15 → 0.
- **Latigazo con desenfoque** (`TR-001`, 26 refs): 2–3 c entre tarjetas; el corte va en la velocidad máxima. Lo que entra conserva la dirección de lo que sale.
- **Reencuadre por CORTE seco** (`CAM-006`, 20 refs, y `CAM-002`, 13 refs): salto de 1 cuadro a ×1,12–1,35, no un zoom animado. Juan odia «muchos zooms»: máximo uno por bloque.
- **La cámara que compone** (`CAM-001`, `PER-015`): corte o empuje a ×1,30–1,35 que corre la cara a un 62 % del ancho, con el gráfico en el hueco, en UN gesto. GH midió 1 → 1,30 en 25 c y la tarjeta entra 4 c después. Es la receta aprobada de Vivante v4.
- **Cámara siempre viva** (`CAM-005`, 17 refs): empuje lento de +5–12 % en 50–240 c; nunca un cuadro congelado.
- **Destello blanco o fuga de luz que esconde el corte** (`TR-004` 18 refs, `TR-008` 17), **objeto que tapa el lente** (`TR-003` 16) y **portal circular desde un detalle** (`TR-002` 14).
- **Modo apagado** (`EFX-001`): la toma cae a B/N ×0,3 en 1–5 c, el gráfico vive encima y vuelve por corte seco. **B/N con la palabra a color** (`EFX-002`, 14 refs). En la joyería, como máximo 1,5 s.
- **Vitrina antes/después** (`FOTO-001`, 16 refs): las tarjetas van RECTAS, con la píldora sobre el borde.
- **Marca a mano que señala** (`GR-001`, 14 refs), una por video; **contador que aterriza** (`GR-002`, 11 refs).
- **Gancho fuerte desde el cuadro 0** (`RIT-001`, 19 refs): algo grande en ≤ 0,33 s. **Algo nuevo cada 0,5–1 s** (`RIT-002`). Bloques de motion cada ≤ 10 s.
- **Sonido:**
  - cada corte lleva su sonido (`SON-008`: golpe en el 86–100 % de los cortes);
  - el golpe cae a −2 ms del aterrizaje de la palabra;
  - el whoosh va +23 ms después del corte (`SON-005`);
  - el sub se pega al corte (`SON-006`);
  - **hueco de música de 0,45 s antes del golpe** (`SON-007`: en las refs, 126 de 136 huecos llevan golpe después; solo lo usa la V8 de SL).

## 4 · Lo más fuerte por cliente
- **Todos:**
  - objeto que asoma detrás del hombro o brota de la mano (`3D-005`, `3D-007`): «un motion por cada sustantivo»;
  - órbita (`3D-006`, `FOTO-002`): a la nuestra le falta el giro de golpe, el desenfoque por muestras y el desvío bajo la barbilla (GH);
  - pila de píldoras de vidrio (`UI-002`) y carrusel 3D en arco (`UI-004`);
  - notificación que se vuelve el resultado (`UI-003`) y haz de luz que sale del celular real (`PER-011`);
  - una forma que cruza el corte (`TR-007`, `UI-025`);
  - palabra de neón detrás de la cabeza (`TXO-009`), contraluz en el borde (`PER-017`) y su sombra en la pared (`PER-018`).
- **la constructora:**
  - del lote vacío a la obra que anochece (`RIT-012`, `EFX-006`) y la torre fantasma sobre el lote (`GR-026`);
  - la casa que se amuebla sola (`EFX-008`: un objeto cada 10–12 c) y «desaparece y queda el espacio» (`PER-012`);
  - obra real → holograma → render (`FOTO-018`) y la cifra detrás del edificio (`TXO-008`): las dos necesitan un mate de cielo;
  - torres que crecen (`3D-016`), cercanías con dron y pin (`FOTO-017`), dron que revela (`CAM-014`) y entrada por la puerta (`TR-009`).
- **la agencia de detectives (detectives):**
  - cámara de seguridad B/N (`EFX-019`);
  - lupa (`GR-021`);
  - tablero de detective con hilo rojo (`GR-041`);
  - documento real con resaltador o censura (`FOTO-008`);
  - la prueba vuelve en la escena (`FOTO-047`);
  - música de detectives (`SON-044`).
- **Abogado:**
  - número 3D de canto, en oro (`TXO-002`);
  - galería con lámpara (`LUZ-002`);
  - documento real (`FOTO-008`);
  - campana de vidrio en el cambio de cámara (`SON-013`, pendiente de que Juan la apruebe).
- **Vivante:**
  - nota de voz de la paciente como gancho (`UI-013`);
  - tarjeta iPhone que se pela (`UI-019`);
  - placas «Visto / Comprado» de Glow (`UI-050`);
  - muro de tarjetas de video con neón (`FOTO-003`, que Juan marcó);
  - contador detrás (`TXO-003`).
- **Iteria:**
  - dashboard vivo (`UI-028`) y galería de UI en cilindro (`CAM-010`);
  - partículas que cambian de forma (`GR-025`);
  - caos de UIs que cae y se ordena (`UI-026`);
  - lo digital que sale de la pantalla (`UI-011`).
- **la joyería:** fondo CLARO siempre. Sirven las de objeto, luz y vidrio (`LUZ-001` materia con luz de persiana, `EFX-009` barrido de brillo, `3D-003` objeto colgado que oscila) y no el apagón largo.

## 5 · Piezas del kit que quedaron MÁS SUAVES que las refs (medido en tira)
Estas son correcciones propuestas. **Nunca se cambian en la base aprobada de un cliente sin preguntarle a Juan**, porque se usaron en videos que le gustaron. En un video nuevo se le propone la versión medida.

| Pieza | Hoy | Medido en las refs |
|---|---|---|
| `notiTransforma` | 10 c | 12–13 c, más la variante destello de 2–3 c |
| `marcaMano` | círculo en ≈ 13 c | 5–7 c, empezando 6–10 c DESPUÉS de la palabra |
| `posterObjeto` | sube en 13,5 c | entra de lado en 4 c con parallax |
| `interludio` | empuje 1,05 → 1 | 1,18 → 1,00 en 7 c, con brillo por el canto |
| `antesDespues` | gira las tarjetas | rectas (o usar `antesDespuesSL`) |
| `chatPantalla` | la persona queda a brillo 0,42 | ≈ 0,25 |
| `contadorDetras` | curva continua | lineal, un número por cuadro, con frenada |
| `camPunch` | zoom animado de 3 c | corte seco de 1 c a ×1,12–1,20 |
| `zoomGlow` (inmobiliario) | 1,9 → 1 en 0,55 s | 1,1–1,6 → 1 en 8–10 c |
| `camEmpuje` (por defecto) | 1 → 1,12 en 11 c, que es un golpe | el empuje lento pide pasar `n`: +5–12 % en 50–240 c |
| `portalDetalle` | 8–12 c | la lente sobre la UI dura ≈ 22 c (4 + 3 + 12) |
| `barrasCine` | 130 px (7 %) | 20–25 % del alto |
| `sonido.py` (`HUECOS = []` en Vivante, GL, la agencia de detectives y abogado) | sin huecos | 0,45 s antes de cada grande |

## 6 · Lo que falta construir, en orden de valor
1. **Para todos:**
   - `naceDe`: haz o cono que sale del celular, la boca o la mano (`PER-011`, `3D-013`, `3D-007`);
   - `porDetras`: objeto detrás del hombro o en la palma (`3D-005`);
   - `morphForma` (`UI-025`, `TR-007`) y `cruzaCorte`, el latigazo que cruza el corte (Glow C4 + GH);
   - `camSalto1c`;
   - `neonDetras`, `contraluzBorde` y `sombraPared` (GH);
   - la carpeta de vidrio (`3D-015`) y lo digital que sale de la pantalla (`UI-011`).
2. **Ritmo y control, que es la mayor carencia (25 de 36 por construir):**
   - el gráfico que sobrevive al corte (`RIT-004`, `GR-004`);
   - el cierre que vuelve al inicio (`RIT-018`);
   - el control medido del render (`RIT-011`: el «mog check», con umbrales).
3. **la constructora:**
   - el mate de cielo, que destraba `FOTO-018` y `TXO-008`;
   - `EFX-008` amueblar, `PER-012` desaparece, `TR-009` y `CAM-020` puerta y piso, `EFX-006` día a noche y `3D-016` torres.
4. **la agencia de detectives:** `EFX-019` cámara de seguridad, `GR-041` tablero, `FOTO-008` documento y `GR-021` lupa (como pieza general).
5. **Vivante:** `UI-013` nota de voz, `UI-019` tarjeta que se pela, `UI-050` placas y `FOTO-003` muro.
6. **Sonido:**
   - una tabla de roles por cliente que arme el `EV` desde `esc.js`;
   - huecos automáticos;
   - paneo según el lado de entrada (hoy Earshot da «casi mono»);
   - un control de desfase (golpe −2 ms, whoosh +23, sub ±1,5 c);
   - un archivo para el scratch del «pero» (`SON-032`).

## 7 · NO copiar (aunque salga en las refs)
- **Piezas marcadas `no_copiar`** (11): la línea de tiempo con nodos y el stepper 1-2-3 (`UI-102`, `GR-075`, rechazados en la V7), las mascotas, monedas y formas infladas (`3D-020`), la palabra inflada (`TXO-041`), la malla de degradado (`LUZ-011`), el logo sobre degradado líquido y el blob gelatinoso (`TR-050`, `TR-051`), las tarjetas de herk a pantalla (`UI-103`, `UI-104`), el sonido viejo del abogado (`SON-033`) y los huecos del centro (`RIT-024`).
- **Piezas del kit que NO se usan:** `palabraInflada`, `escInflada`, `monedaDosCaras` y `nodosGlow`.
- **Sin preguntarle a Juan, no:** la rueda de años (es casi la línea 1-2-3).
- **De las refs, nunca:**
  - el sonido «pop» (el más usado en ellas: 362 veces) → va un toque seco;
  - el grano permanente;
  - los fondos de degradado o mesh y el menta;
  - emojis, billetes y «$»;
  - el mapa plano en SL (allá va dron real + pin);
  - fondos lifestyle en Iteria;
  - nada que «aparezca en su sitio»: todo con viaje (`efectos-texto`).

## 8 · Pendiente de Juan
- **Vivante:** ¿se aceptan los chips de 1 cuadro sin viaje que usa la Dra. Evelyn? Chocan con la regla de que todo llega con viaje.
- **Abogado:** ¿campana de vidrio en el cambio de cámara (`SON-013`)?
- **Las 13 correcciones de §5:** ¿se aplican al kit para los videos nuevos?
- **Los 128 sonidos y 26 gráficos CC0 de `agent-video-editor`:** su registro dice CC0, pero falta verificar la fuente con red antes de meterlos al banco.

## 9 · Terceros (leídos, NUNCA ejecutados)
- **Dónde están:** `~/EditorVideosPro/cache/terceros_revision/` (claude-video-effects, herk-edit-kit, motionmaxxing, agent-video-editor y glow-caption-reels).
- **Licencias:**
  - **MIT** (claude-video-effects, herk + permiso comercial, agent-video-editor): se pueden copiar ideas y código conservando el aviso.
  - **motionmaxxing:** Apache-2.0, salvo el `gsap.min.js` que trae, que NO es libre y no se redistribuye.
  - **claude-video-effects:** su `setup.sh` baja RVM (GPL-3.0) y sonidos Mixkit (no CC0). No se usan; nosotros seguimos con MODNet.
- **Lo que no se instala:** nada de esas carpetas (`npm`, `setup.sh`, `npx skills add`). Las técnicas se reconstruyen en nuestro motor, como con Glow.

## 10 · Mantener el arsenal
- **Técnica nueva** (de una ref nueva o de algo que construimos): agrégala a `arsenal.json` con el mismo esquema y un id nuevo de su prefijo. Después corre:
  ```bash
  B=~/EditorVideosPro/herramientas/motion_kit/biblioteca/arsenal
  cd "<repo>" && uv run --project . python -I $B/scripts/clips.py .claude/skills/arsenal/arsenal.json   # clips (contenedor sin red)
  python3 -I $B/scripts/pagina.py .claude/skills/arsenal/arsenal.json $B/arsenal.html
  python3 -I $B/scripts/generar_md.py .claude/skills/arsenal/arsenal.json .claude/skills/arsenal/catalogo
  ```
- **Cuando se construye una pieza:** cambia su `en_kit` al nombre de la pieza y regenera.
- **Cuando Juan aprueba o rechaza algo:** anótalo en `nota_juan` (y `no_copiar` si la rechaza).

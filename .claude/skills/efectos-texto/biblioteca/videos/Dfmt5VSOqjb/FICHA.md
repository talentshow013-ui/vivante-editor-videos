# Dfmt5VSOqjb · «los sonidos: 3 reglas» (creadora + interfaz editorial)

- **Video:** 47,2 s. No es inmobiliario. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/Dfmt5VSOqjb.mp4`.
- **Por qué está:** es la ref con la letra que más «salta» (Juan: «letras que saltan, vienen de arriba, hacen zoom»).
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/grupo_A/…Dfmt5VSOqjb.md`).
- **Código:** `motion_kit/componentes/biblioteca/Dfmt5VSOqjb.js`.

## El look

| Capa | Regla |
|---|---|
| **3 voces** | Serif cursiva como conector, condensada Heavy dorada como palabra grande y Bold blanca chica como bajada, siempre abajo-izquierda. En SL: SLLI/SLUI, SLB/MONB y SLB. |
| **La palabra grande nunca entra igual** | Cae y cambia de letra, se escribe saltando o se desarma al salir. Mientras está quieta, sus letras «bailan». |
| **Resumen vivo** | Una columna de 3 tarjetas de vidrio (01 · 02 · 03) que se llenan con la voz. |
| **Paleta** | 3 colores: café oscuro, crema y vino, con UN acento dorado. En SL: blanco + rojo. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Cursiva que se enfoca en su sitio** | 7,90 «3 reglas» | Opacidad 0,45/0,85/1 y desenfoque 4/1/0 en 3 c, sin moverse; sale lenta en 6 c | `entrada: "enfoqueCorto"` (ya existe) | — | Conector o título suave |
| **C02** | **Ranuras de vidrio que se llenan** | 7,93 · 10,40–12,40 | Una ranura cada 12 c, al decir «una», «dos»…; se llena palabra a palabra (opacidad 0,4 → 1 en 2 c); al final caen como hoja suelta (giro −30°, 18 c) | `dfmRanuras(g, t, {x, y, ranuras})` | — | «3 razones», «3 zonas», listas |
| **C03** | **Palabra que cae y muta** (★★ la firma) | 13,50–14,47 «SONIDO» | Nace al 3 % del ancho y cae por una curva en 30 c. Cambia de letra 4 veces (cursiva → extendida → cursiva Black → condensada Heavy), se pasa al 95 % y asienta al 58 %, con desenfoque en cada cambio. Al aterrizar, una raya se dibuja en 3 c | `dfmCaeMuta(g, t, {txt, desde, hasta, ancho, fams})` | — | LA palabra del video (una sola vez) |
| **C04** | **Letras que bailan** (vida) | 14,5 en adelante | Cada 2 c, cada letra cambia de alto (0,82–1,12) y de ancho (±6 %) con la base fija | `vida: "bailan"` (ya existe) | — | Vida de la palabra grande |
| **C05** | **Número rodillo que cae** | 15,77 «01» | Baja desde arriba en 12 c, rodando dígitos como un contador | pendiente (`contar` existe, sin rodillo) | — | Numerar reglas o razones |
| **C06** | **Letra por letra con salto** | 19,67 «EMOCIONAL» · 40,30 «SONIDOS» | Una letra cada 2 c; por letra, escala Y 1,30 → 0,75 → 1,0 (sube 20 % y aterriza) | `entrada: "salto"` (ya existe) o `"saltarin"` (V8 de Torre 3) | Un tap por letra + «tin» al final (V8) | Palabra que se dice con énfasis |
| **C07** | **Se desarma y cae** (salida física) | 20,67–21,20 | Cada letra gira ±20–45° y cae con gravedad (+25 % del alto) en 16 c, con 1 c de desfase | `dfmDesarma(g, t, {txt, x, y, fs, t0, t1})` | — | Cuando «se rompe» la idea |
| **C08** | **Cruce de bajada** | 42,20 | Fundido cruzado de 3 c en el mismo lugar | `salida: "desenfoque"` + entrada corta | — | Cambiar la bajada |
| **C09** | **Resaltador de error ✗ / ✓** | 29,60–30,80 | Píldora roja detrás de la palabra equivocada, ✗ en pop 2 c; al corregir pasa a dorada y ✓ | pendiente | — | «Antes / ahora», mitos |
| **C10** | **Toggle + destello** | 17,08–17,93 | Al clic: destello de exposición de 1 c y el toggle se enciende en 3 c | pendiente | — | «Prende» una característica |
| **C11** | **Iris circular entre mundos** | 4,67–4,83 | Círculo blanco que crece de 2 % a pantalla completa en 3 c | pendiente | — | Paso a la interfaz |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C03 + C04 | En Torre 3: «SORPRENDER» nace diminuta arriba, cae cambiando de letra, aterriza con raya roja y queda bailando, como «SONIDO» | `img/C03_vs.jpg` |

**Pendientes:** C05, C09, C10 y C11.

# Composición de las palabras grandes: tamaño, sitio y capas

Aquí está DÓNDE va y CUÁNTO mide cada palabra grande. Cómo entra, vive y sale, y su acabado (vidrio, metal, brillo), es de la skill `efectos-texto`.
Rutas del kit: `~/EditorVideosPro/herramientas/motion_kit/` (abajo, `kit/`). Lienzo: 1080 × 1920.

## 1. Reglas comunes

1. **Una sola héroe por bloque.** El apoyo va al 15–35 % de su tamaño (1:3). Nunca dos palabras grandes del mismo peso a la vez.
2. **El color va solo en el dato o en la palabra clave.** Lo demás, blanco.
3. **Nunca sobre la cara.** Tres sitios válidos: detrás de la cabeza, en el pecho (del mentón hacia abajo) o al lado, en la zona libre.
4. **Detrás de la cabeza:** la cabeza puede tapar hasta el 30 % de la palabra (1–3 letras), nunca la primera letra.
5. **De borde a borde, sin salirse:** la clave ocupa el 60–100 % del ancho y se ajusta sola (`anchoMax`).
6. **Las líneas se tocan o se montan.** Nada separado (Juan, 30-nov: «a veces están tan cerquita que se ve bacano, como una encima de otra… eso es lo que hace ver diferente a un video»).
7. **El significado decide el tamaño** (30-nov): «gran proyecto» va GRANDE; «últimas 10», imponente. Lo que vende nunca va en subtítulo chiquito.

## 2. Dos profundidades: el orden de las capas

La V8 lo dice en la cabecera de su `esc.js`: lo grande vive en el cielo y los edificios, DETRÁS de su cabeza (con el mate); la voz va en el subtítulo chico, delante.

```js
if (E.gancho) luego(() => { cielo();                       // 1 · oscurece arriba (§7)
  enPlano(fctx, () => { /* 2 · lo de DETRÁS: bloques grandes */ });
  personaEncima(fctx);                                     // 3 · su silueta tapa lo anterior
  enPlano(fctx, () => { /* 4 · lo de DELANTE: del mentón hacia abajo */ });
});
/* 5 · al final de pintar.js, encima de todo: subFijo */
```

- **`enPlano`** pinta en las coordenadas de la toma a zoom 1: el texto queda pegado al plano y la cámara lo agranda, lo encoge o se lo lleva.
- **`personaEncima`** dibuja la capa de la persona recortada, y **`luego`** pone cada escena en la cola de pintado. No son del kit: viven en el `extra.js` de cada proyecto (se copian con la base).
- **El mate solo se carga si hay un `BH` activo.** En `esc.js`: `const BH = [{a: 0, b: VIDEO_FIN + 0.05, html: "", alto: 0}];`. Y `mates.py` necesita los tramos explícitos; sin ellos no hay silueta.
- **Dónde está la cara:** `CAB` en `esc.js` (por toma: x, y, alto; mediana de `caras.json`) y, en vivo, `window.__G.f`.
- **Orden completo del sándwich** (Iteria): fondo → palabra → persona → primer plano desenfocado → subtítulo. El subtítulo va siempre delante.

## 3. Bloque en escalera (`bloqueEscalera`, `kit/componentes/recetas_nov29.js`)

La composición base de la V8: **kicker fino + GRANDE + complemento.**

| Pieza | Dónde queda | Tamaño por defecto | Familia por defecto |
|---|---|---|---|
| Grande | centrada en `x`, base en `y`; se encoge sola hasta `anchoMax` (980) | `fs` | `SLB` |
| Kicker | alineado al borde IZQUIERDO de la grande, sentado sobre su cabeza (base en `y − 0,70 × fs − 0,08 × fs del kicker`) | 30 % de la grande | `SLUI` |
| Complemento | alineado al borde DERECHO de la grande, pisando su base (base en `y + 0,62 × fs del complemento`) | 26 % de la grande | `SLB` |

- La grande es la única que puede llevar color.
- Cada pieza entra con SU palabra: `adelanto` (cuadros del kicker antes de la grande) y `retardoComp` (cuadros del complemento después).
- `dx` mueve el kicker o el complemento. En la V8, «entregaremos» se corrió a la izquierda porque detrás de ella no se veía.
- La delgada lleva más sombra que la gruesa (el bloque se la pone sola).
- Ejemplos de la V8: «muchas / personas», «con qué / zonas sociales / entregaremos», «y para los / niños / de la familia», «una última / terraza / comunal».

## 4. Pila pegada (`pilaPegada`, `kit/componentes/biblioteca/DgP3JQRyANn.js`)

Para 2–4 palabras grandes seguidas. Reglas medidas en los 13 pantallazos de Juan (30-nov):

1. Cada línea monta ≈ 30 % (25–35 %) de su alto sobre la anterior; las letras casi se tocan.
2. Tamaños alternos, grande y chica: la chica mide el 40–60 % de la grande. Nunca dos iguales seguidas.
3. La línea grande lleva el color y la chica va en blanco. Nunca blanco sobre su blusa blanca.
4. **Dos profundidades en el MISMO bloque:** la línea a la altura de la cabeza va DETRÁS (la cabeza tapa 1–3 letras); la del pecho va DELANTE.
5. La chica se alinea a un lado de la grande (escalera).
6. En duelos o preguntas, un «vs» o «?» gigante detrás de todo.

Cómo se usa:
- Se llama DOS veces: con `capa: "detras"` antes de `personaEncima` y con `capa: "delante"` después.
- Cada línea dice su capa: `lineas: [{txt, fam, fs, col, capa, alin, t0}]`.
- El bloque entero se ajusta a `anchoBloque` (860 px: zona 108–972). Todas las líneas bajan en la misma proporción.
- `ancla` + `anclaY` ponen una línea a una altura exacta: la grande, a la altura de la cabeza.
- **Guardia de cara automática** (`cuidaCara`, activa por defecto): una línea de adelante cuyo tope quede por encima del mentón más un margen (0,3 × el alto de la cara) baja sola, y con ella las siguientes.
- La sombra solo se aplica a las líneas blancas.

**En la constructora:** hay un solo acento. La línea de la palabra clave va en rojo `#F70C43` y las demás en blanco (la ref usa dos colores; aquí no).

## 5. Otras composiciones

| Composición | Cómo es | Función | Ejemplo |
|---|---|---|---|
| Par fino + gruesa | la línea fina SENTADA sobre la palabra gruesa; las dos son una sola pieza | `parGlow` (`recetas_camara.js`): `arriba`, `grande`, `fsA`, `fsG`, `estilo`, `anchoMax` | «con una / cancha», «ya estamos / comercializando» |
| Fina + clave en UNA línea | la frase fina a la izquierda y la clave grande pegada a su derecha, misma base; se mide con `_mideNov` | dos `palabraGlow` (`recetas_camara.js`) | «a vísperas de fin de **año**» |
| Frase en su sitio | cada palabra aparece con la voz en su posición final ya reservada; la línea no se recentra | `fraseReservada` (`recetas_nov29.js`) | «no dejaremos de» |
| Relevo en el mismo sitio | una palabra reemplaza a otra sin moverse; el kicker se queda | `relevoLetras` (`recetas_nov29.js`) | «con / familia → amigos», «tu / familia → mascotas» |
| Cifra imponente | la cifra en Montserrat Black apretada (`trk` −0,09 por defecto) | `cifraImponente` (`recetas_camara.js`) | «10» de «últimas 10» |
| Pieza suelta | una línea con `fam`, `fs`, `col`, `alin`, `anchoMax`, `track` | `animaTexto` (`animaciones.js`) | kicker «la», «agenda tu / visita» |

## 6. El texto y la cámara

- El texto pegado a la toma crece con el zoom. **Tiene que caber CON el zoom máximo de ese tramo.** En la V8: «sorprenderlos» con `anchoMax` 780 para un empuje de 1,10; «exclusiva» con 760 para 1,08; «familia / amigos» recalculada para no tocar los bordes.
- Comprobación: ancho de la palabra × zoom máximo dentro de la zona 108–972 (864 px). En la V8: 780 × 1,10 = 858.
- Iteria: con un título detrás de la cabeza, el zoom vuelve a 1,0 (VIDEO 10: la cabeza tapaba «BLACK FR…»).
- Qué zoom va en cada frase lo decide `camara-after-effects`; aquí solo se comprueba que el texto quepa.

## 7. Blanco sobre fondo claro

El texto no cambia de color. Se resuelve así:

| Caso | Solución | Origen |
|---|---|---|
| Subtítulo chico | va sobre una zona oscura del cuerpo: el jean (la constructora), la camisa negra (la joyería). Nunca sobre la blusa blanca ni un letrero | V8; la joyería v2 |
| Toda la toma es blanca (mesa, cama) | la frase pasa al sistema grande | segundo video v5, 30-nov |
| Palabras grandes sobre cielo, pared o techo claros | degradado oscuro arriba («cielo»: marino `rgba(10,16,30)` del 34–42 % en el borde superior a 0 % en y 1000–1050) + la sombra del bloque | V8 y segundo video |
| Fachada blanca | oscurecer la toma un 15–25 % | estudio de 30 reels inmobiliarios |
| Iteria, su pared clara | (1) modo apagado: la toma cae al 15–30 %; (2) detrás de él: su silueta lo recorta, con sombra difusa de 20 px al 35 %; (3) bicolor por silueta; (4) lámina propia COSMOS o VOID de 0,6–2 s | estudio de las 140 refs |
| Iteria, contraste sin tocar la toma | texto COSMOS con una caja NEURAL detrás de la clave, o una píldora de vidrio u oscura. Nunca un tono nuevo | Juan, 27-nov |

- El «cielo» hoy es una función local de cada `pintar.js` (se copia de la V8); no está en el kit.
- la joyería: nunca un panel negro detrás de la letra.

## 8. Qué dato va grande (inmobiliario)

1. **Lugar o minutos** («a 4 min», «norte de Neiva»): la clave.
2. **Confianza en cifras** («+1.200 familias», «25 años», «entregado»).
3. **Plan de pago o subsidio.**
4. **Ficha** («3 alcobas · 2 baños · 72 m²»): número grande y unidad fina, sobre el espacio que describe, tarde en el video.
5. **Precio:** solo como gancho o en el cierre.

**Cifras reales siempre.** Nunca se inventan precios, porcentajes ni familias (constitución, principio 6). En una demo va la etiqueta «DATOS DE EJEMPLO».

## 9. Iteria: composición de sus tratamientos (`kit/componentes/recetas_140.js`)

| Tratamiento | Composición | Función |
|---|---|---|
| Bicolor por silueta | la palabra cruza su cuerpo, al 70–85 % del ancho, tracking −5 %, sin sombra ni contorno: COSMOS sobre la pared y BLANCA sobre él. Si la palabra es el dato, la parte sobre él va en NEURAL | `palabraBicolor` |
| Sándwich | palabra blanca al 70–95 % del ancho, a la altura de la cabeza, entre el fondo y él | `palabraSandwich` |
| Póster de jerarquías | conector en SF Pro Light (1×) + concepto en Tusker (3–3,2×) + matiz en Instrument Serif Italic (1–1,4×); líneas montadas 25–30 %; 2–4 bloques a la izquierda, a la derecha y abajo de la cabeza, con un margen del 5 % alrededor de la cara; la palabra de arriba va DETRÁS de la cabeza | `posterPalabras` |
| Encendido | la palabra ya está en su sitio; para palabras pesadas («PIERDES», «NADIE», «RIESGO», «CERO») | `palabraEnciende` |
| Cifra que aterriza | corre mientras habla, cae EXACTA en la palabra y se SOSTIENE quieta ≥ 2 s; el sufijo («/mes», «COP») va en Instrument Serif Italic NEURAL | `cifraAterriza` |
| Letras de vidrio | palabras-gancho gigantes detrás de él: SF Pro Bold 280–380, tracking −3,5 %, interlineado 0,82 | `letrasVidrio` |

- **El subtítulo sube el volumen:** la misma letra y la misma zona del subtítulo sellado, ×4, palabra por palabra. Solo en 3–4 frases por video.
- **Densidad en persona hablando:** 1 palabra grande cada 4–8 s, en ráfagas; en ganchos y clímax, hasta 1 cada 0,5–1,7 s.
- **Contenido** entre y 210 y 1450.

## 10. Bloque titular al lado de la cabeza (ref del carrusel dental; Iteria, abogado, la joyería)

- 2–4 líneas pegadas a la cabeza, del lado vacío; se arma palabra por palabra. Mientras hay bloque, el bloque ES el subtítulo.
- Medidas de la ref (a 1080): SF Pro Semibold de ≈ 94 px (0,36 × el ancho de la cabeza), tracking −5,5 %, interlineado 0,80; a ≈ 65 px del borde de la cabeza, con el tope a la altura del pelo; no baja de la barbilla.
- Ancho del bloque: 34–40 % del lienzo, en el espacio vacío.
- Solo dos tamaños: chica (≈ 3 % del alto) y clave (6,5–9 %).
- En el código sellado: x 64 (izquierda) o 1016 (derecha), `top` 770, ancho ≤ 420 px. Ver `sellado_iteria.md`.

## 11. Prohibido

- Texto sobre los ojos o la boca.
- Dos claves del mismo tamaño a la vez.
- Bloques separados (kicker o complemento flotando lejos de la clave).
- la constructora: palabras grandes en mayúscula; texto azul, índigo o coral.
- Iteria: palabra inflada o sticker, Tusker «puffy», extrusión con contorno grueso, degradados de fuego, menta, lima, itálica gigante.
- Abogado: cursiva en el texto blanco; contorno oscuro en el oro.
- la joyería: serif cursiva amarilla; panel negro.

# Letra por cliente: fuente, peso, tracking, caja, color y medidas

Los números salen del código del video aprobado de cada cliente. Si un número de aquí choca con ese código, manda el código.
Rutas del kit: `~/EditorVideosPro/herramientas/motion_kit/` (abajo, `kit/`). Lienzo: 1080 × 1920.

## 1. Lo común a todo cliente nuevo

**La familia es SF Pro y es tema cerrado** (Juan, 28-nov: «siempre vamos a utilizar el mismo tipo de letra… SF Pro»).

**Los pesos que eligió Juan** (29-nov, de la hoja `MATERIAL/5_RECURSOS/fuentes/muestra_SF_Pro_que_tengo.png`):

| # | Peso | Familia en el kit | Para qué |
|---|---|---|---|
| 3 | Bold derecha | `SLB` | TODO subtítulo («normalmente para cualquier tipo de subtítulo»); también grande («si no la hace grande también se ve bonita») |
| 8 | Heavy Italic | `SLHI` | algunas palabras de énfasis |
| 4 | Ultralight Italic | `SLUI` | solo «cositas pequeñas»: kicker, conector, etiqueta |

- Medium, Regular y Light Italic no son voz principal, salvo que una ref lo muestre.
- «Ellos a veces varían mucho», pero «todo muy bien estructurado»: se varía el tratamiento, no la familia.
- Otras familias que declara el proyecto de la constructora en `piezas/ui.html`: `SLM` (Medium), `SLR` (Regular), `SLLI` (Light Italic), `SLTI` (Thin Italic), `SLSI` (Semibold Italic) y `MONB` (Montserrat Black, OFL).
- `kit/cabeza.html` solo declara `SFB`, `SFM` e `ISI`. Las `SL*` las declara cada proyecto: se copia el `ui.html` de la V8.

**Tracking: −1 solo entre letras, y que se VEA.**
- Juan, 28-nov: «le quitas un espacio entre las letras, no de las palabras». 30-nov: «quítale un espacio entre letras… se sigue viendo súper feo» (el −1 % era invisible).
- Cada proyecto fija `window.TRACK = -0.045` en `esc.js` (−4,5 % del cuerpo). Sin esa línea, `animaTexto` usa −1 %.
- En el lienzo, `letterSpacing` también encoge los espacios; `wordSpacing` los devuelve a su ancho. Ya lo hacen `animaTexto`, `subFijo`, `_mideNov` y las piezas Glow.
- Una pieza puede llevar su propio `track` (las cifras en Montserrat Black: −0,07 a −0,1).
- Única excepción: el rótulo espaciado (N E I V A, teléfono, eslogan), con +20 a +40 %.

**Interlineado apretado.** Entre 0,75 y 0,85: las líneas se tocan o se montan un 20–30 %. Nada «tan separado», ni entre líneas ni entre elementos (Juan, Iteria, noviembre; y el 30-nov en la constructora: «súper separadísimos»).

**Jerarquía.** 1 grande + 1–2 chicas (relación 1:3). Nunca dos claves del mismo tamaño a la vez.

**Color.** Blanco para el texto; UN acento de la marca, solo en la palabra clave. Nunca un tono inventado ni «medido»: solo los códigos exactos de la tabla del cliente.

**Sombra.** Difusa y suave; nunca contorno duro (Juan, 26-nov, sobre el borde oscuro del abogado: «se ve muy mal»).

**Archivos y licencias.**
- `MATERIAL/5_RECURSOS/fuentes/sf-pro-display.zip` trae Regular, Medium y Bold derechas, y Ultralight, Thin, Light, Semibold, Heavy y Black en itálica. No trae Light, Thin ni Heavy derechas.
- «Heavy derecha» = Bold + trazo del mismo color del 3,5 % del cuerpo: `peso: "heavy"` en `animaTexto`.
- La licencia de SF Pro corre por cuenta de Juan (enmienda de la ADR-0007). Cubre su zip, para la constructora y la joyería. Usar `SFNS.ttf` del Mac (todos los pesos) necesita su OK.
- Las fuentes con licencia de Iteria no se usan en otros clientes sin su OK.

## 2. la constructora (base: Torre 3 V8, `kit/biblioteca/sl-torre3/piezas/`)

**Caja:** las palabras grandes van en minúscula («torre 3», «tenis», «mascotas»). Juan, 29-nov: «cuando las letras se colocan en grande no se colocan en mayúsculas, sino en minúscula, para que se vean mejor».

**Color:**
| Uso | Color |
|---|---|
| Subtítulo y palabras grandes | BLANCO `#FFFFFF` con sombra |
| La palabra clave (1 por bloque) | ROJO `#F70C43`; en estilo Glow «rojo», el degradado `#FF9AB0 → #FF5279 → #F70C43 → #B8002E` |
| Estilos Glow permitidos | «blanco» (blanco con bisel marino y resplandor blanco), «rojo», «fino» (blanco con sombra suave) |
| PROHIBIDO en subtítulos y palabras grandes | texto azul, marino `#121C2E` o índigo; `#E84D68` y `#272758`; estilos Glow «indigo» y «finoI» |

Por qué: el logo de la constructora SÍ es coral (#E84868) e índigo (#202058), medidos del archivo oficial; el 30-nov se pintó la LETRA con ellos y Juan lo rechazó dos veces («usas colores que no son»; «sigues usando el color de letra que no es, revisa el video V8»). Los colores del logo van en el logo y en la tarjeta final; la letra sigue a la V8.

**Medidas de la V8** (la asesora sale de cuerpo entero: su cabeza mide 43–75 px de alto y cae en y 1013–1194):

| Pieza | Familia | Tamaño | Color | Sombra | Dónde |
|---|---|---|---|---|---|
| Subtítulo (`subFijo`) | `SLB` | 54 | blanco | negro al 55 %, desenfoque 0,16 × cuerpo, 0,04 × cuerpo hacia abajo | x 540; y por toma: 1385, 1350, 1395, 1290, 1262; sobre B-roll, 1300. Siempre sobre el jean oscuro, nunca sobre la blusa blanca ni un letrero |
| Grande | `SLB` | 170–300, ajustada a `anchoMax` 700–960 | blanco | `SOMB`: negro al 42 %, desenfoque 24, 6 px hacia abajo | detrás de su cabeza (base en y 1062–1090) o en el cielo (y 560–880) |
| Énfasis | `SLHI` | 300–320, ajustada a `anchoMax` 760–1000 | rojo o blanco | `SOMB` | y 780–862 |
| Kicker | `SLUI` | 110–120 | blanco | negro al 65 %, desenfoque 18, 3 px hacia abajo | pegado arriba a la izquierda de la grande |
| Complemento | `SLB` | 76–84 | blanco (`SLHI` 120 en rojo: «infantiles») | la del bloque | pegado abajo a la derecha de la grande |
| Línea de apoyo | `SLB` | 66 | blanco | `SOMB` | alineada a la derecha (x 1000) |
| Frase palabra por palabra | `SLB` | 124 | blanco | la de la pieza | y 740 |
| Par fino + gruesa | `SLUI` 96 + `SLB` 235 | — | estilo «blanco» | — | y 880, `anchoMax` 700 |

**Segundo video** (`cache/sl-segundo/piezas/pintar.js`, ejemplo vigente; sin veredicto de Juan todavía):
- kicker en `SLUI` o `SLSI`, 88–104; grande en `SLB`, 180–300 (`anchoMax` 820–1010); énfasis en `SLHI`, 220–300;
- cifras en `MONB` (Montserrat Black apretada): «10» a 420 con tracking −0,1; «2026» a 300 con −0,07; también la palabra-ventana «colina» (330, −0,06);
- todo en minúscula y centrado; kicker siempre BLANCO con sombra (negro al 60 %, desenfoque 16);
- `subFijo` a 54 en y 1480–1640: queda por debajo de la zona segura (duda abierta en `SKILL.md`).

**Rótulo espaciado** (N E I V A · H U I L A, teléfono, eslogan): `SLR`, 2,5–5 % del alto, +20 a +40 %, en mayúsculas.

**Montserrat Black en palabras** (pila pegada): Juan aceptó las 3 variantes (todo SF Pro, todo Montserrat Black, mezcla) y no eligió una. Hasta que elija: SF Pro en las palabras y `MONB` en las cifras, como en el segundo video.

## 3. Iteria (base: VIDEO 12 v3, `kit/biblioteca/iteria-v19/piezas/`)

- **Texto chico:** SELLADO. Receta exacta en `sellado_iteria.md`. No se le aplica el −4,5 % ni el Bold para todo: tiene su tracking propio (−3,5 a −6 %).
- **Palabras grandes, tres familias con papel fijo:**
  - Tusker Grotesk (o SF Pro Heavy / Bold) = el concepto;
  - Instrument Serif Italic = la emoción o el matiz, nunca como héroe gigante;
  - SF Pro Regular o Light = el conector.
- Las líneas se tocan: interlineado 0,75–0,85 y tracking de −2 a −5 %.
- Cada palabra gigante se ajusta sola al ancho (≤ 980) y nunca se sale del cuadro.
- **Color:** solo la paleta exacta: VOID `#000`, COSMOS `#0A0A1A`, NEURAL `#00E5CB`, SYNAPSIS `#7B5EA7`, blanco. Rojo `#FF2B3A` solo en alertas. `ensamblar.py` falla con turquesas inventados (`#00a894`, `#00796b`…).
- **Texto BLANCO** es la orden más reciente de Juan (27-nov), también sobre su pared clara. Cómo se lee: `composicion_grandes.md` §7.
- **Prohibido:** palabra inflada o sticker, Tusker «puffy», extrusión con contorno grueso, degradados de fuego, menta, lima, itálica gigante.

## 4. Abogado el abogado (base: C1060 v2, «me gusta», `kit/biblioteca/abogado-c1060/piezas/ui.html`)

| Voz | Letra | Tamaño / interlineado | Tracking | Color |
|---|---|---|---|---|
| Texto blanco | SF Pro Medium (`SFM`) RECTA | 60 / 1,0 | −3,5 % | blanco |
| Palabra clave | Inter Black (`INT` 900) | 150 / 0,86 | −5,5 % | oro `#F1C611`, sombra suave, NUNCA contorno oscuro |
| Emoción | Instrument Serif Italic (`ISI`) | 118 / 0,9 | −1 % | oro; solo en lo emotivo |
| Alerta | Inter Black | 150 / 0,86 | −5,5 % | rojo `#FF2B3A` |

- El blanco NUNCA va en cursiva. Juan, 27-nov: «usa SF Pro, no me metas esa letra de lado, es un ABOGADO… respetado, amado y sincero».
- Marca: azul marino `#001A3B`, oro `#F1C611` y blanco. Nada más.
- **Forma (Juan, 30-nov):** para el abogado y las marcas personales, el look de la doctora: texto que se escribe a un lado de la persona, más personal; no el `subFijo`. En el kit, lo más cercano es el bloque al lado de la cabeza de `fr.js` (`{b: "izq"|"der"}`), que se arma palabra por palabra.
- **Qué texto NO va:** nombres de personas ni lugares específicos (privacidad).

## 5. la joyería (v3 del 28-nov, veredicto pendiente; `cache/joyeria-argollas/piezas/`, aún sin archivar en la biblioteca)

- Es el sistema sellado del VIDEO 12 con los dorados del logo (`#F0CD70` / `#B6883A`) en vez de NEURAL. Texto chico BLANCO.
- **Subtítulo:** cuerpo SF Pro Medium 64 / 1,02 (−3,5 %); acentos `~` y `#` en SF Pro Bold 80 (−4,5 %), dorado `#F0CD70`.
- **Dónde:** `YC` 1300, sobre su camisa NEGRA o su mano, no sobre la pared. Por eso va en modo `claro` (blanco + dorado) aunque la toma sea clara. El modo `osc` (texto oscuro) es solo para bloques que caen sobre la pared.
- **Grandes:** TODO en SF Pro Bold dorado: trazo pesado + metal `ORO2` + sombra suave `SOMBRA_GL` (negro al 30 %). No necesariamente en mayúscula. Nunca un panel negro detrás.
- **Sin serif cursiva.** Juan rechazó la Bodoni cursiva amarilla («esa letra amarilla no me gustó») y le gustó la SF Pro Bold dorada («se ve muy elegante… hazla un poco más grande»).
- **Rótulos:** SF Pro en mayúsculas con tracking ancho («PARA MATRIMONIO»).
- `ORO2`, `SOMBRA_GL` y `rotuloGL` viven en el `extra.js` de ese proyecto, no en el kit.

## 6. Lo que quedó superado (no volver a usarlo)

| Antes | Ahora | Por qué |
|---|---|---|
| Subtítulo en SF Pro Medium o Semibold; Regular gris en B/N | Bold (#3) siempre | Juan, 29-nov; V8 |
| Azul marino `#121C2E` sobre paredes blancas (también el kicker `K_CLARO` de la V8) | blanco con sombra + cielo oscurecido | Juan, 30-nov; la guardia falla con `col: MARINO` |
| Coral `#E84D68` e índigo `#272758` «medidos del logo» | blanco + `#F70C43` | error del 30-nov |
| Sin sombra («el contraste sale del fondo») | blanco CON sombra | V8 aprobada |
| −1 = −1 % del cuerpo | `window.TRACK = -0.045` | Juan, 30-nov |
| Claves en MAYÚSCULA | minúscula (la constructora) | Juan, 29-nov |
| Subtítulo en B-roll más abajo (y 80 %) y en Regular | el mismo `subFijo` Bold, en y 1300 | V8 |
| Bodoni cursiva y Bodoni Black en la joyería | todo SF Pro Bold dorado | Juan, 28-nov (v3) |
| `bloqueSL` y sus voces (Light Italic, Medium; tracking fijo de −1 %) | `bloqueEscalera` con `SLUI` / `SLB` / `SLHI` | Juan, 29-nov; V8 |
| Iteria: subtítulos a la izquierda, derecha, arriba y abajo | centrados en x 540 | Juan, 9-nov |
| Iteria: palabra inflada 3D como tercera voz | prohibida | Juan, 27-nov (dos veces) |

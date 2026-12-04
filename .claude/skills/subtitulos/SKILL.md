---
name: subtitulos
description: Qué texto va en pantalla, con qué letra, dónde y cuándo, en los reels de Juan (la constructora, Iteria, abogado el abogado, la joyería). Manda sobre la letra de cada cliente (fuente, peso, tracking, caja y color), el subtítulo chico (`subFijo`), la composición de las palabras grandes (tamaño, posición, detrás de la cabeza o delante del pecho, bloque en escalera, pila pegada), la cobertura (toda palabra dicha está en pantalla), la sincronía con la voz real, la zona segura de Instagram y la legibilidad. Usar SIEMPRE que haya que poner, corregir o revisar subtítulos o palabras grandes, y cuando Juan diga «los subtítulos», «las letras», «no se lee», «le tapa la cara», «sale tarde», «falta una palabra», «muy separado», «esos no son los colores», «déjalos como en la V8» o «como en el VIDEO 12». No cubre cómo se mueve el texto (eso es `efectos-texto`).
---

# subtitulos: qué texto va, con qué letra, dónde y cuándo


## 0 · ESTRUCTURA como la Dra (1-dic noche, Juan agotado: «siempre el mismo problema… no es colocar los subtítulos por colocarlos») — vale para TODOS los clientes
- **Cajita al LADO de la persona, a la altura de la cara, que va BAJANDO:** las líneas nuevas entran debajo mientras habla, alineadas a la misma margen y PEGADAS (sin aire). La cámara abre el espacio (se acerca y la corre a un lado). Nunca lejos arriba («¿a quién se le pasa por la cabeza dejar esa letra allá arriba?»).
- **Por frase se DISEÑA la estructura:** 1 por 1, 2 por 2, bloque compacto, grande arriba–chica abajo. Nada de líneas sueltas con espacios («tantos espacios se ven súper feos»).
- **PALABRA POR PALABRA, no letra por letra** (abogado, 2-dic noche: «ya se ve como mucho, como si se estuviera escribiendo… que salga palabra por palabra, como subtítulos automáticos, con nuestra letra… e ir variando»):
  - Cada palabra entra ENTERA en el instante en que la dice (`lxPalabras`, `T(i) − 0,03`).
  - Las estructuras se turnan por frase: CAJITA que baja al lado de la cara · AUTOMÁTICO (una tanda al pecho o al lado que se reemplaza) · 2×2 (de a dos palabras) · LARGO ARRIBA (una línea) · GRANDE/CHICO.
  - Lo que se escribe letra a letra (`teclea`), máximo UN momento por video, y solo si la idea lo pide (un buscador, por ejemplo).
  - Base: `biblioteca/abogado-dic02` (v3).
- **Una letra principal** (SF Pro Bold) + UN énfasis en color o serif cursiva pegado a la línea de arriba («durante / *Todo un año*»). Nunca tres letras en una línea corta.
- **Los productos van en TARJETA blanca tipo la Dra** (`lxProducto`: su foto, nombre, tienda con ícono, entra y gira en 3D, sello) y no como lista de texto. Nunca precios ni materiales que él no dijo.
- Antes del render: hoja de prueba al lado de sus pantallazos de la ref. Memoria: `feedback_subtitulos_estructurados`.

## 1. Qué manda esta skill

- **El texto:** toda palabra que la persona dice está en pantalla, grande o en subtítulo, cortada a su voz real.
- **La letra:** fuente, peso, tracking, caja y color de cada cliente.
- **El sitio:** tamaño y posición del subtítulo chico y de las palabras grandes; legible, sin tapar la cara y dentro de la zona segura de Instagram.

**Lo que NO manda:**

| Tema | Skill dueña |
|---|---|
| Cómo entra, vive y sale el texto; acabados (vidrio, metal, brillo) | `efectos-texto` |
| Objetos, tarjetas, íconos, fotos, planos, imágenes IA | `motion-graficos` |
| Zoom, transiciones, luz, color de la toma, 3D de cámara | `camara-after-effects` |
| Efectos de sonido y música | `sonido` |
| El proceso completo y la ficha de cada cliente | `motion-pro` |

**Si dos fuentes chocan:** (1) el video APROBADO manda sobre cualquier estudio o nota; (2) la corrección más reciente de Juan manda sobre la anterior; (3) las palabras de Juan mandan sobre los estudios de refs.

## 2. Reglas que no se discuten

1. **Se parte del último video aprobado del cliente** (§5), sin rediseñarlo. «Mejorarlo» no es preguntarle. *(Juan, 30-nov: «otra vez volvimos a lo mismo… ya me cansé»)*
2. **Cobertura:** toda palabra dicha está en pantalla, grande o en subtítulo. Nunca se quita una palabra por diseño. *(30-nov; guardia `// COBERTURA`)*
3. **Tiempos de la voz real:** whisper por palabra, UNA pasada por frase, sobre la voz final. Con tiempos estimados el texto sale tarde. *(30-nov: hasta 0,68 s tarde en la v4 del segundo video)*
4. **El texto nunca tapa la cara.** Detrás de la cabeza, sí; delante, solo del mentón hacia abajo. *(Juan, 30-nov: «no le tape la cara a la asesora»)*
5. **El subtítulo chico es `subFijo`:** SF Pro Bold blanco a 54, sombra suave, 1–3 palabras, sobre una zona oscura. *(V8; Juan, 30-nov: «los vamos a utilizar casi con todos los videos»)* Excepciones en el §5.
6. **Fondo blanco → sistema grande.** Sobre mesa, cama o pared blancas el subtítulo blanco no se lee: esa frase pasa a palabras grandes. El texto no cambia de color. *(segundo video v5, 30-nov)*
7. **La letra es SF Pro, tema cerrado.** Bold (#3) en todo subtítulo y también en grande; Heavy Italic (#8) en palabras de énfasis; Ultralight Italic (#4) solo en cositas pequeñas. *(Juan, 28 y 29-nov)*
8. **−1 entre letras, no entre palabras, y que se VEA:** `window.TRACK = -0.045` en `esc.js`. *(Juan, 28 y 30-nov: con −1 % «se sigue viendo súper feo»)*
9. **Nada separado.** El kicker se sienta sobre la grande; en pila, cada línea monta ≈ 30 % sobre la anterior. *(Juan, 30-nov: «súper separadísimos»)* Las columnas y bloques se calculan con `vvPila` (tinta real) y no con `y` a mano; la v1 de Vivante DuoAge volvió a salir con aire (Juan, 4-dic: «casi son los mismos errores»). Todas las líneas de una columna se mueven juntas.
10. **Jerarquía 1:3.** Una sola héroe por bloque, con 1–2 chicas. Nunca dos del mismo tamaño a la vez. *(estudios de las 140 y de las 30 refs)*
11. **El significado decide el tamaño.** «gran proyecto» va GRANDE; lo que vende nunca va en subtítulo chiquito. *(Juan, 30-nov)*
12. **Un solo acento, solo en la palabra clave;** lo demás, blanco. Solo los códigos del video aprobado: nunca un tono inventado, y los colores del logo no pasan a la letra sin su OK. *(Iteria, 27-nov: «ese color menta»; la constructora, 30-nov: «esos no son los colores»)*
13. **la constructora: las grandes van en minúscula.** *(Juan, 29-nov)*
14. **Zona segura de Instagram:** nada importante arriba de y 210 ni debajo de y 1450; nunca un texto encima de otro. *(Iteria, 9 y 10-nov: «ni tan arriba tocando el filo, ni tan abajo»)*
15. **Dos subtítulos nunca conviven.** Si el bloque grande DICE la frase, el bloque ES el subtítulo. *(ref dental; V8)*
16. **Cifras reales.** Nunca se inventan precios, porcentajes ni familias. *(constitución, principio 6)*

## 3. Cómo se hace, paso a paso

1. **Carga la base del cliente** (§5): su `ui.html` (familias de letra) y la cabecera de `esc.js` (`const SUBS_PROPIOS = 1; window.TRACK = -0.045;`).
2. **Mide los tiempos.** `palabras_prog.json` = `[{texto, inicio_s, fin_s}]`, con whisper por palabra (`-ml 1 -sow`) sobre la voz final, frase por frase. En el motor, `T(i)` es el inicio de la palabra `i`.
3. **Reparte cada palabra** en una tabla: grande o subtítulo. Grande: lo que vende, el lugar, la cifra, la emoción y TODA frase sobre fondo claro. Subtítulo: los conectores que quedan.
4. **Escribe la línea de cobertura** en `pintar.js`, con los índices de `PAL`: `// COBERTURA subs=34 grandes=0-33,35-62`.
5. **Compón lo grande** con una pieza del menú (§4), dentro de `enPlano` y ANTES de `personaEncima(fctx)` para que quede detrás de la cabeza; lo del pecho va DESPUÉS. Todos los tiempos, relativos a `T(i)`.
6. **Comprueba que cabe:** mide con `_mideNov` y baja `anchoMax` hasta que la palabra quede en x 108–972 con el zoom máximo de ese tramo.
7. **Pon el subtítulo** al final de `pintar.js`, con su `y` por toma, sobre lo oscuro.
8. **Cuida la lectura:** si hay pared, techo o cielo claros, oscurece arriba («cielo») y deja la sombra de la V8.
9. **Ensambla.** En proyectos `sl-`, el `ensamblar.py` de la plantilla falla si falta cobertura, si la letra lleva un color rechazado, si el subtítulo no es el `subFijo` blanco o si un texto aparece o se funde en el sitio.
10. **Revisa antes de entregar:** un cuadro del MP4 en el instante de cada palabra clave (ya está en pantalla); un cuadro por frase al lado del aprobado (misma letra, mismo color, mismo subtítulo); cara libre; zona segura.

```js
// pintar.js · patrón de la V8
luego(() => { cielo();
  enPlano(fctx, () => bloqueEscalera(fctx, t, {t0: T(7) - 0.03, t1: T(10) - 0.1, x: 540, y: 1075, anchoMax: 920,
    adelanto: (T(7) - T(5)) * 30, retardoComp: (T(9) - T(7)) * 30,          /* cada pieza entra con SU palabra */
    salida: "dgp3Tijera",                                                    /* cada pieza DICE su entrada y su salida con viaje (efectos-texto) */
    kicker: {txt: "con qué", fam: "SLUI", fs: 120, entrada: "estelaIzq"}, grande: {txt: "zonas sociales", fam: "SLB", fs: 190, entrada: "dgp3Tren"},
    comp: {txt: "entregaremos", fam: "SLB", fs: 84, entrada: "saltarin"}}));
  personaEncima(fctx); });                                                  /* su cabeza tapa el bloque: queda DETRÁS */
luego(() => {                                                               /* al FINAL del archivo: el subtítulo queda encima de todo */
  const S = (txt, i0, i1, fin) => ({txt, a: Math.floor((T(i0) - 0.02) * 30) / 30, b: fin ?? Math.ceil((PAL[i1].fin_s + 0.12) * 30) / 30});
  const L = [S("nos han", 2, 3), S("preguntado", 4, 4), S("y esta vez", 13, 15)];
  for (let k = 0; k + 1 < L.length; k++) L[k].b = Math.min(L[k].b, L[k + 1].a);   /* nunca dos a la vez */
  subFijo(fctx, t, L, {y: 1385, fs: 54}); });
```

## 4. Menú de piezas

Aquí está la COMPOSICIÓN; cómo llega y se va cada pieza lo da `efectos-texto`. Todas existen en `~/EditorVideosPro/herramientas/motion_kit/componentes/` (comprobado con grep el 30-nov), salvo `pintarSubs`, que es del motor.

| Pieza | Qué hace | Función (archivo) | Cuándo |
|---|---|---|---|
| Subtítulo fijo | lista cerrada `[{txt, a, b}]`; SF Pro Bold blanca centrada en x 540; corta en cuadro entero | `subFijo` (`recetas_nov29.js`) | todo lo dicho que no va grande |
| Bloque en escalera | kicker fino arriba a la izquierda + GRANDE (la única con color) + complemento abajo a la derecha; se ajusta a `anchoMax` | `bloqueEscalera` (`recetas_nov29.js`) | la frase con UNA palabra que vende; es la base de la V8 |
| Pila pegada | 2–4 líneas montadas 30 %, tamaños alternos, unas detrás de la cabeza y otras delante del pecho; guardia de cara | `pilaPegada` (`biblioteca/DgP3JQRyANn.js`) | 2–4 palabras grandes seguidas; duelos y preguntas |
| Par fino + gruesa | línea fina sentada sobre la palabra gruesa, como una sola pieza | `parGlow` (`recetas_camara.js`) | frase corta en dos partes: «ya estamos / comercializando» |
| Palabra con estilo | una línea en estilo «blanco», «rojo» o «fino», para componer a mano | `palabraGlow` (`recetas_camara.js`) | fina + clave en UNA línea: «a vísperas de fin de **año**» |
| Frase en su sitio | cada palabra aparece con la voz en su lugar ya reservado | `fraseReservada` (`recetas_nov29.js`) | frase que se arma palabra por palabra: «no dejaremos de» |
| Relevo | una palabra reemplaza a otra en el mismo sitio | `relevoLetras` (`recetas_nov29.js`) | «familia → amigos» |
| Cifra imponente | cifra en Montserrat Black apretada | `cifraImponente` (`recetas_camara.js`) | «últimas 10», años, cantidades |
| Pieza suelta | una línea con `fam`, `fs`, `col`, `alin`, `anchoMax`, `track`, `peso: "heavy"` | `animaTexto` (`animaciones.js`) | kicker suelto, cierre, lo que no cabe en un bloque |
| Pegar a la toma | pinta en coordenadas de la toma: el texto viaja con el zoom | `enPlano` (`recetas_nov29.js`) | SIEMPRE con texto grande sobre video |
| Medir | ancho real de un texto con el tracking del proyecto | `_mideNov` (`recetas_nov29.js`) | ajustar tamaños, alinear el kicker, ver si cabe |
| Sistema `fr.js` | subtítulo corrido + bloque al lado de la cabeza | `pintarSubs` (`motor_base.html`) + piezas de `iteria-v19` | Iteria, abogado, la joyería |
| Grandes de Iteria | bicolor por silueta, sándwich, póster, encendido, cifra, vidrio | `palabraBicolor`, `palabraSandwich`, `posterPalabras`, `palabraEnciende`, `cifraAterriza`, `letrasVidrio` (`recetas_140.js`) | Iteria (`referencias/composicion_grandes.md` §9) |

**Pendiente (NO está en el kit; no se cita como función del kit):**
- `personaEncima`, `luego` y el «cielo» (los tres salen en el ejemplo del §3): viven en el `extra.js` y el `pintar.js` de cada proyecto; se copian de la V8.
- `rotuloGL`, `ORO2` y `SOMBRA_GL`: solo en el proyecto de la joyería.
- Control automático de zona segura para lo pintado en el lienzo, y guardia de cara fuera de `pilaPegada`.
- Un script en la plantilla para la pasada de whisper por frase (hoy: `oir_tramo.py a b`, frase por frase).
- `subtituloSL()` y la caja gris para subtítulos sobre B-roll: nunca se construyeron; la V8 usa `subFijo`.

## 5. Por cliente (solo lo que cambia)

| | la constructora | Iteria | Abogado el abogado | la joyería |
|---|---|---|---|---|
| **Base** | Torre 3 V8 (aprobada): `motion_kit/biblioteca/sl-torre3/piezas/` | VIDEO 12 v3 (aprobada): `motion_kit/biblioteca/iteria-v19/piezas/` | C1060 v2 (aprobada): `motion_kit/biblioteca/abogado-c1060/piezas/` | v3, sin veredicto: `cache/joyeria-argollas/piezas/` |
| **Texto chico** | `subFijo` `SLB` 54 blanco; `y` por toma (V8: 1262–1395), sobre el jean oscuro | SELLADO (`fr.js`): se copia tal cual, con su tracking propio; `YC` 1330 | SF Pro **MEDIUM** RECTA (`"SFM"`, `SFMedium.otf`, −3,5 %), nunca el Bold de la constructora (`SLB`): «¿tú estás utilizando el tipo de letra del abogado? Porque no» (2-dic, guardia `abogado*`); palabra por palabra; se TURNAN el cuadrito al lado de su cara (2–3 líneas, la cámara lo corre al otro lado; `cuadrito()` de `abogado-dic02`) y 1–3 palabras al pecho con sombra suave; máximo 3 líneas (guardia `abogado`); nunca cursiva | sistema `fr.js`: cuerpo SF Pro Medium 64, acentos SF Pro Bold 80 dorados; `YC` 1300, sobre su camisa negra |
| **Grandes** | minúscula; `SLB` blanca; énfasis `SLHI`; kicker `SLUI`; cifras `MONB` | Tusker o SF Pro Heavy / Bold; serif itálica solo en el matiz; nunca inflada ni itálica gigante | la clave en `oro3D` GIGANTE detrás de su cabeza (línea base con `caraR`, la cámara real) o Bebas blanca monumental; serif cursiva dorada pegada debajo solo en lo emotivo («PUEDE / también suceder»); oro sin contorno oscuro | TODO SF Pro Bold dorado; sin serif cursiva; no hace falta mayúscula |
| **Color** | blanco con sombra + rojo `#F70C43` solo en la clave. PROHIBIDO texto azul, índigo o coral (`#272758`, `#E84D68`) | `#00E5CB`, `#7B5EA7`, `#0A0A1A`, `#000`, blanco; rojo `#FF2B3A` solo en alertas | marino `#001A3B`, oro `#F1C611`, blanco | dorados `#F0CD70` / `#B6883A` + blanco; nunca panel negro |
| **Abierto (lo decide Juan)** | letra de la pila (SF Pro, Montserrat Black o mezcla); subtítulo del segundo video en y 1480–1640 | texto BLANCO sobre su pared clara: probar 2 cuadros y mostrárselo | — | ¿sigue con el sistema `fr.js` o pasa al de Torre 3? |

**Cliente nuevo:** parte del sistema de Torre 3 V8 y cambia solo los colores y, si la tiene, la letra de la marca. **Marcas personales:** como el abogado. *(Juan, 30-nov)*

## 6. Trampas conocidas

- **Tiempos estimados.** Si falta el alineador, `palabras_prog.json` trae tiempos estimados y todo sale tarde. Una sola pasada de whisper sobre el archivo entero colapsa las palabras que siguen a un tramo sin voz.
- **La cobertura se declara a mano.** La guardia comprueba los índices de la línea, no lo que se pinta. Al mover una frase, actualiza la línea y mira el cuadro.
- **La V8 no pasa las guardias nuevas.** Su `pintar.js` no trae la línea de cobertura, usa entradas quietas y tiene un kicker en azul marino (`K_CLARO`). De la V8 se copia el SISTEMA (letra, composición, cámara, piezas); el `ensamblar.py` es el de la plantilla. El kicker va siempre blanco, con sombra fuerte. El ejemplo vigente que sí pasa todo es `motion_kit/biblioteca/sl-segundo/piezas/pintar.js`.
- **Sin `window.TRACK`,** el −1 vuelve a ser −1 % (invisible).
- **Piezas viejas que siguen en el kit:** `bloqueSL` (tracking fijo de −1 %, voces Light Italic y Medium) y `subChico` (trocea solo). No son el estándar.
- **`bloqueEscalera` y `pilaPegada` aparecen en el sitio por defecto** (`enfoqueSitio`, `kicker`, `seco`). La guardia ya exige `entrada:` en cada `kicker`, `grande` y `comp` de un `bloqueEscalera`; en `pilaPegada` todavía no lo ve: escribe siempre la entrada y la salida que dé `efectos-texto`.
- **La palabra se sale con el zoom.** El texto pegado a la toma crece con el empuje de cámara: baja `anchoMax`. En Iteria, con un título detrás de la cabeza el zoom vuelve a 1,0.
- **Detrás del cuerpo no se ve.** Lo que ella tapa se corre con `dx` (V8: «entregaremos», a la izquierda).
- **Blanco sobre blanco:** blusa, letrero, mesa, cama. El subtítulo va al jean, o la frase pasa al sistema grande.
- **Render a 60 cps:** `a` y `b` del subtítulo van en cuadros enteros de 30; si no, quedan dos subtítulos encimados.
- **Sin `SUBS_PROPIOS = 1`,** el motor vuelve a pintar sus subtítulos al final del cuadro y pisa los de `pintar.js` (C1060).
- **Iteria:** la frase oculta (`-`) no cuenta como «siguiente» y la anterior se queda hasta 2,4 s: usa `{sale: t}`. Una frase toma el `YC` de la escena de su PRIMERA palabra.
- **El lienzo no se revisa solo.** El control de zona (20–1060 × 200–1420) mide los subtítulos de `fr.js`, no `subFijo` ni los bloques.
- **Sin mate no hay «detrás».** Hacen falta un `BH` activo en `esc.js` y los tramos en `mates.py`.
- **El color del logo no es el color de la letra.** El logo de la constructora es coral e índigo (archivo oficial, medido); el 30-nov pinté la LETRA con ellos, lo regué por el kit, la biblioteca y las skills, y Juan lo rechazó dos veces. La letra sigue al video aprobado y solo cambia con su OK.

## 7. Índice de referencias

| Archivo | Qué trae |
|---|---|
| `referencias/letra_por_cliente.md` | pesos de SF Pro, familias del kit, tracking, color y medidas exactas por cliente; lo que quedó superado |
| `referencias/composicion_grandes.md` | capas (detrás y delante), bloque en escalera, pila pegada, texto y cámara, blanco sobre fondo claro, qué dato va grande, tratamientos de Iteria |
| `referencias/sincronia_y_cobertura.md` | medir tiempos, `T(i)`, lista del subtítulo, cuándo NO va, línea de cobertura, zona segura, comprobaciones y guardias |
| `referencias/sellado_iteria.md` | el sistema sellado del VIDEO 12: 5 pasos, gramática de `fr.js`, medidas, color y tiempos |

**Código que es la verdad** (en `~/EditorVideosPro/`): `herramientas/motion_kit/biblioteca/sl-torre3/piezas/` (V8) · `herramientas/motion_kit/componentes/recetas_nov29.js` · `cache/sl-segundo/` (ejemplo vigente y guardias).

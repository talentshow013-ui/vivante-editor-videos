# Sincronía con la voz, cobertura y zona segura

Rutas del kit: `~/EditorVideosPro/herramientas/motion_kit/` (abajo, `kit/`).

## 1. Medir los tiempos de cada palabra

**Qué pasó (segundo video de la constructora, v4, 30-nov):** faltaban los pesos del alineador (wav2vec2-es) y `palabras_prog.json` quedó con tiempos ESTIMADOS. Los textos salían hasta 0,68 s tarde. Se arregló en la v5.

**Cómo se mide ahora:**
1. Whisper por palabra (`whisper-cli … -ml 1 -sow`) sobre la voz FINAL del video (la ya cortada, la del máster), en el contenedor `evp-media` sin red.
2. **Una pasada POR FRASE.** Una sola pasada sobre todo el archivo colapsa las palabras que vienen después de un tramo sin voz (en ese video, 12 s de solo música).
3. El resultado va a `palabras_prog.json`: una lista `[{texto, inicio_s, fin_s}]`, una entrada por palabra dicha, en orden. Los tiempos viejos se guardan aparte (`palabras_prog_estimado.json`).

**Con qué:**
| Script | Dónde está | Qué hace |
|---|---|---|
| `retiempo.py` | `kit/plantilla/` | whisper por palabra sobre TODO `comp/voz.wav`; corrige en `palabras_prog.json` las palabras que difieren más de 0,2 s. Sirve si no hay tramos largos sin voz. |
| `oir_tramo.py a b` | `kit/biblioteca/sl-segundo/` (no está en la plantilla) | whisper por palabra de un tramo (de `a` a `b` segundos) de `comp/voz.wav`. Es la pasada por frase: imprime los tiempos, no los escribe. |

**Pendiente:** un script en la plantilla que haga la pasada por frase y escriba `palabras_prog.json` solo.

**Límite de estos tiempos:** sirven para poner texto, no para cortar retomas (para cortar tienen ±0,3 s de error; eso es del proceso de cortes, no de esta skill). Antes de afinar un texto a menos de 3 cuadros, mira la onda.

## 2. Usar los tiempos

- En el motor, `PAL` es `palabras_prog.json` y `T(i)` es el inicio de la palabra `i` (`const T = i => PAL[i].inicio_s`, en `kit/motor_base.html`).
- **Todo tiempo de texto en `pintar.js` es relativo a `T(i)`**, nunca un segundo escrito a mano. Si la voz se vuelve a cortar, el texto se mueve solo.
- **El texto aterriza en su palabra, nunca tarde.** En la V8 cada pieza entra entre 0,02 y 0,08 s antes de `T(i)` (1–2 cuadros): `t0: T(7) - 0.03`.
- Cada pieza del bloque va con SU palabra: en `bloqueEscalera`, `adelanto: (T(grande) - T(kicker)) * 30` y `retardoComp: (T(comp) - T(grande)) * 30` (en cuadros).
- El sistema sellado de Iteria arranca cada palabra 0,03 s (≈ 1 cuadro) antes de su tiempo de voz.
- En un corte de toma, la V8 hace entrar el bloque después de que la toma aterriza (ejemplo: «una última» entra 10 cuadros después del latigazo).

## 3. El subtítulo fijo: cómo se arma la lista

Patrón de la V8 (al FINAL de `pintar.js`, encima de todo):

```js
if (!E.fin) luego(() => {
  const S = (txt, i0, i1, fin) => ({txt,
    a: Math.floor((T(i0) - 0.02) * 30) / 30,                    /* entra 0,02 s antes de su primera palabra, en cuadro entero */
    b: fin ?? Math.ceil((PAL[i1].fin_s + 0.12) * 30) / 30});    /* sale 0,12 s después del fin de su última palabra */
  const L = [S("nos han", 2, 3), S("preguntado", 4, 4), S("la torre 3", 30, 32, T(33) - 0.04)];
  for (let k = 0; k + 1 < L.length; k++) L[k].b = Math.min(L[k].b, L[k + 1].a);   /* el anterior se va ANTES de que entre el siguiente */
  subFijo(fctx, t, L, {y: [1385, 1350, 1395, 1290, 1262][E.toma ?? 0], fs: 54}); });   /* y por toma, sobre lo oscuro */
```

- `i0` e `i1` son los índices de la primera y la última palabra del trozo en `PAL`.
- **1–3 palabras por trozo**, en minúscula, sin puntuación.
- `fin` fuerza la salida cuando lo que sigue es un bloque grande, un corte o un B-roll (`T(33) - 0.04`, `tW`).
- Va dentro de `luego(…)` y al final del archivo: así se pinta después de la persona y de los bloques.
- **Cuadros enteros.** Con el render a 60 cps las dos muestras de un mismo cuadro deben mostrar el MISMO subtítulo; si no, quedan dos encimados. `subFijo` cuantiza `t` al cuadro de 30 y por eso `a` y `b` se redondean a cuadros.
- El subtítulo fijo corta seco en su cuadro: así es el de la V8 aprobada.

## 4. Cuándo NO va subtítulo

- Mientras un bloque grande DICE esa frase: el bloque ES el subtítulo. Dos subtítulos nunca conviven.
- En las pausas largas (≥ 0,7 s): el subtítulo desaparece.
- En la escena final (logo) y en los tramos sin voz (sesión de solo música).
- Sobre fondo claro (mesa, cama, pared blanca): esa frase pasa al sistema grande.
- Iteria (sellado): la frase que dice un gráfico va oculta con `-` en `fr.js`.

## 5. Cobertura: toda palabra dicha está en pantalla

**Regla:** cada palabra de `palabras_prog.json` está en pantalla, grande o en subtítulo. Nunca se quita una palabra por diseño.

**la constructora (guardia del 30-nov):**
- `pintar.js` lleva UNA línea con los índices de `PAL`, por rangos:
  `// COBERTURA subs=34 grandes=0-33,35-62`
- `ensamblar.py` falla si falta la línea o si algún índice de `0 … n−1` no aparece en `subs` ni en `grandes`: «palabras que ella dice SIN estar en pantalla».
- **Ojo:** la línea se escribe a mano. La guardia comprueba lo DECLARADO, no lo que se pinta. Al mover una frase de subtítulo a grande (o al revés) se actualiza la línea, y se confirma con un cuadro por frase.

**Iteria, abogado y la joyería (motor del kit):**
- El motor anota un error si `fr.js` no usa todas las palabras de `PAL` («subtítulos usan N de M palabras»), si una muletilla cortada queda visible o si una frase se sale de la zona.

**Cómo repartir** (tabla antes de escribir código):

| # | Palabras (índices) | Va en | Por qué |
|---|---|---|---|
| 1 | «estamos» (0) | grande | gancho, cuadro 0 |
| 2 | «a vísperas de fin de año» (1–6) | grande (fina + «año» en rojo) | mesa blanca: el subtítulo no se lee |
| 3 | «entre» (34) | subtítulo | conector, toma oscura |

- **El significado decide:** lo que vende, el lugar, la cifra y la emoción van grandes («gran proyecto» grande; «últimas 10» imponente). Los conectores que quedan entre bloques van al subtítulo.
- En la V8 quedaron 12 trozos de subtítulo; en el segundo video (dos tomas sobre fondo blanco), 1.

## 6. Zona segura de Instagram (lienzo de 1080 × 1920)

| Límite | Valor | Origen |
|---|---|---|
| Arriba | nada importante por encima de y 210 | Iteria, 10-nov: «ni tan arriba tocando el filo» |
| Abajo | nada importante por debajo de y 1450 | Iteria, 9-nov: «tan abajo, se pierden»; ahí está la interfaz |
| Control del motor (subtítulos HTML) | 20–1060 en x, 200–1420 en y | `kit/motor_base.html` |
| Bloque grande | 108–972 en x (`pilaPegada`: 860 px de ancho) | V8 y `pilaPegada` |
| Centro | x 540 | todos |

- El control automático SOLO mide los subtítulos HTML del motor (clase `.fr`: Iteria, abogado, la joyería). Lo pintado en el lienzo (`subFijo`, bloques, pilas) no se comprueba solo: se revisa en la hoja de cuadros.
- Nunca un subtítulo encima de otro, ni encima de un gráfico.

## 7. Comprobaciones antes de entregar

1. **Sincronía:** un cuadro del MP4 FINAL en el instante en que se dice cada palabra clave. La palabra ya está en pantalla en ese cuadro (así se probó la v5: `pruebas/SL_AltosColina_v5_sincronia.jpg`).
2. **Cobertura:** pasa la guardia y, frase por frase, la palabra se VE (no basta la línea).
3. **Cara:** ningún texto sobre los ojos ni la boca en ningún cuadro de la hoja.
4. **Legibilidad:** cada subtítulo cae sobre una zona oscura; ningún blanco sobre blanco.
5. **Zona segura:** nada fuera de la tabla del §6.
6. **Contra el aprobado:** un cuadro por frase al lado de su equivalente en el video aprobado del cliente: misma letra, mismo color, mismo subtítulo.
7. **Palabras completas:** whisper sobre la mezcla final y comparar con `palabras_prog.json` (`whisper_final.py` del proyecto).

## 8. Guardias que existen hoy

| Qué comprueba | Dónde vive | Proyectos |
|---|---|---|
| línea `// COBERTURA` completa | `ensamblar.py` del segundo video (`kit/biblioteca/sl-segundo/`) | carpetas `sl-*` |
| colores rechazados (#E84D68, #272758), texto «indigo» / «finoI», `col: INDIGO\|GLM\|MARINO` | ídem | `sl-*` |
| hay `subFijo(` y no lleva `col:` | ídem | `sl-*` |
| tonos inventados de NEURAL (#00a894, #00796b…) | `ensamblar.py` del kit y de `iteria-v19` | `iteria*` |
| todas las `PAL` usadas, muletilla visible, frase fuera de zona | `kit/motor_base.html` (`window.__errores`) | los que usan `fr.js` |
| el motor no pisa los subtítulos propios (`SUBS_PROPIOS`) | `kit/plantilla/ensamblar.py` | todos |

**Pendiente:** las tres guardias de `sl-*` no están en `kit/plantilla/ensamblar.py` ni en la V8 archivada (`kit/biblioteca/sl-torre3/ensamblar.py`). Hoy se copia el `ensamblar.py` del segundo video (`kit/biblioteca/sl-segundo/`). La copia de trabajo (`cache/sl-segundo/`) trae además la guardia de entradas y salidas con viaje, que es de `efectos-texto`.

# El motor `animaTexto` y las leyes del estudio que siguen vigentes

## Qué es

`animaTexto(g, t, o)` pinta UN texto en el segundo `t`. Es una función pura de `t` sobre el cuadro de 1080×1920: no guarda estado, así que cualquier cuadro se puede pintar suelto.

- **Dónde está:** `~/EditorVideosPro/herramientas/motion_kit/componentes/animaciones.js`.
- **Sus tablas:** `ANI_E` (entradas de bloque), `ANI_L` (entradas por letra), `ANI_V` (vidas), `ANI_VL` (vidas por letra) y `ANI_S` (salidas).
- **Quién las amplía**, en este orden de carga (el de `ensamblar.py`): `animaciones.js` → `recetas_nov29.js` → `recetas_camara.js` → `biblioteca/*.js` en orden alfabético. Por eso un archivo de la librería puede reusar una entrada del motor (`dgnkBarrido: ANI_E.barrido`).

## Opciones

**Qué y dónde:**

| Opción | Qué es | Por defecto |
|---|---|---|
| `txt` | el texto | — |
| `x`, `y` | posición. `y` es la LÍNEA BASE | — |
| `fs` | tamaño en px | 160 |
| `fam` | familia ya registrada en el html del proyecto | `"SLB"` |
| `col` | color | blanco |
| `alin` | `"left"`, `"right"` o centrado | centrado |
| `anchoMax` | si el texto mide más, se achica solo hasta caber | 1000 |
| `peso: "heavy"` | Bold con un trazo del 3,5 % del cuerpo | no |
| `wght` | peso de una fuente variable | — |
| `track` | espaciado entre letras, en fracción del cuerpo | el del proyecto (`window.TRACK`) |

**Cuándo y cómo se mueve:**

| Opción | Qué es | Por defecto |
|---|---|---|
| `t0` | segundo en que empieza a entrar | 0 |
| `t1` | segundo en que empieza a salir | nunca sale |
| `entrada` | clave de `ANI_E` o de `ANI_L` | si el nombre no existe: `enfoque` (QUIETA) |
| `vida` | clave de `ANI_V` o de `ANI_VL` | `deriva` |
| `salida` | clave de `ANI_S` | `desenfoque` (QUIETA) |
| `dir` | `[dx, dy]`: reemplaza la dirección de la entrada para la vida y la salida | la de la entrada |
| `lado` | 1 (derecha) o −1 (izquierda): hacia dónde sale con `dgp3Tijera`, `tijera` o `estelaSale` | la dirección de la entrada (`tijera`: derecha) |
| `pops` | `[t, …]`: da un pop de 1,06 en 4 c en cada uno de esos segundos | — |
| `contar` | `{de, a, dur, fmt}`: contador; `dur` en cuadros | — |

**Cómo se ve** (detalle en `acabados.md`): `acabado`, `colIni`, `acento`, `glowCol`, `glowR`, `sombra: {c, blur, dy}`, `mezcla`, `flashCol` y `flashMax` (color y tope del destello de pantalla que traen `ddhCamara`, `destello` y `giro`).

## Cómo se comporta (leído del código)

- **Entrada de bloque:** el estado de la entrada se aplica hasta su último cuadro. Después empieza la vida. Desde `t1` se suma la salida, y cuando termina ya no se pinta nada.
- **Entrada por letra:** la palabra NO se mueve como bloque; cada letra hace su entrada con su retardo. Dura `dur + paso × (letras − 1)` cuadros.
- **Una sola vida:** de bloque o por letra, no las dos.
- **`dir` hace que un bloque viaje junto:** la línea chica hereda la dirección de su palabra clave (se le pasa el mismo `dir`), y así derivan y salen para el mismo lado.
- **`deriva` multiplica por `dir`:** si la entrada tiene `dir: [0, 0]` (golpes, cifras, por letra), `deriva` no mueve nada.
- **Los nombres mal escritos no avisan:**
  - una `entrada` que no existe cae en `enfoque`;
  - una `vida` que no existe queda quieta;
  - una `salida` que no existe rompe el cuadro cuando llega `t1` (antes, no).
- **El 3D es por tiras** (40 tiras): con un `fs` gigante, revisa el cuadro ampliado.
- **El espaciado:** `track` o `window.TRACK` se aplican solo ENTRE letras; el espacio entre palabras queda normal. El valor de cada cliente lo manda `subtitulos`.

## Cómo se escribe una entrada nueva (para la librería)

```js
Object.assign(ANI_E, {
  // C01 · nombre del efecto: qué hace, con los números medidos de la ref
  xyzTren: {dur: 15, dir: [1, -0.3], f: n => ({x: -1080 * 0.40 * Math.pow(0.78, n), y: 1920 * 0.09 * Math.pow(0.78, n), bx: _kf([170, 90, 60, 40, 25, 15, 0], n), al: 1})},
});
```

- **`dur`:** cuadros que dura. **`dir`:** hacia dónde viaja (lo heredan la vida y la salida). **`f(n)`:** el estado en el cuadro `n`.
- **Lo que puede devolver `f`:** `x`, `y` (px) · `sx`, `sy` (escala) · `rot`, `rx`, `ry` (grados) · `al` (opacidad) · `bl` (desenfoque) · `bx`, `by` (estela horizontal y vertical) · `tr` (tracking extra) · `tono` · `glow` · `flash` · `franjas`.
- **Por letra** (`ANI_L`): `{paso, dur, dir, f}`, con `x` e `y` en em y `paso` = cuadros entre letras.
- **Salidas** (`ANI_S`): `{dur, f: (n, E, o) => …}`. `E.dir` es la dirección de la entrada y `o` son las opciones (de ahí sale `lado`).
- **`_kf([v0, v1, …], n)`** interpola una lista de valores medidos, uno por cuadro. Es la forma de copiar una ref cuadro a cuadro.
- **`_fr(k, n, d)`** es una frenada geométrica (× `k` por cuadro). Pásale `d` (la duración): sin ella la curva no llega a 0 y la palabra terminó 9 % más grande.
- **El nombre lleva el prefijo del video** (`dgp3…`, `dgnk…`) para que no pise a otro.
- Después de agregarla, corre `scripts/clasifica_viaje.js` y anótala en `entradas_salidas.md`.

## Las leyes del estudio del 28-nov, una por una

El estudio midió a 30 cps cómo se mueve el texto en 40 referencias. La regla central del 30-nov cambió varias. Así quedó cada una:

| Ley del estudio | Estado | Cómo queda |
|---|---|---|
| Las palabras enteras frenan sin rebote (expo-out, factor 0,6–0,84 por cuadro); lo que salta son las letras sueltas | **Vigente** | Excepciones: `dgp3ZoomPop` y `dgnkEscala` (medidas de sus refs), `cifraImponente` (pedida por Juan) y `saltarin` (por letra) |
| Primero la forma y después la luz: el tono, el brillo y el resplandor llegan 4–12 c después | **Vigente** | — |
| Una sola dirección por texto: la vida deriva hacia donde entró y la salida sigue de largo, más corta y acelerando | **Vigente** | Entre un texto y el siguiente, además, se alterna el lado (30-nov) |
| Las piezas ya puestas reaccionan cuando entra una nueva | **Vigente** | `pops` |
| Si vive más de 1 s, algo se mueve dentro | **Vigente** | Juan lo repitió el 30-nov |
| Una sola salida explosiva por video | **Vigente** | `dsbEsquirlas` |
| El nuevo nace en el sitio del viejo, con 0–2 c de solape; el relevo empuja, no funde | **Vigente** | `dgnkFranjas` + `dgnkFranjasEntra`, `cintaLateral` |
| En el gancho, el texto va pegado al plano | **Vigente** | `enPlano`; el zoom es de `camara-after-effects` |
| Toda entrada nace de un desenfoque que se limpia | **Cambió** | El desenfoque que vale es la ESTELA del viaje. Nacer de un desenfoque en el sitio es una entrada quieta |
| La escala viene de más grande a 1 (1,15 en lo elegante, 1,6 en el golpe, 2,3 si cae, 6 en la cifra) | **Cambió** | Solo cuenta como llegada desde 1,5. El «1,15 elegante» (`enfoque`) es quieta |
| La salida neutra es `desenfoque` | **Anulada** | Prohibida en la constructora |
| El subtítulo chico cambia en seco | **Pasa a `subtitulos`** | Sigue así solo en el subtítulo chico de la V8 (`subFijo`); `seco` como `entrada` de un texto grande está prohibida |
| La palabra chica entra 5–12 c antes; la grande cae en su sílaba | **Pasa a `subtitulos`** | Es sincronía |
| Lo grande va detrás de la persona y lo chico delante | **Pasa a `subtitulos`** | Aquí solo la mecánica: lo que va detrás se pinta ANTES de la persona |
| Antes de la palabra grande, el fondo se apaga | **Pasa a `camara-after-effects`** | — |

## Cómo comprobar que un nombre existe

Todo nombre de entrada, salida o función que se escriba en esta skill tiene que existir en el código. Para comprobar uno:

```sh
grep -rnw "dgp3Tijera" ~/EditorVideosPro/herramientas/motion_kit/componentes/
```

Si no aparece, no va en el menú: va a `pendiente.md`.

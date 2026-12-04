# 02 — Motion graphics con oficio humano (que NO se vea IA)

> Base de conocimiento para el agente de motion design · v1 · 2026-09-27
> Motor objetivo: HyperFrames (HTML + CSS + SVG + GSAP 3.14, WebGL/three.js opcional, shaders de transición), render determinista frame a frame en Chrome headless, alfa, composición sobre metraje con ffmpeg.
> Alcance: **diseño de movimiento**. Montaje, color, sonido, tipografía y playbooks de nicho los cubren otros agentes; aquí solo se tocan cuando afectan al movimiento.
> Contexto de usuario: productora en Colombia, clientes de cine/promo, inmobiliario de lujo, clínicas estéticas y médicas, marcas premium; redes (9:16) y YouTube; español.

**Convención de etiquetas**

- **[VERIFICADO — url]**: dato comprobado en la fuente durante esta investigación.
- **[DERIVADO]**: cálculo propio y reproducible (se muestra la fórmula).
- **[CRITERIO DE OFICIO]**: práctica profesional o juicio de diseño. No es un estándar publicado. Son valores de partida que se calibran con renders reales.
- **[NO RE-VERIFICADO]**: conocimiento general de la industria que no pude comprobar en esta sesión.

---

## 0. Resumen ejecutivo: las 10 reglas anti-IA

1. **Cada movimiento tiene un motivo y un origen físico.** Si no puedes decir por qué se mueve algo y de dónde viene, no se anima.
2. **Un protagonista por momento.** Máximo 1 elemento "hero" animando a la vez. Los elementos de apoyo entran desfasados (offset/stagger), nunca todos en el mismo frame.
3. **Curvas diseñadas, no por defecto.** Nada lineal en entradas o salidas. Nada de "Easy Ease 33 %" ni `power1.out` en todo. Las entradas desaceleran fuerte (influencia de llegada de 70–100 %) y las salidas aceleran.
4. **Un sistema de motion por marca, con variedad dentro del sistema.** De 2 a 4 curvas y de 3 a 5 duraciones en tokens. La pareja (ease, duración) más usada no pasa del 50 % de los tweens.
5. **Holds diseñados.** Tras cada reveal clave, quietud de al menos 2× el tiempo de lectura (mínimo 1 s; 2–3 s en lujo). La quietud también es motion.
6. **Contraste de velocidades.** Cámara lenta y elegante frente a detalles rápidos y precisos. Un solo tempo en todo es plantilla.
7. **Restricción de efectos.** Sin glow neón, sin degradados morado-azul, sin partículas "burst", sin blur-in en todos los textos, sin rebote en todo. Como máximo 3 transiciones shader por pieza, y el 90 % o más de los cortes son secos.
8. **Integración con el metraje.** Los gráficos comparten el grano, el punto de negro, la suavidad y el motion blur del plano (obturador de 180°). Un vector perfecto flotando sobre video delata el pegote.
9. **Composición con retícula y espacio negativo.** Nada centrado "por defecto". Texto y gráficos ocupan como máximo el 35 % del cuadro (20 % en lujo). Cada frame congelado debe funcionar como un style frame.
10. **El movimiento llega con el sonido.** Los aterrizajes (el final del ease) caen en los acentos de música o VO, pero no todo en cada beat. Los picos se sincronizan; lo demás respira.

---

## 1. Fundamentos

### 1.1 Los 12 principios de Disney aplicados a motion graphics

[VERIFICADO — https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation] Los 12 principios vienen de Johnston y Thomas, *The Illusion of Life* (1981). "Slow in / slow out" se describe como dibujar más poses cerca del inicio y del final de la acción, y el timing como el número de frames de una acción.

| Principio | Traducción a motion graphics | Parámetro práctico [CRITERIO DE OFICIO] |
|---|---|---|
| Squash & stretch | Deformar en la dirección de la velocidad: una pastilla UI, un punto o un pin que cae | scaleY 1.06–1.12 y scaleX 0.94 en el pico de velocidad. Volumen ≈ constante. **Nunca en texto de marca premium** |
| Anticipation | Pequeño contra-movimiento antes de un movimiento grande | 3–6 frames @24, amplitud del 5–10 % del recorrido en sentido opuesto. Úsalo con `back.in` o una CustomEase con valle inicial |
| Staging | Una sola lectura por momento: la jerarquía de movimiento | 1 hero activo. El resto quieto o a un 30–60 % de energía |
| Straight ahead / pose to pose | Pose to pose = keyframes con curvas (por defecto). Straight ahead = simulación y ruido | Procedural solo en capas secundarias (partículas, drift) |
| Follow-through & overlap | Las partes no se detienen a la vez: el subtítulo llega después del título y la sombra se retrasa | Retraso de 2–4 frames entre partes. La parte "colgante" tiene un 10–20 % más de duración |
| Slow in & slow out | Easing. En motion gráfico se usa casi siempre asimétrico: arranque decidido y llegada muy suave | Influencia de llegada del 70–100 % (ver §2.1) |
| Arcs | Recorridos curvos en movimientos grandes. Una trayectoria recta y diagonal parece de robot | Con MotionPath, curviness 0.6–1.2 cuando el recorrido supera el 20 % del cuadro |
| Secondary action | Un detalle que refuerza sin robar: la línea subraya y el icono gira 8° | 30–50 % de la amplitud del principal, con un desfase de 2–6 frames |
| Timing | La duración comunica peso: lo grande es lento y lo pequeño, rápido | Ver la tabla de §2.5 |
| Exaggeration | Dosificada según la personalidad: casi nula en clínica y lujo, moderada en social | Overshoot del 0 % en clínica, 0–2 % en lujo y 3–6 % en social (ver §2.3) |
| Solid drawing | Coherencia volumétrica en 3D y en perspectiva CSS: un solo punto de fuga y una sola dirección de luz | Una sola `perspective` por escena. Sombras con el mismo ángulo |
| Appeal | Formas y ritmos con carácter propio de la marca | Tokens de marca (ver §6) |

### 1.2 Los 12 principios de UX in Motion (Issara Willenskomer)

[VERIFICADO — https://medium.com/ux-in-motion/creating-usability-with-motion-the-ux-in-motion-manifesto-a87a4584ddc y el resumen en https://ixd.prattsi.org/2017/04/creating-usability-with-motion-the-ux-in-motion-manifest/] Son 12 principios: easing, offset & delay, parenting, transformation, value change, masking, overlay, cloning, obscuration, parallax, dimensionality y dolly & zoom. El motion sirve a la usabilidad por cuatro vías: **expectativa, continuidad, narrativa y relación**.

| Principio | Qué significa en video | Implementación |
|---|---|---|
| Easing | El comportamiento cumple la expectativa física | Tokens de §2 |
| Offset & delay | El desfase **define la jerarquía y la relación** entre elementos | Parámetro de posición de GSAP: `"<+=0.08"` y `stagger` |
| Parenting | Los hijos heredan el movimiento del padre, que es la cámara del grupo | Contenedor animado con hijos que añaden su movimiento propio |
| Transformation | Un objeto se convierte en otro para explicar un cambio de estado | MorphSVG, o un `clip-path` que pasa de pastilla a tarjeta |
| Value change | Los números cambian con continuidad (contadores) | Tween de valor + `Intl.NumberFormat('es-CO')` |
| Masking | Revelar u ocultar una parte cambia el significado | `clip-path`, `mask-image`, SplitText `mask:"lines"` |
| Overlay | Capas que se deslizan para mostrar relaciones espaciales | Paneles con z-index y sombra coherente |
| Cloning | Nuevos objetos nacen de uno existente: continuidad | Duplicar el nodo y animarlo desde la posición del original |
| Obscuration | Desenfoque o velo para orientar sin perder el contexto | Blur 4–12 px + oscurecer un 20–40 % el fondo |
| Parallax | Jerarquía espacial por velocidades distintas | Factores de profundidad (ver §3.8) |
| Dimensionality | Espacio 3D coherente para entradas y salidas | CSS 3D o three.js |
| Dolly & zoom | Navegar por el espacio manteniendo la continuidad | Cámara virtual: escala y traslación del mundo |

**Lectura clave para evitar el look IA:** el offset no es decoración. Es la manera de decir "esto depende de aquello". Si todo entra a la vez, no hay relación y el ojo no sabe qué leer.

### 1.3 Timing vs spacing y el graph editor

- **Timing** = cuántos frames dura. **Spacing** = dónde cae el objeto en cada frame. El mismo timing con distinto spacing produce sensaciones opuestas. [VERIFICADO — https://lollypop.design/blog/2019/march/the-forgotten-art-of-spacing/]
- **Value graph** = el valor de la propiedad en el tiempo (su pendiente es la velocidad). **Speed graph** = la velocidad en el tiempo (su área es la distancia). [VERIFICADO — https://schoolofmotion.com/blog/graph-editor-after-effects]
- **Influence** = qué fracción del intervalo entre dos keyframes ocupa el tirador de bézier. Cuanto más alta, más larga la aceleración o desaceleración. Easy Ease en AE deja velocidad 0 con **33,33 %** de influencia a cada lado. [VERIFICADO — Adobe Help "Speed", citado en https://vdci.edu/learn/after-effects/mastering-motion-animations y https://www.richardharrington.com/blog/2025/11/11/its-ease-y-in-adobe-after-effects]
- Los animadores suben la influencia a 60–75 % o más para conseguir movimiento "snappy" o "silky". [VERIFICADO — mismas fuentes]
- School of Motion lo dice sin rodeos: *"An easy ease can be spotted from a mile away."* [VERIFICADO — https://schoolofmotion.com/blog/things-motion-designers-need-to-stop-doing]

**Cómo leer una curva profesional (speed graph)** [CRITERIO DE OFICIO]:
- Entrada protagonista: pico de velocidad muy temprano (en el primer 10–25 % del tiempo) y una cola larga que muere en 0. Parece una aleta de tiburón inclinada hacia la izquierda.
- Salida: espejo de la entrada, con arranque lento y fuga rápida, y por lo general más corta.
- Movimiento de cámara: campana ancha y simétrica (inOut suave). Nunca un pico agudo.
- Señal de amateur: una campana simétrica al 33 % en *todo* (el F9) o una meseta plana (lineal).

### 1.4 Anticipación, overshoot, follow-through, stagger, arcos, holds y jerarquía

| Técnica | Cuándo sí | Cuándo no | Valores de partida [CRITERIO DE OFICIO] |
|---|---|---|---|
| Anticipación | Golpes de energía (social, cine) y objetos "físicos" (pin, tarjeta) | Texto clínico, lujo | 3–6 f @24, 5–10 % del recorrido |
| Overshoot & settle | Elementos UI, iconos, chips, en social o marca joven | Titulares de lujo, datos médicos | Pico ≤ 3 % en premium y ≤ 6 % en social. El settle ocupa el 30–40 % de la duración |
| Follow-through / overlap | Siempre, en grupos (título → subtítulo → línea) | — | 2–4 f de retraso entre partes |
| Offset & stagger | Listas, líneas de texto, grids | Elementos que deben leerse como una unidad (logo + claim) | Ver §2.6 |
| Arcos | Recorridos de más del 20 % del cuadro, objetos lanzados, cursores | Texto que entra en su línea base (debe ir recto) | MotionPath con curviness 0.6–1.2 |
| Secondary action | Subrayados, destellos de acento, sombras | Si compite con el hero | 30–50 % de la amplitud |
| Holds | Tras reveals de titular, precio, logo o dato clave | — | ≥ max(1 s, 2 × lectura). En lujo, ≥ 2,5 s |
| Jerarquía | Siempre | — | Hero: la duración más larga y la llegada más suave. Apoyo: 60–80 % de la duración del hero. Detalle: 40–60 % |

### Cómo lo aplica nuestro agente (§1)

Cada nodo animable lleva `data-motion-role="hero|support|detail|bg"`. El constructor de timeline impone la jerarquía y el auditor de §7 la mide.

```js
// Helper de jerarquía: hero primero y el resto desfasado. Nunca todos en el mismo frame.
const FPS = 30, f = n => n / FPS;                 // frames → segundos
function revealGroup(tl, at, { hero, support = [], detail = [] }, T) {
  tl.from(hero,    { yPercent: 100, duration: T.L, ease: "hf.in-hero" }, at);              // entra por máscara
  tl.from(support, { autoAlpha: 0, y: "1.2vh", duration: T.M, ease: "hf.in",
                     stagger: { each: f(3) } }, `<+=${f(4)}`);                              // follow-through
  tl.from(detail,  { autoAlpha: 0, duration: T.S, ease: "hf.in" }, `<+=${f(3)}`);
  tl.to({}, { duration: T.HOLD }, ">");            // hold diseñado (no es un "tween vacío" decorativo)
  return tl;
}
```

---

## 2. Easing y timing: tablas

### 2.1 De la influencia de After Effects a `cubic-bezier` [DERIVADO]

En una propiedad 1D, con dos keyframes a velocidad 0, AE dibuja una bézier cúbica en el value graph normalizado con puntos de control **(influencia_salida, 0)** y **(1 − influencia_llegada, 1)**. De ahí sale la equivalencia exacta:

`cubic-bezier(inflSalida, 0, 1 − inflLlegada, 1)`

| Receta AE (salida / llegada) | cubic-bezier | Sensación | Equivalente cercano |
|---|---|---|---|
| Easy Ease 33,33 / 33,33 | `0.333, 0, 0.667, 1` | El F9 genérico, reconocible al instante | `power1.inOut` aprox. |
| 50 / 50 | `0.5, 0, 0.5, 1` | Suave, simétrico | — |
| 75 / 75 | `0.75, 0, 0.25, 1` | "Silky" de cámara | `power3.inOut` aprox. (easings.net Quart `0.76,0,0.24,1`) |
| 20 / 100 | `0.2, 0, 0, 1` | Entrada decidida y llegada larguísima | **Es exactamente el `standard` de Material 3** |
| 10 / 90 | `0.1, 0, 0.1, 1` | "Hard ease" de entrada premium | Entre expo y quint |
| 0 (lineal) / 85 | `0.25, 0.9, 0.15, 1` aprox.* | Fuga desde velocidad > 0 y frenado muy largo | `expo.out` (`0.16,1,0.3,1`) |
| 85 / 0 (salida) | `0.85, 0, 1, 1` aprox. | Salida que acelera y se va | `power3.in` / expoIn `0.7,0,0.84,0` |

*Con velocidad inicial distinta de 0, el primer tirador deja de ser horizontal y hay que ajustarlo a ojo en el graph editor. El resto de la tabla es exacto para 1D con velocidad 0. En propiedades espaciales, AE separa trayectoria y velocidad: aplica esto al speed graph o separa dimensiones.

### 2.2 Equivalencias GSAP ↔ CSS `cubic-bezier`

[VERIFICADO — https://gsap.com/docs/v3/Eases/] Mapeo de GSAP: `power1`=quad, `power2`=cubic, `power3`=quart, `power4`=quint. El ease por defecto de GSAP es **`power1.out`**, y solo por eso ya conviene no dejarlo implícito nunca.
[VERIFICADO — https://raw.githubusercontent.com/ai/easings.net/master/src/easings.yml] Aproximaciones cúbicas de easings.net:

| GSAP | CSS in | CSS out | CSS inOut |
|---|---|---|---|
| `sine` | `0.12, 0, 0.39, 0` | `0.61, 1, 0.88, 1` | `0.37, 0, 0.63, 1` |
| `power1` (quad) | `0.11, 0, 0.5, 0` | `0.5, 1, 0.89, 1` | `0.45, 0, 0.55, 1` |
| `power2` (cubic) | `0.32, 0, 0.67, 0` | `0.33, 1, 0.68, 1` | `0.65, 0, 0.35, 1` |
| `power3` (quart) | `0.5, 0, 0.75, 0` | `0.25, 1, 0.5, 1` | `0.76, 0, 0.24, 1` |
| `power4` (quint) | `0.64, 0, 0.78, 0` | `0.22, 1, 0.36, 1` | `0.83, 0, 0.17, 1` |
| `expo` | `0.7, 0, 0.84, 0` | `0.16, 1, 0.3, 1` | `0.87, 0, 0.13, 1` |
| `circ` | `0.55, 0, 1, 0.45` | `0, 0.55, 0.45, 1` | `0.85, 0, 0.15, 1` |
| `back` | `0.36, 0, 0.66, -0.56` | `0.34, 1.56, 0.64, 1` | `0.68, -0.6, 0.32, 1.6` |

`elastic` y `bounce` no se pueden expresar con cubic-bezier. En GSAP: `elastic.out(amplitud, periodo)`, CustomBounce y CustomWiggle. [VERIFICADO — https://gsap.com/docs/v3/Eases/CustomWiggle] CustomWiggle acepta los tipos `easeOut`, `easeInOut`, `anticipate`, `uniform` y `random`. **No uses `random` en render determinista** mientras no se verifique que es estable entre workers.

### 2.3 Overshoot real de `back.out(s)` [DERIVADO]

`back.out` con parámetro s: f(t) = 1 + (s+1)(t−1)³ + s(t−1)². El pico está en t−1 = −2s / (3(s+1)).

| `back.out(s)` | Overshoot (% del recorrido) | Uso [CRITERIO DE OFICIO] |
|---|---|---|
| 0.5 | 0,8 % | "Asentamiento" casi imperceptible. Válido en lujo |
| 0.8 | 2,3 % | Premium sutil |
| 1.0 | 3,7 % | Marca cálida |
| 1.2 | 5,3 % | Techo para social premium |
| 1.70158 (por defecto) | 10,0 % | Juguetón. **Evitar como default** |
| 2.5 | 18,9 % | Cartoon |
| 3.0 | 25 % | Solo como chiste deliberado |

El overshoot en **escala** se nota más o menos el doble que en posición, así que conviene usar la mitad del valor. En rotación, el techo es de 2–4°.

### 2.4 Tokens de sistemas de diseño públicos

**Material Design 3** [VERIFICADO — https://github.com/aldefy/compose-skill/blob/master/skills/compose-expert/references/material3-motion.md, que replica los tokens de https://m3.material.io/styles/motion/easing-and-duration/tokens-specs]
- Duraciones (ms): short 50/100/150/200; medium 250/300/350/400; long 450/500/550/600; extra-long 700/800/900/1000.
- Easing: `standard 0.2,0,0,1`; `standardDecelerate 0,0,0,1`; `standardAccelerate 0.3,0,1,1`; `emphasizedDecelerate 0.05,0.7,0.1,1`; `emphasizedAccelerate 0.3,0,0.8,0.15`. `emphasized` es en origen una curva compuesta; en web se aproxima con `0.2,0,0,1`. `legacy` es `0.4,0,0.2,1` [NO RE-VERIFICADO el valor legacy].

**Material Design 1/2** [VERIFICADO — https://m1.material.io/motion/duration-easing.html vía resumen de búsqueda]
- Entrar 225 ms, salir 195 ms, transiciones grandes a pantalla completa de 375 ms o más.
- En tablet, +30 %; en wearables, −30 %.
- Principio útil: **la salida es más corta que la entrada, y a mayor superficie, mayor duración.**

**IBM Carbon** [VERIFICADO — https://v10.carbondesignsystem.com/guidelines/motion/overview/]

| Curva | Productive | Expressive |
|---|---|---|
| Standard | `0.2, 0, 0.38, 0.9` | `0.4, 0.14, 0.3, 1` |
| Entrance | `0, 0, 0.38, 0.9` | `0, 0, 0.3, 1` |
| Exit | `0.2, 0, 1, 0.9` | `0.4, 0.14, 1, 1` |

- Duraciones: fast-01 70, fast-02 110, moderate-01 150, moderate-02 240, slow-01 400, slow-02 700 ms.
- Citas: *"Reserve expressive motion for occasional, important moments"* y *"the larger the change in distance (traveled) or size (scaling) of the element, the longer the animation takes."*

**Apple HIG** [VERIFICADO — https://developer.apple.com/design/human-interface-guidelines/motion, citas vía búsqueda]
- *"Add motion purposefully, supporting the experience without overshadowing it. Don't add motion for the sake of adding motion."*
- *"Prefer quick, precise animations."*
- *"Gratuitous or excessive animation can distract people…"*

**NN/g** [VERIFICADO — https://www.nngroup.com/articles/animation-duration/]
- 100–400 ms en UI; 100 ms se percibe como instantáneo.
- Una aparición de ~300 ms frente a una salida de 200–250 ms.
- A los 500 ms la UI empieza a sentirse lenta.

**Vercel Web Interface Guidelines** [VERIFICADO — https://vercel.com/design/guidelines]
- *"Only animate when it clarifies cause & effect or when it adds deliberate delight."*
- *"Choose easing based on what changes (size, distance, trigger)."*
- *"Anchor motion to where it 'physically' starts."*
- Animar solo `transform` y `opacity`, y nunca `transition: all`.

> **Ojo: UI no es video.** Las duraciones de UI (100–500 ms) responden a un clic del usuario. En video, el espectador no disparó nada y tiene que leer la composición, así que las entradas duran 1,5–2× más que en UI y los holds son largos. [CRITERIO DE OFICIO]

### 2.5 Duraciones para video por tamaño y distancia [CRITERIO DE OFICIO]

Conversión: 1 f = 41,7 ms @24 · 33,3 ms @30 · 16,7 ms @60.

| Clase de elemento | ms | f @24 | f @30 | f @60 | Ease típica |
|---|---|---|---|---|---|
| Micro (tick, punto, subrayado) | 250–420 | 6–10 | 8–13 | 15–25 | `power3.out` |
| Pequeño (icono, etiqueta, chip) | 420–580 | 10–14 | 13–17 | 25–35 | `power3.out` / `hf.in` |
| Medio (línea de titular, lower third, tarjeta) | 580–830 | 14–20 | 17–25 | 35–50 | `hf.in-hero` (expo-out) |
| Grande (panel, número gigante, wipe a lo ancho) | 830–1250 | 20–30 | 25–38 | 50–75 | `hf.in-hero` / `power4.out` |
| Escena o gran desplazamiento | 1250–2000 | 30–48 | 38–60 | 75–120 | `power3.inOut` |
| Cámara, drift o tracking de letras | 3000–10000 | 72–240 | 90–300 | 180–600 | `sine.inOut` / `hf.camera` |

Reglas de escalado:
- **Salidas:** 65–85 % de la entrada, con ease *in* (acelera). Coincide con la asimetría de NN/g y Material.
- **Distancia:** `d = d₀ · √(recorrido / 10 % del alto del cuadro)`. Duplicar la distancia no duplica la duración. Carbon confirma la dirección (más distancia, más duración); el exponente 0,5 es nuestro.
- **Plataforma:** 9:16 social ×0,8 · YouTube 16:9 ×1,0 · cine, TV o pantalla grande ×1,2 (análogo al +30 % de tablet de Material).
- **Personalidad:** lujo ×1,3–1,6 · clínica ×1,2 · social ×0,7–0,85 (ver §6).
- **Snap a frame:** todos los tiempos se redondean a 1/fps (regla del student-kit, ver `../02-hyperframes-student-kit.md`).

### 2.6 Stagger, overshoot y holds [CRITERIO DE OFICIO, salvo lo indicado]

| Unidad | `each` (s) | f @24 | Notas |
|---|---|---|---|
| Caracteres | 0,015–0,03 | < 1 | A 24 fps varios caracteres arrancan en el mismo frame y se ve "escalonado". A 24 fps es mejor partir por palabras o líneas; los caracteres, a 60 fps |
| Palabras | 0,04–0,08 | 1–2 | Social: 0,04–0,05 |
| Líneas | 0,08–0,15 | 2–4 | [VERIFICADO — https://olafmotion.com/tutorials/how-to-create-expensive-brand-animations/: stagger de 3–6 frames en reveals en cascada] |
| Items o tarjetas | 0,06–0,12 | 1,5–3 | En grupos de más de 8 usa `amount` (total ≤ 0,6 s) en lugar de `each` |
| Grid | `amount` 0,3–0,6 | — | `from:"center"` o `"edges"`, `grid:"auto"`. **Nunca `from:"random"`** (ver abajo) |

- **Stagger no uniforme** (señal humana): `stagger: { each: 0.06, ease: "power2.in" }`, con huecos que se aprietan hacia el final. [VERIFICADO — la opción `ease` del stagger reparte los tiempos de inicio: https://gsap.com/docs/v3/Staggers/]
- **Determinismo:** la guía de HyperFrames prohíbe `stagger:{from:"random"}`, `Math.random`, `Date.now` y `repeat:-1`. [VERIFICADO — https://github.com/heygen-com/hyperframes/blob/main/docs/guides/claude-design-hyperframes.md] Con varios workers, cada uno construiría un orden aleatorio distinto y el resultado parpadearía.
- **Holds mínimos:** texto ≥ max(1,0 s, 2 × lectura). Dato o precio ≥ 1,5 s. Logo final ≥ 2 s (lujo, 3 s). Respiro entre beats de 6–12 f antes de que entre lo siguiente. El kit de HyperFrames propone además 1 s de descanso cada 7–8 s.

### Cómo lo aplica nuestro agente (§2)

```js
// motion-tokens.js: se inyecta en todas las composiciones
gsap.registerPlugin(CustomEase, SplitText, DrawSVGPlugin, MotionPathPlugin, MorphSVGPlugin);
const FPS = window.__FPS || 30;
const f = n => n / FPS, snap = t => Math.round(t * FPS) / FPS;

// Curvas de marca: de 2 a 4 por pieza, siempre con nombre (nunca el ease por defecto de GSAP)
CustomEase.create("hf.in-hero", "0.16,1,0.3,1");    // llegada muy larga (expo-out)
CustomEase.create("hf.in",      "0.25,1,0.5,1");    // entradas secundarias (quart-out)
CustomEase.create("hf.out",     "0.7,0,0.84,0");    // salidas que aceleran (expo-in)
CustomEase.create("hf.camera",  "0.45,0,0.55,1");   // cámara y drift (inOut suave)
CustomEase.create("hf.std",     "0.2,0,0,1");       // M3 standard = AE 20/100
gsap.defaults({ ease: "hf.in" });                   // si alguien olvida el ease, al menos no queda power1.out

// Duración escalada por distancia (vh) y personalidad
const dur = (base, distVh = 10, k = 1) => snap(base * Math.sqrt(Math.max(distVh, 1) / 10) * k);
```

---

## 3. Técnica de AE / C4D / Blender → nuestra implementación

### 3.1 Tabla maestra

| Técnica | Implementación HyperFrames | Límites y cuidados |
|---|---|---|
| **Trim paths** | DrawSVG (`drawSVG:"0% 100%"`) o `stroke-dasharray/dashoffset` | El trazo tiene que existir con `stroke` y `stroke-width` definidos. En Firefox, 102 % (el render es Chrome, así que no aplica). Los `<rect>` se convierten a `<path>` [VERIFICADO — https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/] |
| **Track y alpha matte** | `clip-path` (inset, polygon, path), `mask-image` con gradientes o SVG, SVG `<mask>` | Los bordes duros de `clip-path` se suavizan con un `mask-image` de 2–6 % de degradado |
| **Shape layers y repeaters** | SVG + `<use>` + tweens con stagger o `gsap.utils.distribute` | Los repeaters generativos de más de 50 copias suelen ser un tic de plantilla |
| **Precomps** | Sub-composiciones en `<template>` con `data-composition-src` y su propio timeline | Un timeline por precomp. El master lo posiciona |
| **Text animators** | SplitText (`type:"lines,words,chars"`, `mask:"lines"`, `propIndex`) | [VERIFICADO — https://gsap.com/docs/v3/Plugins/SplitText/] `mask` envuelve cada línea con `visibility:clip`. En español, `¿¡` y las tildes deben quedar dentro de la palabra (ver `smartWrap`) |
| **wiggle()** | Ruido con semilla (value noise) muestreado a keyframes | Nunca `Math.random`. Ver §3.4 |
| **Inertial bounce** | Ease función: `p => 1 − e^(−kp)·cos(ωp)` | Frecuencia y decay a partir de los tokens |
| **loopOut()** | `repeat: floor(dur/ciclo) − 1`; `yoyo:true` para ping-pong | Nada de `repeat:-1` |
| **valueAtTime(t − d)** | Mismo tween desplazado con el parámetro de posición, o el ease función evaluado con `t − d` | Para "follow" o "delay" en cadena |
| **Motion blur** | (a) acumulación de subframes con ffmpeg `tmix`; (b) blur direccional SVG proporcional a la velocidad; (c) shader `whip-pan` | Ver §3.5 |
| **Cámara 3D y parallax** | CSS `perspective` + `preserve-3d`, o three.js `PerspectiveCamera` | Una sola cámara por escena y un solo punto de fuga |
| **Depth of field** | Blur por capa según `|z − foco|`; en three.js, `BokehPass` | Para un rack focus, cruzar los blur de dos capas |
| **Turbulent displace** | `feTurbulence` (con `seed` fijo) + `feDisplacementMap`, o shader `domain-warp` | Caro en CPU: limita la región del filtro |
| **Glow y bloom** | Copia con `feGaussianBlur` + blend `screen` a opacidad ≤ 0,35 | Solo en fuentes de luz. Ver §4 |
| **Light leaks** | Plate real de leak filmado, blend `screen` en ffmpeg, o shader `light-leak` | Como máximo 1 por pieza, y nunca en clínica |
| **Chromatic aberration** | Canales R y B separados ±1–2 px, **radial** (crece hacia los bordes) | Un split RGB uniforme es el look de "preset glitch" |
| **Partículas** | Deterministas por semilla, como mucho 40–60, motivadas por el plano (polvo en un haz de luz) | Mejor un plate real de partículas filmado |
| **Morphs** | MorphSVG (`shapeIndex`), `clip-path` entre formas | Solo cuando la transformación significa algo |
| **Liquid transitions** | Shaders `cross-warp-morph` y `domain-warp` | Máximo 1 por pieza, solo en social o cine |
| **Kinetic typography** | SplitText + máscaras + sincronía con la VO | Ver §3.3 |
| **Camera shake** | Ruido 1/f de 3 octavas en x, y, rotación y escala | Ver §3.4 |
| **Speed ramps (gráficos)** | CustomEase rápido-lento-rápido o `slow(0.6,0.8)` | Los ramps de metraje los hace el agente de edición |
| **Match-move / tracking** | Datos de tracking externos (JSON de AE, Resolve o Blender) aplicados como keyframes | Sin datos reales, nada de pseudo-anclar a un plano en mano. Ver §3.9 |
| **UI / screen recording** | Cursor suavizado (MotionPath), zoom de cámara 1,6–2× y spring | Ver §3.10 |
| **Data viz** | Contadores `es-CO`, barras `scaleY`, líneas con DrawSVG | `tabular-nums` obligatorio |
| **Logo reveal** | Construido desde la geometría del propio logo | Nada de partículas convergiendo ni flare |
| **Lower thirds** | Barra, máscara del nombre y cargo desfasados | Zonas seguras 9:16 |
| **Mapas** | Ruta con DrawSVG, punto líder en MotionPath y pin con settle | Licencia de la base cartográfica |
| **Antes/después** | `clip-path: inset()` animado y manija | Cumplimiento: lo cubre el agente de nicho |

### 3.2 Trim paths y máscaras

```js
// Trim path: la línea arquitectónica se dibuja desde un vértice (motivado: "traza el plano")
tl.fromTo("#planta path", { drawSVG: "0% 0%" },
  { drawSVG: "0% 100%", duration: 1.4, ease: "hf.camera", stagger: { each: f(4), ease: "power1.in" } }, 0.3);

// Sin plugin: longitud → dashoffset
const p = document.querySelector("#ruta"), L = p.getTotalLength();
gsap.set(p, { strokeDasharray: L, strokeDashoffset: L });
tl.to(p, { strokeDashoffset: 0, duration: 2.2, ease: "power1.inOut" }, 1);

// Track matte: reveal horizontal con borde suave (el borde duro delata la plantilla)
gsap.set("#foto", { maskImage: "linear-gradient(90deg,#000 45%,transparent 55%)",
                    maskSize: "220% 100%", maskPosition: "100% 0" });
tl.to("#foto", { maskPosition: "0% 0", duration: 1.2, ease: "hf.std" }, 2);

// Clip-path como caja que se abre desde su origen físico
tl.fromTo("#panel", { clipPath: "inset(0 100% 0 0)" },
  { clipPath: "inset(0 0% 0 0)", duration: 0.9, ease: "hf.in-hero" }, 3);
```

### 3.3 Text animators

```js
// Reveal por línea con máscara: el estándar premium (el texto "sale" de su propia línea base)
const s = SplitText.create("#titular", { type: "lines,words", mask: "lines" });
tl.from(s.lines, { yPercent: 105, duration: 0.9, ease: "hf.in-hero",
                   stagger: { each: f(3) } }, 0.4);

// Tracking de lujo: de abierto a cerrado muy lento, casi imperceptible
tl.fromTo("#marca", { letterSpacing: "0.32em", autoAlpha: 0 },
  { letterSpacing: "0.14em", autoAlpha: 1, duration: 3.2, ease: "hf.camera" }, 0);

// Énfasis por timing, no por efecto: la palabra clave llega 4 frames después y un 6 % mayor
const w = SplitText.create("#claim", { type: "words" }).words, key = w[2];
tl.from(w.filter(x => x !== key), { autoAlpha: 0, y: "0.8vh", duration: 0.5, stagger: f(2) }, 1)
  .from(key, { autoAlpha: 0, scale: 0.94, duration: 0.7, ease: "hf.in-hero" }, `<+=${f(4)}`);
```

Reglas de tipografía cinética [CRITERIO DE OFICIO]:
- La unidad de lectura es la línea o el grupo de 2–4 palabras. El carácter se reserva para palabras sueltas y grandes.
- Un solo efecto por frase.
- El énfasis se consigue con timing y tamaño, no con más efectos.
- Blur-in (blur 8–20 px → 0), como máximo en 1 de cada 5 textos, y nunca en todos.
- Sincroniza el aterrizaje de la palabra con la sílaba tónica de la VO, con una anticipación de ≤ 0,15 s (regla de captions del kit).

### 3.4 Expresiones deterministas: wiggle, handheld, bounce, loop y delay

```js
// PRNG con semilla (mulberry32) + value noise suavizado: el wiggle() determinista
const rng = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
function noise1D(seed, n = 512) { const r = rng(seed), v = Array.from({ length: n }, () => r() * 2 - 1);
  return t => { const i = Math.floor(t), u = t - i, s = u * u * (3 - 2 * u);
    const a = v[((i % n) + n) % n], b = v[(((i + 1) % n) + n) % n]; return a + (b - a) * s; }; }

// Handheld realista: ruido 1/f en 3 octavas, rotación y escala correlacionadas y overscan
function handheld(tl, el, at, D, { seed = 7, ampPct = 0.35, rotDeg = 0.25, rate = 12 } = {}) {
  const W = innerWidth, nx = noise1D(seed), ny = noise1D(seed + 1), nr = noise1D(seed + 2);
  const oct = (n, t) => n(t * 0.3) + 0.45 * n(t * 0.9 + 17) + 0.15 * n(t * 2.7 + 41); // Hz: 0.3/0.9/2.7
  const N = Math.ceil(D * rate), x = [], y = [], r = [];
  for (let i = 0; i <= N; i++) { const t = i / rate;
    x.push(oct(nx, t) * W * ampPct / 100); y.push(oct(ny, t) * W * ampPct / 130);
    r.push(oct(nr, t) * rotDeg); }
  gsap.set(el, { scale: 1.04 });                        // overscan: nunca se ven los bordes
  tl.to(el, { keyframes: { x, y, rotation: r, easeEach: "sine.inOut" }, duration: D, ease: "none" }, at);
}

// Inertial bounce (la expresión clásica de AE) como ease función
const settle = (freq = 2.2, decay = 6) => p => 1 - Math.exp(-decay * p) * Math.cos(freq * 2 * Math.PI * p);
tl.from("#pin", { y: "-4vh", duration: 0.9, ease: settle(1.6, 7) }, 5);

// loopOut("cycle") finito: nunca repeat:-1
const cycle = 4.0, slot = 12.0;
tl.to("#halo", { rotation: 360, duration: cycle, ease: "none",
                 repeat: Math.max(0, Math.floor(slot / cycle) - 1) }, 0);
```

- **valueAtTime(time − d):** para seguir a un "padre" con retraso, reutiliza la misma función de ruido o de ease evaluada en `t − d`, o duplica el tween con el parámetro de posición `"<+=d"`.
- **Shake de impacto** [CRITERIO DE OFICIO]: una ráfaga de 8–15 frames a 6–10 Hz que decae exponencialmente. La amplitud es proporcional al golpe sonoro y el shake arranca en el transiente, no antes.
- **Handheld** [CRITERIO DE OFICIO]: frecuencias bajas de 0,3–3 Hz, amplitud del 0,2–0,5 % del ancho y rotación de ±0,15–0,4°. School of Motion advierte que el `wiggle` a secas se ve "too perfect" frente a la cámara en mano real [VERIFICADO — https://schoolofmotion.com/blog/how-to-simulate-camera-shake-adobe-after-effects y resumen de https://aejuice.com/blog/how-to-do-camera-shake-in-after-effects/]. De ahí las 3 octavas, la correlación y el overscan.

### 3.5 Motion blur determinista

**Referencia:** obturador de 180°, que equivale a 1/48 s a 24 fps. After Effects usa por defecto 180° de ángulo y −90° de fase (blur centrado en el frame). [VERIFICADO — https://www.provideocoalition.com/tip_create_cinematic_motion_blur_in_after_effects_and_in_life/ y https://creativecow.net/forums/thread/motion-blur-shutter-angle-phase/] Olaf Motion avisa: *"Overly strong blur looks messy and video-like rather than cinematic."* [VERIFICADO — olafmotion, arriba]

**Opción A — acumulación de subframes (la más fiel).** Renderizar a `fps × N` y promediar K = N·(ángulo/360) subframes por frame. [VERIFICADO — `tmix` promedia frames sucesivos y admite `frames` y `weights`: https://ffmpeg.org/ffmpeg-filters.html#tmix]

```bash
# Salida a 24 fps, N=8 (render a 192 fps), obturador 180° → K=4. Premultiplicar para no ensuciar el alfa.
ffmpeg -i gfx_192.mov -vf "premultiply=inplace=1,tmix=frames=4,select='eq(mod(n\,8)\,1)',unpremultiply=inplace=1,setpts=N/24/TB" \
  -r 24 -c:v prores_ks -profile:v 4444 gfx_mb.mov
```

- *A validar:* si HyperFrames acepta `--fps` alto. Si no, la variante B consiste en N renders con un desplazamiento temporal de k/(fps·N) s y la mezcla con `ffmpeg … -filter_complex mix=inputs=N`.
- La fase se ajusta desplazando el `select`.

**Opción B — blur direccional por velocidad (barata y precalculada).**
- Longitud del rastro L = velocidad (px/frame) × ángulo/360.
- σ gaussiana ≈ 0,29·L, que es la σ de una caja de longitud L [DERIVADO].
- Todo se precalcula desde la derivada del ease, sin depender de callbacks.

```js
// feGaussianBlur con stdDeviation="sx 0" es blur SOLO en X
function blurTrack(tl, blurNode, at, distPx, T, ease, { shutter = 180, samples = 24 } = {}) {
  const E = gsap.parseEase(ease), vals = [];
  for (let i = 0; i <= samples; i++) { const p = i / samples, h = 1e-3;
    const v = distPx * (E(Math.min(1, p + h)) - E(Math.max(0, p - h))) / (2 * h) / (T * FPS); // px/frame
    vals.push(`${(0.29 * Math.abs(v) * shutter / 360).toFixed(2)} 0`); }
  tl.to(blurNode, { keyframes: { attr: vals.map(s => ({ stdDeviation: s })) }, duration: T, ease: "none" }, at);
}
```

- **Regla anti-estroboscopio** [CRITERIO DE OFICIO]: si un elemento recorre más de ~8 % del ancho por frame, lleva blur. Sin blur, esa velocidad "salta" y se ve de videojuego.
- Si hay blur, que sea coherente en toda la pieza: mismo ángulo en todas las capas.
- **Opción C:** el shader `whip-pan` del paquete de transiciones de HyperFrames, solo en cortes. [VERIFICADO — https://hyperframes.heygen.com/packages/shader-transitions]

### 3.6 Displacement, glow y aberración cromática (con restricción)

```html
<filter id="calor" x="0" y="60%" width="100%" height="40%">   <!-- región limitada: rendimiento -->
  <feTurbulence type="fractalNoise" baseFrequency="0.012 0.04" numOctaves="2" seed="19" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="0" xChannelSelector="R" yChannelSelector="G"/>
</filter>
```

```js
// seed fijo = determinista. La "liquidez" se anima con scale, no con la aleatoriedad.
tl.to("#calor feDisplacementMap", { attr: { scale: 24 }, duration: 0.35, ease: "power2.in" }, 7.8)
  .to("#calor feDisplacementMap", { attr: { scale: 0 },  duration: 0.5,  ease: "hf.in" });
```

[VERIFICADO — https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence] `feTurbulence` acepta `baseFrequency`, `numOctaves`, `seed`, `stitchTiles` y `type` (`turbulence`|`fractalNoise`).

Límites [CRITERIO DE OFICIO]:
- **Glow:** solo en objetos que emiten luz (pantallas, lámparas, sol). Radio ≤ 1,5 % del alto del cuadro, opacidad ≤ 0,35. Prohibido en texto de cuerpo.
- **Aberración cromática:** ≤ 1,5 px a 1080p en los bordes y 0 en el centro (radial, como una lente real). En transiciones, ≤ 6 frames.
- **Light leak:** un plate real filmado en blend `screen`, como máximo 1 por pieza en lujo o cine y nunca en clínica.

### 3.7 Partículas con motivo

```js
// 36 motas de polvo en un haz de luz (interior inmobiliario). Deterministas por semilla.
const R = rng(2026), box = document.querySelector("#haz");
for (let i = 0; i < 36; i++) {
  const z = R(), d = document.createElement("i"); d.className = "mota"; box.appendChild(d);
  gsap.set(d, { left: `${R() * 100}%`, top: `${R() * 100}%`, width: 1 + z * 3, height: 1 + z * 3,
                opacity: 0.12 + z * 0.35, filter: `blur(${(1 - z) * 1.5}px)` });   // profundidad
  tl.to(d, { x: `+=${8 + z * 22}`, y: `-=${4 + z * 10}`, duration: 10, ease: "none" }, 0); // 1–3 px/s
}
```

Reglas: como mucho 40–60 partículas, a 3–15 px/s, con tamaño, blur y opacidad dependientes de la profundidad y **siempre motivadas por la luz o el espacio del plano**. Prohibido el "burst" radial, los destellos alrededor del logo y el bokeh en bucle sobre fondo oscuro. [CRITERIO DE OFICIO]

### 3.8 Cámara 3D, parallax y profundidad de campo

```html
<div class="stage" style="perspective:1600px;perspective-origin:50% 42%">
  <div class="world" style="transform-style:preserve-3d">
    <img class="capa" data-z="-900" src="fondo.jpg"> <div class="capa" data-z="0">…</div>
    <div class="capa" data-z="350">…</div></div></div>
```

```js
document.querySelectorAll(".capa").forEach(c => gsap.set(c, { z: +c.dataset.z }));
// Push lento: el mundo se acerca 180 px en 6 s con un giro mínimo. Cámara = contraste de velocidad.
tl.fromTo(".world", { z: 0, rotationY: -2.5 }, { z: 180, rotationY: 1.5, duration: 6, ease: "hf.camera" }, 0);
// Rack focus: el primer plano se desenfoca mientras el fondo se enfoca
tl.to('.capa[data-z="350"]', { filter: "blur(6px)", duration: 1, ease: "power2.inOut" }, 3)
  .to('.capa[data-z="-900"]', { filter: "blur(0px)", duration: 1, ease: "power2.inOut" }, 3);
```

Parallax 2D sin 3D [CRITERIO DE OFICIO]: factores de velocidad por capa de 0,2 (fondo), 0,5, 1,0 (sujeto) y 1,3 (primer plano). En three.js, un FOV de 20–35° da el "tele" de producto (compresión elegante), y los FOV de más de 60° quedan para la acción. La profundidad de campo con `BokehPass` debe ser sutil: el desenfoque no debe comerse el producto.

### 3.9 Match-move: qué es viable

- **Viable:**
  - Plano en trípode: gráficos en "espacio de pantalla" alineados a líneas reales, como un lower third que sigue la vertical de una columna.
  - Plano con dron o gimbal *con datos de tracking externos* (exportados de AE, Resolve o Blender) convertidos a keyframes JSON y aplicados a `x`, `y`, `scale` y `rotation`.
  - Oclusión detrás del sujeto con un matte de segmentación externo (video alfa) superpuesto.
- **No viable sin datos:** "pegar" un texto a una pared en un plano en mano. Si no hay tracking, **el gráfico va de forma deliberada en capa de pantalla** (tipo UI o editorial). Un pseudo-anclaje que patina es la señal más barata de todas. [CRITERIO DE OFICIO]

### 3.10 UI y screen recording al estilo Screen Studio

[VERIFICADO — descripción de terceros de Screen Studio y alternativas: https://www.screenify.studio/blog/2026-04-20-smooth-cursor-recording y https://www.datastudios.org/post/screen-studio-auto-zoom-mechanism-mac-only-limits-and-pricing-explained] El zoom se genera en los clics, el cursor se suaviza (promedio móvil + bézier) y el zoom y la panorámica usan easing tipo spring con motion blur opcional. Sin suavizado, el auto-zoom amplifica cada micro-movimiento.

```js
// Cursor: 4–5 puntos de control y MotionPath con curviness (nunca coordenadas crudas)
tl.to("#cursor", { motionPath: { path: pts, curviness: 1.1 }, duration: 1.1, ease: "power2.inOut" }, t0);
// Zoom de cámara hacia el clic con follow-through: la panorámica llega 3 frames después que la escala
tl.to("#pantalla", { scale: 1.8, duration: 0.8, ease: "hf.std", transformOrigin: `${cx}% ${cy}%` }, t0 + 0.9)
  .to("#pantalla", { x: dx, y: dy, duration: 0.9, ease: "hf.std" }, `<+=${f(3)}`)
  .fromTo("#ripple", { scale: 0, autoAlpha: 0.5 }, { scale: 1, autoAlpha: 0, duration: 0.22, ease: "power2.out" }, t0 + 1.1)
  .to("#pantalla", { scale: 1, x: 0, y: 0, duration: 1.0, ease: "hf.camera" }, "+=1.6");   // hold ≥ 1,5 s
```

Reglas [CRITERIO DE OFICIO]:
- Como mucho un zoom por grupo de acciones; no se hace zoom en cada clic.
- Escala de 1,6–2,2×.
- Cursor a 1,5–2× para verlo en móvil.
- Ripple de 180–250 ms y 20–30 px.

### 3.11 Data viz, logo, lower third, mapa y antes/después

```js
// Contador con formato colombiano: separador de miles "." y decimales ","
const fmt = new Intl.NumberFormat("es-CO", { style: "currency", currency: "COP", maximumFractionDigits: 0 });
const o = { v: 0 }; const el = document.querySelector("#precio");            // CSS: font-variant-numeric: tabular-nums
tl.to(o, { v: 1250000000, duration: 1.6, ease: "hf.in-hero",
           onUpdate: () => el.textContent = fmt.format(Math.round(o.v / 1e6) * 1e6) }, 2);   // → "$ 1.250.000.000"
```

- *onUpdate:* la guía de HyperFrames lo propone como reemplazo de `setInterval`. Aun así, verifica haciendo scrubbing hacia atrás en el preview.
- **Charts:** primero los ejes y la retícula (0,4 s, DrawSVG), luego las barras (`scaleY` 0→1, `transformOrigin:"50% 100%"`, stagger de 0,06 s, `power3.out`, 0,8 s), después las etiquetas cuando la barra pasa del 90 % y, por último, el acento de color **solo en la barra que importa**, tras el asentamiento. Así la jerarquía queda por orden.
- **Logo reveal** [CRITERIO DE OFICIO]:
  - Construido desde su geometría: contorno con DrawSVG (0,8–1,2 s), relleno (0,3 s), wordmark con tracking que se cierra (1,5 s) y hold de 2–3 s.
  - En lujo basta un fundido de 1,2 s con tracking de 0,2 a 0,1 em.
  - Prohibidos las partículas que convergen, el flare que barre, el giro 3D y el glitch (salvo que el glitch sea de marca).
- **Lower third:**
  - La barra entra primero (`scaleX` 0→1 desde la izquierda, 10–12 f, `hf.in-hero`), el nombre 3 f después con máscara y el cargo 2 f después al 70 % de opacidad.
  - Hold ≥ 2× el tiempo de lectura. Salida en 8 f con `hf.out`.
  - En 9:16, por encima de la franja de UI inferior.
  - En inmobiliario: *"never centered… a clean lower third adds information without pulling focus"*, y sin fuentes script, sombras ni animaciones pesadas. [VERIFICADO — https://www.studiobinder.com/blog/real-estate-video-production/]
- **Mapa:**
  - La ruta se dibuja con DrawSVG en 2–3 s `power1.inOut` y un punto líder sobre el mismo path (MotionPath `align`).
  - La cámara sigue la ruta a 1,15× con 0,2 s de retraso (follow-through).
  - El pin cae con `back.out(1.2)` o `settle()`, y su sombra escala de 0,6 a 1.
  - La etiqueta entra 4 f después.
  - La base cartográfica tiene que ser licenciada (OSM con atribución, o un estilo propio).
- **Antes/después:**
  - `clipPath: inset(0 50% 0 0)` animado 1,5–2 s `sine.inOut`, con manija y línea de 1–2 px.
  - Hold de 1,5 s en cada estado.
  - Como mucho 1 ida y vuelta, sin flash-cuts repetidos.
  - El encuadre y la luz idénticos, y el aspecto legal, los cubre el playbook clínico.

### 3.12 Integración con el metraje (lo que más separa lo humano de lo "pegado")

```bash
# Grano aplicado UNA vez sobre el compuesto final (gráficos + metraje comparten grano), determinista por semilla
ffmpeg -i plate.mov -i gfx.mov -filter_complex \
 "[0][1]overlay=format=auto[c];[c]noise=alls=6:allf=t:all_seed=1337[g]" -map "[g]" -map 0:a? out.mp4
```

[CRITERIO DE OFICIO]
- **Punto de negro y de blanco:** muestrea el plano. El "negro" del gráfico es el p2 de luminancia del metraje graduado y el "blanco" es su p98, o un off-white de marca. Nada de #000 o #FFF puros sobre un plano graduado con los negros levantados.
- **Suavidad:** un vector perfecto sobre metraje 1080p ligeramente blando se ve recortado. Aplica `filter: blur(0.3–0.5px)` al grupo gráfico o compón a la misma resolución efectiva.
- **Luz:** las sombras y los brillos del gráfico siguen la dirección de la luz del plano.
- **Light wrap** (avanzado): un borde del fondo desenfocado, en `screen` al 10–20 %, enmascarado por el borde del alfa.
- **Motion blur coherente** con el del metraje (180°).

### Cómo lo aplica nuestro agente (§3)

1. Consulta la tabla de §3.1 para traducir la intención ("trazar el plano", "revelar la foto") en técnica.
2. Usa solo helpers deterministas: `rng`, `noise1D`, `handheld`, `settle`, `blurTrack`.
3. Filtros: primero comprueba el coste, limitando la región del filtro y usando como mucho 2 filtros SVG activos a la vez.
4. Todo lo que puede ser real (leaks, partículas, grano) se toma de plates reales licenciados. Lo generado es el plan B.
5. Cierra siempre con el paso de integración de §3.12.

---

## 4. El núcleo: por qué el motion se ve IA, plantilla o barato, y cómo corregirlo

### 4.1 Lo que dicen diseñadores y críticos [VERIFICADO]

- **Causa raíz:** un modelo sin dirección devuelve "la mediana" de su entrenamiento. *"The cure for AI slop is constraint."* — https://www.925studios.co/blog/ai-slop-design-tells
- **Firmas visuales IA** (catálogo de "slop" de Impeccable, https://impeccable.style/slop/):
  - Easing con rebote o elástico en acciones rutinarias; animación "pulsante" sin cambio de estado.
  - Movimiento de imágenes sin propósito.
  - Degradados morado-azul, neón sobre fondo oscuro, halos radiales y glassmorphism por todas partes.
  - Texto en degradado.
  - Fuentes por defecto (Inter, Geist).
  - Espaciado monótono y grids de tarjetas idénticas.
  - Frases de contraste forzado ("Not a feature. A platform."), abuso del guion largo y claims genéricos.
- **Señal más ruidosa en 2026:** 925studios llama al degradado azul-morado *"the single loudest AI tell"*, junto con Inter, las tres tarjetas redondeadas y el copy sin peso.
- **Easy Ease a secas:** *"An easy ease can be spotted from a mile away."* — School of Motion.
- **Video IA:** piel plástica y encerada por el suavizado temporal, que elimina el ruido de cada frame; fondos y líneas arquitectónicas que se deforman; texto y logos que tiemblan; manos que se funden con los objetos. — https://digitalsynopsis.com/tools/ai-videos-look-fake-how-to-fix/ y https://picto.video/en/learn/temporal-consistency/
- **Captions tipo Hormozi (palabra a palabra con emojis):** la industria de captions reporta fatiga y "banner blindness" por plantillas idénticas. Tómalo como señal cualitativa; las cifras de esas fuentes son de marketing y no se usan. — https://viralday.app/en/blog/6-caption-styles-beyond-hormozi-that-retain-high-attention
- **Tendencia 2026:** reacción "anti-IA" hacia lo táctil (grano, ruido, imperfección, stop-motion, animación con elementos no perfectamente sincronizados) y el minimalismo de dejar respirar el contenido. — https://elements.envato.com/learn/motion-design-trends
- **Lo caro, según Olaf Motion:**
  - *"Minimal effects, no clutter, very few fonts and colors"*.
  - 1–2 curvas primarias coherentes.
  - Blur moderado.
  - *"silence in motion often reads as luxury"*.
  - Un color de acento más neutros.
  - Fuente: https://olafmotion.com/tutorials/how-to-create-expensive-brand-animations/
- **HyperFrames (guía propia):** alrededor del 95 % de los cortes son secos y los shaders se reservan para 2–3 momentos. — https://github.com/heygen-com/hyperframes/blob/main/docs/guides/claude-design-hyperframes.md

### 4.2 Catálogo de síntomas → detector → corrección

| ID | Síntoma | Por qué delata IA o plantilla | Detector (ver §7) | Corrección |
|---|---|---|---|---|
| IA-01 | La misma ease y duración en todo | Nadie decidió nada: es el valor por defecto | Pareja (ease, dur) dominante > 50 % | Tokens por rol (hero, apoyo, detalle) |
| IA-02 | Todo entra en el mismo frame | Sin relación ni jerarquía | Más de 3 inicios en ±1 f entre roles distintos | Offset de 2–4 f y stagger |
| IA-03 | Movimiento lineal en entradas o salidas | Robótico | Tweens espaciales con `none`/`linear` | Hard ease (§2.1). Lineal solo en drift o rotación continua |
| IA-04 | "Fade + sube 40 px" en todos los elementos | Es el default de los LLM (`from {y:40, opacity:0}`) | > 40 % de las entradas con la misma firma y desplazamiento | Variar por rol: máscara de línea, clip desde el origen, escala desde el ancla, solo opacidad |
| IA-05 | Rebote o elástico en todo | "Fussy". Plantilla infantil | Overshoot > techo de la personalidad | `settle()` sutil solo en UI y pins |
| IA-06 | Blur-in en cada texto | Truco de moda repetido hasta el cansancio | > 20 % de los textos con `filter: blur` de entrada | Máscara de línea o tracking |
| IA-07 | Pulsos, "respiración" y glow que late sin cambio de estado | Movimiento sin información | Tweens yoyo con período < 3 s en elementos quietos | Hold real. Drift ≤ 2 % en ≥ 4 s |
| IA-08 | Degradados morado-azul, neón y halos radiales | La firma IA número 1 | Tono 230–290° con saturación > 70 % en más del 3 % del área | Paleta de marca: un acento más neutros |
| IA-09 | Glassmorphism y tarjetas brillantes por todas partes | Decoración sin problema de capas que resolver | Más de un panel `backdrop-filter` por escena | Planos sólidos, filetes finos y tipografía |
| IA-10 | Fuentes por defecto (Inter, Geist, Poppins, Montserrat sin intención) | Todo se parece a todo | Lista negra configurable por marca | Sistema tipográfico de marca (agente de tipografía) |
| IA-11 | Texto en degradado o cromado | Adorno barato. Además `background-clip:text` ha dado problemas de render en el kit | Detección en CSS | Color sólido. Énfasis con peso o tamaño |
| IA-12 | Partículas "burst", destellos y bokeh en bucle | Plantilla de logo sting | > 60 partículas, emisión radial | Partículas motivadas (§3.7) o ninguna |
| IA-13 | Whoosh, zoom o glitch en cada corte | Plantilla de CapCut | < 85 % cortes secos, o la misma transición repetida más de 2 veces seguidas | Cortes secos, match cuts y como máximo 3 shaders |
| IA-14 | Captions que rebotan palabra a palabra y emojis en cada frase | Fatiga y apariencia genérica | Escala pop por palabra; emojis > 1 cada 15 s | Grupos de 2–4 palabras, una sola palabra clave resaltada y sin rebote |
| IA-15 | Todo centrado y simétrico | Composición por defecto | > 40 % de escenas con el bloque centrado en ambos ejes (salvo lujo simétrico deliberado) | Retícula de 12 columnas, anclas a tercios o márgenes |
| IA-16 | Sin espacio negativo | Ansiedad, "PowerPoint" | Cobertura de texto y gráficos > 35 % (> 20 % en lujo) | Quitar elementos y dividir en beats |
| IA-17 | Jerarquía plana | El ojo no sabe dónde mirar | Ratio de tamaño hero/apoyo < 1,6 | Escala tipográfica ≥ 1,6–2,5× y orden de entrada |
| IA-18 | Espaciado monótono y 3 tarjetas idénticas | Patrón de landing IA | Gaps iguales en todos los grupos | Proximidad: juntar lo relacionado y separar grupos |
| IA-19 | Imágenes IA (piel plástica, manos, texto deformado) | Delata IA de forma inmediata | Revisión humana y detector de caras o texto | Metraje real del cliente o stock licenciado |
| IA-20 | Morphs "líquidos" entre todo | Suavidad IA sin sentido | > 1 transición morph por pieza | Cortes. El morph solo con significado (UX in Motion "transformation") |
| IA-21 | Vector perfecto sin grano sobre metraje con grano | Pegote | Grano ausente en el gráfico y presente en el plano | Integración (§3.12) |
| IA-22 | Loops perfectos y cortos | Mecánico, "screensaver" | Ciclo < 4 s visible | Ruido con semilla, ciclos largos o sin loop |
| IA-23 | Movimiento sin motivo | Ruido visual | Tween sin `data-motion-reason` | Justificar o borrar |
| IA-24 | Lenguaje de motion inconsistente entre escenas | Collage de plantillas | Curvas fuera del set de tokens | Un solo sistema por marca (§6) |
| IA-25 | Shake como jitter aleatorio de alta frecuencia | "Too perfect" o falso | Frecuencia > 4 Hz sostenida | Handheld 1/f (§3.4) |
| IA-26 | Sin blur en movimientos rápidos, o blur exagerado | Estroboscopio o "video-like" | Velocidad > 8 % del ancho por frame sin blur | Blur de 180° coherente |
| IA-27 | Copy genérico: "No es solo X, es Y", "Transforma tu vida", "Descubre…" | Plantilla de copy IA en español | Lista de patrones en el guion | Beneficio concreto del cliente (agente de guion) |
| IA-28 | Todo sincronizado a cada beat | Metrónomo, no música | > 70 % de los eventos exactamente en beat | Sincronizar acentos y frases. Dejar respirar |
| IA-29 | Contadores que tiemblan o cifras absurdas | Sin oficio tipográfico | Sin `tabular-nums`; decimales innecesarios | `tabular-nums`, redondeo y formato `es-CO` |
| IA-30 | Leaks y flares decorativos en clínica | Rompe la confianza | Leak en la personalidad Clínico | Prohibido por token |
| IA-31 | Texto imposible de leer (rápido o denso) | Nadie lo probó | Caracteres/s > umbral (§7) | Menos palabras y más hold |
| IA-32 | Iconos de línea fina genéricos | "Kit de iconos IA" | Revisión | Iconografía de marca, o sin iconos |
| IA-33 | El elemento anima pero su contenedor no, o al revés | Sin parenting coherente | Revisión | Parenting (§1.2) |
| IA-34 | Final sin resolución: el video "se corta" | Sin arco narrativo | Último evento a menos de 1 s del final | Cierre compuesto como póster y hold ≥ 2 s |

### 4.3 Las señales de oficio humano

1. **Movimiento motivado.** Cada tween lleva un porqué: revelar, relacionar, transformar, guiar o puntuar. *"Only animate when it clarifies cause & effect or when it adds deliberate delight"* (Vercel) y *"Don't add motion for the sake of adding motion"* (Apple).
2. **Origen físico.** Lo que entra viene de algún lugar con sentido: de su línea base, de su ancla o del objeto que lo "causa" (*"Anchor motion to where it physically starts"*, Vercel).
3. **Un sistema coherente por marca**, con productive y expressive: *"Reserve expressive motion for occasional, important moments"* (Carbon).
4. **Jerarquía de movimiento:** un hero cada vez, con apoyo en overlap.
5. **Holds diseñados y respiración.** El lujo se lee en la quietud.
6. **Contraste de velocidades:** una cámara de 6 s con detalles de 10 f.
7. **Disciplina de retícula:** los elementos viajan sobre las líneas de la retícula y aterrizan en sus anclas.
8. **Restricción:** como mucho un "momento wow" cada 15–30 s.
9. **Integración con el plano:** grano, negros, luz, blur y suavidad compartidos.
10. **Textura con intención** (grano 35 mm, papel, halftone) cuando el concepto la pide, y de manera consistente en toda la pieza.
11. **Imperfección sutil y determinista:** stagger con ease, ±1 f de jitter con semilla en los inicios de un grupo, trazos de ancho variable y ruido 1/f en lugar de loops.
12. **Oficio tipográfico en movimiento:** el tracking cambia con el tamaño, `tabular-nums`, el corte por línea respeta la sintaxis en español y nunca se parten "¿Qué" ni las tildes.
13. **Material real:** metraje del cliente, texturas escaneadas y plates filmados.
14. **Disciplina de color:** un acento y neutros. El color anima el significado; no es decoración.
15. **Sonido y movimiento:** el *final* del ease cae en el transiente (para golpes) y el *inicio* en el ataque (para crecimientos). Se sincronizan las frases, no cada beat.
16. **Curvas diseñadas**, no por defecto (*"Motion curves are designed, not defaulted"*, Linear vía https://mantlr.com/blog/stripe-linear-vercel-premium-ui).
17. **Transiciones motivadas por el contenido:** match cut, wipe con un objeto real y corte en la acción.
18. **Principio, desarrollo y fin.** Bass trataba el título como un prólogo con arco propio (ver §5.6), y el último frame es un póster.

### Cómo lo aplica nuestro agente (§4)

- **Antes de construir:** cada escena declara en el storyboard `reason` (por qué se mueve), `hero` (qué se mira) y `hold` (cuánto respira). Sin esos tres campos no se genera código.
- **Mientras construye:** el linter bloquea IA-01…IA-34 que se pueden detectar en el código (eases fuera de tokens, `from:{y:40,opacity:0}` repetido, `repeat:-1`, `backdrop-filter` múltiple, gradientes en tonos 230–290°, `filter:blur` de entrada en más del 20 % de los textos).
- **Después del render:** el auditor de §7 y la revisión visual.

---

## 5. Estudios de estilo: parámetros observables para emular principios, no copiar

> No se imitan marcas, logos ni piezas concretas. Se extraen **principios**. Los valores numéricos son observación y oficio [CRITERIO DE OFICIO], salvo las citas marcadas.

### 5.1 Apple (films de producto y gráficos de keynote)

- **Verificado (HIG):** motion con propósito, breve y precisa, y nada gratuito.
- **Observable:**
  - Cámara que orbita o empuja muy lento (4–8 s por movimiento, ease inOut amplia, sin picos).
  - Fondos neutros o negros con un solo foco de luz.
  - Espacio negativo generoso (el texto ocupa el 10–20 % del cuadro).
  - Tipografía sans grotesca con tracking ajustado según el tamaño.
  - Una idea por plano, con holds largos.
  - Entradas de texto por opacidad y un desplazamiento mínimo (≤ 1–2 % del alto).
  - Números grandes que "aterrizan" con un ease-out largo.
- **Tercero (sin verificar en la fuente primaria):** "slow orbits… gentle push-ins", movimiento *"slightly slower than you think it should be"*, luz de estudio suave con rim light y nada de efectos "because you can". — https://renderedgestudio.com/what-is-apple-style-3d-animation/
- **Emular:** contraste de velocidades, luz como jerarquía y la cantidad mínima de elementos.
- **Licencia:** SF Pro tiene restricciones; ver `03-tipografia.md`.

### 5.2 Promos al estilo Stripe, Linear y Vercel

- **Verificado:** Linear publicó "Details Matter" sobre decisiones como las curvas del sidebar. Rauno Freiberg (Vercel) propone *"Define your curves… Define your durations. Use them consistently"*. — https://mantlr.com/blog/stripe-linear-vercel-premium-ui
- **Observable:**
  - UI real como protagonista, nunca mockups genéricos.
  - Cámara virtual que hace dolly sobre la interfaz, con zooms 1,3–2× hacia la función.
  - Fondos oscuros con luz de acento *de marca*, sin morado genérico.
  - Transiciones como continuidad espacial: el elemento de la escena A se transforma en el de la B.
  - Micro-interacciones de 150–300 ms dentro de planos de cámara de 2–4 s.
  - Motion blur en las panorámicas rápidas.
  - Retícula visible solo cuando significa algo.
- **Emular:** el "mundo persistente" (la cámara navega por un único espacio, igual que en el kit), eases de UI rápidos dentro de cámaras lentas y ninguna tarjeta flotando sin anclaje.

### 5.3 Lujo (restricción al estilo Chanel o Rolex)

- **Observable:**
  - Muy pocos elementos y mucho negro o blanco.
  - Serif o sans de gran tracking en tamaños pequeños.
  - Texto que aparece por opacidad (0,8–1,5 s) casi sin desplazamiento.
  - El tracking se cierra lento.
  - Cortes al negro de 18–30 f.
  - Música con silencios, y el gráfico respeta ese silencio.
  - Holds de 3 s o más.
  - Logo final en solitario.
- **Verificado:** en lujo, *"silence in motion often reads as luxury"* (Olaf Motion). Las serif clásicas se usan para evocar atemporalidad (Dior, Rolex) — https://dirtylinestudio.com/luxury-brand-typography/.
- **Emular:** ocupación ≤ 20 %, cero overshoot, curvas largas y el lujo del tiempo.

### 5.4 Inmobiliario de alto nivel

- **Verificado (StudioBinder):**
  - Lower thirds con dirección, precio, agente y specs, nunca centrados.
  - Sin fuentes script ni sombras ni animaciones pesadas.
  - Cortes en los tiempos fuertes.
  - Nada de ojo de pez.
  - Gimbal o slider para revelar.
  - Fuente: https://www.studiobinder.com/blog/real-estate-video-production/
- **Observable y oficio:**
  - Gráficos que dialogan con la arquitectura: líneas que trazan la planta, cotas que se dibujan y lower thirds alineados a verticales reales del plano.
  - Specs (m², habitaciones, baños) con contadores sobrios.
  - Mapas de ubicación con ruta y pin.
  - Polvo en haces de luz solo si existe en el plano.
  - Push lento del 3–6 % de escala por plano.
- **Emular:** "el gráfico como plano del arquitecto", precisión de línea fina (1–1,5 px a 1080p) y color neutro cálido.

### 5.5 Marcas médicas y clínicas (calma y confianza)

- **Verificado (fuentes sectoriales, nivel medio):**
  - Easing suave in-out en lugar de rebotes, que pueden parecer poco profesionales.
  - Empezar diseñando la experiencia de movimiento reducido.
  - Duración proporcional al tamaño.
  - Fuentes: https://www.better.care/blog-en/using-animation-and-motion-to-improve-usability-and-user-experience-in-healthcare-applications/ y https://wings.design/insights/animating-trust-why-financial-tech-and-healthcare-brands-need-motion-design
- **Oficio:**
  - Cero overshoot, cero glitch y cero leaks.
  - Movimientos cortos en distancia (2–4 % del alto) y medios en duración (0,7–0,9 s).
  - Datos con fuente visible.
  - Mucho blanco "clínico" cálido, no azul hospital saturado.
  - Captions en frases, sin pop.
  - En estética: mostrar el *proceso y el cuidado* (manos del profesional, instrumentos) con un motion que "acompaña", nunca que "vende a gritos".
- **Accesibilidad:** nunca más de 3 flashes en 1 s [VERIFICADO — WCAG 2.3.1: https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html].

### 5.6 Estudios de títulos: el legado de Saul Bass, Prologue y Elastic

- **Saul Bass** [VERIFICADO — https://en.wikiquote.org/wiki/Saul_Bass y https://medium.com/@georgepef/film-title-sequence-symbolize-and-summarize-saul-bass-19d74f434ef5]:
  - *"Symbolize and summarize."*
  - Buscar *"a simple, visual phrase that tells you what the picture is all about"*.
  - Sus títulos tenían principio, desarrollo y fin, y la tipografía se integraba con la acción. En *The Man with the Golden Arm*, barras blancas sobre fondo plano [VERIFICADO — resumen de https://fwdlabs.com/blog/saul-bass-titles/].
  - **Emular:** reducción a formas y una metáfora visual por pieza.
- **Kyle Cooper (Prologue)** [VERIFICADO — https://www.thunderchunky.co.uk/articles/talking-title-sequences-with-the-master-kyle-cooper/]:
  - *"the best titles become the first scene of the movie"*.
  - Cada película es "un problema distinto", y su estándar tipográfico viene de Paul Rand.
  - Fundó Prologue [VERIFICADO — https://en.wikipedia.org/wiki/Kyle_Cooper].
  - **Emular:** una solución específica por proyecto; nada de un "look" reciclado.
- **Elastic / Patrick Clair** [VERIFICADO — https://www.artofthetitle.com/title/true-detective/ y https://www.studiodaily.com/2014/03/elastic-director-patrick-clair-on-true-detectives-title-sequence/]:
  - True Detective (Emmy 2014) se inspiró en dobles exposiciones fotográficas.
  - El metraje resultaba demasiado nervioso y las fotos demasiado planas, así que ralentizaron el metraje de forma extrema hasta lograr "fotografías vivas".
  - **Emular:** encontrar la **velocidad intermedia** entre la foto y el video: movimiento casi quieto, dobles exposiciones con máscaras de figura y paleta reducida.
  - [NO RE-VERIFICADO] Elastic también firma los títulos de Game of Thrones y Westworld.

### 5.7 Estudios de motion: Buck, ManvsMachine, Ordinary Folk y Giant Ant

- **ManvsMachine** [VERIFICADO — https://www.commarts.com/features/manvsmachine]:
  - "Design by doing": artesanía práctica que incluye stop-motion y animación a mano.
  - La misma exigencia de idea fuerte y ejecución meticulosa en cada encargo.
  - Clientes como Magnum, reMarkable, Moncler, Cash App y Mustang.
  - **Emular:** el objeto o producto como héroe, luz de estudio, materiales táctiles y cámara con peso.
- **Ordinary Folk** (Vancouver) [VERIFICADO — https://www.ordinaryfolk.co/about y https://schoolofmotion.com/blog/ordinary-folk-podcast]:
  - Estudio de motion y animación con clientes como Webflow, Google y TED.
  - Animación 2D compleja y cálida.
  - **Emular:** secundarias ricas (overlap, follow-through) en 2D, curvas muy trabajadas y humor sutil.
- **Buck y Giant Ant** [NO RE-VERIFICADO: descripción general]:
  - Estudios orientados al diseño, que mezclan ilustración, 2D y 3D con dirección de arte fuerte (Buck) y animación de personajes cálida y expresiva (Giant Ant).
  - **Emular:** el *style frame primero* (cada frame debe ser una ilustración terminada) y la acción secundaria generosa.

### Cómo lo aplica nuestro agente (§5)

Los estudios se convierten en **referencias de personalidad** (§6), no en plantillas. Al recibir el brief, el agente elige 1–2 referencias de principio, las declara en `DESIGN.md` ("Apple: contraste de velocidades + luz como jerarquía") y hereda de ellas los tokens. Está prohibido replicar composiciones, logos o secuencias reconocibles.

---

## 6. Sistema de motion design para nuestro agente

### 6.1 Tokens base (independientes de la marca)

```json
{
  "fps": { "social": 30, "youtube": 30, "cine": 24, "ui-detalle": 60 },
  "duration_s": { "micro": 0.3, "s": 0.5, "m": 0.7, "l": 1.0, "xl": 1.6, "camera": 5.0 },
  "exit_ratio": 0.75,
  "distance_vh": { "xs": 1, "s": 2.5, "m": 5, "l": 12 },
  "stagger_s": { "chars": 0.02, "words": 0.06, "lines": 0.12, "items": 0.08 },
  "ease": { "in-hero": "0.16,1,0.3,1", "in": "0.25,1,0.5,1", "out": "0.7,0,0.84,0",
            "camera": "0.45,0,0.55,1", "std": "0.2,0,0,1" },
  "overshoot_max_pct": 0,
  "hold_min_s": 1.0,
  "max_concurrent": { "hero": 1, "total": 3 },
  "transitions": { "hard_cut_min_pct": 90, "shader_max": 3 },
  "motion_blur": { "shutter_deg": 180 }
}
```

Las distancias se expresan en `vh` (o en % del lado corto) para que el mismo token funcione en 9:16 y en 16:9.

### 6.2 Personalidades de marca (presets)

| Parámetro | **Clínico-sereno** | **Lujo-editorial** | **Arquitectónico** (inmobiliario) | **Cine-épico** | **Social-enérgico-premium** |
|---|---|---|---|---|---|
| Intención | Calma, precisión, confianza | Deseo, tiempo, exclusividad | Espacio, luz, precisión | Escala, tensión, emoción | Ritmo, claridad, energía con clase |
| fps | 30 | 24/25 | 24/30 | 24 | 30 (60 en UI) |
| Ease de entrada | `std` / power2.out | `in-hero` largo | power3.out | power4.out (golpes) · `in-hero` | power4.out / expo.out |
| Ease de salida | fundido 0,5 s | fundido 0,8 s | `out` | `out` y corte | `out` 0,2–0,3 s |
| Ease de cámara | `camera` | `camera` 5–8 s | `camera` 3–6 s | expo.inOut, empujes de 3–8 s | power3.inOut 1–2 s |
| Duración media (m) | 0,8 s | 1,2 s | 0,9 s | 0,6 s (golpes) / 2 s (swells) | 0,4 s |
| Distancia típica | 2–4 vh | 0–2 vh (sobre todo opacidad y máscara) | 3–5 vh o trazo de líneas | 5–15 vh con blur | 3–8 vh |
| Stagger por líneas | 0,12 s | 0,2 s | 0,12 s | 0,1 s | 0,06 s |
| Overshoot | 0 % | 0 % | 0–2 % | 0 % en texto | ≤ 5 % (`back.out(1.1)`) |
| Motion blur | No hace falta | No hace falta | En panorámicas | 180° siempre | 180° en golpes y zooms |
| Máx. simultáneos | 2 | 1–2 | 2 | 2 | 3 |
| Hold tras reveal | ≥ 1,5 s | ≥ 2,5 s | ≥ 2 s (precio y specs) | ≥ 2 s (título) | ≥ 0,8 s |
| Ocupación máx. | 30 % | 20 % | 30 % | 25 % | 35 % |
| Transiciones | Corte y disolvencia de 12–18 f | Corte y fundido a negro de 18–30 f | Corte en beat y wipe por arista real | Corte a negro, flash ≤ 3/s, ≤ 2 shaders | 90 % cortes, match cuts, ≤ 1 shader cada 20 s |
| Textura | Ninguna o grano del plano | Grano fino de 35 mm | Grano sutil | Grano, halation y letterbox 2.39 | Grano del plano |
| Glow, leak y CA | Prohibidos | 1 leak real como máximo | Sol real; CA 0 | Halation en luces; CA ≤ 1,5 px en bordes | CA solo en golpes (≤ 6 f) |
| Texto en movimiento | Línea que sube 2 vh + opacidad | Opacidad + tracking que se cierra | Máscara de línea y cotas que se dibujan | Tracking in + escala 100→106 % en todo el hold | Máscara de línea rápida y palabra clave con retraso |
| Captions | Frases en sentence case, sin pop | Mínimos; mejor sin captions quemados | Frases | Frases, pocas | 2–4 palabras, una clave resaltada, sin rebote, sin emojis (o como mucho 1 cada 15 s) |
| Sincronía musical | Frases, no beats | Silencios y cadencias | Downbeats de compás | Transientes de percusión | Beats y acentos (≤ 70 % de eventos en beat) |
| Prohibiciones | Glitch, rebote, flares, neón, shake | Partículas, overshoot, whoosh, emojis | Ojo de pez, script, sombras pesadas | Morphs líquidos, emojis | Bounce en captions, zoom en cada frase |

### 6.3 Reglas de elección

1. **Por nicho, por defecto:**
   - Clínica médica → Clínico-sereno.
   - Clínica estética → Clínico-sereno, con acentos de Lujo-editorial (tipografía y holds).
   - Inmobiliario de lujo → Arquitectónico + Lujo-editorial.
   - Promo cinematográfica → Cine-épico.
   - Marca premium en redes → Social-enérgico-premium.
2. **El brief de marca manda sobre el nicho:** si la marca ya tiene manual de motion, sus tokens reemplazan a los nuestros.
3. **Plataforma:** 9:16 social ×0,8 en duraciones · YouTube ×1,0 · cine o evento ×1,2. Los holds nunca bajan del mínimo de lectura.
4. **Música:** con BPM b, un beat dura 60/b s. En personalidades calmadas, las entradas duran 1–2 beats; en energéticas, ½ beat. Los reveals clave *terminan* en el downbeat.
5. **Mezcla de personalidades:** como máximo 2, con una dominante (≥ 70 % de los tweens) y la otra reservada para 1–3 "momentos expresivos" (el principio productive/expressive de Carbon).
6. **Consistencia:** los tokens se fijan en `MOTION.md` del proyecto y no cambian entre escenas. Si una escena necesita otro, se justifica por escrito.

### Cómo lo aplica nuestro agente (§6)

```js
// Carga de personalidad → tokens efectivos
const PERSONALIDADES = {
  "clinico-sereno":  { k: 1.2, over: 0,    hold: 1.5, maxConc: 2, eases: ["std", "in", "camera"] },
  "lujo-editorial":  { k: 1.5, over: 0,    hold: 2.5, maxConc: 2, eases: ["in-hero", "camera"] },
  "arquitectonico":  { k: 1.1, over: 0.02, hold: 2.0, maxConc: 2, eases: ["in", "in-hero", "camera"] },
  "cine-epico":      { k: 1.0, over: 0,    hold: 2.0, maxConc: 2, eases: ["in-hero", "out", "camera"] },
  "social-premium":  { k: 0.8, over: 0.05, hold: 0.8, maxConc: 3, eases: ["in-hero", "in", "out"] }
};
const P = PERSONALIDADES[window.__MOTION_PERSONALITY], T = { S: dur(0.5, 5, P.k), M: dur(0.7, 5, P.k),
  L: dur(1.0, 10, P.k), HOLD: P.hold };
```

---

## 7. QA "¿Se ve IA?": checklist medible

### 7.1 Chequeos automáticos (sobre el timeline y el render)

| # | Chequeo | Umbral de fallo | Fuente del umbral |
|---|---|---|---|
| Q1 | Pareja (ease, duración) dominante | > 50 % de los tweens | [CRITERIO] |
| Q2 | Eases fuera del set de tokens de la marca | > 0 | [CRITERIO] |
| Q3 | Familias de ease distintas en la pieza | < 2 o > 5 | [CRITERIO]. La guía de HyperFrames pide ≥ 3 por escena; nosotros exigimos ≥ 2 **dentro de los tokens** |
| Q4 | Ease lineal en tweens de posición, escala u opacidad de entrada o salida | > 0 | [CRITERIO] |
| Q5 | Ease por defecto implícito (`power1.out` sin declarar) | > 0 | [VERIFICADO: es el default de GSAP] |
| Q6 | Inicios en ±1 f entre elementos de roles distintos | > 3 | [CRITERIO] |
| Q7 | Heroes animando a la vez | > 1 | [CRITERIO] |
| Q8 | Elementos animando a la vez (un grupo con stagger cuenta como 1) | > `maxConc` | Personalidad |
| Q9 | Hold tras un reveal clave | < max(`hold_min`, 2 × lectura) | [VERIFICADO — "read twice" a 200 wpm: https://www.ssw.com.au/rules/post-production-do-you-give-enough-time-to-read-texts-in-your-videos] |
| Q10 | Velocidad de lectura de títulos diseñados | > 13 caracteres/s en quietud | [VERIFICADO — https://legibility.info/rules-for-text-in-videos] |
| Q11 | Velocidad de captions | > 17 cps; duración < 5/6 s (20 f @24) o > 7 s | [VERIFICADO — Netflix, español LatAm y España 17 cps: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217349997-Spanish-Latin-America-Spain-Timed-Text-Style-Guide; mín./máx.: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements] |
| Q12 | Tamaño de texto de cuerpo a 1080p | < 40 px (títulos ≥ 1,5× el cuerpo) | [VERIFICADO — legibility.info] |
| Q13 | Overshoot medido | > techo de la personalidad | §2.3 |
| Q14 | Cortes secos | < 85–90 % | [VERIFICADO — la guía de HyperFrames dice ~95 %] |
| Q15 | Transiciones shader | > 3 por pieza, o la misma más de 2 veces seguidas | [VERIFICADO — HyperFrames: 2–3] |
| Q16 | Flashes | > 3 en cualquier segundo | [VERIFICADO — WCAG 2.3.1] |
| Q17 | Área con glow | > 5 % del cuadro, o glow sobre texto de cuerpo | [CRITERIO] |
| Q18 | Área en tonos 230–290° con saturación > 70 % | > 3 % (salvo que sea el color de marca) | [CRITERIO] |
| Q19 | Ocupación de texto y gráficos | > ocupación máx. de la personalidad | [CRITERIO] |
| Q20 | Escenas con el bloque centrado en ambos ejes | > 40 % (excepción: simetría editorial declarada) | [CRITERIO] |
| Q21 | Alineación a la retícula (anclas en ≤ 3 ejes verticales por escena) | < 90 % de los elementos | [CRITERIO] |
| Q22 | Velocidad sin blur | > 8 % del ancho por frame | [CRITERIO] |
| Q23 | Loops visibles | Ciclo < 4 s en un elemento de primer plano | [CRITERIO] |
| Q24 | Yoyo o pulso sin cambio de estado | Período < 3 s | [CRITERIO] |
| Q25 | Partículas | > 60, o emisión radial | [CRITERIO] |
| Q26 | Emojis | > 0 en Clínico, Lujo o Cine; > 1 cada 15 s en Social | [CRITERIO] |
| Q27 | Grano | Presente en el plano y ausente en el gráfico | [CRITERIO] |
| Q28 | Negros y blancos del gráfico sobre el plano | Fuera del p2–p98 del plano ±5 % | [CRITERIO] |
| Q29 | Tiempos fuera de la rejilla de frames | > 0 | [VERIFICADO — regla del kit] |
| Q30 | Determinismo | `Math.random`, `Date.now`, `repeat:-1` o `from:"random"` > 0; dos renders con hash distinto | [VERIFICADO — guía de HyperFrames] |
| Q31 | Eventos exactamente en beat | > 70 % (sensación de metrónomo) | [CRITERIO] |
| Q32 | Final | Último evento a menos de 1 s del final o sin hold del cierre ≥ 2 s | [CRITERIO] |
| Q33 | Tweens sin `data-motion-reason` en el target | > 0 | [CRITERIO] |

### 7.2 Auditor del timeline (se ejecuta en la página headless antes del render)

```js
function auditarMotion(tl, { fps = 30, tokens, P }) {
  const tw = tl.getChildren(true, true, false), sig = {}, ev = [], fails = [];
  const gstart = t => { let s = t.startTime(), p = t.parent; while (p && p !== tl) { s += p.startTime(); p = p.parent; } return s; };
  tw.forEach(t => {
    const e = typeof t.vars.ease === "string" ? t.vars.ease : (t.vars.ease ? "fn" : "DEFAULT");
    const k = `${e}|${t.duration().toFixed(3)}`; sig[k] = (sig[k] || 0) + 1;
    const el = t.targets()[0], role = el?.dataset?.motionRole || "?";
    if (e === "DEFAULT") fails.push(["Q5", k]);
    if (/none|linear/.test(e) && ("x" in t.vars || "y" in t.vars || "scale" in t.vars || "autoAlpha" in t.vars)) fails.push(["Q4", k]);
    if (e !== "fn" && !tokens.includes(e) && e !== "DEFAULT") fails.push(["Q2", e]);
    if (t.vars.repeat === -1 || (t.vars.stagger && t.vars.stagger.from === "random")) fails.push(["Q30", k]);
    if (el && el.dataset && !el.dataset.motionReason) fails.push(["Q33", el.id || el.className]);
    const s = gstart(t);
    if (Math.abs(s * fps - Math.round(s * fps)) > 1e-3) fails.push(["Q29", s]);
    ev.push({ s, e: s + t.totalDuration(), role });
  });
  const top = Math.max(...Object.values(sig)) / tw.length; if (top > 0.5) fails.push(["Q1", top]);
  const end = tl.duration();
  for (let fr = 0; fr < end * fps; fr++) {                                   // concurrencia por frame
    const t = fr / fps, act = ev.filter(v => v.s <= t && v.e > t);
    if (act.filter(v => v.role === "hero").length > 1) { fails.push(["Q7", t]); break; }
    if (act.length > P.maxConc + 2) { fails.push(["Q8", t]); break; }      // +2 de tolerancia: detalles y fondo
    const st = ev.filter(v => Math.abs(v.s - t) < 1 / fps), roles = new Set(st.map(v => v.role));
    if (st.length > 3 && roles.size > 1) { fails.push(["Q6", t]); break; }
  }
  return { ok: fails.length === 0, fails, dominante: top };
}
```

### 7.3 Revisión visual (el humano, o un revisor con contexto limpio)

1. **Contact sheet** con un frame cada 12. Cada frame congelado debe parecer un *style frame* terminado: composición, jerarquía y espacio.
2. **Prueba de congelado aleatorio:** 10 frames elegidos con una semilla fija. Si alguno es "feo" (elementos a medio camino ilegibles o solapes), se corrige.
3. **Tiras de 3–5 frames en cada transición**, contiguos y leídos uno a uno (práctica del kit).
4. **Ver al 50 % de velocidad:** las curvas genéricas y los inicios simultáneos saltan a la vista.
5. **Ver en silencio:** ¿se entiende la jerarquía sin audio? Y al revés, ¿los aterrizajes caen en los acentos?
6. **Squint test:** con los ojos entrecerrados, ¿hay una sola mancha dominante por momento?
7. **Prueba del "¿quién decidió esto?":** para cada efecto, ¿hay una razón escrita en el storyboard? Si no la hay, se elimina.
8. **Comparación A/B contra la referencia de personalidad** declarada en `DESIGN.md`.

### Cómo lo aplica nuestro agente (§7)

- **Gate 1 (código):** `auditarMotion` + linter de patrones IA-xx. Si falla, se corrige antes de renderizar.
- **Gate 2 (render):** métricas de imagen sobre el MP4 (flashes, área de glow y saturación en tonos 230–290°, ocupación, grano, niveles, velocidad sin blur) calculadas con ffmpeg y el análisis de frames del agente de calidad.
- **Gate 3 (humano o revisor independiente):** §7.3. **El silencio no es aprobación.**
- **Informe `VERIFY-MOTION.md`:** puntuación por chequeo, capturas de los fallos y hash del render.

---

## Fuentes principales

- Disney, 12 principios: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
- UX in Motion (Willenskomer): https://medium.com/ux-in-motion/creating-usability-with-motion-the-ux-in-motion-manifesto-a87a4584ddc · https://ixd.prattsi.org/2017/04/creating-usability-with-motion-the-ux-in-motion-manifest/
- School of Motion: https://schoolofmotion.com/blog/things-motion-designers-need-to-stop-doing · https://schoolofmotion.com/blog/graph-editor-after-effects · https://schoolofmotion.com/blog/how-to-simulate-camera-shake-adobe-after-effects
- Easy Ease e influencia en AE: https://vdci.edu/learn/after-effects/mastering-motion-animations · https://www.richardharrington.com/blog/2025/11/11/its-ease-y-in-adobe-after-effects
- GSAP: https://gsap.com/docs/v3/Eases/ · https://gsap.com/docs/v3/Staggers/ · https://gsap.com/docs/v3/Plugins/SplitText/ · https://gsap.com/docs/v3/Plugins/DrawSVGPlugin/ · https://gsap.com/docs/v3/Eases/CustomWiggle · licencia gratuita: https://css-tricks.com/gsap-is-now-completely-free-even-for-commercial-use/
- easings.net (valores): https://raw.githubusercontent.com/ai/easings.net/master/src/easings.yml
- Material 3 (tokens): https://m3.material.io/styles/motion/easing-and-duration/tokens-specs (réplica: https://github.com/aldefy/compose-skill/blob/master/skills/compose-expert/references/material3-motion.md) · Material 1: https://m1.material.io/motion/duration-easing.html
- IBM Carbon: https://v10.carbondesignsystem.com/guidelines/motion/overview/
- Apple HIG Motion: https://developer.apple.com/design/human-interface-guidelines/motion
- NN/g, duración de animación: https://www.nngroup.com/articles/animation-duration/
- Vercel Web Interface Guidelines: https://vercel.com/design/guidelines
- HyperFrames: https://github.com/heygen-com/hyperframes/blob/main/docs/guides/claude-design-hyperframes.md · https://hyperframes.heygen.com/packages/shader-transitions
- Motion blur y obturador: https://www.provideocoalition.com/tip_create_cinematic_motion_blur_in_after_effects_and_in_life/ · https://creativecow.net/forums/thread/motion-blur-shutter-angle-phase/
- ffmpeg tmix: https://ffmpeg.org/ffmpeg-filters.html#tmix
- MDN feTurbulence: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTurbulence
- Slop IA: https://impeccable.style/slop/ · https://www.925studios.co/blog/ai-slop-design-tells
- Video IA: https://digitalsynopsis.com/tools/ai-videos-look-fake-how-to-fix/ · https://picto.video/en/learn/temporal-consistency/
- Tendencias 2026: https://elements.envato.com/learn/motion-design-trends
- Lujo y marca "cara": https://olafmotion.com/tutorials/how-to-create-expensive-brand-animations/ · https://dirtylinestudio.com/luxury-brand-typography/
- Inmobiliario: https://www.studiobinder.com/blog/real-estate-video-production/
- Salud: https://www.better.care/blog-en/using-animation-and-motion-to-improve-usability-and-user-experience-in-healthcare-applications/ · https://wings.design/insights/animating-trust-why-financial-tech-and-healthcare-brands-need-motion-design
- Títulos: https://en.wikiquote.org/wiki/Saul_Bass · https://www.thunderchunky.co.uk/articles/talking-title-sequences-with-the-master-kyle-cooper/ · https://www.artofthetitle.com/title/true-detective/ · https://www.studiodaily.com/2014/03/elastic-director-patrick-clair-on-true-detectives-title-sequence/
- Estudios: https://www.commarts.com/features/manvsmachine · https://www.ordinaryfolk.co/about
- Stripe, Linear y Vercel: https://mantlr.com/blog/stripe-linear-vercel-premium-ui
- Screen Studio (descripciones de terceros): https://www.screenify.studio/blog/2026-04-20-smooth-cursor-recording · https://www.datastudios.org/post/screen-studio-auto-zoom-mechanism-mac-only-limits-and-pricing-explained
- Lectura y subtítulos: https://partnerhelp.netflixstudios.com/hc/en-us/articles/217349997-Spanish-Latin-America-Spain-Timed-Text-Style-Guide · https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements · https://legibility.info/rules-for-text-in-videos · https://www.ssw.com.au/rules/post-production-do-you-give-enough-time-to-read-texts-in-your-videos
- Flashes: https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html

## Pendientes de validar en nuestro motor

1. Si HyperFrames acepta `--fps` de más de 60 para el motion blur por subframes (opción A de §3.5). Si no, probar la variante con N renders desplazados y `mix`.
2. Si `onUpdate` se dispara en el seek de HyperFrames en todos los casos, incluido el scrubbing hacia atrás. Afecta a los contadores.
3. Si `CustomWiggle type:"random"` es estable entre workers. Hasta confirmarlo, está prohibido.
4. El coste de render de los filtros SVG (`feTurbulence`, `feGaussianBlur` direccional) a 1080p y 4K en Chrome headless.
5. El conflicto con la guía de HyperFrames: su regla "todo elemento debe seguir moviéndose" y los ejemplos `back.out(1.6)` y "glow pulse" se **sustituyen** en nuestro sistema por el drift ≤ 2 % en ≥ 4 s, overshoot ≤ 5 % y cero pulsos (ver IA-05 e IA-07).

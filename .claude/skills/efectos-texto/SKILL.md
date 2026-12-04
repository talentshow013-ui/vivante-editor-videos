---
name: efectos-texto
description: Cómo se MUEVE y cómo SE VE el texto en los reels de Juan (motion_kit) — de dónde llega cada palabra o frase, qué hace mientras vive, por dónde se va y con qué acabado (vidrio, brillo, metal, foto dentro de la letra). Trae la regla central (todo texto llega y se va con viaje y estela, nunca aparece ni se funde en el sitio), el menú de entradas, salidas, letra por letra, vidas, acabados y piezas compuestas (par que vuela, cifra que cae, palabra ventana, texto en el piso) y la librería de efectos medidos de sus referencias con la prueba REF contra NUESTRO. Usar al animar o revisar cualquier texto en pantalla, al pedir «el efecto de tal video» o un código («DgP3·C01»), al agregar un video a la librería, y cuando Juan diga «cómo salen», «cómo llegan», «que vengan de lado», «que salten», «el brillo», «la letra cristalina», «no veo ninguna animación», «muy suave» o «¿aplicaste la skill que compramos?».
---

# efectos-texto: cómo llega, vive, se va y se ve el texto

## 1. Qué manda esta skill
- **El MOVIMIENTO del texto:** de dónde llega, qué hace mientras vive, por dónde se va, letra por letra, relevos y piezas compuestas.
- **Su ACABADO** (vidrio, brillo, metal, foto dentro de la letra, contorno) **y la LIBRERÍA** de efectos medidos de las referencias (`biblioteca/`), con su prueba REF contra NUESTRO.
- **El código es la verdad.** Todo sale de `animaTexto(g, t, o)` y de las piezas de `~/EditorVideosPro/herramientas/motion_kit/componentes/`. Si esta skill y el código no coinciden, gana el código y se corrige la skill.

**No manda** (ve a la skill dueña): qué palabras van, con qué letra, tamaño y color, dónde y en qué momento → `subtitulos` · objetos, tarjetas, íconos, vidrio de tarjetas, fotos, planos e imágenes IA → `motion-graficos` · zooms, transiciones entre tomas, destellos, luz y color → `camara-after-effects` · qué sonido lleva cada efecto → `sonido` · el proceso y la ficha de cada cliente → `motion-pro`.

## 2. Reglas que no se discuten
1. **Todo texto LLEGA y SE VA con viaje y estela de velocidad** (30-nov, regla «Text motion» de la skill comprada; Juan: «son los efectos, o sea cómo salen y aparecen los subtítulos»). Nunca aparece en el sitio («pop-up: barato») ni se va con un fundido. La v5 del segundo video tenía 9 fundidos y 4 pop-ups, y él lo leyó como «no veo ninguna animación».
2. **Se alternan los lados** (30-nov): izquierda, luego derecha, luego arriba. «Se vuelve como interactivo el video». No todo centrado ni todo por el mismo lado.
3. **«Efectos» = movimiento** (30-nov): de dónde sale la letra, qué tan rápido, si hace zoom. Al proponer o revisar un efecto se habla de eso, no del color.
4. **La skill comprada se aplica LITERAL** (30-nov: «pagué 70.000 y no veo aplicado nada»): sus números y su look. Solo cambian la letra y el color del cliente; nunca se «mejora». Su motor no se ejecuta (ADR-0014). Ver (documento del paquete comprado: no viene).
5. **Un video aprobado manda sobre un estudio.** En la constructora se parte del sistema de la V8 de Torre 3 y no se cambia un estándar aprobado sin preguntar (30-nov: «ya me cansé»). Ojo: la V8 se aprobó ANTES de la regla 1 y usa 12 `persiana` y 5 `kicker`. De ella se copia la composición; las entradas y salidas siguen la regla 1.
6. **Nada quieto más de ~1 s** (30-nov, nota de la v5: 3 s sin movimiento). Si un texto vive más, algo se mueve dentro.
7. **Vidrio líquido transparente tipo iPhone, sí** (28-nov: «se ve más imponente»). **Letras infladas, tipo sticker o de metal dorado, no** (la inflada se rechazó dos veces en Iteria).
8. **No repetir** (25-nov y 30-nov): 1–2 momentos que rompan por video, pedidos por SU guion. Los efectos son ideas, no plantilla.
9. **La librería es solo de EFECTOS** (30-nov). De una referencia nunca se copia la letra ni la paleta.
10. **Leyes del estudio a 30 cps que siguen vigentes** (28-nov, 40 refs): las palabras enteras frenan sin rebote y lo que salta son las letras sueltas · primero llega la forma y la luz 4–12 cuadros después · cada texto lleva una sola dirección · una sola salida explosiva por video · un solo acabado por pantalla.
11. **Antes de entregar** (30-nov): tira a 30 cps de cada entrada y cada salida. El texto tiene que verse viajando en 2–3 cuadros.

## 3. Cómo se elige el efecto de una frase
1. Lee la ficha del cliente en `motion-pro`. La composición (qué palabra es grande, dónde va) ya viene de `subtitulos`.
2. Por cada texto decide cuatro cosas, en este orden: **de dónde llega → qué hace mientras vive → por dónde se va → acabado** (casi siempre, ninguno).
3. Escoge la llegada por el tipo de frase (sale de las fichas de la librería y del segundo video de SL):

| Frase | Llegada → salida |
|---|---|
| Línea fina o kicker | `estelaIzq` / `estelaDer` → `dgp3Tijera` |
| Fina + gruesa con remate | `parGlow` (trae su salida y su brillo) |
| Nombre de lugar o proyecto | `dgp3Tren` / `dgp3TrenDer` → `dgp3Tijera` |
| Titular, palabra que vende | `dgnkBarrido` → `dgnkFuera` |
| Palabra de impacto | `dsbGolpe` → `dsbEsquirlas` (una vez por video) |
| Cifra | `ddhCamara`, o `cifraImponente` si es LA cifra |
| Énfasis o CTA que salta | `saltarin` |
| Emoción | `sube`, desde detrás de la cabeza → `sube` |
| 2–4 palabras grandes seguidas | `pilaPegada` con `dgp3Estiron` o `dgp3Tren` por línea |

4. Mira el texto anterior y **cambia de lado**. El que entra por la izquierda sale por la derecha; dos líneas salen en tijera.
5. Si vive más de 1 s, ponle vida (`deriva` con `dir`, `respira` o un brillo).
6. Marca los 1–2 momentos que rompen (una pieza compuesta) y propónselos a Juan antes de construir. Lista antes las piezas firma de los últimos 2–3 videos del cliente para no repetirlas.
7. Escribe SIEMPRE `entrada` y `salida` con su nombre: los valores por defecto son quietos (ver Trampas).
8. Prueba: `renderizar.py prueba` en los cuadros de la llegada y de la salida, y tira a 30 cps. Si la pieza viene de la librería, compárala con `comparar.py`.

## 4. Menú
c = cuadro a 30 cps · % = del cuadro de 1080×1920 · ✓ = validada REF contra NUESTRO. Todos los números están en `referencias/entradas_salidas.md`.

**Entradas CON VIAJE** (mueven más del 5 % de la pantalla, o llegan desde la cámara con escala ≥ 1,5):

| Clave | Qué hace | De dónde viene | Cuándo |
|---|---|---|---|
| `dgp3Tren` · `dgp3TrenDer` | de lado 40 % y sube 9 %, frena ×0,78 por c, estela 170 → 0 | DgP3·C01 ✓ | nombre de lugar, gancho |
| `dgnkBarrido` | x −35/−12/−3/0 % en 4 c, estela 90 → 0 | DgNK·C01 ✓ | titular, palabra que vende |
| `estelaIzq` · `estelaDer` | 20 % desde su lado en 6 c, estela 35 → 0 | refs 29-nov | línea fina, kicker |
| `ddgDesliza` · `desdeBorde` | −60 % → 0 en 5 c con estela (`desdeBorde` pasa de `colIni` a su color) | DdGs·C07 · refs 29-nov | nombre del proyecto, palabra de color |
| `ddhBarridoLento` · `dsbMarquesina` | barrido lento de 45 % en 15 c · desde la derecha 27 % y deriva | DdHg·C07 · DeSBB·C03 | CTA final · letrero del gancho |
| `sube` · `subeKicker` | sube 11,6 % en 12 c · 14 % en 6 c | estudio 28-nov · DdGs·C01 | emoción, desde detrás de la cabeza |
| `dgp3Estiron` | sube 13,5 %, cuadro 0 estirado ×1,57, sin fundido | DgP3·C02 ✓ | pila golpe a golpe |
| `dfiHalo` · `dfiBandera` | sube 8,2 % estirada, con halo que se apaga · rota 15° → 0 y sube 12 % | DfIP1·C02 · C03 | palabra de decisión · cierre |
| `volteo` | giro en X 80 → 0° y sube 11 %, 2 copias de estela | estudio 28-nov | palabra que sale de la persona |
| `dsbGolpe` | desde la cámara 1,6 → 1 en 5 c, cuadro 0 roto en franjas | DeSBB·C05 ✓ | palabra de impacto |
| `ddhCamara` | escala 6 → 1,6 acelerando y corte a 1 con destello; arranca 13 c antes | DdHg·C03 | cifras |
| `cae` · `lente` | escala 2,3 → 1 en 15 c · 5 → 1 en 10 c | estudio 28-nov · refs 29-nov | gancho en el cuadro 0 |

- Con viaje también, en la referencia: `dgnkFranjasEntra`, `dgnkSubeEco`, `ddhP1`, `dwzDesliza`, `dfiDiagonal`, `dwzDesdeIzq`, `ddgGigante`, `ddhCrece`.
- `barrido`, `golpe`, `desdeCamara`, `franjas` y `esquirlas` son los mismos efectos con su nombre viejo (la librería los reusa). `tren` y `tijera` SÍ son versiones viejas con otros números: usa `dgp3Tren` y `dgp3Tijera`.

**Entradas y salidas QUIETAS: prohibidas en la constructora.** Aparecen o se apagan en el sitio.
- **Las 8 que la guardia rechaza:** entradas `enfoqueSitio`, `enfoqueCorto`, `kicker`, `seco` · salidas `fundido`, `persiana`, `dgp3Fundido`, `desenfoque`.
- **Quietas por la misma medida, que la guardia NO ve:** entradas `enfoque`, `aparece`, `apila`, `golpeCerca`, `entinta`, `cierra`, `destello`, `estrobo`, `neon`, `lineaLuz`, `revelaArriba`, `dklRespira`, `dceMetal`, `dceBaja`, `ddgEnfoca`, `dwzTine` y otras de la librería · salidas `baja`, `eco`, `evapora`, `deshace`, `caeApaga`, `relevo`, `estroboSale`, `apaga4`, `dklParpadeo`, `dgnkDisuelve`, `dgp3Estrobo`.
- **Quietas por el criterio, con otro movimiento** (crecen, giran o se estiran en el sitio): `desdeFondo`, `delRegalo`, `dgp3ZoomPop`, `dgnkEscala`, `dfiPuerta`, `dsbGiroY`, `dgp3Evapora`, `dfiDerrite`. No están aprobadas como llegada: deciden la tira a 30 cps y Juan.
- `corte` no es una salida: es el texto que se queda hasta el cambio de toma.
- Fuera de la constructora, lo que cada cliente ya tiene aprobado está en su ficha (`motion-pro`).

**Salidas CON VIAJE:**

| Clave | Qué hace | De dónde viene | Cuándo |
|---|---|---|---|
| `dgp3Tijera` + `lado` | cada línea sale a su lado hasta 80 % en 8 c, estela creciente, sin fundido | DgP3·C10 ✓ | bloque de 2 líneas |
| `dgnkFuera` | +3/+18/+40/+72/+105 % rompiéndose en franjas, 5 c | DgNK·C10 | fin de un titular |
| `dgnkFranjas` | se rompe en franjas y se va hasta 60 %, 5 c | DgNK·C03 | relevo en el mismo sitio, con `dgnkFranjasEntra` |
| `dfiTajadas` | tajadas corridas 40 % a la derecha, estela 40, 6 c | DfIP1·C04 | fin de bloque |
| `dsbEsquirlas` | 8 fragmentos que vuelan girando, 6 c | DeSBB·C07 ✓ | la única explosiva del video |
| `estelaSale` + `lado` | hasta 42 % con estela 4 → 30, 7 c | refs 29-nov | espejo de `estelaIzq` y `estelaDer` |
| `sigue` · `sube` · `hunde` | de largo en su dirección · sigue subiendo 10 % · cae 16 % detrás de la persona | estudio 28-nov · refs 29-nov | después de un tren, un barrido o un `sube` |
| `dwzGiro` | gira ~70° en Y y se va 10 % a la izquierda, 4 c | DewT·C01 ✓ | cerrar un consejo |
| `dfiTorsion` | se tuerce 8° y cae 4,5 % en diagonal, desenfoque 30, 3 c | DfIP1·C10 | viaje corto; salida del gancho |

**Por letra** (`entrada`). Se arman en el sitio; de estas, solo `saltarin` está en la lista de llegadas válidas del 30-nov:

| Clave | Qué hace | De dónde viene | Cuándo |
|---|---|---|---|
| `saltarin` | cada letra cae 0,55 em, se aplasta y rebota; una cada 1,2 c | V8 (Juan: «tipo saltarín, ta-ta-ta») | énfasis; va con su sonido |
| `salto` | alto 1,30 → 0,75 → 1; una cada 2 c | Dfmt·C06 | CTA |
| `df5Letra` | letra a letra con estela 25 → 0; una cada 2,5 c | Df-5·C01 ✓ | nombre propio |
| `ensambla` · `brota` | suben 0,3 em · crecen desde la base | estudio 28-nov | palabra que se arma |
| `ddhTeclea` · `teclea` | 2 letras por c · 1 letra por c | DdHg·C04 · estudio 28-nov | conector antes de la cifra |
| `decodifica` · `parpadeo` | letras al azar que se fijan · parpadeo por letra | estudio 28-nov · refs 29-nov | datos, «automático» |

**PALABRA POR PALABRA (por defecto en los subtítulos, abogado 2-dic: «ya se ve como si se estuviera escribiendo… que salga palabra por palabra»):**
- Pieza: `lxPalabras(g, t, {x, y, alin, ancho, fs, fam, ent, t1, sal, palabras: [{txt, t: T(i) − 0,03, fam, fs, estilo, salto}]})` en `recetas_lujo.js`.
- **Cambio de subtítulo (2-dic noche):** el que sale usa `sal: "relevo"` (sube 0,45 em y se va en 5 c, toda la línea junta) con `t1` = siguiente − 0,24 s. Con `abre` las letras de cada palabra se juntaban («queactuócon») y con `mascara` la salida todavía se veía cuando entraba la siguiente.
- Cada palabra entra ENTERA con una de estas entradas:
  - `pop`: crece de 0,6 a 1,07 y se asienta en 8 cuadros;
  - `golpe`: llega desde la cámara, de 1,75 a 1 en 6 cuadros (para la palabra en oro);
  - `sube`, `cae` y `mascara`: la palabra entera;
  - `lado`: desliza con estela.
- La línea que no cabe se encoge hasta el ancho; nunca se corta ni se monta (base a base ≥ 0,9). Los saltos de línea los pone uno (`salto: true`).
- Se alterna la entrada por escena.

**Por letra, ENTRADA y SALIDA** (`lxTexto` / `lxBloque` en `recetas_lujo.js`, la joyería v2, 1-dic: «esos efectos de salida de letras son muy básicos»). Entradas `mascara`, `sube`, `tracking`, `flip`, `tren`, `cae` · salidas `vuela`, `abre`, `flip`, `corte`, `lado`, `mascara`, `cae`, `polvo` (una vez por video). Todas viajan; detalle y trampas en la skill `joyeria` (§4 y §12).

**Vida** (`vida`, una por texto):

| Clave | Qué hace | Cuándo |
|---|---|---|
| `deriva` (por defecto) | 1,6 px por c de lado y 1,5 en vertical, hacia donde entró | casi siempre |
| `respira` | crece 1,2 % por segundo | entradas sin dirección (golpe, cifra) |
| `quieta` | nada | vive menos de 1 s, o la persona camina hacia la cámara |
| `bailan` · `dsbOndea` | por letra: cambian de alto cada 2 c · ondean como bandera | palabra grande que se queda |
| `pops: [t…]` | pop de 1,06 en 4 c cuando entra otra pieza | bloques que se arman por partes |
| `enPlano(g, fn)` | el texto vive en la toma: el zoom de cámara lo agranda o se lo lleva | texto con zoom de cámara |

**Acabados** (uno solo por pantalla; el resto, blanco plano). Opciones en `referencias/acabados.md`:

| Acabado | Cómo es | Cuándo |
|---|---|---|
| `acabado: {tipo: "vidrio"}` | letra cristalina: refracta lo que ya está pintado detrás, con cantos de luz | palabra gancho o concepto; el favorito de Juan |
| `letrasVidrio` | letras gigantes de vidrio, una palabra por línea; se materializan en el sitio | Iteria (VIDEO 12 v3); en SL choca con la regla 1 |
| `{tipo: "foto", img}` · `{tipo: "degradado", c}` · `{tipo: "contorno"}` | la escena dentro de la letra · 2 tonos del mismo color · letra hueca | sobre dron · clave detrás del pelo · voz de apoyo |
| `{tipo: "metal", stops}` | `DCE_METAL_ROJO`, `DCE_METAL_BLANCO` | solo con el OK de Juan; dorado no |
| `brilloTexto` · vidas `barre`, `lengueta` | banda blanca que cruza la palabra después de aterrizar | cada par Glow; fuera de Glow, poco |
| `colIni` · vidas `ola`, `dklPulso`, `dwzBrillo` con `acento` · `dfiRellena` | el color llega después de la forma, o recorre la palabra | cifra o palabra que hay que mirar |
| `glowCol` con vidas `late`, `dsbParpadeo` | resplandor del color de la letra; solo se enciende con esas vidas o con `dfiHalo` | solo sobre fondo oscuro |
| `dsb3D` | extrusión con brillo líquido | rechazada en Iteria; en SL solo probada en copia |

**Compuestas** (firmas y valores por defecto en `referencias/compuestas.md`):

| Pieza | Qué hace | De dónde viene | Cuándo |
|---|---|---|---|
| `parGlow` | fina + gruesa vuelan JUNTAS desde la derecha (0,30 s), salen por la izquierda (0,24 s); brillo al aterrizar | skill comprada, E1 | frase con remate |
| `palabraGlow` | una palabra con el look Glow; `ent`: izq, der, halo, golpe · `sal`: izq, der | skill comprada + DfIP1·C02 + DeSBB·C05 | composiciones a mano; alternar lados |
| `cifraImponente` · `contadorDetras` | la cifra cae 35 % del alto acelerando, aplasta, rebota y deja una onda · la cifra CUENTA hacia arriba detrás de la cabeza | segundo video SL · DdcobPXoVMY (lote 3) | LA cifra del video · cifra que crece |
| `palabraVentana` | letras que son ventana a la toma siguiente; la cámara entra por una letra | segundo video SL v3 | cambio de capítulo |
| `textoSuelo` · `letras3D` | el texto se acuesta sobre el terreno, en perspectiva y con relieve · letras 3D de piedra DENTRO de la toma, que llegan volando de lado | DfIP1·C09 · Dfzlf6PudPi (lote 3) | lote, obra (sobre foto fija) · nombre del lugar sobre la toma |
| `pilaPegada` | 2–4 líneas montadas 30 %, unas detrás y otras delante de la persona | DgP3·C16 ✓ | palabras grandes seguidas (la composición es de `subtitulos`) |
| `dgp3Bloque` · `ddhCascada` · `dwzEscalera` | 2 líneas en tren con tijera · 3 pisos en cascada · escalera en zigzag | DgP3·C01 ✓ · DdHg·C01 ✓ · DewT·C01 ✓ | nombre de lugar · gancho de 3 palabras · frase-consejo (entra quieta: no en SL) |
| `cintaLateral` · `relevoLetras` | cada palabra entra por un lado y sale por el otro · relevo letra a letra | refs 29-nov | lista en el mismo sitio |
| `dfmCaeMuta` · `dfmDesarma` | cae por una curva cambiando de letra · se desarma y cae | Dfmt·C03 ✓ · C07 | LA palabra del video · cuando se rompe la idea |

**Llevan sonido** (cuál y en qué cuadro, en `sonido`): tren, barrido, golpe, cifra desde la cámara, saltarín, par Glow y su brillo, franjas, tajadas, esquirlas y estrobo.

## 5. La librería (`biblioteca/`)
11 videos de referencia y 122 códigos. Cada video tiene su ficha (`biblioteca/videos/<id>/FICHA.md`), una foto por código (`img/Cxx.jpg`) y su código en `componentes/biblioteca/<id>.js`, que `ensamblar.py` carga solo.

**Para usarla:**
1. Abre `biblioteca/biblioteca.html` y escoge por FRASE el código que pide. Se pide así: «DgP3·C01 en "zonas sociales"».
2. Lee su fila en la ficha (números, nombre en el motor, sonido) y mira primero cómo LLEGA y cómo SE VA: varios códigos son quietos.
3. Úsalo tal cual. Cambia solo la letra y el color del cliente.

La librería guarda también tarjetas, íconos, fotos y destellos: viven aquí, pero los mandan `motion-graficos` y `camara-after-effects`.

**Para agregar un video** (el método del piloto; pasos completos en `referencias/biblioteca_uso.md`):
1. **Tiras cuadro a cuadro:** tira a 12 cps como índice y lupa a 30 cps solo en los momentos rápidos. Se mide por cuadro: x, y, escala, desenfoque y opacidad.
2. **Código:** un código por efecto distinto. Las entradas llevan el prefijo del video y sus keyframes son los números medidos.
3. **Prueba REF contra NUESTRO:** se aplica en una COPIA temporal de un proyecto real, se sacan 3 cuadros con `renderizar.py prueba` y se montan con `comparar.py` (REF arriba, NUESTRO abajo) hasta que sea igual. Se guarda `img/Cxx_vs.jpg` y se restaura el proyecto.
4. Ficha, página (`pagina.py`) y `scripts/clasifica_viaje.js` para anotar si cada pieza nueva viaja o es quieta. Juan revisa cada lote de 5 videos antes del siguiente.

## 6. Trampas conocidas
- **Los valores por defecto son quietos.** `animaTexto` sin `salida` usa `desenfoque`, y con una `entrada` mal escrita cae en `enfoque` sin avisar. Una `salida` mal escrita rompe el cuadro al llegar `t1`.
- **Qué ve la guardia** (`motion_kit/plantilla/ensamblar.py`, proyectos `sl-`): los 8 nombres quietos escritos en `pintar.js`; cada `kicker`, `grande` y `comp` de un `bloqueEscalera` sin `entrada:`; y cada `animaTexto` sin `entrada:` o con `t1` y sin `salida:` (los valores por defecto son quietos). NO ve los quietos fuera de sus 8 ni lo que hacen `pilaPegada` y las piezas compuestas por dentro: eso lo decide la tira a 30 cps.
- **Piezas compuestas con quietos por dentro.** `bloqueEscalera` entra con `kicker`, `enfoqueSitio` y `enfoqueCorto` y sale con `deshace` · `pilaPegada` entra con `seco` · `relevoLetras` y `fraseReservada` usan `enfoqueSitio`, `aparece` y `persiana` · `palabraGlow` y `letras3D` sin `ent`, y `palabraGlow` y `cifraImponente` sin `sal`, aparecen o se funden en el sitio. Pásales siempre sus entradas y salidas.
- **`deriva` no mueve nada si la entrada no tiene dirección** (`dsbGolpe`, `ddhCamara`, `saltarin`): pásale `dir` o usa `respira`.
- **`parGlow` siempre viene de la derecha y sale por la izquierda** (es su número). Para alternar lados usa `palabraGlow`, el tren o la estela; no le cambies el camino al par.
- **Un destello por texto se multiplica** (6 palabras lavaron el cuadro): va UNA vez por bloque. Y con `dsb3D` solo la cara sale en esquirlas, no las copias de la extrusión.
- **El vidrio refracta lo que YA está pintado:** pinta antes el fondo y una luz, o se ve gris. `getImageData` revienta el render.
- **La palabra grande tiene que caber CON el zoom** que va a tener (cámara × vida), dentro de x 108–972.
- **Render a 60 muestras:** lo que cambia por cuadro (tecleo, estrobo, contador) se calcula con `t` cuantizado al cuadro de 30, o sale doble.
- **Dos versiones del mismo efecto:** gana la de la librería, que está medida y validada (`dgp3Tren` sobre `tren`, `dgp3Tijera` sobre `tijera`, `df5Letra` sobre `estela`).

## 7. Índice de referencias
- `referencias/entradas_salidas.md`: TODAS las entradas, salidas, por letra y vidas, con sus números y su clase.
- (documento del paquete comprado: no viene): la regla de la skill comprada, con los números de su motor y cómo quedó en el nuestro.
- `referencias/compuestas.md` · `referencias/acabados.md` · `referencias/motor.md`: firmas y valores por defecto de cada pieza · vidrio, brillo, metal y qué está rechazado · opciones de `animaTexto` y leyes del estudio.
- `referencias/biblioteca_uso.md` · `referencias/pendiente.md`: usar y ampliar la librería, reparto de códigos entre skills · lo que todavía NO está en el código.
- `scripts/clasifica_viaje.js`: mide el viaje de cada entrada y salida leyendo sus keyframes (no renderiza).
- Ejemplo vigente: `~/EditorVideosPro/cache/sl-segundo/piezas/pintar.js` · aprobado (V8): `~/EditorVideosPro/cache/sl-torre3/piezas/pintar.js`.

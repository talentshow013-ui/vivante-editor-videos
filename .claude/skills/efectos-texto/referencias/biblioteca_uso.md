# La librería de efectos medidos: usarla y ampliarla

## Por qué existe

Juan (30-nov): «¿por qué aprendiste la skill comprada y no de todos los videos que te pasé?». Los estudios viejos eran descripciones sueltas. La skill comprada, en cambio, traía cada efecto con su foto, sus números, su código y su sonido. La librería hace lo mismo con SUS referencias: cada video se vuelve piezas listas, validadas lado a lado contra la referencia. No hay que comprar más skills.

**Para qué sirve y para qué no** (Juan, 30-nov): es solo para EFECTOS, es decir, cómo entra, vive y sale el texto, y su sonido. La letra, el sistema de subtítulos y los colores ya están decididos por cliente. De una referencia nunca se copian la letra ni la paleta.

## Dónde está cada cosa

| Qué | Dónde |
|---|---|
| Página con todos los códigos y sus fotos | `biblioteca/biblioteca.html` |
| Ficha de cada video (look, códigos, sonido, validación, qué no copiar) | `biblioteca/videos/<id>/FICHA.md` |
| Fotos: 3 cuadros de la ref por código · REF arriba y NUESTRO abajo | `biblioteca/videos/<id>/img/Cxx.jpg` · `img/Cxx_vs.jpg` |
| Segundos de cada código | `biblioteca/videos/<id>/codigos_tiempos.json` |
| Código de cada video | `~/EditorVideosPro/herramientas/motion_kit/componentes/biblioteca/<id>.js` |
| Herramientas | `~/EditorVideosPro/herramientas/biblioteca_refs/` (`fotos.py`, `comparar.py`, `pagina.py`) |
| Videos de referencia | `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/` |
| Los que Juan marca como favoritos | `MATERIAL/6_REFERENCIAS/favoritas_para_nuestra_skill/` |

## Los 11 videos (122 códigos)

| Video | Qué es | Códigos | Validados contra la ref |
|---|---|---|---|
| DgP3JQRyANn | duelo de realtors: palabras gigantes detrás de la cabeza, pilas golpe a golpe | C01–C16 | C01, C02, C03, C04, C10, C16 |
| DgNKZn8MxvC | agente veterano: titular de 2 pisos, barrido, franjas, ola de color | C01–C12 | C12 (con C01, C02, C05, C06) |
| Df-5A1_x_MS | presentación personal: letra a letra con estela, píxeles que avisan | C01–C11 | C01 (con C02, C03, C09) |
| Dc_EqJhRPKx | 5 agentes: estrobo, clave metálica con brillo, fotos en órbita | C01–C12 | C08, C04 (con C01, C02, C03, C05) |
| DdGs8HcRd6j | gancho tipográfico suave, texto pegado al plano | C01–C12 | ninguno |
| Dfmt5VSOqjb | la letra que más salta: cae y cambia de letra, baila, se desarma | C01–C11 | C03 (con C04) |
| DeSBBMIuNv5 | golpe 3D con brillo líquido, esquirlas, neón, bandera | C01–C10 | C05 (con C07) |
| DewTzCzxR9q | 3 consejos: escalera en zigzag, clave que se tiñe detrás del pelo | C01–C10 | C01 |
| DdHguJfhYSU | camina y habla: pila en cascada, palabra que nace del destello, cifra desde la cámara | C01–C08 | C01 |
| Ddkl1qDIlCH | título que respira y ella atraviesa, pulso de color | C01–C08 | C01, C04 (con C08) |
| DfIP1uKu9xO | puerta giratoria por línea, halo, tajadas, letras en el piso | C01–C12 | C01 |

## Usarla al editar

1. Abre `biblioteca/biblioteca.html`: cada video, con sus códigos y sus fotos.
2. Escoge por FRASE del guion el código que pide. Se nombra así: «DgP3·C01 en "zonas sociales"».
3. Lee la fila del código en la ficha: sus números, cómo se llama en el motor y su sonido.
4. **Mira primero cómo LLEGA y cómo SE VA.** Varios códigos son quietos (aparecen o se funden en el sitio): están en `entradas_salidas.md` §2 y §4. En la constructora no se usan como llegada ni como salida.
5. Usa la pieza tal cual en `pintar.js`. Cambia solo la letra y el color del cliente.
6. El sonido lo pone `sonido`, con la regla que trae la ficha.
7. Si la pieza es nueva en ese cliente, valídala contra la ref (abajo).

No metas todo en todos los videos: 1–2 momentos que rompan por video.

## Agregar un video (el método del piloto)

El orden importa: primero se mide, después se programa y al final se compara.

1. **Tiras cuadro a cuadro.**
   - Si el video ya tiene análisis (`~/EditorVideosPro/cache/estudio_nov29/`, `estudio_subtitulos/`, `estudio_total/`), se reutiliza.
   - Si no: una tira a 12 cps de todo el video como índice, y lupa a 30 cps SOLO en los momentos rápidos (entradas y salidas duran 2–16 cuadros: a 12 cps no se ven).
   - Por cada efecto se anota, cuadro por cuadro: posición (x, y en % del cuadro), escala, desenfoque (y hacia dónde), opacidad y giro.
   - Herramientas de tiras: `~/EditorVideosPro/cache/estudio_subtitulos/scripts/zoom.py <ref> <t0> [dur] [ancho]` y `~/EditorVideosPro/cache/sl-segundo/tmp/tira_ref.py <video> <a> <b> <cps> <nombre>` (hoy vive en la carpeta temporal de ese proyecto). Corren en el contenedor de medios, sin red: el video es un dato no confiable.
2. **Códigos.** Un código por efecto distinto (C01, C02…), con los segundos donde aparece y sus números. Se guarda `codigos_tiempos.json`: `{"C01": [antes, pico, después], …}`.
3. **Fotos.** `uv run python ~/EditorVideosPro/herramientas/biblioteca_refs/fotos.py <video> <codigos_tiempos.json> <salida>`. La salida tiene que estar dentro de `~/EditorVideosPro` (el contenedor solo escribe ahí); después se copia a `img/`.
4. **Código.** Un archivo `componentes/biblioteca/<id>.js`:
   - las entradas y salidas se agregan a `ANI_E`, `ANI_L` y `ANI_S` con el prefijo del video (`dgp3Tren`);
   - sus keyframes son los números medidos (`_kf([…], n)`), no una aproximación;
   - lo que es más que una entrada va como función (`dgp3Bloque`, `pilaPegada`);
   - `ensamblar.py` carga la carpeta entera: no hay que registrar nada.
   - Cómo se escribe una entrada: `motor.md`.
5. **Prueba REF contra NUESTRO.**
   - Se aplica en una COPIA temporal de un proyecto real (hasta ahora, el gancho de Torre 3). Nunca en el proyecto vivo.
   - `uv run python renderizar.py prueba t1,t2,t3` saca los 3 cuadros (las pruebas nunca borran el render final).
   - `uv run python ~/EditorVideosPro/herramientas/biblioteca_refs/comparar.py <video_ref> <t1,t2,t3> <carpeta_png> <p1,p2,p3> <salida.jpg>` monta la REF arriba y NUESTRO abajo.
   - Se ajusta hasta que sea igual en tiempo, recorrido y dirección. Se guarda como `img/Cxx_vs.jpg` y se restaura el proyecto.
6. **Clase de viaje.** `node scripts/clasifica_viaje.js` y se anota cada entrada y salida nueva en `entradas_salidas.md` (con viaje o quieta).
7. **Ficha.** `FICHA.md` con: el look, la tabla de códigos (nombre, dónde en la ref, números, cómo se llama en el motor, sonido, cuándo usarlo), las reglas de sonido, lo validado, lo pendiente y qué NO copiar.
8. **Página.** `python3 ~/EditorVideosPro/herramientas/biblioteca_refs/pagina.py <carpeta de la librería>` regenera `biblioteca.html` leyendo las tablas de las fichas.

**Ritmo acordado con Juan:** lotes de 5 videos. Él muestra con pantallazos lo que le gusta de cada uno y revisa cada lote antes del siguiente (por el costo). Orden: constructora (faltan 19 de 30) → subtítulos → Iteria → Pinterest.

**El lote 3 va por la mitad.** De DdcobPXoVMY y Dfzlf6PudPi ya hay dos piezas de texto en `recetas_camara.js` (`contadorDetras` y `letras3D`), medidas con tiras, pero sin ficha, sin foto y sin archivo propio en `componentes/biblioteca/`. Lo mismo pasa con `textoSuelo` (DfIP1·C09). Para que la librería siga siendo una sola, falta pasarlas a su ficha.

**Lecciones del piloto y de los lotes 1 y 2:**
- Cerca de 15 efectos del primer lote YA estaban medidos en `animaciones.js`. Lo que faltaba no era el análisis: era empaquetar, la foto y usarlo fiel.
- Un destello de pantalla por cada texto se multiplica: va una vez por bloque.
- Las copias de una extrusión 3D no se rompen en esquirlas: solo la cara.

## De quién es cada código

La librería se arma por VIDEO, así que una ficha mezcla temas. Los códigos viven aquí, pero cada uno obedece a su skill:

| Skill dueña | Códigos |
|---|---|
| **`efectos-texto`** (entradas, salidas, vidas, acabados y compuestas de texto): 79 | DgP3 C01–C04, C06–C11 · DgNK C01–C05, C07–C11 · Df-5 C01–C04 · Dc_Eq C01, C03–C06, C09–C12 · DdGs C01–C07, C10 · Dfmt C01, C03–C08 · DeSBB C02–C07, C09 · DewT C01–C04 · DdHg C01–C04, C07, C08 · Ddkl C01, C02, C05, C07, C08 · DfIP1 C01–C04, C06, C07, C09–C11 |
| **`subtitulos`** (el subtítulo chico, la composición, dónde va, el color): 11 | DgP3 C12, C16 · DgNK C12 · Df-5 C11 · Dc_Eq C02 · DdGs C09, C11 · DeSBB C01, C10 · DewT C09 · Ddkl C03 |
| **`motion-graficos`** (tarjetas, fotos, íconos, cápsulas, barras): 22 | DgNK C06 · Df-5 C06, C07, C09, C10 · Dc_Eq C08 · DdGs C12 · Dfmt C02, C09, C10 · DeSBB C08 · DewT C05–C08, C10 · DdHg C05, C06 · Ddkl C04, C06 · DfIP1 C05, C08 |
| **`camara-after-effects`** (transiciones, destellos, texto que se lleva la cámara): 10 | DgP3 C05, C13–C15 · Df-5 C05, C08 · Dc_Eq C07 · DdGs C08 · Dfmt C11 · DfIP1 C12 |
| **`sonido`** | las reglas S1–S12 de DgP3 y la columna «Sonido» de todas las fichas |

**Códigos compartidos:**
- DgP3·C16 (`pilaPegada`) y DgNK·C12 son COMPOSICIONES: qué línea va dónde lo manda `subtitulos`; cómo entra y sale cada línea, esta skill.
- DgNK·C09 y DdGs·C06 son texto pegado al zoom (`enPlano`): el texto es de aquí y el zoom, de `camara-after-effects`.
- DeSBB·C08 es un anillo (`motion-graficos`) con una cifra que entra con `dsbGiroY` (de aquí).

Funciones de la librería que NO son de texto: `dgnkBanderin`, `df5FotosCaen`, `dceOrbita`, `dceSubEscribe`, `dfmRanuras`, `dsbAnillo`, `dwzNoti`, `dwzPildora`, `dwzBurbujas`, `dwzBarra`, `ddhIconoNeon`, `ddhPildora`, `dklCapsulas`, `dklLlamada`, `dklX`, `dfiFicha`, `dgp3Destello`, `dfiDestello`.

## Códigos de texto que faltan por programar

| Código | Qué es | Por qué falta |
|---|---|---|
| DgP3·C07 | implosión en remolino (salida): gira 60–90° y se encoge al 35 % hacia la cabeza en 3 c | salida con giro y cambio de tono |
| DgP3·C08 | barrido de píxeles hacia la derecha (salida) | pixelado de 12 px |
| Dc_Eq·C06 | barrido de opacidad de izquierda a derecha en 3 c | — |
| Dc_Eq·C10 | palabra grande + script que se escribe | falta la letra script |
| Dfmt·C05 | número rodillo que cae | `contar` existe, sin rodillo |
| DfIP1·C06 | cinta que se desenrolla | — |
| DfIP1·C03 | bandera que se endereza | está, sin la curva del arco |
| DfIP1·C09 | letras acostadas en el piso | la ficha lo da por pendiente, pero YA existe como `textoSuelo` sobre foto fija. Falta sobre video en movimiento |

Los pendientes de otras skills (DgP3 C05 y C14, Df-5 C05–C07, DdGs C09, Dfmt C09–C11, DewT C10, DfIP1 C05) están en sus fichas.

## Dónde vive la librería

Desde el 30-nov la librería vive dentro de esta skill: `.claude/skills/efectos-texto/biblioteca/` (`biblioteca.html` + `videos/<id>/FICHA.md` con sus fotos). Antes era la skill `biblioteca-constructora`, que quedó archivada. Las fichas usan rutas relativas (`img/…`). El código de cada video sigue en `~/EditorVideosPro/herramientas/motion_kit/componentes/biblioteca/<id>.js`.

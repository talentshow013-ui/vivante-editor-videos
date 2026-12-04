---
name: camara-after-effects
description: Lo que le pasa a la TOMA y al cuadro entero en los reels de Juan (la constructora, Iteria, abogado el abogado, la joyería) — cámara digital y zoom, transiciones entre tomas, luz y composición tipo After Effects, color y filtros, cámara lenta, corte de tomas falsas, render y exportación. Usar al armar o corregir la cámara de un video, antes de cualquier render, y cuando Juan diga «no veo los zoom», «acércala», «muy suave», «muchos zoom», «las transiciones», «el corte se nota», «se ve amarillo», «un filtro», «¿cortaste donde me equivoqué?», «¿otra vez 27 minutos?» o «perdió calidad».
---

# camara-after-effects: la toma y el cuadro entero

## 1. Qué manda esta skill y qué no

- Manda en la cámara digital, las transiciones entre tomas, la luz y la composición del cuadro, el color, el B-roll en cámara lenta, el corte de tomas falsas, el render y la exportación.
- Cuando dos fuentes chocan gana, en este orden: un video que Juan aprobó, su corrección más reciente, sus palabras. Los estudios de referencias van de últimos. Por eso la cámara de la constructora sale de la V8 de Torre 3 y no de los estudios.
- La cámara cambia por cliente (sección 5) y esas reglas no se mezclan: lo que Juan pidió en un cliente lo rechazó en otro.

| Si la duda es… | Ve a |
|---|---|
| qué texto va, con qué letra, dónde y cuándo | `subtitulos` |
| cómo entra, sale o brilla el TEXTO | `efectos-texto` |
| objetos, tarjetas, íconos, fotos, planos, imágenes IA, 3D de objetos, contadores | `motion-graficos` |
| efectos de sonido, música o voz | `sonido` |
| proceso, ficha del cliente y colores de marca, formatos de reel, lista de rodaje | `motion-pro` |

## 2. Reglas que no se discuten

1. **La cámara se tiene que ver.** Juan rechazó videos por «no veo los zoom, acercamientos» (30-nov). En la constructora nada queda quieto más de ~1 s.
2. **Cada cliente con su cámara.** En Iteria el encuadre cambia como mucho cada 2 s («los zoom se ven como cortes», 22-nov) y en el abogado el zoom es suave («muchos zoom y muchos gestos raros», 27-nov). Ver sección 5.
3. **Lo aprobado se copia, no se «mejora».** Un video de la constructora arranca copiando la cámara de la V8 y solo cambia los tiempos («ya me cansé», 30-nov noche).
4. **Los números de la skill comprada van literales** (1,9 → 1 en 0,55 s, doble destello), rehechos en el kit. Su motor no se ejecuta («pagué 70.000 y no veo aplicado nada», 30-nov).
5. **Su color es SU color.** El iPhone graba en HLG y se pasa a SDR. **«Sin filtro» en un HLG NO es su color:** sale lavado y sepia (abogado 2-dic: «se ve sepio»; saturación medida 8,5 contra 17 convertido). Guardia: si `color_transfer` = arib-std-b67 y la saturación media (`signalstats` SATAVG) del cuadro preparado es < 11, está sin convertir. Nunca un grade estilizado sobre su metraje, aunque la ref o el crítico lo pidan («quiero MI color», 21-nov; «sépido… súper feo», 23-nov). Las tomas oscuras sí se aclaran. Un filtro va solo si él lo pidió o ya lo aprobó.
6. **El fondo no se apaga el video entero.** El apagón o el B/N dura ≤ 1,5 s antes de una palabra grande y vuelve («¿por qué ese fondo negro si somos una joyería?», 28-nov).
7. **La cámara no rompe el texto.** Cada patada se revisa contra lo que hay en pantalla: el texto grande cabe en x 108–972 con el zoom puesto, la cabeza no tapa el título y el subtítulo no se mueve con la cámara.
8. **No se le quita una palabra por criterio propio.** Solo silencios profundos y retomas verificadas, buscadas ANTES de construir el motion (10-nov y 27-nov). Detalle en `referencias/bloopers.md`.
9. **Prueba de cuadros antes de renderizar; el completo va en `todo60`; un cambio chico va con `parcial.py`** («¿otra vez 27 minutos?», 21-nov; «¿por qué tanto tiempo si es algo breve?», 30-nov).
10. **Exportación:** 1080×1920, 12–16 Mbps o más, sin grano («se ve súper feo», 12-nov).
11. **Todo determinista:** funciones puras de `t`, sin `Math.random` (usa `R(k)`), sin reloj y sin `getImageData`.

## 3. Cómo se arma la cámara de un video

La cámara vive en `piezas/esc.js` (cuánto zoom y hacia dónde) y en `piezas/pintar.js` (lo que se pinta encima del cuadro). Los números de abajo son los de la constructora; para otro cliente cambia las capas por las de la sección 5. Las rutas `biblioteca/…` y `componentes/…` cuelgan de `~/EditorVideosPro/herramientas/motion_kit/`.

1. **Parte de lo aprobado.** Copia `esc.js` del último video aprobado de ese cliente. la constructora: `biblioteca/sl-torre3/piezas/esc.js`.
2. **Mide la toma.** `caras.py` da la cara por toma (`CAB`, la mediana). `mates.py a-b` saca la silueta en los tramos donde algo va detrás de ella o donde destella. `CORTES` se mide en cuadros de `comp/vivo`; no se calcula.
3. **Ancla el zoom a su cabeza** con `FOCO_P`: `{x: 675, y: C.y / 0.8, yp: C.y, z: ZOOM_P(t), k: 1}`. Con x centrado el zoom no muestra bordes ni le corta la cara.
4. **Arma `ZOOM_P(t)` multiplicando capas:**
   - vida: `1 + 0.008 * (t - E.a)`, un empuje de +0,8 % por segundo;
   - apertura: `zoomGlow(t, c, 1.9, 0.55)` en cada escena de la persona (1,5 cuando vuelve de un B-roll corto);
   - acercamiento: `camAcerca(t, a, b, 1.2)` cuando sale un objeto a su lado, 8 c de ida y 8 de vuelta;
   - patada: `patadaGlow(t, tk, amp, queda, baja)` en la palabra que vende, con `amp` 0,10–0,25, `queda` 0,15–0,3 s y `baja` 0,45 s;
   - relleno: patadas de 0,04–0,06 en los tramos que quedarían quietos;
   - asentar: `camEmpuje(t, tA, 1.08, 9)` después de que aterriza una palabra grande.
5. **Cuantiza el tiempo al cuadro** dentro de `ZOOM_P` y de `escena`: `Math.floor(t * 30 + 1e-6) / 30`. Sin eso, `todo60` deja dobles exposiciones (sección 7).
6. **Cortes secos:** `TR = 0.001` quita el fundido de 0,32 s del motor. Cada corte lleva el desenfoque de la toma nueva (12 → 0 px en 6 c) y una transición del menú.
7. **Lo que va encima de todo** se pinta al final de `pintar.js`, en este orden: `fugaLuzSL`, `destelloDoble`, `zoomBlurGlow`.
8. **Sacudida** con `sacudidaGlow`, 0,12–0,25 s después de 3 a 6 palabras grandes, amplitud 8–10 (15 en el golpe mayor).
9. **Uno o dos momentos que rompen** por video: dolly zoom, zoom a través de la letra, palabra-ventana o foto que traga. No los mismos en todos («no siempre así, pero hay que tener la idea de romperla», 30-nov).
10. **Revisa antes de renderizar:** lista los tramos de más de 1 s sin evento de cámara y rellénalos; pasa la regla 7 en cada patada; corre `renderizar.py prueba` con cada corte ±3 c, cada apertura y el cuadro del destello a tamaño completo.

## 4. Menú

Rutas desde `~/EditorVideosPro/herramientas/motion_kit/`. Dónde vive cada pieza:
- **glow** = `componentes/recetas_camara.js` · **nov29** = `componentes/recetas_nov29.js` · **140** = `componentes/recetas_140.js` · **113** = `componentes/recetas_113.js`;
- **V8** = `biblioteca/sl-torre3/piezas/` (`esc.js`, `extra.js`, `pintar.js`). Son piezas de proyecto: se copian a `piezas/` del video nuevo;
- **C1060** = `biblioteca/abogado-c1060/piezas/extra.js`. Se copian y se cambia el dorado por el color del cliente.

### Cámara

| Pieza | Qué hace | Función · dónde | Cuándo |
|---|---|---|---|
| Zoom out de apertura | 1,9 → 1 en 0,55 s, frenando | `zoomGlow` · glow | al abrir cada escena de la persona |
| Patada | sube en 0,12 s, se sostiene y baja | `patadaGlow` · glow | la palabra que vende |
| Acercamiento | 1 → 1,2 en 8 c y vuelve en 8 c | `camAcerca` · V8 `esc.js` | sale un objeto a su lado |
| Empuje que asienta | 1 → 1,08–1,12 en 9–11 c | `camEmpuje` · nov29 | después de aterrizar la palabra grande |
| Zoom out corto | 1,18–1,40 → 1 en 6–9 c | `camZoomOut` · nov29 | una palabra que llega desde el lente |
| Golpe seco | 1 → 1,25 en 3 c | `camPunch` · nov29 | un impacto único |
| Sacudida | 0,38 s amortiguada, todo el cuadro | `sacudidaGlow` · glow | justo después de la palabra grande |
| Dolly zoom | el fondo baja 1,14 → 1 mientras ella sube 1,14 → 1,30 en 0,7 s | `vertigoSorpresa` · V8 `esc.js` | la palabra sorpresa, una vez |
| Ancla a la cabeza | el zoom gira alrededor de su cabeza | `FOCO_P` · `esc.js` | siempre |
| Pegado a la toma | lo dibujado sigue a la cámara | `enPlano` · nov29 | texto grande y objetos «dentro» del plano |
| B-roll vivo | empuje o alejamiento continuo de 3–7 % | `brollF` · V8 `extra.js` | toda toma de B-roll |
| Cámara lenta | 0,4–0,6 de velocidad | `master.py` del proyecto | sesión de B-roll sin voz |

### Transiciones

| Pieza | Qué hace | Función · dónde | Cuándo |
|---|---|---|---|
| Corte con desenfoque | la toma nueva entra con 12 → 0 px en 6 c | filtro CSS en `pintar.js` · V8 | todo corte |
| Destello de silueta | su silueta en blanco dos veces en 0,42 s | `destelloDoble` · glow | apertura de cada escena de la persona |
| Desenfoque de zoom | 3 copias escaladas del cuadro entero | `zoomBlurGlow` · glow | junto con el zoom out |
| Fuga de luz cálida | #FFD38A en pantalla, 0,35 s montada sobre el corte | `fugaLuzSL` · glow | entre el B-roll y ella |
| Corte blanco | blanco 100 → 80 → 35 → 10 % en 4 c | `corteBlanco` · V8 `pintar.js` | pasar a un B-roll, separar ideas |
| Destello de pantalla | blanco o cálido que cae en 9 c | `destelloNov` · nov29 | golpe de luz en una palabra |
| Destello de exposición | la toma entra +1 EV y baja en 7 c | `dgp3Destello` · `componentes/biblioteca/DgP3JQRyANn.js` | corte suave |
| Destello de tarjeta | blanco 35 → 70 → 70 → 20 % en 4 c | `dfiDestello` · `componentes/biblioteca/DfIP1uKu9xO.js` | separar frases |
| Latigazo al B-roll | el video real cae desde arriba, 40 → 0 px en 4 c | `latigazoV` · V8 `extra.js` | de ella al lugar real |
| Zoom a través de la letra | la letra vuela ×60 en 0,24 s y llena de color | bloque «ZOOM A TRAVÉS» · V8 `pintar.js` | del título a la toma siguiente |
| Palabra-ventana | la palabra muestra la toma siguiente y la cámara entra por una letra | `palabraVentana` · glow | corte invisible a un B-roll |
| Foto que traga | la foto llega de 3,4 a 1 girando, con estela, en 0,27 s | `fotoTraga` + `enFoto` · glow | inserto a pantalla completa |
| Silueta pegada al lente | su silueta desenfocada tapa el corte | `corteLente` · 140 | cortar dentro de su misma toma |
| Portal desde un detalle | el punto que miras se abre con la escena dentro | `portalDetalle` · 140 | entrar a una pantalla |
| Cortina de péndulo | el hilo es el borde del barrido | `penduloBarrido` · `componentes/recetas_pinterest.js` | una vez por video |
| Interludio | negro o blanco con una palabra, 15–18 c | `interludio` · 113 | silencio visual |
| Estática y glitch | franjas y RGB de 2–3 c | `estatica`, `glitch` · `componentes/efectos_v3.js` | Iteria, entre escenas del gancho |
| Barrido blanco, negativo, barras de cine, papel rasgado | — | `barridoBlanco`, `negativo`, `barrasCine`, `rasgar` · C1060 | abogado |
| Cierre | el logo entra sobre la toma viva y el blanco borra solo el fondo | `finCierre` · V8 `extra.js` | final |

### Luz y composición

| Pieza | Qué hace | Función · dónde | Cuándo |
|---|---|---|---|
| Persona delante | vuelve a pintar su capa encima | `personaEncima` · V8 `extra.js` · `_encima113` · 113 | algo va detrás de ella |
| Rayos detrás | 14 rayos, dos pulsos y polvo | `rayosRevela` · glow | la palabra o cifra más importante |
| Apagón B/N | apaga la toma y vuelve con corte seco | `modoApagado` · 140 | ≤ 1,5 s antes de una palabra grande |
| La luz tiñe a la persona | el color del gráfico sobre su silueta | `luzTine` · 140 | una pantalla a su lado |
| Día ↔ noche | parpadeo entre dos tomas del mismo plano | `parpadeoDiaNoche` · `componentes/recetas_constructora.js` | inmobiliario |
| Cielo oscurecido | degradado oscuro arriba | `cielo` · V8 `pintar.js` | letra blanca sobre paredes claras |
| Desenfoque de movimiento | 60 muestras mezcladas a 30 cps | `renderizar.py todo60` | todo render final |

### Color

| Pieza | Qué hace | Con qué | Cuándo |
|---|---|---|---|
| HDR → SDR medido | curva por canal contra su captura de QuickTime | `plantilla/prep.py` (automático) | toda fuente HLG o PQ |
| HDR → SDR de la constructora | tonemap hable + filtro aprobado | `master.py` del proyecto | la constructora |
| HDR → SDR estándar (iPhone de él en su oficina) | `zscale` HLG → lineal npl=203 → bt709, `tonemap=mobius:param=0.3:desat=0`, `eq=saturation=0.88` | `cache/abogado-dic02/vivo_hd.py` | abogado iPhone 4K (2-dic) |
| Cuadros de la persona en 4K | `comp/vivo` a 2160x3840 directo del crudo (nunca 4K → máster 1440 → 1350: los zoom se ablandan). El motor los dibuja a 1350·s con reducción alta; caras y mates no cambian | `vivo_hd.py` (mismo número de cuadros) | todo crudo 4K con zoom > 1,2 |
| Aclarar toma oscura | brillo 1,32–1,45 sobre la toma y sobre su capa | filtro CSS en `pintar.js` | toma oscura |
| Copiar, sacar o probar un filtro | LUT `.cube` | `herramientas/color/color_lut.py` | Juan pide un filtro |

**Pendiente (no existe en el kit; receta en las referencias):** `transPico`, `latigazo` horizontal con giro, `zoomPuerta`, `zoomInmersion`, `cruzaCorte`, iris desde el pin, `camaraGrafico`, `rackFocus`, `siluetaBlanca`, `teletransporte` y la corrección de `portalDetalle`.

## 5. Por cliente (solo donde difieren)

| | la constructora | Iteria | Abogado el abogado | la joyería |
|---|---|---|---|---|
| Base | V8 de Torre 3, aprobada el 30-nov | VIDEO 9 v3 y VIDEO 10 (22 y 23-nov) | C1060 v2, «me gusta» (27-nov) | ninguna aprobada aún |
| Zoom | se acerca ≈ 1,2 con el objeto; patadas 1,10–1,25 sostenidas; nada quieto > ~1 s | un cambio de encuadre cada ≥ 2 s, al empezar una frase, con 0,3 s de suavizado y empuje de 1 %/s; vuelve a 1,0 mientras hay un título detrás de la cabeza | 6 % por frase con entrada de +3,5 %, empuje de 1,2 %/s, tope 1,6; sin golpe en cada palabra dorada; base 1,0 en el plano abierto | ≤ 1,07: la toma es cerrada y se le corta la cara |
| Apertura y golpes | zoom out 1,9 → 1 con doble destello en cada escena de ella; sacudida tras la palabra grande | abre de 1,18 a 1 en 0,5 s sin desenfoque (cara nítida en el cuadro 0); sacudida y flash solo en el impacto | sin sacudidas ni destello de silueta mientras Juan no los pida | sin regla todavía |
| Transiciones | desenfoque de corte, corte blanco, fuga cálida, latigazo al B-roll real | 1 firma + 1 variante, 2–3 usos; flash y velo en blanco, nunca crema, dorado ni un tono inventado | el cambio de cámara va en un corte, con desenfoque de zoom + `barridoBlanco` | sin regla todavía |
| Color y fondo | tonemap hable + `Colina_film_claro.cube`; interiores luminosos | curva medida, sin filtro; apagón B/N corto | curva medida; el dorado va solo en gráficos | su pared clara tal cual; B/N solo ≤ 1,5 s en un golpe |

Abogado con dos cámaras: `hoja_camaras.py` cada 0,25 s en las dos; cuando en la Sony voltea hacia el iPhone va la cámara 2 (`cam2.py`).

## 6. Render y exportación

Los scripts están en la carpeta de cada proyecto y corren en contenedor sin red.

| Paso | Comando | Para qué |
|---|---|---|
| Prueba | `renderizar.py prueba t1,t2,…` | hoja de cuadros en `tmp/hoja.png`; escribe en `salida_prueba/` y nunca borra el render |
| Completo | `renderizar.py todo60` | 60 muestras por segundo mezcladas de a 2 a 30 cps: desenfoque de movimiento real |
| Arreglo | `parcial.py a b [a b …]` | rehace solo esos segundos sobre los cuadros hechos y vuelve a codificar, en minutos |
| Solo codificar | `codificar.py` | cambió el audio, o falló un control que no toca la imagen |

- `renderizar.py` se niega a borrar un render completo sin `--de-nuevo`, y uno cuyo control falló sin `--forzar`. Úsalos solo si cambió casi todo el video.
- Códec: libx264 `-preset slower -crf 14`, perfil high 4.2, yuv420p BT.709, AAC 320k a 48 kHz, 1080×1920 a 30 cps. Sin grano ni ruido.
- El MP4 no se toca antes del aviso de fin.
- A Juan: pasar el archivo por AirDrop, Drive o cable (nunca WhatsApp), exportar de CapCut en 1080p con bitrate alto y subir a Instagram en máxima calidad. Si la fuente es una copia de 720 px, pedirle el original.

## 7. Trampas conocidas

1. **Doble exposición en `todo60`.** El render actual mezcla la muestra n con n+½, así que todo lo que salta (zoom, corte, subtítulo) se cuantiza con `Math.floor(t * 30 + 1e-6) / 30`. Los proyectos viejos (Iteria v19, C1060) mezclaban n−½ con n y usaban `+ 0.5`. Si clonas uno, no mezcles las dos fórmulas.
2. **El mate se lleva cosas del fondo** (lámparas, mesa, cama). Recorta la capa de la persona por debajo de la cabeza o quita el destello en esa toma.
3. **El motor borra el mate por encima de 0,72 × la cara** y corta el pelo plano. La V8 lo subió a 1,6 ×.
4. **Durante un B-roll real se apaga la capa de la persona;** si no, asoman sus piernas en el latigazo.
5. **Un golpe de zoom mueve lo que va pegado a la toma.** Revisa que el título siga cabiendo y que el subtítulo esté fuera de `enPlano`.
6. **`sacudidaGlow` mueve el cuerpo de la página:** `pintar.js` arranca cada cuadro con `document.body.style.transform = ""`.
7. **La capa de efectos es transparente:** `screen` o `multiply` ahí pintan un velo opaco. Para luz real se copia primero la toma.
8. **`getImageData` revienta el render.** Lo que lea píxeles se precalcula con ffmpeg.
9. **`eb(0)` no es 0:** condiciona con `t >= t0` o con `q > 0.001`.
10. **Un `//` a mitad de línea se traga el código** (así desapareció el destello de la V8). El comentario va al final de la línea.
11. **El zoom hecho en ffmpeg con `scale` tiembla.** Va con `perspective` e interpolación cúbica.
12. **Disco:** `todo60` guarda unos 60 PNG por segundo (83 s ≈ 7 GB). Mira `df -h ~` antes; si no cabe, `render_trozos.py`.
13. **`mates.py` necesita los tramos escritos,** y `caras.py` se corre de nuevo al cambiar de cámara.

## 8. Índice de referencias

- `referencias/camara.md`: la cámara de la V8 capa por capa, la firma y los números de cada función, el `ZOOM_P` de Iteria y del abogado, B-roll, dolly zoom, zoom sin temblor y lo pendiente.
- `referencias/transiciones.md`: cada transición con sus cuadros a 30 cps, el sistema de firma por cliente y las recetas pendientes.
- `referencias/luz_composicion.md`: capas con la persona delante, mate, destello de silueta, rayos, fugas, apagón, desenfoques y los efectos tipo After Effects que faltan.
- `referencias/color.md`: HDR a SDR, filtros y LUT, por cliente.
- `referencias/bloopers.md`: cortar tomas falsas sin comerse palabras, y los bloopers como contenido (sin estudiar).
- `referencias/render_trampas.md`: comandos, códec, guardias y cada trampa con su historia.
- Código que es la verdad: `biblioteca/sl-torre3/piezas/esc.js` y `pintar.js` (V8 aprobada), `componentes/recetas_camara.js`, `componentes/recetas_nov29.js`, `plantilla/renderizar.py`.

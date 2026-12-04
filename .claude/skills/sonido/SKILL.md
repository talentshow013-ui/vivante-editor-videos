---
name: sonido
description: Todo lo que se OYE en un video de Juan (Iteria, la constructora, abogado el abogado, la joyería y cualquier cliente). Cubre la cadena de la voz, la música (elegirla, licencia, arranque, ducking, huecos), qué sonido va con cada evento visual y a qué volumen, las herramientas (Openverse, Real SFX y Earshot en el contenedor sin red), los paquetes con licencia y los tres controles obligatorios antes de entregar. Usar siempre que haya que limpiar o nivelar una voz, elegir o poner música o efectos, armar o corregir el `sonido.py` de un proyecto, cuando Juan diga «falta como sonidos», «colócale una música», «¿dónde están los efectos de sonido?», «ese pop», «se escucha feo», «el audio se baja y se sube» o «no me lo bajes», y ANTES de entregar cualquier video.
---

# sonido: todo lo que se oye

## 1. Qué manda esta skill

- Es la única dueña de lo que se oye: voz, música, efectos, mezcla, licencias de audio y controles de audio. Si otra skill dice algo de sonido y choca con esta, vale esta.
- No decide lo que se ve. `subtitulos`, `efectos-texto`, `motion-graficos` y `camara-after-effects` crean el evento visual; esta le pone su sonido en el cuadro real en que ocurre.
- Si dos fuentes chocan, manda en este orden: video aprobado por Juan → su corrección más reciente → sus palabras → los estudios de referencias → Earshot.

## 2. Reglas que no se discuten

1. **No puedes oír.** Nunca digas que algo «suena bien» sin una lectura de Earshot detrás, con el número: «match z +3,9», «p_real 0,96», «−12,6 LUFS». (desde que se instaló Earshot, 11-nov)
2. **La voz manda y a Juan nunca se le baja.** Va a su nivel crudo (≈ −13 LUFS); música y efectos van por debajo. («no me lo bajes porque está muy bien», 14-nov)
3. **Voz pareja siempre:** `nivelar` + `limitar`, nunca solo normalizar en bloque. Todo lo que se pega después del render se iguala. («el audio se baja y se sube», C1058 v3, 13-nov)
4. **El sonido va pegado al momento REAL del evento visual.** Los tiempos salen de la voz medida, nunca de tiempos estimados: con estimados todo sonó hasta 0,68 s tarde. (30-nov)
5. **Un sonido por golpe, cada uno con su rol, secos y reales** (`realness` de 0,9 o más). Si un sonido no tiene rol en la tabla del §4, sobra. Nada de «pop» como sonido de interfaz o de texto; un pop solo cuando es el sonido real de algo que se ve. (Juan, 10-nov; así está la V8)
6. **Arranque limpio:** un golpe en el cuadro 0 y después pocos. Nunca una ráfaga. (Juan, 9-oct)
7. **Nada de ametralladora:** el mismo sonido repetido solo cuando se ven letras que entran una por una o un tecleo. (9-oct; letras saltarinas, 30-nov)
8. **Sonido rico:** nada importante pasa en silencio, y no se quitan ni se bajan efectos para cumplir un estudio o apagar una marca de Earshot. Es la corrección más reciente sobre cantidad. («falta como sonidos», 28-nov; «¿dónde están los efectos de sonido?», 30-nov)
9. **Los golpes GRANDES (sub, boom, riser) son para las revelaciones:** uno cada ~3 cortes. (estudio de 140 refs + corrección del 28-nov)
10. **El subtítulo chico nunca suena.** (estudio de 34 refs, 29-nov; así está la V8)
11. **El video terminado lleva música real.** Si Juan dice que la pone él, se entrega sin música y se le avisa que Earshot la va a marcar. (28-nov)
12. **Licencias:** solo CC0, dominio público y CC BY con crédito; nunca NC, ND ni SA. El paquete Glow comprado sirve para cualquier cliente. Los sonidos de CapCut y los paquetes de Iteria son SOLO de Iteria. Con cada entrega va el archivo de créditos. (ADR-0008, 0009, 0012, 0014)
13. **Los sonidos y la música de un reel de referencia no se usan:** no tienen licencia. Son el molde para buscar un gemelo. La única excepción es la música que Juan pide con sus palabras, reel por reel. (ADR-0013)
14. **El audio se procesa en el contenedor sin red.** La única excepción registrada es la limpieza de voz, que corre local y no envía nada (ADR-0011). Prohibidos `earshot llm` (sube el audio a Google), `real-sfx listen_page --lan` (abre `0.0.0.0`), `listen.py` y `from_synth.py`. El programa del paquete Glow no se ejecuta. (ADR-0012, 0014)
15. **Sin los tres controles del §7 no se entrega.** Juan publica de inmediato y un reel publicado no se arregla.

Las reglas 6, 8 y 9 parecen chocar y no chocan: hablan del arranque, del total y de los golpes grandes. Cómo quedó cada una por cliente y por qué: `referencias/decisiones_y_pendientes.md`, punto 1.

## 3. Cómo se hace el sonido de un video

**Antes de empezar:** copia el `sonido.py` del último video APROBADO de ese cliente (§6) y lee su lista `EV`. No se arranca de cero ni de la plantilla.

1. **Voz** (detalle en `referencias/cadena_voz.md`). Declip con −6 dB de margen si satura → DeepFilterNet → `realzar.py` solo si es Juan sin micrófono → EQ por medición de bandas si suena opaca → `nivelar` → nivel de quien habla → `limitar` al final de la mezcla.
2. **Tiempos.** Comprueba que `palabras_prog.json` salió de la voz real. Si hay un `palabras_prog_estimado.json` o el alineador no corrió, se mide primero (whisper palabra por palabra, una pasada por frase). Los eventos de `EV` se escriben relativos a `T(i)`; los cortes de toma, con el segundo del EDL de ESTA versión.
3. **Música** (detalle en `referencias/musica_y_mezcla.md`). Busca en Openverse → elige con `earshot rank` contra el ánimo de las referencias → si Juan no ha elegido, dale 3 opciones → el bombo más fuerte cae en el cuadro 0 → ducking bajo la voz → un hueco de 0,4 s antes de cada cambio grande → refuerzo en los tramos sin voz.
4. **Efectos.** Recorre el video evento por evento con la tabla del §4. Elige cada sonido con `earshot rank` y una descripción concreta («a soft dry click», «a dry whip whoosh», «a deep sub drop»); pásale `realness` al elegido. Si falta algo, búscalo en Openverse, CC0 primero.
5. **Mezcla.** Corre el `sonido.py` del proyecto y después `codificar.py`, que une audio y video sin volver a renderizar.
6. **Controles** (§7) sobre el MP4 final, ya con el cierre pegado si lo hay.
7. **Entrega:** el archivo de créditos junto al video y la tabla corta de números para Juan.

## 4. Evento visual → sonido → volumen

Valores de la constructora: Torre 3 V8 (aprobada) y el segundo video. `g/` es el paquete Glow; «CC0» es la carpeta de Openverse. Los dB son la ganancia del evento en `EV`, antes del ducking. Los nombres exactos de los CC0 están en (documento del paquete comprado: no viene).

| Evento visual | Sonido | dB | Nota |
|---|---|---|---|
| Cuadro 0 (gancho) | `g/charge_w_flicker_01` + `g/click_big` | −8 / −10 | Un golpe y después pocos. Con zoom out de apertura, además `g/whoosh_deep` a −12 |
| Par o tren de texto que llega volando | `g/swoosh_02` en el vuelo + `g/click_big` al aterrizar | −9 a −17 / −8 a −12 | El swoosh empieza 0,1–0,26 s ANTES de la palabra; el golpe cae en el aterrizaje, no en el arranque |
| Brillo que cruza la palabra | `g/shine_1` o `g/shine_5` | −12 a −16 | 0,2–0,5 s después de aterrizar, cortado a 0,6–1,2 s |
| Golpe de palabra grande | `g/click_big` | −8 a −12 | Si es LA revelación: además golpe sordo CC0 (−13 a −17, `pico`) |
| Palabra chica que acompaña a la grande | `g/click_01` | −13 a −15 | El subtítulo chico (la voz transcrita) no suena |
| Letras que entran una por una («saltarinas») | `g/tap_01` por letra + `g/chime` de remate | −15 / −13 | 6 toques cada 0,08 s: «tiqui-tiqui-tin» (V8). Solo en la palabra destacada |
| Tarjeta, cápsula u objeto que entra de lado | `g/swoosh_02` | −11 a −18 | Paneado hacia el lado por donde entra (`barrido`) |
| Objeto que vuela (sticker, balón, regalo) | `g/button_22` | −13 / −14 | |
| Widget, píldora o etiqueta que aparece | `g/click_tone` | −12 a −16 | |
| Check, sello, clic del cursor | `g/click_double` | −10 / −11 | En la palabra que lo marca |
| Fila o abanico de tarjetas | `g/chime` + 3 × `g/tap_01` cada 0,1 s | −13 a −15 / −18 | |
| Foto nueva | `g/camera_shutter_03` | −15 / −16 | Un obturador por foto |
| Flecha que se dibuja, objeto que avanza | `g/ticking_steps` | −14 a −16 | Cortado a lo que dura el movimiento |
| Corte fuerte, latigazo, zoom que atraviesa | `g/whoosh_deep` | −9 a −12 | Con `pico` en el corte. Riser de 0,5–1 s antes si cambia de bloque |
| Corte que vuelve a quien habla | `g/whoosh_smooth` (+ `g/click_big`) | −11 a −13 | Así está la V8. La ficha DgP3 (S4) dice «al volver, nada»: manda la V8 |
| Cambio de escena simple | `g/tape_measure` | −10 | |
| Abre un capítulo o entra una sesión de tomas | `g/charge_01` o `g/whoosh_deep` + caída de sub CC0 | −9 a −10 / −12 a −13 | Golpe GRANDE. La música se calla 0,4 s antes |
| Cifra que cae («10») | riser CC0 + caída de sub CC0, y después el brillo | −14 / −14 | Golpe GRANDE. Los dos con `pico` en la palabra; hueco de música antes |
| Revelación con dolly zoom o rayos de luz | swell CC0 con su pico en la palabra + caída de sub CC0 | −15 a −18 / −14 a −15 | Golpe GRANDE |
| Notificación, teléfono que suena | `g/dings` | −11 a −13 | |
| Dinero, pago, ventas | `g/cash_register` | −11 | |
| Texto que se teclea | `g/typing_phone` | −17 | Solo mientras se teclea. Nunca en el arranque ni encima de una palabra dicha |
| Vidrio: tarjeta, cápsula, letra de vidrio | toque de vidrio CC0 | −15 | Uno por elemento |
| Algo que se ve y suena de verdad (raqueta, putt, perro, regalo) | su sonido real, CC0 | −11 a −16 | |
| Estrobo, neón, parpadeo día ↔ noche | un tic por apagón o por cambio (`g/tap_01`); zumbido eléctrico en el neón | sin número medido | Sale de la ficha DgP3 (S3) y de `efectos-sonido`; falta fijarlo en un video aprobado |
| Logo y cierre | `g/charge_01` 0,85 s antes + `g/confirm` en el logo | −12 / −10 | La música sale con el logo |
| Cola después de la última palabra | timbre, boom o riser | — | Nunca un hueco: tumba el control de nivel |
| Silencio visual | silencio: se corta hasta la música 2–4 cuadros | — | El silencio también es un efecto |

**En Iteria** los mismos roles se hacen con sus favoritos de CapCut (`~/EditorVideosPro/clientes/iteria/marca/sfx/capcut_favoritos/`): whoosh `108_Title_Swoosh` y `130_Zoom_Whoosh_Sound_1`; clic `112_Finger_patchon`, `034_clic_pop`, `147_Enter_Click_Select_sound` y `160_Decision_Tap_Click`; golpe `019_Sundon_Impact_sound` y `059_toque_grave`; brillo `025_brillo_campana`; obturador real `001` y `125` (Canon); sub en `paquete2/`. Los sci-fi de `sfx50/` van solo en lo «IA» (escaneo, holograma) y en pocos golpes fuertes. Nunca `148_Pon_Pop` ni `156_Popi_Pop`.

## 5. Herramientas y órdenes

Se ejecutan desde la raíz del repo; abrevio `S=~/EditorVideosPro/herramientas/sonido/sonido.py`.

| Para qué | Orden |
|---|---|
| Buscar efectos CC0/PDM | `uv run --no-project python -I ~/EditorVideosPro/herramientas/openverse/openverse.py buscar "whoosh" --n 10` |
| Buscar música | `… openverse.py buscar "<género>" --musica --con-credito` |
| Bajarlos con licencia y hash | `… openverse.py bajar <id> <id>` (`--con-credito` permite CC BY → queda en `CREDITOS.md`) |
| Escuchar / describir | `uv run python $S earshot describe <archivo>` · `rank "<descripción>" <carpeta> --top 5` · `find <archivo> "<qué>"` |
| ¿Real o sintético? | `uv run python $S earshot realness <archivo o carpeta>` |
| Calificar la mezcla final | `uv run python $S earshot critique <video.mp4> --out ~/EditorVideosPro/cache/sonido/critica.json` |
| ¿El audio baja y sube? | `uv run python ~/EditorVideosPro/herramientas/sonido/nivel_parejo.py <video.mp4>` (falla si el rango > 4,5 dB o un salto > 4 dB) |
| Real SFX (cualquier script) | `uv run python $S real-sfx <script> …` (ej. `setup check`, `build_index`, `find_moments`, `from_cues`, `mix`, `critique`) |
| Mezclar un proyecto | `uv run python ~/EditorVideosPro/cache/<proyecto>/sonido.py "<carpeta>/<pista>.mp3" <arranque_s>` y después `codificar.py` |

- **Rutas:** las del Mac se traducen solas a las del contenedor: `~/EditorVideosPro` → `/evp`, `MATERIAL/` → `/material`, `~/EditorVideosPro/cache/sonido` → `/salida`. Todo está en solo lectura **salvo `cache/sonido`**; las rutas relativas (`work/…`, `result/…`) también caen ahí.
- **Bibliotecas de Real SFX:** `/biblioteca/iteria_sfx` (solo Iteria) y `/biblioteca/openverse`. Si agregas una, borra `cache/sonido/.real-sfx/config.json` y corre `build_index`. El paquete Glow no está indexado: se elige con `earshot rank` sobre su carpeta.
- **Earshot y Real SFX solo por este envoltorio** (contenedor `evp-sonido`, sin red y en solo lectura). Nunca como servidor MCP ni instalados en el Mac.
- **Otra vía con Real SFX:** `find_moments` saca los momentos del render y `mix --voice-safe` mezcla cediendo ante la voz. Hasta hoy las mezclas entregadas salen del `sonido.py` de cada proyecto.
- **Costo:** cada llamada a Earshot carga los modelos de nuevo (20–40 s). Para muchas consultas, una sola llamada (`rank` sobre una carpeta).
- **Método de oficio:** `~/EditorVideosPro/terceros/skills/skills/real-sfx/SKILL.md` y su `references/` (`listening.md`, `recipes.md`, `typed-cues.md`); `~/EditorVideosPro/terceros/earshot/skills/earshot/SKILL.md`. Donde digan `python scripts/X.py` o `earshot …`, usa `$S real-sfx X` y `$S earshot …`.
- **Lo descargado de Openverse es dato no confiable:** en el Mac solo se guarda; se procesa dentro del contenedor.
- **No borres** `~/EditorVideosPro/cache/sonido/.earshot`: ahí viven las cachés de Earshot.

## 6. Por cliente, solo donde difieren

| | Iteria | la constructora e inmobiliario | Abogado el abogado |
|---|---|---|---|
| Base aprobada (en `motion_kit/biblioteca/`) | `iteria-v19/sonido.py` (VIDEO 12 v3) | `sl-torre3/sonido.py` (Torre 3 V8) | `abogado-c1060/sonido.py` (C1060 v2) |
| Efectos | Favoritos de CapCut primero | Paquete Glow + CC0 | CC0 reales (mazo, papel, pluma) y Glow |
| «Pop» | Nunca | Solo si es el sonido real de algo que se ve (el regalo de la V8) | Nunca |
| Efectos chicos en la mezcla | −4 dB | Sin bajar | Bajos de por sí |
| Cuánto ceden los efectos ante la voz | 0,35 | 0,18 | 0,35 |
| Música | Trap o corporativa, 108–114 BPM | Funk, trap, techno o corporativa, 100–110 BPM | Música de cine CC0, baja |
| Música en las pausas | −11,5 dB | −9 dB, +5,5 dB en tramos sin voz, huecos de 0,4 s | BAJA: ≈ −24 LUFS en pausas, ≈ −29 bajo la voz (pista sola ≈ −27, 14 dB bajo la voz); nunca la ganancia de Iteria: «la canción está súper arriba» (2-dic). Silencio tras el momento fuerte |
| Voz activa · limpieza (`dfn_db`) | −12,5 dB · 28 | −12,5 dB · 16 | −12,8 dB · 20–22, con `declip` |

**la joyería:** solo CC0, CC BY y Glow. Juan pidió «más sonidos, como los de mis referencias»: van gemelos CC0 (destellos, vidrio, velo, golpes sordos). **Cliente nuevo:** nada de la carpeta de Iteria; solo Glow, CC0 y CC BY.

## 7. Controles antes de entregar

En este orden, sobre el MP4 final. Cómo leer cada número: `referencias/controles_earshot.md`.

1. **`nivel_parejo.py` → `✓ nivel parejo`.** Rango de 4,5 dB o menos y saltos de 4 dB o menos. Si falla, el mensaje dice el segundo: casi siempre es la voz sin nivelar, un cierre pegado sin igualar, una cola vacía o un tramo de solo música que quedó abajo.
2. **Earshot `critique` → ningún `critical` y ningún `major` de volumen.** La meta es `launch-grade`. Lectura rápida:
   - volumen entre −16 y −9 LUFS (los nuestros: −12,0 a −14,1);
   - «no music» es `critical`, y es lo esperado solo si Juan dijo que la pone él;
   - sonido en los cortes: Earshot lo da por bueno desde 45 % y la meta es 81 % (VIDEO 12 y Torre 3 V7 dieron 94 %);
   - **«too many salient hits»** sale `major` por encima de 1,86 por segundo y casi siempre son las sílabas de la voz. No se bajan efectos por eso: se mide la voz sola y se le reporta a Juan con la causa.
3. **La voz final transcrita con todas sus palabras** (whisper sobre el MP4 final, contra `palabras_prog.json`). Se reporta como «86/86 palabras».
4. **A Juan, una tabla corta con números:** LUFS, nivel parejo, veredicto y porcentaje de Earshot, palabras, y cada marca que quede con su causa.

Ningún control ve si un sonido cae en su cuadro: eso se mira en un cuadro del MP4 final en el instante de cada evento clave.

## 8. Trampas conocidas

- **Tiempos de palabra estimados:** todo suena y se ve tarde a la vez (30-nov). Hoy falta `model.safetensors` del alineador en `~/EditorVideosPro/modelos/wav2vec2-es/`.
- **Segundos fijos dentro de `EV`** (los cortes de toma): se quedan viejos cuando cambia el montaje.
- **El `sonido.py` del segundo video de la constructora baja 4 dB los efectos chicos,** al contrario de la V8 aprobada. No lo copies sin decidir eso.
- **`motion_kit/plantilla/sonido.py` trae los «pop» descartados** y no tiene música.
- **El declip sin −6 dB de margen no hace nada.** Un compresor antes de limpiar levanta el ruido del cuarto.
- **Earshot no ve que la voz se apaga** ni juzga el tono de una voz (`rank` eligió la más opaca). Sus etiquetas son pistas: muchos «golpes» son el bombo de la música.
- **Earshot compara con 7 películas suyas,** no con las referencias de Juan.
- **`whisper_final.py` trae rutas fijas de otro video.** Whisper además inventa un «gracias» sobre el cierre y se salta palabras cortas.
- **Un tecleo encima de una palabra dicha** la tapa: whisper la pierde.
- **`real-sfx critique` (su control anti-ametralladora) no aplica todavía:** pide la lista de eventos en el formato de Real SFX, y nuestras mezclas no la generan.
- **La carpeta de Openverse mezcla CC0 y CC BY:** mira `registro.json` antes de escribir los créditos.
- **Real SFX tiene indexados los sonidos de Iteria:** en un cliente se descartan a mano.
- **`realzar.py` sin `--ref` falla:** sus voces de referencia por defecto ya no existen.
- **Si el contenedor falla con «XPC connection error»:** `container system start`.

## 9. Índice de referencias

| Archivo | Qué tiene |
|---|---|
| `referencias/cadena_voz.md` | Los 9 pasos de la voz con sus números, niveles por persona, lo que se pega después, tiempos de palabra y la transcripción final |
| `referencias/musica_y_mezcla.md` | Cómo está hecho un `sonido.py` (`EV`, `pico`, `HUECOS`, tramos sin voz, ducking, estéreo), cómo se elige la música y la de una referencia |
| (documento del paquete comprado: no viene) | Los 30 sonidos comprados: la regla de la diseñadora, cómo los usamos y los CC0 que cubren lo que el paquete no trae |
| `referencias/estudio_referencias.md` | Lo medido en las 140 refs, los 30 reels inmobiliarios y las 34 del 29-nov; la ficha DgP3 (S1–S12); dónde el estudio perdió contra Juan |
| `referencias/licencias.md` | Qué fuente sirve para qué cliente, el archivo de créditos, las trampas y los ADR |
| `referencias/controles_earshot.md` | Cómo leer `nivel_parejo`, cada medida de Earshot, la marca de «demasiados golpes» y la tabla para Juan |
| `referencias/decisiones_y_pendientes.md` | Las contradicciones entre las skills viejas y cómo quedó cada una; lo que falta por construir; las dudas para Juan |

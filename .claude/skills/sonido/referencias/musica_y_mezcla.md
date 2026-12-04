# Música y mezcla: cómo está hecho el `sonido.py` de un proyecto

Cada video tiene su propio `sonido.py`. No hay un mezclador genérico: se copia el del último video APROBADO de ese cliente y se reescribe la lista de eventos. Todas las rutas de abajo se comprobaron en el disco el 30-nov.

## De cuál se copia

| Cliente | Base aprobada | Qué trae |
|---|---|---|
| la constructora e inmobiliario | `motion_kit/biblioteca/sl-torre3/sonido.py` (Torre 3 V8) | Paquete Glow + CC0, música con huecos, efectos chicos sin bajar |
| la constructora, ejemplo más completo | `~/EditorVideosPro/cache/sl-segundo/sonido.py` (segundo video, en curso, sin aprobar) | Lo mismo, más el refuerzo de la música en los tramos sin voz. Ojo: baja 4 dB los efectos chicos, al contrario de la V8 |
| Iteria | `motion_kit/biblioteca/iteria-v19/sonido.py` (VIDEO 12 v3) | Favoritos de CapCut, música CC BY, Earshot «launch-grade» |
| Abogado el abogado | `motion_kit/biblioteca/abogado-c1060/sonido.py` (C1060 v2, «me gusta») | EQ de voz por medición, efectos CC0 bajos, música de cine baja |

`motion_kit/plantilla/sonido.py` es el ejemplo del VIDEO 5 de Iteria. No se copia tal cual: no tiene música y todavía usa los «pop» 148 y 156 que Juan descartó el 10-nov.

## La lista de eventos `EV`

Cada evento es `(t, archivo, dB)` o `(t, archivo, dB, {opciones})`.

- **`t`** es el segundo del programa. Lo normal es `T(i) ± x`, donde `T(i)` es el inicio de la palabra `i` en `palabras_prog.json`. Los cortes de toma van como segundo fijo sacado del EDL, y ese número se queda viejo si el montaje cambia: hay que revisarlo en cada versión.
- **`archivo`** es el nombre dentro de la carpeta de Openverse, o `"g/archivo.wav"` para el paquete Glow.
- **`dB`** es la ganancia de ese efecto antes del ducking.
- **`"pico": True`** hace que el PICO del sonido caiga en `t`. Va en los sonidos que crecen: riser, swell, whoosh largo, caída de sub. Sin `pico`, lo que cae en `t` es el arranque del sonido.
- **`"dur": s`** corta el sonido a `s` segundos (por defecto, 2,5 s). Sirve para que un brillo o un tecleo duren lo que dura la animación.
- **`"barrido": (a, b)`** panea de `a` a `b` (−1 izquierda, +1 derecha). En la V8: la familia entra por la izquierda y los amigos por la derecha.
- Todo efecto termina con un fundido de 30 ms.

**Antes o después del evento.** El sonido de un movimiento empieza ANTES de la palabra (el swoosh del par que vuela va en `T − 0,1`). El golpe va en el ATERRIZAJE (`T + 0…0,05`), no cuando la animación arranca. El brillo va después (`T + 0,2…0,5`).

**Grandes y chicos.** `GRANDES` es el conjunto de sonidos de revelación (boom, riser, caída de sub, swell). En el bucle de mezcla, los que no son grandes ni llevan `pico` reciben un ajuste: 0 dB en la V8 de la constructora y −4 dB en el VIDEO 12 de Iteria. Ver `decisiones_y_pendientes.md`, punto 1.

**Los efectos también ceden ante la voz.** `duck = 1 − k × (envolvente de la voz)`: con `k` = 0,18 bajan como mucho 1,7 dB cuando ella habla (la constructora); con 0,35 bajan 3,7 dB (Iteria y abogado).

## La música dentro del `sonido.py`

1. **Arranque.** El script recibe la pista y, si se quiere, el segundo de arranque: `sonido.py "<carpeta>/<pista>.mp3" <segundo>`, con la ruta relativa a `~/EditorVideosPro/cache/`. Sin el segundo, busca el bombo más fuerte (energía por debajo de 140 Hz) entre los 4 y los 70 s y lo pone en el cuadro 0.
2. **Nivel de partida.** Mide la pista en el tramo que va a usar y la lleva a −8,5 LUFS. Así los números del ducking valen para cualquier pista.
3. **Sitio para la voz.** Pasa-altos en 32 Hz, −3,5 dB en 2,4 kHz y −1,5 dB en 380 Hz.
4. **Ducking.** Sigue a la voz: baja en 50 ms y sube en 350 ms. Bajo la voz queda a −17,5 dB. En las pausas sube a −9 dB en la constructora (`−17,5 + 8,5`) y a −11,5 dB en Iteria (`−17,5 + 6`).
   - El −9 de la constructora salió de una falla real: en Torre 3 v1 la pausa después de «parques infantiles» caía 4,2 dB y `nivel_parejo.py` lo marcó.
   - La nota vieja «ducking de −6 dB» estaba mal (cerrado el 28-nov).
5. **Huecos (`HUECOS`).** Lista de tramos `(a, b)` donde la música se calla, con 30 ms de fundido. Va un hueco de 0,34–0,44 s justo ANTES de cada cambio grande: entra una sesión, vuelve la persona, cae una cifra. La música vuelve con el golpe. Sale de las refs DgP3, DfHj y Dd_Uh.
6. **Tramos sin voz (`SOLO`).** Donde solo hay música (una sesión de tomas, el cierre), la música sube +5,5 dB con rampas de 0,25 s. Sin eso esos tramos quedaban 5,7 dB por debajo y el control de nivel fallaba (segundo video, 30-nov).
7. **Entrada y salida.** Entra con 50 ms de fundido y sale con el logo.
8. **Estéreo.** La voz es mono y deja la mezcla «casi mono». Se abren los lados de la música (×2,2 en la constructora y abogado, ×1,8 en Iteria) y los de los efectos (×2,4 en la constructora, ×2,2 en Iteria). La voz se queda al centro.
9. **Salida.** `limitar(vz + mix, SR)` → `comp/mezcla.wav` en 24 bits. El script imprime cuántos efectos puso y el volumen integrado. Después `codificar.py` une audio y video sin volver a renderizar.

**El silencio también se usa.** En un «silencio visual» se corta hasta la música durante 2–4 cuadros. El abogado C1060 deja la música callada después del choque y la devuelve en 0,35 s.

## Elegir la música

1. **Buscar** en Openverse con `--musica --con-credito`. Jamendo llama «mp32» a su MP3; el script lo guarda como `.mp3`.
2. **Elegir con Earshot `rank`** contra una descripción del ánimo que usan las referencias, siempre sin voz cantada:
   - **Iteria:** trap beat o corporativa inspiradora, «confident and cool», 108–114 BPM.
   - **la constructora:** funk, trap, techno o corporativa, «confident and cool», 100–110 BPM.
   - **Abogado:** música de cine CC0 (C1051 v2 usó «FILM SCORE», de Freesound).
3. **Si Juan rechazó la música anterior o no ha elegido,** se le dan 3 opciones para oír. En Torre 3 v1 dijo «ese audio de fondo» y las opciones quedaron en `MATERIAL/1_VIDEOS_ENTREGADOS/constructora/pruebas/torre3_musica_opciones/`.
4. **Arranque.** Se busca el punto que deja el bombo más fuerte en el cuadro 0 y más cortes sobre el pulso (±80 ms). En el VIDEO 12 fue el segundo 4,44 de la pista.
5. **Crédito.** Si la pista es CC BY, va el archivo de créditos junto al video (ver `licencias.md`).

| Video aprobado | Pista | Licencia | Resultado |
|---|---|---|---|
| Iteria VIDEO 12 v3 | «electronique beat hip hop», dj beck, desde 4,44 s | CC BY | Earshot «launch-grade», sonido en el 94 % de los eventos visuales |
| la constructora Torre 3 V8 | «808 Mafia Type Beat – All Out», Soundrider/Dope, desde 29,54 s | CC BY 3.0 | «launch-grade» 92 % (medido en la V7). Era la opción 3 de 3; Juan no ha elegido |
| la joyería argollas | «Not Enough Luxury», J1* | CC BY | «close» 90 % |
| Abogado C1051 v2 | «FILM SCORE» | CC0 | «launch-grade» |

**Música tranquila y fotos** (lección del apto modelo, 23-nov): con una pista calmada de ~126 BPM cada foto necesita al menos un pulso entero. Con la pista de 111 BPM gustaron fotos de 0,18 s.

## Música de un reel de referencia (ADR-0013)

Solo cuando Juan lo pide con sus palabras («con esa misma música»). Vale para ese reel y nada más:

- la pista se extrae dentro del contenedor y se trata como dato no confiable;
- no entra a ninguna biblioteca ni se usa en otro video;
- se entregan DOS archivos: con música y sin música (solo efectos). El segundo es para subirlo y ponerle el audio desde Instagram con «Usar audio», que es la vía con licencia;
- si Juan ya editó el video en CapCut con su audio, se conserva SU audio y se cambia solo lo que pidió.

## El editor general (`evp`)

Los proyectos que van por la CLI y no por `motion_kit` ponen la música así:

- `uv run evp licencia registrar -c <cliente> --medio <sha> --titulo "…" --tipo musica --licencia "…" --usos redes --prueba <ruta o URL>`
- `uv run evp musica poner -p <ref> --medio <sha> [--inicio-s 0] [--ducking-db 14]`

Sin licencia registrada, `evp` se niega a poner la música (`MUSICA_SIN_LICENCIA`).

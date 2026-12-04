# La cadena de la voz

La voz es lo único que no se puede rehacer. Juan publica apenas recibe el video, así que una falla de voz llega al público antes de que alguien la oiga. Pasó con el reel C1058 v3 del abogado (13-nov): «el audio se baja y se sube… ya subí el video, pailas».

## Los pasos, en orden

| # | Paso | Dónde vive | Números | Por qué |
|---|---|---|---|---|
| 1 | Fuente | `proyecto.json` del video | El archivo del micrófono si existe, sincronizado por correlación. Si no hay, el audio del celular o de la cámara | Regla de Iteria n.º 5 |
| 2 | Declip con margen | `"declip": true` → `motion_kit/plantilla/prep.py` | `aformat=sample_fmts=fltp,adeclip,volume=-6dB` antes de guardar en 16 bits | Sin los −6 dB, los picos reparados (+5 dB) se cortan otra vez al guardar y el declip no hace nada (C1060, 27-nov: en C1051 quedaron 442 de 443 muestras a tope). Comprobación: cero tramos planos a tope en `tmp/mic48.wav` |
| 3 | Limpieza | `herramientas/dfn/limpiar.py` (DeepFilterNet3, ADR-0011), clave `dfn_db` | Juan 28 · abogado 20–22 · gerente de la constructora 16 (valores de los `proyecto.json` entregados) | Menos atenuación deja la voz más natural. Nunca un compresor ANTES de limpiar: levanta el ruido del cuarto (VIDEO 5) |
| 4 | Parecerse a su micrófono | `herramientas/dfn/realzar.py` (usa `igualar.py`) | SOLO la voz de Juan grabada sin micrófono. Con otra persona: `"realzar": false` | Copia la curva del micrófono de Juan; en otra voz la deforma |
| 5 | EQ por medición | `motion_kit/biblioteca/abogado-c1060/bandas.py` · `herramientas/dfn/medir_voz.py` | Se mide la voz por bandas contra una voz aprobada y se corrige LA MITAD de la diferencia. C1060: −2,5 dB en 190 Hz, +2 en 1,7 kHz, +3 en 3,6 kHz y repisa de +4 dB desde 7 kHz | C1058 salió con −44 dB en 5–8 kHz contra −29 de la voz aprobada: opaca. Con el EQ, el «aire» medido por Earshot pasó de −41 a −31 dB |
| 6 | Pasa-altos y puerta | `sonido.py` del proyecto | `highpass=f=70` + `agate` | Quita el retumbe y el piso entre frases |
| 7 | Nivelar | `herramientas/dfn/nivelar.py` → `nivelar(vz, SR)` | Seguidor por frase (ventana 1,6 s, hasta ±8 dB) + compresor 2,5:1 (ataque 5 ms, suelta 150 ms) | Quita la deriva entre frases y conserva la dinámica dentro de cada una. Nunca solo normalizar en bloque |
| 8 | Fijar el nivel | `sonido.py` del proyecto | Voz activa a −12,5 dB (Juan y la constructora) o −12,8 dB (abogado) | Ver «Niveles» |
| 9 | Limitar la mezcla | `limitar(vz + mix, SR)` | Techo 0,85 (−1,4 dBFS), suelta 80 ms | Un golpe fuerte ya no baja toda la mezcla |

Earshot `rank` no sirve para juzgar el tono de una voz: en C1060 puso primero la voz más opaca. El tono se decide con la medición por bandas.

**Ojo con `realzar.py`:** sin `--ref` busca la voz limpia de los VIDEOS 3 y 5 en `cache/iteria-v11` y `cache/iteria-v09`, y esas carpetas ya no existen. Hay que pasarle `--ref` con una voz limpia de Juan. Hoy queda una: `~/EditorVideosPro/cache/iteria-v19/comp/mic_dfn.wav` (VIDEO 12), y está en el caché, que se borra.

## Niveles

El código fija el nivel de la **voz activa** (los cuadros donde se habla), no el del archivo completo. Por eso el volumen integrado del MP4 final cambia según cuántas pausas y cuánta música haya:

| Quién habla | Voz activa en el código | Archivo final medido por Earshot |
|---|---|---|
| Juan (Iteria) | −12,5 dB | −12,5 LUFS (VIDEO 12 v3) |
| Gerente de la constructora | −12,5 dB | −12,6 LUFS (Torre 3 V7, la última crítica guardada) · −12,0 (segundo video v5) |
| Abogado el abogado | −12,8 dB | −14,1 LUFS (C1060 v2, con música baja) |
| el joyero (la joyería) | — | −12,2 LUFS (v1 a v3) |

- **Nunca por debajo del nivel crudo de quien habla.** El micrófono de Juan sale a −12,7 LUFS y el abogado a −13,2. La meta vieja de −16 LUFS le bajaba la voz 3,5 dB en cada entrega. Juan, 14-nov: «no me lo bajes porque está muy bien».
- Las referencias están en −14,1 / −14,2 LUFS. Es un dato de contexto, no una meta: no se baja la voz para llegar a −14.
- Earshot acepta entre −16 y −9 LUFS para web.

## Lo que se pega después del render

Una tarjeta de cierre, una intro o una música pegada después entran con otro volumen. En C1058 v3 el cierre entró 9,2 dB más fuerte que el final de la voz.

- El cierre va **4 dB por debajo del cuerpo**, sin su arranque mudo (`-ss 0.5`). Lo hace `motion_kit/biblioteca/abogado-c1060/final.py`, que mide los dos tramos antes de pegar.
- La cola visual después de la última palabra nunca queda vacía: se llena con un timbre, un golpe grave o un riser con licencia. En C1059 v2 un segundo de cola más el arranque mudo del cierre dejaron un hueco de −25 / −32 dB y el control marcó +6,3 dB.
- Después de pegar, se vuelve a correr `nivel_parejo.py` sobre el archivo pegado.

## Tiempos de palabra: de aquí sale la sincronía de todo

Los efectos, los subtítulos y los motions leen los mismos tiempos: `palabras_prog.json`, que `sonido.py` consulta con `T(i)`. Si esos tiempos están mal, todo suena y se ve tarde a la vez. La skill `subtitulos` es la dueña de cómo se miden; aquí va lo que el sonido necesita saber.

- **30-nov, segundo video de la constructora:** faltaban los pesos del alineador y `palabras_prog.json` traía tiempos ESTIMADOS. Los textos y sus sonidos salían hasta 0,68 s tarde (v4). Se arregló en la v5 midiendo la voz real.
- **Cómo se midió:** whisper palabra por palabra (`-ml 1 -sow`) sobre `fuente/voz_master.wav`, **una pasada por frase**. Una sola pasada sobre el archivo entero junta las palabras que vienen después de un tramo largo sin voz (allí, 12 s de solo música).
- **Cómo se comprobó:** un cuadro del MP4 final en el instante en que se dice cada palabra clave (`MATERIAL/1_VIDEOS_ENTREGADOS/constructora/pruebas/SL_AltosColina_v5_sincronia.jpg`).
- **Antes de fiarse de `T(i)`:** si existe `palabras_prog_estimado.json` o el alineador no corrió, los tiempos no son reales. Se miden primero.
- Los tiempos por palabra de una pasada normal de whisper tienen ±0,3–0,7 s de error. No sirven para cortar retomas ni como guardia.

## La voz final, transcrita (control obligatorio)

Se transcribe el MP4 FINAL (con música y efectos encima) y se compara con la lista de palabras del proyecto. Sirve para descubrir que un efecto o la música tapó una palabra.

- Whisper corre dentro del contenedor `evp-media` (no está instalado en el Mac). Cada proyecto trae su script: `whisper_final.py` en la constructora y `verif_palabras.py` en Iteria (`motion_kit/biblioteca/iteria-v19/`).
- **Esos scripts no son genéricos:** traen fijas la ruta de `palabras_prog.json` y la carpeta de salida del video para el que se escribieron. El de `sl-segundo` todavía apunta a `cache/sl-torre3/`. Al copiarlo, se cambian las dos rutas.
- Whisper se salta palabras cortas al azar («el», «y»). Si falta una, se mide la voz contra el resto en esa ventana antes de culpar a un efecto.
- Whisper inventa un «Gracias» o «gracias por ver el video» sobre la tarjeta de cierre. Se ignora.
- Un tecleo encima de una palabra dicha la tapa para whisper (VIDEO 2 de Iteria): el tecleo empieza en la frase que se teclea, no antes.

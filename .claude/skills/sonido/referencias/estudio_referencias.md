# Lo que hacen las referencias de Juan con el sonido

Tres estudios medidos con Earshot `timeline` y una ficha por video. Describen lo que hacen los editores que a Juan le gustan. **No son órdenes:** donde un estudio chocó con una frase de Juan o con un video aprobado, ganó Juan (ver el final de este archivo).

Una advertencia sobre las etiquetas de Earshot: son pistas, no verdades. En el estudio del 29-nov, entre el 30 y el 60 % de los «golpes» que etiquetó eran el bombo de la música. El tipo real de cada efecto es el que un analista confirmó mirando el cuadro.

## 1. Las 140 referencias de Iteria (27-nov)

Datos: `~/EditorVideosPro/cache/sonido/refs_timeline/<video>.json` y `~/EditorVideosPro/cache/estudio_total/sonido_resumen.md`. Scripts: `motion_kit/biblioteca/estudio_total/scripts/sonido_refs.py` y `sonido_resumen.py`.

| Medida | Valor |
|---|---|
| Volumen integrado | −14,1 LUFS (casi todas entre −14,2 y −14,1) |
| Música presente | 92 % del tiempo (mediana) |
| Voz presente | 79 % del tiempo |
| Tempo de la música | ~114 BPM (casi todas entre 95 y 126) |
| Cortes con un golpe FUERTE (10 dB o más sobre la cama) a ±100 ms | 32–35 %, contra 17 % al azar |
| Cortes sobre el pulso de la música | 35 %, contra 20 % al azar |
| Cortes sin ningún sonido | 5 % |

**Lo que suena en los cortes** (±150 ms, sin contar la voz): «pop» de mensaje o interfaz 76 · golpe orquestal 42 · whoosh de latigazo 35 · bombo 19 · caída de sub 17 · golpe seco 16 · redoblante 14 · burbuja 13 · uplifter 5.

**Por tipo de momento:**
- Latigazo o transición rápida → whoosh de latigazo.
- Revelación o palabra gigante → caída de sub o golpe seco.
- Interfaz, notificación o chat → «pop» de mensaje o ding. Es lo más usado en las refs. Juan pidió cambiarlo por un toque seco.
- Antes de un cambio de bloque → platillo al revés o riser de 0,5–1 s que termina en el corte.
- Gancho → golpe orquestal + caída de sub en el cuadro 0.

**Lectura:** solo 1 de cada 3 cortes lleva un golpe fuerte; los demás van sobre la cama de música y voz o con un toque suave. Y los cortes caen en el pulso 1,7 veces más que al azar.

## 2. Los 30 reels inmobiliarios (28-nov)

Datos: `~/EditorVideosPro/cache/sonido/refs_timeline/refs_constructora_nov28__*.json`.

| Medida | Valor |
|---|---|
| Volumen | −14,2 LUFS (mediana) |
| Música presente | 89 % del tiempo |
| Tempo | ~104 BPM (la mayoría entre 86 y 126) |
| Género y ánimo | funk, trap, techno y corporativa inspiradora; casi siempre «confident and cool», a veces «aggressive» |
| Cortes con golpe fuerte (±100 ms) | 34 % |
| Qué suena en los cortes | «pop» de mensaje, caída de sub, whoosh de latigazo, bombo, golpe seco, campanita, ding de notificación |

## 3. Las 34 referencias de subtítulos, cámara y sonido (29-nov)

Estudio a 30 cuadros por segundo con 7 analistas: `~/EditorVideosPro/cache/estudio_nov29/analisis/grupo_N/<id>.md` (la sección D de cada archivo es el sonido). De cada ref se recortaron sus efectos: `~/EditorVideosPro/cache/sonido/sfx_refs/<id>/` (un WAV por efecto y `efectos.json`, 419 en total).

**Esos WAV son solo el molde.** Llevan la voz y la música de otra persona debajo y no tienen licencia. Juan pidió dos veces sacar los sonidos de sus referencias (DgP3: «revisa si los podemos extraer»; la joyería v3: «como los de mis referencias»). Se extrajeron para estudiarlos y en el video va un gemelo con licencia.

**La regla que se repite en los 7 grupos:** el sonido va solo en los eventos grandes y marca el FINAL de la animación, no su arranque.
- cuadro 0;
- un sonido por objeto o tarjeta;
- un obturador por foto;
- un swell que llega a su pico en la palabra clave;
- la música se calla 0,4 s antes de un cambio de tema;
- una caída de sub al abrir un capítulo;
- un whoosh en el latigazo;
- el subtítulo chico (la voz transcrita) NUNCA suena.

Las refs llevan entre 15 y 40 efectos por minuto. Nuestros videos aprobados llevan muchos más (ver abajo).

## 4. La ficha DgP3JQRyANn (duelo de dos asesores)

Juan: «me gustó los efectos de sonidos». En ese video el 89 % de los efectos tiene un motivo visible, y van a la IMAGEN, no al pulso de la música. Es el mejor ejemplo de «sonido con motivo».

| Código | Regla (tal como está en la ficha) | Con qué dice la ficha que se hace |
|---|---|---|
| S1 | Cuadro 0: golpe grave + agudo | `g/click_big` + golpe sordo CC0 |
| S2 | Palabra que entra en tren: golpe o pop en su ATERRIZAJE (cuadros 5–6), no en el cuadro 0 | `g/click_big` o pop CC0 |
| S3 | Estrobo: un tic agudo por cada apagón | `g/tap_01` |
| S4 | Corte de la persona a B-roll: golpe 1–3 cuadros después. Al volver a la persona: nada, manda la voz | `g/click_01` |
| S5 | Enumeración de un dato o de lugares: un pop por palabra clave cada ~0,5 s, el último más fuerte | pop CC0 o `g/tap_02` |
| S6 | Palabra de lujo o adjetivo de venta: pop suave | pop CC0 |
| S7 | Palabra polémica: scratch, una sola vez por video | scratch CC0 |
| S8 | Látigo o palabra de reacción: whoosh que CRECE 1 s y estalla en el corte | `g/whoosh_deep` con `pico` en el corte |
| S9 | Implosión de texto: whoosh + golpe + boom grave de cola | `g/whoosh_smooth` + `g/click_big` + caída de sub CC0 |
| S10 | Cambio de sección: la música calla 0,35–0,45 s antes | `HUECOS` en `sonido.py` |
| S11 | Jump-cut: un pop que lo tapa | pop CC0 |
| S12 | Llamado final: golpe sobre el gesto | `g/click_big` |

**El «pop» de esta ficha está sin resolver.** La ficha pide pop en S2, S5, S6 y S11, y a Juan le gustaron los sonidos de este video. Pero el 10-nov, en Iteria, Juan descartó los «pop». En la V8 aprobada de la constructora los toques son los secos del paquete Glow (`g/tap_01`, `g/click_01`, `g/click_soft`) y hay un solo pop, el del regalo que se abre. Mientras Juan no diga otra cosa, se hace como en la V8. Está en la lista de dudas de `decisiones_y_pendientes.md`.

Otra ref que le gustó: DfKmqvsiIbf, por la campana de vidrio en la palabra clave.

## 5. la joyería v3 (28-nov): gemelos CC0 de sus referencias

- `foley_whoosh_clothes`: el velo que cae.
- `sparkling_star_01` y `04`: destellos sobre las argollas.
- `glass_ding_toast_with_champagne_glasses`: brindis en «matrimonio».
- `glass_ding`: un destello corto.
- `dullthud`: los golpes de cámara.

Están en `MATERIAL/5_RECURSOS/efectos_sonido/openverse/`, con su registro.

## Dónde el estudio perdió contra Juan

| El estudio decía | Juan dijo o aprobó | Queda |
|---|---|---|
| «Solo 1 de 3 cortes lleva golpe» → bajé el VIDEO 12 de 103 a 65 efectos, sin música | 28-nov: «falta como sonidos… colócale una música… hazlo genial» | El «1 de 3» limita solo los golpes GRANDES. El total va rico |
| 15–40 efectos por minuto (34 refs) | Torre 3 v3, 30-nov: «¿dónde están los efectos de sonido?»; aprobó la V6 con 94 efectos en unos 35 s | El conteo de las refs no es un techo |
| El efecto más usado en las refs es el «pop» de mensaje | 10-nov, Iteria: los «pop» 148 y 156 no le suenan bien; pidió clics y toques secos y sencillos | Toque seco |
| Las refs están a −14 LUFS | 14-nov: «no me lo bajes porque está muy bien» | La voz se queda en su nivel |

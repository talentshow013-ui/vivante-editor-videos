# Bloopers: tomas falsas y retomas

Hoy «blooper» significa la toma falsa que se CORTA. Usar los bloopers como contenido no está estudiado (sección 5).

## 1. Reglas ya establecidas

1. **No se cortan palabras suyas.** VIDEO 3 v1, rechazado: «me dejas con la boca… no termino de decir», «cortas partes importantes».
   - Los incisos se quedan: «prácticamente», «que hemos venido hablando…», «volviendo al pasado», «¿verdad?», «podemos decir», «en realidad». Cortarlos suena roto.
   - `quitar` va vacío en `proyecto.json`.
   - Él casi no hace pausas, así que recortar silencios ahorra unos 2 s. Que el final dure casi lo mismo que el crudo es lo esperado.
2. **Solo silencios profundos:** `umbral_corte` 0,25, `pausa_min` 0,35, cola de 0,16 s y 0,08 s antes de hablar (`prep.py`).
3. **Solo retomas verificadas,** con `cortes_mic` `[[a, b]]` en segundos del MICRÓFONO y escuchadas con whisper. Ejemplo: «nos tiene que… / nos tiene que quitar, son las tareas».
4. **Se buscan ANTES de construir el motion.** VIDEO 12: «¿cortaste donde me equivoqué?». Whisper había fundido «todavía faltan tres meses… todavía faltan tres días» en una sola frase y nadie lo vio.
5. **Nunca se corta por índice de palabra.** Los tiempos por palabra de whisper se corren ±0,3–0,7 s. En el VIDEO 11, `quitar` [52-54] se comió «…vicios el cual esté» y [144-149] se comió «es ahí donde».
6. **Palabras dichas rápido** («que esté») funden sus vocales: nunca se corta entre ellas.
7. **Arranque limpio.** VIDEO 5 v1, «muy mal video»: las tomas falsas se colaron en el segundo 0–1.
   - `inicio` es una palabra que venga DESPUÉS de un silencio real. Si `prep.py` avisa «ARRANQUE SIN SILENCIO», se elige otra.
   - Whisper funde la toma falsa con la buena: se transcribe de nuevo con `-ot <ms>` desde la buena y se pone `voz_desde` en `proyecto.json`.
   - Si Juan da el segundo de inicio y de fin, se respeta.
   - La guardia de `prep.py` adelanta el inicio si la voz real arranca más de 0,3 s después del corte.
8. **El final también:**
   - si hay otra toma después del cierre, se corta y el video termina antes;
   - el «Gracias.» del final casi siempre lo inventa whisper. `prep.py` lo quita si la voz limpia no suena ahí (< −40 dB).
9. **El editor propone, Juan decide.** En el flujo `evp` nunca se aprueba un corte por cuenta propia.

## 2. Cómo se tapa el salto (esto sí es cámara)

- **En el kit:** el cambio de encuadre de `ZOOM_P` cae en el corte. Menos cortes dan menos saltos y el video se ve «plano»: por eso la cámara del cliente (sección 5 del `SKILL.md`) va igual aunque casi no haya cortes.
- **Con dos cámaras (abogado):** el cambio de cámara va siempre en un corte del EDL o en un límite de escena. El corte de una retoma es uno de esos cortes.
- **En `evp`:** `lt ajustes --punch-in si` cubre los saltos, solo si el material tiene resolución de sobra.
- **Con B-roll encima del corte:** qué B-roll va es de `motion-graficos`.

## 3. Cómo se detecta una retoma (receta del kit)

| Paso | Qué | Con qué |
|---|---|---|
| 1 | Lista los huecos de más de 0,45 s entre palabras | transcripción numerada de `estudio.py` |
| 2 | Transcribe esos tramos del audio ORIGINAL, palabra por palabra | `whisper-cli -ml 1 -sow -dtw` con `large-v3-turbo`, en el contenedor |
| 3 | Mira la energía cada 5 ms y busca el silencio real | ejemplo: el cierre antes de la misma palabra, «esté \| conectado», a 15,925 y 16,825 s, ambos a −47 dB |
| 4 | Si una frase se repite corregida, corta en un silencio que exista en LAS DOS tomas | `cortes_mic` en `proyecto.json` |
| 5 | Después de `prep.py`, transcribe `comp/voz.wav` y compara palabra por palabra | `retiempo` puede correr palabras |
| 6 | Sobre el MP4 final, verifica que estén todas las palabras, menos las de las retomas cortadas | `motion_kit/biblioteca/iteria-v19/verif_palabras.py` |

Whisper también se salta palabras cortas al azar («el», «y»). Antes de culpar a un corte, se mide la voz en esa ventana.

## 4. En el editor general (`evp`)

- `evp transcribir -p <ref> --todos` detecta silencios, respiraciones, muletillas, retomas y falsos arranques. **Nunca crea cortes.**
- Reglas del detector (`src/evp/transcripcion/retomas.py`):
  - las frases se separan por pausas de ≥ 0,7 s o por la puntuación;
  - **retoma:** Jaccard de palabras de contenido ≥ 0,34, o 2 de los 3 primeros tokens iguales, contra las 4 frases siguientes dentro de 45 s;
  - **falso arranque:** una frase de menos de 4 s que empieza igual que la siguiente;
  - por defecto se conserva la ÚLTIMA toma completa.
- `evp candidatos listar -p <ref> --tipo retoma|falso_arranque|sonido_no_transcrito`: voz sin palabras de ≥ 0,5 s significa volver a escuchar. Un «silencio» con voz no transcrita no se propone como corte.
- Flujo: `evp editar proponer` → resumen «lo que pediste / lo que decidí yo» → `evp revision crear` y `evp revision abrir` (él aprueba cada corte en una página local) → `evp revision aplicar` con el archivo que exportó ÉL.
- El detector también propone muletillas. A Juan NO se le cortan (regla 1), salvo que lo pida.

## 5. Bloopers como contenido: sin estudiar

No se midieron en ninguna tanda de referencias y el kit no tiene ninguna técnica de blooper. **No se inventa una.** Primero se le pregunta a Juan, de a una pregunta si hace falta:

1. ¿Quieres bloopers en tus videos, o solo que corte bien las equivocaciones?
2. Si sí, ¿dónde? Al final después del logo, como gancho, o en un reel aparte de detrás de cámaras.
3. ¿En qué clientes? Iteria (marca personal), el abogado (imagen seria y privacidad), la constructora.
4. ¿Cuánto? ¿Un blooper de 1–2 s o un montaje de varios?
5. ¿Con qué tono? Con un sonido, con texto encima, congelado, o crudo.
6. ¿Guardo aparte las tomas falsas que corto, por video, para usarlas después? Hoy no se guardan.

Y se le piden 3–5 reels donde le guste CÓMO usan los bloopers, con el segundo exacto. Cuando lleguen se estudian igual que las demás referencias y recién ahí se escribe aquí la técnica con sus números.

Lo que aplica aunque haya bloopers: la privacidad del abogado (nunca el acusado, nombres ni lugares), nunca una cara de Juan generada por IA, y el corte de la voz principal sigue las reglas de la sección 1.

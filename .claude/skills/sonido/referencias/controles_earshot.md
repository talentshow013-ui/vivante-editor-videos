# Los controles de audio y cómo se leen

Son tres y van en este orden sobre el MP4 FINAL (el que se va a entregar, ya con el cierre pegado si lo hay). Cada uno detecta algo que los otros dos no ven. Si alguno falla, no se entrega.

| # | Control | Qué detecta | Qué NO detecta |
|---|---|---|---|
| 1 | `nivel_parejo.py` | La voz que se apaga o crece, un cierre o un tramo que entra a otro volumen | Si la mezcla está bien hecha |
| 2 | Earshot `critique` | Volumen total, música, sonido en los cortes, graves, estéreo, sonidos sintéticos | La voz que se apaga (por eso existe el control 1) y las palabras tapadas |
| 3 | Whisper sobre el final | Una palabra que un efecto o la música tapó, o que un corte se comió | Todo lo demás |

## 1. `nivel_parejo.py`

Mide el volumen a corto plazo (ventanas de 3 s) solo donde hay sonido activo. Imprime la curva segundo a segundo respecto a la mediana, una línea con el rango y el peor salto, y al final `✓ nivel parejo` o `✗ EL AUDIO BAJA Y SUBE` con la causa. Sale con código 1 si falla.

| Lo que mide | Límite | Si falla, casi siempre es |
|---|---|---|
| Rango p5–p95 del corto plazo | 4,5 dB | La voz sin nivelar: empieza fuerte y se apaga. Se pasa por `nivelar` |
| Diferencia entre dos ventanas seguidas de 3 s | 4 dB | Algo pegado o un tramo distinto, en el segundo que el mensaje indica |

Causas reales de un salto, todas ya vividas:

- **Cierre pegado sin igualar** (C1058 v3: +9,2 dB). El cierre va 4 dB por debajo del cuerpo.
- **Cola vacía antes del cierre** (C1059 v2: +6,3 dB). Se llena la cola y se le quita al cierre su arranque mudo.
- **Pausa larga de la voz con la música muy abajo** (Torre 3 v1: caía 4,2 dB). La música en las pausas sube a −9 dB.
- **Tramo de solo música** (segundo video de la constructora: 5,7 dB por debajo). La música sube +5,5 dB en esos tramos.

El script acepta `--max-rango` y `--max-salto`, pero la regla de entrega se mide con los límites de fábrica.

## 2. Earshot `critique`

Compara la mezcla con un perfil de **7 películas de lanzamiento que trae Earshot**, no con las referencias de Juan. Sus rangos son los de esas 7 películas. Se le puede pasar otro perfil con `--profile`, pero todavía no hemos construido uno con las refs de Juan (pendiente).

**Veredictos:** `launch-grade` (90 % o más de las medidas en rango y nada crítico) · `close` (75 % o más, nada crítico) · `needs work` (50 % o más) · `not launch-grade`.

**Gravedad de cada marca:** `critical`, `major`, `minor`.

**La puerta de entrega:** ningún `critical` y ningún `major` en el grupo de volumen (`lufs_i`, `true_peak`, `lra`, `crest_lu`). **La meta:** `launch-grade`. Cualquier otro `major` se diagnostica y se le reporta a Juan con su causa; no se esconde.

| Medida (clave en el JSON) | Rango que Earshot da por bueno | Nuestros videos | Si la marca |
|---|---|---|---|
| Volumen integrado (`lufs_i`) | −16 a −9 LUFS | −12,0 a −14,1 | Revisar el nivel de la voz. Nunca se arregla bajándole la voz a Juan |
| Pico real (`true_peak`) | 0 dBTP o menos | −1,0 (segundo video v5) | Falta el limitador al final |
| Música presente (`music_frac`) | 62 % o más | 100 % con música; 12 % sin ella (VIDEO 12 antes de ponérsela: `critical`) | Si Juan dijo que la pone él, es lo esperado: se le avisa y no se «arregla» |
| Sonido en los eventos visuales, ±100 ms (`cuts_with_sound`) | 45 % o más (mediana de sus películas: 81 %) | 94 % VIDEO 12 y Torre 3 V7 · 74 % segundo video v5 · 25 % la joyería v2 (`major`) | Hay cortes mudos: Earshot dice en qué segundos. En la joyería se añadieron dos golpes sordos y un destello |
| Golpes salientes por segundo (`hit_rate`) | Hasta 1,86 | Ver la tabla de abajo | Leer la sección siguiente antes de tocar nada |
| Sonido real (`p_real`) | 0,77 o más | 0,87 a 0,99 | Hay un efecto sintético: se busca con `realness` y se cambia |
| Ancho estéreo (`side_to_mid_db`) | −15,5 a −4 dB | −11,7 (segundo video v5) | «Casi mono»: se abren los lados de la música y se panean los whooshes |
| Graves, brillo y aire (`band_sub`, `band_low`, `band_air`…) | Varios | Suelen salir `minor` | Se anotan; no frenan la entrega |
| Primer sonido (`first_sound_s`) | 0,58 s o menos | 0,01 s (segundo video v5) | El cuadro 0 quedó mudo |
| Silencio al final (`end_silence_s`) | 2,15 s o menos | 0,06 s (segundo video v5) | Cola vacía |

Las críticas se guardan con `--out` en `~/EditorVideosPro/cache/sonido/critica_<video>_<versión>.json`. La clave `text` trae la tabla ya armada y `actions` la lista de arreglos por orden de importancia.

Cada llamada a Earshot carga los modelos de nuevo (20–40 s). Para muchas consultas, una sola llamada: `rank` sobre una carpeta entera.

## La marca de «demasiados golpes» (`hit_rate`)

Es la marca que más confunde, porque parece decir «quita efectos» y casi nunca es eso.

- Earshot cuenta TODOS los ataques salientes de la mezcla: las sílabas de la voz, el bombo de la música y los efectos.
- Su mensaje cita «refs 0,10 a 1,66 por segundo», pero el rango que da por bueno llega a 1,86. En nuestras críticas guardadas, 1,79 pasó sin marca y 1,88 salió `major`.
- La prueba de que cuenta la voz: la voz SOLA de la joyería, sin un solo efecto, dio 2,09 golpes por segundo (`critica_gl_voz.json`).
- La prueba de que bajar efectos no la mueve: en Torre 3 se bajaron los efectos chicos 6 y hasta 9 dB y el número siguió en 2,00.

| Video | Golpes/s | Veredicto | Efectos chicos |
|---|---|---|---|
| Iteria VIDEO 12 v3, con música | 1,70–1,72 | `launch-grade`, sin marca | −4 dB |
| Abogado C1060 v2 | 1,57 | `launch-grade`, sin marca | — |
| la joyería v1 a v3 | 2,04 | `close`, con la marca | — |
| la constructora Torre 3 v1 a v4 | 1,91–2,03 | `close`, con la marca | −6 dB hasta la v3; sin bajar desde la v4 |
| la constructora Torre 3 V6 y V7 (aprobadas) | 1,88–1,94 | `launch-grade`, con la marca | sin bajar |
| la constructora segundo video v1 a v5 | 1,90–2,05 | `launch-grade`, con la marca | −4 dB desde la v2 |

**Qué se hace cuando sale la marca:**

1. Se revisa lo que sí es culpa de los efectos: una ráfaga en el arranque o el mismo sonido repetido sin que se vean letras o teclas. Eso se arregla.
2. Se mide la voz sola: `earshot critique` sobre `comp/voz.wav`. Si la voz sola ya está cerca del número de la mezcla, la marca es de la voz.
3. Si es de la voz, se deja y se reporta con esa explicación. **No se bajan ni se quitan efectos para apagarla:** cuando se hizo, Juan preguntó «¿dónde están los efectos de sonido?» (Torre 3 v3, 30-nov).

Honestidad sobre el punto 2: la voz sola se midió en la joyería. En la constructora la conclusión salió de la prueba de bajar los efectos, no de medir la voz sola.

## 3. La voz final, transcrita

Se transcribe el MP4 final y se cuentan las palabras contra `palabras_prog.json`. El resultado se reporta como «86/86 palabras». El detalle (qué script, sus rutas fijas y las mañas de whisper) está en `cadena_voz.md`.

## La tabla que recibe Juan

Corta, con números y sin adjetivos. Ejemplo real (Torre 3 V7): «parejo ✓ · 86/86 palabras · Earshot 92 %».

| Dato | De dónde sale |
|---|---|
| Volumen final en LUFS | `lufs_i` de Earshot |
| Nivel parejo: ✓ y el rango en dB | `nivel_parejo.py` |
| Veredicto de Earshot y su porcentaje | `verdict` y `score` |
| Marcas `major` que quedan, cada una con su causa | `actions` |
| Palabras oídas / palabras del guion | whisper sobre el final |
| Crédito de la música, si es CC BY | archivo de créditos |

## Lo que ningún control ve

- Si un sonido cae en el cuadro correcto del evento. Eso se revisa mirando: un cuadro del MP4 final en el instante de cada evento clave.
- Si el tono de la voz es opaco. Eso se mide por bandas (`cadena_voz.md`).
- Si el sonido elegido le gusta a Juan.

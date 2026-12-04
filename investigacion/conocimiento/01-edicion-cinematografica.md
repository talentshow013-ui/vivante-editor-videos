# 01 · Edición cinematográfica: oficio, look, color, sonido y entrega

> Base de conocimiento para el agente editor. Cubre **edición, look de cinematografía, color, sonido y entrega**. Motion graphics, tipografía y los playbooks por nicho los cubren otros documentos.
> Pipeline de referencia: **timeline JSON propio (EDL) como fuente de verdad → ffmpeg (corte, color, mezcla) → HyperFrames (HTML + GSAP, render determinista cuadro a cuadro, con alfa) → composición y entrega en ffmpeg.**
> Usuario en **Colombia**: red eléctrica de 60 Hz, contenido mayormente en español.
> Fecha de la investigación: septiembre de 2026.

## Convenciones de este documento

- **[VERIFICADO]**: dato comprobado en una fuente primaria u oficial, o en una fuente técnica reconocida. El enlace va al lado.
- **[CRITERIO DE OFICIO]**: práctica profesional habitual y opinión de editor. Son rangos de partida, no leyes. Se ajustan por pieza.
- Los frames se expresan a 24 fps salvo que se diga otra cosa. 1 frame dura 41.7 ms a 24 fps, 40 ms a 25 fps, 33.3 ms a 30 fps y 16.7 ms a 60 fps.
- Los nombres de campos del timeline JSON (`cut.reason`, `audio.split_offset_f`, etc.) son **propuestas**. Hay que alinearlos con el esquema real del EDL.

---

## 1. Teoría de edición

### 1.1 La Regla de Seis de Walter Murch

[VERIFICADO] Murch (*In the Blink of an Eye*) prioriza así los criterios de un corte, con pesos explícitos. Si hay que sacrificar uno, se sacrifica de abajo hacia arriba ([No Film School](https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch); [Artlist](https://artlist.io/blog/eye-trace-and-rule-of-six-editing/)).

| # | Criterio | Peso | Pregunta que responde el corte |
|---|---|---|---|
| 1 | Emoción | **51 %** | ¿El corte es fiel a lo que el público debe sentir en este momento? |
| 2 | Historia | 23 % | ¿Hace avanzar la historia o el mensaje? |
| 3 | Ritmo | 10 % | ¿Cae en el momento rítmicamente "correcto"? |
| 4 | Eye-trace (rastro de la mirada) | 7 % | ¿El ojo del espectador encuentra el punto de interés del plano nuevo donde ya estaba mirando? |
| 5 | Plano 2D de la pantalla | 5 % | ¿Respeta la geografía de pantalla (eje, dirección de miradas y movimiento)? |
| 6 | Espacio 3D | 4 % | ¿Respeta la continuidad espacial real (posiciones, distancias)? |

La emoción, sola, pesa más que las otras cinco juntas. Un corte que funciona emocionalmente pero rompe la continuidad casi siempre vale más que uno impecable y sin emoción.

### 1.2 Cortar en la acción y cortar en el parpadeo

- [CRITERIO DE OFICIO] **Cortar en la acción (cut on action):** el corte cae *durante* un movimiento (se levanta, gira, abre una puerta). El movimiento enmascara el corte y el ojo lo sigue al plano siguiente.
  - Punto de corte típico: entre 1/3 y 2/3 del gesto.
  - En acciones rápidas se suele solapar de 1 a 3 frames de acción: el plano B repite brevemente lo último del A. Así el golpe "se siente" completo, porque el cerebro pierde unos frames en cada corte.
- [VERIFICADO] **Cortar en el parpadeo:** Murch observa que el parpadeo acompaña el ritmo del pensamiento. El oyente parpadea en el instante en que "entiende" la idea. El corte funciona como un parpadeo que separa ideas ([PremiumBeat](https://www.premiumbeat.com/blog/cutting-on-the-blink-editing-tips-from-walter-murch/)).
  - [CRITERIO DE OFICIO] En la práctica, se corta cuando el pensamiento del plano se completa: fin de frase + 4–10 frames. Si el hablante parpadea en una pausa de frase, ese parpadeo es un punto de corte natural.

### 1.3 Match cuts

[CRITERIO DE OFICIO]

| Tipo | Qué empareja | Ejemplo | Regla práctica |
|---|---|---|---|
| **Gráfico** | Forma, posición o color | Iris de un ojo → lámpara redonda | El elemento emparejado debe caer en la misma zona de pantalla (±5 % del ancho) y con tamaño parecido (±15 %). |
| **De acción** | Un movimiento continuo entre dos espacios | Lanza la toalla (spa) → la toalla cae en el apartamento | Se conserva la dirección y la velocidad del gesto, con corte a mitad del movimiento. |
| **De sonido** | Un sonido que se transforma en otro | Secador de pelo → turbina de avión | El sonido cruza el corte (J-cut o L-cut) y cambia de fuente en el pico o en la cola. |
| **Match de movimiento de cámara** | La dirección del movimiento | Dolly hacia adelante → dolly hacia adelante | Clave en inmobiliario: el espectador "sigue caminando" por la casa. |

### 1.4 J-cuts y L-cuts (split edits)

[VERIFICADO] En un **J-cut**, el audio del plano siguiente empieza antes que su imagen. En un **L-cut**, el audio del plano anterior continúa sobre la imagen del siguiente ([Wikipedia: J cut](https://en.wikipedia.org/wiki/J_cut)).

[CRITERIO DE OFICIO] Desfases típicos:

| Situación | Tipo | Desfase @24 fps | En segundos |
|---|---|---|---|
| Diálogo rápido, réplica | J o L | 2–8 f | 0.08–0.33 s |
| Mostrar la reacción del que escucha | L | 8–24 f | 0.33–1.0 s |
| Voz en off que entra sobre el plano anterior | J | 6–12 f | 0.25–0.5 s |
| Cambio de escena o locación (ambiente de la siguiente) | J | 12–48 f | 0.5–2.0 s |
| Cold open: sonido sobre negro antes de la primera imagen | J | 12–36 f | 0.5–1.5 s |
| Salida emocional (la música o la voz sigue sobre el plano nuevo) | L | 24–72 f | 1–3 s |

Una edición donde **todos** los cortes son "rectos" (audio e imagen cortan juntos) delata una edición automática. Una pieza profesional con diálogo suele tener entre 30 % y 60 % de sus cortes en split.

### 1.5 Jump cuts: cuándo funcionan

- [VERIFICADO] Regla de los 30°: entre planos sucesivos del mismo sujeto, la cámara debe moverse al menos 30°. Un cambio de focal menor de unos 20 mm con el mismo ángulo produce el mismo efecto de salto. Si no se cumple, el corte se lee como jump cut accidental ([Wikipedia: 30-degree rule](https://en.wikipedia.org/wiki/30-degree_rule)).
- [CRITERIO DE OFICIO] El jump cut **funciona** cuando:
  1. Es un estilo declarado desde el principio (vlog, talking head de YouTube o Reels).
  2. Comprime tiempo (el mismo encuadre, pasa el día).
  3. Expresa estado mental (ansiedad, urgencia).
  4. Se disimula con un **punch-in**: escala 110–120 % alternada entre bloques, sobre fuente 4K para no perder nitidez en salida 1080.
- **No funciona** si es involuntario en una pieza premium (testimonio de clínica, brand film). Ahí se cubre con B-roll o con cutaway a manos o detalles, o se usa un plano de otro ángulo.

### 1.6 Montaje: Eisenstein y el efecto Kuleshov

[VERIFICADO] Los cinco métodos de montaje de Eisenstein ([StudioBinder](https://www.studiobinder.com/blog/soviet-montage-theory/)):

| Método | Principio | Uso moderno |
|---|---|---|
| **Métrico** | Cortes por longitud fija, como compases. Se acelera acortando en proporción. | Montaje a tempo de música, cuenta regresiva. |
| **Rítmico** | La duración se ajusta al contenido y al movimiento dentro del plano. | Acción, deportes, promos. |
| **Tonal** | Cortes por la carga emocional o el "tono" (luz, forma, textura). | Brand films y piezas de mood. |
| **Sobretonal** | Combina los tres anteriores. | Clímax de tráiler. |
| **Intelectual** | Se yuxtaponen imágenes para crear un concepto que no está en ninguna. | Manifiestos, anuncios con metáfora. |

[VERIFICADO] **Efecto Kuleshov:** el espectador extrae de dos planos seguidos más significado que de uno aislado. El rostro neutro de Mosjoukine se leía como hambre, duelo o deseo según el plano siguiente (sopa, ataúd, mujer). Réplicas modernas confirman el efecto (Mobbs 2006, fMRI; Barratt 2016) ([Wikipedia](https://en.wikipedia.org/wiki/Kuleshov_effect)).

[CRITERIO DE OFICIO] Implicación directa: **la reacción define el significado.** En testimonios de clínica, el plano del resultado seguido de la mirada al espejo y una sonrisa crea emoción sin que nadie lo diga. En inmobiliario, la vista seguida de la persona que respira hondo vende el estilo de vida.

### 1.7 Ritmo, cadencia y duración media de plano (ASL)

[VERIFICADO] Cutting et al. (2011) midieron 160 películas de Hollywood entre 1935 y 2010 ([i-Perception, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803/)):

- La ASL bajó de **unos 10 s en los años 30 y 40 a menos de 4 s después de 2000**.
- La tendencia se da en los cinco géneros estudiados.
- Extremos de la muestra: *The Seven Year Itch* con 26.2 s y *Rocky IV* con 2.2 s.

[CRITERIO DE OFICIO] ASL objetivo por formato, como punto de partida:

| Formato | ASL típica | Rango de planos | Nota |
|---|---|---|---|
| Drama o testimonio emocional | 4–7 s | 2–15 s | Se sostiene la actuación. |
| Brand film / manifiesto | 2–4 s | 0.8–8 s | Un "plano héroe" sostenido de 4–8 s. |
| Tráiler, acto 1 | 2.5–4 s | — | Establecer el mundo. |
| Tráiler, acto 2 | 1.2–2 s | — | Subir la tensión. |
| Tráiler, acto 3 (montaje) | 0.4–1 s | Hasta 4–6 f en ráfagas | Cortes sobre golpes. |
| Recorrido inmobiliario | 3–5 s | 2–7 s | El movimiento de cámara debe **completarse** o cortarse en su tramo de velocidad constante. |
| Clínica estética o médica (promo) | 2.5–4 s | 1–6 s | Planos de procedimiento más largos, detalle macro corto. |
| Reels/TikTok premium | 1–2.5 s | 0.5–5 s | Cambio visual cada 2–4 s, incluso en talking head. |
| YouTube largo (talking head) | 4–10 s entre cambios visuales | — | B-roll insertado de 2–4 s. |

**Variación (lo que separa a un humano de una máquina):**

- [CRITERIO DE OFICIO] Hay que medir el **coeficiente de variación (CV = desviación estándar / media)** de las duraciones en cada sección.
  - CV < 0.2: se siente robótico, "slideshow". Solo vale si se busca un montaje métrico deliberado.
  - Objetivo general: CV entre 0.35 y 0.8.
- **Acelerando:** hacia un clímax, cada plano dura 70–85 % del anterior.
- **Después del clímax, sostener:** un plano de 2 a 4 veces la ASL de la sección, o un silencio. El contraste crea el impacto.
- **Regla de tres (Derek Lieu):** no montar más de tres cosas similares seguidas. La tercera sirve como variación o transición ([Derek Lieu](https://www.derek-lieu.com/blog/2020/11/16/how-to-think-about-pacing-in-a-trailer)).

**Tempo musical a frames.** Fórmula: frames por beat = fps × 60 / BPM.

| BPM | f/beat @24 | f/beat @30 | 1 compás 4/4 @24 |
|---|---|---|---|
| 80 | 18 | 22.5 | 72 f (3.0 s) |
| 90 | 16 | 20 | 64 f |
| 100 | 14.4 | 18 | 57.6 f |
| 120 | 12 | 15 | 48 f (2.0 s) |
| 128 | 11.25 | 14.06 | 45 f |
| 140 | 10.29 | 12.86 | 41.1 f |

Los beats casi nunca caen en frames enteros. Se calcula el tiempo **acumulado en segundos** y se redondea cada corte al frame más cercano. Si se acumulan frames ya redondeados, la rejilla deriva.

### 1.8 Cobertura y tamaños de plano

[CRITERIO DE OFICIO] Vocabulario estándar:

| EN | ES | Siglas | Función |
|---|---|---|---|
| Extreme wide / establishing | Gran plano general / de situación | EWS / GPG | Geografía, escala, lujo del lugar. |
| Wide / long shot | Plano general | WS / PG | La persona entera en el espacio. |
| Full shot | Plano entero | FS | Cuerpo completo. |
| Medium wide / cowboy | Plano americano | MWS | Desde las rodillas. |
| Medium | Plano medio | MS / PM | Desde la cintura: diálogo, presentador. |
| Medium close-up | Plano medio corto | MCU / PMC | Desde el pecho: testimonios. |
| Close-up | Primer plano | CU / PP | Rostro: emoción. |
| Extreme close-up | Primerísimo primer plano / plano detalle | ECU / PPP | Ojos, textura de piel, detalle de producto. |
| Insert / cutaway | Inserto / plano de corte | — | Manos, objetos. Cubre jump cuts. |
| Over-the-shoulder | Plano sobre el hombro | OTS | Diálogo. |
| POV | Plano subjetivo | POV | "Tú entras a la casa". |
| Two-shot | Plano a dos | 2S | Relación entre dos personas. |
| Top shot / overhead | Cenital | — | Mesa, procedimiento, arquitectura. |

- [CRITERIO DE OFICIO] **Progresión:** en una escena se suele ir de lo general a lo particular (EWS → MS → CU) y abrir de nuevo para cerrar.
- Saltar de un **WS** a un **ECU** es un corte fuerte, útil para énfasis.
- Cortar entre dos tamaños casi iguales (MS a MS un poco más cerrado) es el error clásico del que advierte Murch: cambia lo bastante para notarse, pero no lo bastante para dar información nueva ([Wikipedia: 30-degree rule](https://en.wikipedia.org/wiki/30-degree_rule)).
  - Regla práctica: el cambio de tamaño entre planos del mismo sujeto debe ser de al menos 1.5× en escala o de 30° en ángulo.

### 1.9 Continuidad

[CRITERIO DE OFICIO], con la base de los criterios 5 y 6 de Murch.

- **Eje de 180°:** entre dos personajes, o entre sujeto y dirección de movimiento, la cámara se queda de un lado. Si se cruza, se invierten las direcciones de pantalla.
  - Se puede cruzar de forma justificada: con un plano neutro sobre el eje, con un movimiento de cámara que cruce en plano, o con un corte a un plano cenital.
- **Dirección de pantalla:** si alguien sale por la derecha, entra por la izquierda en el plano siguiente. En inmobiliario, si el dolly avanza de izquierda a derecha, el siguiente plano mantiene la dirección.
- **Eyeline match:** si A mira fuera de cuadro a la derecha y arriba, el plano siguiente muestra lo que mira desde un ángulo coherente.
- **Continuidad de raccord:** objetos, vestuario, nivel de líquidos, luz. En promos se perdona más que en narrativa, pero un cambio evidente de luz entre planos de la misma escena rompe la inmersión. Se corrige en color con *shot matching*.

### 1.10 Respiración, beats emocionales y cuándo sostener

[CRITERIO DE OFICIO]

**"Dejar la respiración" o edición apretada.** Pausas entre frases en talking head:

| Estilo | Pausa que se conserva |
|---|---|
| Short-form rápido | 0.12–0.3 s (3–7 f) |
| YouTube estándar | 0.25–0.5 s |
| Premium, brand o testimonio emocional | 0.4–1.0 s |

- Se conserva la **inhalación antes de una frase emocional**: humaniza y anticipa.
- Una respiración se corta *antes* de que empiece o *después* de que termine, nunca a la mitad.
- **Colchón en los cortes de palabra:** los timestamps de ASR tienen un error de ±50–100 ms. Se deja de 30 a 80 ms antes del inicio de palabra y de 60 a 120 ms después del final, para no comer consonantes finales ni la caída de las plosivas. Se valida con energía o VAD, no solo con el ASR.
- **Beat emocional:** cada momento clave (revelación, resultado, sonrisa, vista) necesita un "tiempo de aterrizaje". Tras la frase clave, se sostiene de 1 a 3 s antes de cortar, y la música también respira (baja o cambia).
- **Cuándo sostener un plano:**
  1. Cuando la actuación o la reacción sigue aportando.
  2. Cuando el movimiento de cámara aún no ha revelado lo que promete.
  3. Después de un clímax, por contraste.
  4. Cuando hay texto en pantalla que leer.
- **Cuándo cortar:** cuando la información del plano ya se entregó. La primera señal de que "ya lo entendí" marca el momento.
- **Mínimo legible de un plano:** unos 12–18 f (0.5–0.75 s) para una imagen simple. Con texto hay que dar tiempo de lectura (sección 2).

### Cómo lo aplica nuestro agente (sección 1)

1. **Cada corte lleva `cut.reason`** con una de estas etiquetas: `emotion | story | rhythm | action | eyetrace | match | cover`. Si no se puede justificar al menos por emoción o por historia, el corte se revisa. Así se cumple Murch de forma auditable.
2. **Split edits por defecto:** en diálogo y voz en off, `audio.split_offset_f` usa los valores de la tabla 1.4. Objetivo: 30–60 % de cortes en split en piezas con diálogo. En ffmpeg se hace recortando la pista de audio con `atrim` en un rango desplazado respecto de la de video `trim`.
3. **Validador de ritmo:** calcula ASL y CV por sección. Rechaza CV < 0.2, salvo `section.style = "metric"`. En clímax verifica la cadena de acelerando (ratio 0.7–0.85) seguida de un hold ≥ 2× ASL.
4. **Rejilla de beats:** a partir de BPM y downbeat detectados (análisis de onsets), genera `beats[]` en segundos. Los cortes marcados `rhythm` se ajustan a ±1 frame del beat o compás (sección 5.5).
5. **Regla de 30° y 1.5×:** si dos planos consecutivos del mismo sujeto y fuente tienen un cambio de escala < 1.5× y el mismo ángulo, se marca `jump_cut` y hay que declarar la intención (`style: jump`) o cubrir con B-roll o punch-in (`scale: 1.12`).
6. **Pausas:** el recorte de silencios usa el perfil del estilo (tabla 1.10) y los colchones de palabra de 30–80 ms antes y 60–120 ms después.

---

## 2. Estructura

### 2.1 Anatomía del tráiler o promo

[VERIFICADO] Los tráileres se construyen en oleadas: apertura atmosférica, un segundo acto que sube lo que está en juego y un tercero con ráfaga de golpes, un **button** y el título. El silencio justo antes del golpe final suele pegar más que cualquier impacto ([Violet Recording](https://violetrecording.com/sound-design-for-trailers/); [Duende Sounds](https://duendesounds.com/trailer-sound-design-elements/)).

Derek Lieu, editor de tráileres, añade tres puntos ([derek-lieu.com](https://www.derek-lieu.com/blog/2020/11/16/how-to-think-about-pacing-in-a-trailer)):

- Hay que variar la longitud de las secciones. Su ejemplo, *Spiritfarer*: 6-14-5-14-15-5-16-6-60 s.
- Tras el clímax va una "respiración" de unos 5 s.
- Las cartelas y los cambios de música marcan las secciones.

[CRITERIO DE OFICIO] Plantilla para una promo de 60 s y su versión de 30 s:

| Bloque | 60 s | 30 s | Música / sonido | Imagen |
|---|---|---|---|---|
| **Cold open** | 0–4 s | 0–2 s | Sonido sobre negro (J-cut de 0.5–1.5 s), ambiente o frase clave | La imagen más intrigante (no la mejor: esa se guarda) |
| **Acto 1: mundo o premisa** | 4–18 s | 2–8 s | Pad o piano bajo, pulso lento | ASL 2.5–4 s, planos abiertos, primera cartela hacia 10–15 s |
| **Giro 1** | ~18 s | ~8 s | Golpe (hit) + 0.3–0.5 s de silencio | Corte a negro o cartela |
| **Acto 2: conflicto o beneficios** | 18–38 s | 8–18 s | **Riser** de 4–8 s, percusión entrando | ASL 1.2–2 s; cartelas cada 6–10 s |
| **Acto 3: clímax** | 38–50 s | 18–25 s | Música completa, braams y golpes en el tiempo fuerte | ASL 0.4–1 s, cortes en golpes, planos héroe |
| **Drop / silencio** | 50–51 s | 25–26 s | Todo se corta de 6 a 18 f (la "succión") | Negro o plano quieto |
| **Título o logo** | 51–55 s | 26–28 s | Hit final + cola de reverb, sub-drop | Revelado del logo |
| **Button** | 55–60 s | 28–30 s | Silencio o ambiente, remate musical | Un último beat: frase, sonrisa, detalle + CTA |

**Cadencia de cartelas:**

- 2–5 palabras por cartela.
- Hold = 1.0 s + 0.25 s por palabra, con mínimo 1.5 s. En español se suma un 10–15 %, porque las palabras son más largas.
- Cada cartela entra en un golpe musical.
- Se alterna cartela, footage y cartela, y todas las cartelas comparten un sistema visual (el diseño lo cubre el documento de tipografía).
- Máximo 4–6 cartelas en 60 s.

### 2.2 Brand film

[CRITERIO DE OFICIO] Estructura de manifiesto, 60–120 s:

1. **Tensión o insight humano** (0–20 %): una verdad del público, no de la marca.
2. **Desarrollo** (20–50 %): la tensión se vuelve específica. Planos humanos, textura.
3. **Giro** (~50 %): aparece el rol de la marca. Cambio musical y cambio de luz o paleta.
4. **Prueba o emoción** (50–85 %): resultados, personas, momentos. El plano héroe se sostiene 4–8 s.
5. **Resolución** (85–100 %): frase de marca, logo, silencio o remate.

- La voz en off o el manifiesto dirige. La música tiene un solo arco y no cambia de canción.
- ASL de 2–4 s.
- Nunca se abre con el logo.
- Se usan pocas cartelas, o ninguna si hay voz en off.

### 2.3 Short-form con retención, hecho con buen gusto

[VERIFICADO] Guías oficiales:

- **TikTok** ([Creative best practices](https://ads.tiktok.com/help/article/creative-best-practices?lang=en)):
  - "Introduce tu propuesta de contenido en los primeros 3 s".
  - "Prioriza el hook en los primeros 6 s".
  - Usar sonido o música, formato 9:16, al menos 720p y respetar la zona segura de la interfaz.
  - Texto en pantalla a **5–10 palabras por segundo**.
- **Meta** ([Ads Guide: Reels](https://www.facebook.com/business/ads-guide/update/video/instagram-reels)): dejar libre de texto y logos el 14 % superior, el 35 % inferior y el 6 % de cada lado.

[CRITERIO DE OFICIO] Estructura premium, no spam:

| Tramo | Función | Cómo se ve "premium" | Cómo se ve "spam" (evitar) |
|---|---|---|---|
| 0–1 s | **Hook visual:** la imagen o movimiento más fuerte, o el resultado primero | Plano bello con movimiento, el "después" o la vista | Zoom brusco, flash, emoji, "ESPERA" |
| 1–3 s | **Propuesta:** texto de ≤7 palabras y la primera frase | Frase concreta con tensión: "Así se ve un rinomodelado a los 7 días" | "No vas a creer lo que…" |
| Cada 5–8 s | **Re-hook:** información nueva o cambio de patrón | Cambio de ángulo, B-roll revelador, dato, acento sonoro sutil | Zoom-punch cada 2 s, whoosh en cada corte |
| 60–80 % | **Payoff:** se entrega lo prometido | El resultado se sostiene 1.5–3 s | Payoff escondido o que no llega |
| Últimos 2–3 s | **CTA suave + loop** | La última frase conecta con la primera; CTA en texto discreto | CTA gritado, pantalla final larga |

- Duración: anuncios de 15–30 s; orgánico de 20–60 s.
- El logo **no** va en el primer segundo. Si la marca lo exige, se integra en el mundo: marca en el uniforme, fachada, packaging.

### 2.4 YouTube long-form

- [VERIFICADO] YouTube Studio mide el **Intro**: el porcentaje de la audiencia que sigue viendo tras los primeros 30 s. También marca "top moments", "spikes" y "dips". Si el Intro es débil, YouTube recomienda que los primeros 30 s cumplan lo que prometen el título y la miniatura ([YouTube Help](https://support.google.com/youtube/answer/9314415?hl=en)).
- [CRITERIO DE OFICIO]
  - Cumplir la promesa del título entre los 5 y 15 s.
  - Adelantar un avance del payoff.
  - Nada de intro de marca de más de 3–5 s.
  - Capítulos cada 1–3 min.
  - Un cambio visual (B-roll, gráfico, punch-in, cambio de ángulo) cada 4–10 s.
  - Un "reset" de sección cada 60–120 s: cartela o sting de 1–2 s. Da respiro y es un punto de re-entrada.
  - Los *dips* del informe de retención apuntan a los tramos que hay que recortar en la siguiente versión.

### Cómo lo aplica nuestro agente (sección 2)

1. **Plantillas estructurales en el EDL:** `structure.template = trailer60 | trailer30 | brandfilm | short_premium | youtube_long`. Cada una tiene bloques con `start_pct`, `end_pct`, ASL objetivo y la *cue* musical esperada (`riser`, `hit`, `drop`, `button`).
2. **Gate de 3 s en short-form:** a los 3.0 s tiene que haber hook visual y propuesta, en texto o en voz. Si no, se reordena. El logo no puede aparecer antes de 1.0 s.
3. **Temporizador de cartelas:** `hold = max(1.5, 1.0 + 0.25·palabras) × 1.12` en español. Se valida que la entrada caiga en ±1 f de un golpe musical.
4. **Mapa de re-hooks:** en short-form debe haber un evento de cambio de patrón (`pattern_change`) cada 5–8 s, y no se puede repetir el mismo tipo más de dos veces seguidas (zoom, B-roll, gráfico, sonido).
5. **Zonas seguras 9:16 (1080×1920)** para texto crítico: x entre 65 y 1015 px, y entre 269 y 1248 px, según Meta: 14 % arriba = 269 px, 35 % abajo = 672 px, 6 % a cada lado = 65 px. HyperFrames recibe estas zonas como variables CSS.

---

## 3. Look cinematográfico

### 3.1 Relaciones de aspecto y letterbox

Las cifras son cálculo aritmético, con ancho par ([The Post Flow](https://thepostflow.com/filmmaker-resources/the-post-flow-aspect-ratio-cheat-sheet-v3/)).

| Relación | En un cuadro 1920×1080 | Barras (cada una) | En 3840×2160 | Barras |
|---|---|---|---|---|
| 2.39:1 (scope) | 1920×804 | 138 px | 3840×1608 | 276 px |
| 2.35:1 | 1920×816 | 132 px | 3840×1634 | 263 px |
| 2.00:1 | 1920×960 | 60 px | 3840×1920 | 120 px |
| 1.85:1 (flat) | 1920×1038 | 21 px | 3840×2076 | 42 px |
| 4:5 (feed vertical) | 1080×1350 nativo | — | — | — |
| 9:16 (Reels, TikTok, Shorts) | 1080×1920 nativo | — | 2160×3840 | — |

[CRITERIO DE OFICIO] Reglas:

- **2.39:1** sirve para tráileres y brand films en YouTube o web horizontal. **1.85:1** da un toque cinematográfico sutil. **16:9 nativo** es para contenido de YouTube (talking heads, tutoriales).
- **Nunca se hace letterbox dentro de 9:16 ni de 4:5**, salvo un diseño deliberado de "marco de cine" con gráficos en las barras. En redes verticales las barras son pantalla desperdiciada y delatan un reciclaje amateur. Se reencuadra.
- Las barras son **negro puro** (RGB 0, que en YUV limitado es Y=16), fijas y consistentes en toda la pieza. No se usan barras distintas por plano. Si se usan barras animadas, es un único gesto intencional (al abrir o cerrar).
- Las barras se deciden **antes** de componer gráficos: los textos se diseñan dentro del área activa o, en cine, se ubican los subtítulos en la barra de forma consciente.
- En letterbox, el encuadre se reposiciona plano a plano (ajuste de la Y del recorte): no siempre al centro.

### 3.2 24 fps, obturador de 180° y motion blur

- [VERIFICADO] Regla de 180°: la velocidad de obturación es el doble del frame rate (24 fps → 1/48 o 1/50; 30 fps → 1/60). Viene de los obturadores rotativos de película. El blur depende de la exposición: a 50 fps y 180° hay la mitad de blur que a 25 fps ([StudioBinder](https://www.studiobinder.com/blog/what-is-the-180-degree-shutter-rule/); [DIYPhotography](https://www.diyphotography.net/180-degree-shutter-rule/)).
- [VERIFICADO] **Colombia usa red de 60 Hz** ([WorldStandards](https://www.worldstandards.eu/electricity/plug-voltage-by-country/colombia/)).
  - [CRITERIO DE OFICIO] Bajo luz LED o fluorescente, con 60 Hz la luz parpadea a 120 Hz. Las obturaciones seguras son **1/60 y 1/120**. A 24 fps con 1/50 puede aparecer flicker (bandas que ruedan).
  - Recomendación para Colombia: grabar a **24 fps con 1/60** (unos 144°, apenas menos blur) o a **30 fps con 1/60**. Para slow motion, a **60 fps con 1/120**.
  - Si llega material con flicker: filtro `deflicker` (mode=pm, size 5–10). Ayuda con flicker lento, no con bandas rodantes.
- [VERIFICADO] En After Effects, el motion blur por defecto usa ángulo 180° y fase −90° ([Evercast](https://www.evercast.us/blog/after-effects-motion-blur)).
- [CRITERIO DE OFICIO]
  - El footage de celular grabado en exteriores de día suele tener obturación muy rápida (1/1000 o más) y resulta "entrecortado" (staccato). En edición no se "arregla" del todo. Se puede suavizar un poco con `tmix=frames=2` en movimientos de cámara (con cuidado: hace ghosting) o elegir planos más quietos.
  - Los gráficos de HyperFrames sin motion blur en movimientos rápidos delatan lo sintético. Se añade blur por sobremuestreo temporal (sección 6).
  - **Frame rate de entrega = frame rate de la fuente principal.** YouTube pide subir al mismo frame rate con el que se grabó ([YouTube Help](https://support.google.com/youtube/answer/1722171?hl=en)). No se convierte 30 a 24 (produce judder). Si el proyecto es a 24 y hay material a 30, se usa para slow motion (80 %) o se convierte con cuidado.

### 3.3 Vocabulario de movimiento de cámara

[CRITERIO DE OFICIO]

| Movimiento | Qué comunica | Equivalente virtual (sobre footage o foto) | Parámetros de partida |
|---|---|---|---|
| **Push-in** (dolly in) | Intimidad, revelación, importancia | Escala lenta | 100 → 106–112 % en 3–6 s, easing `sine.inOut` |
| **Pull-out** (dolly out) | Contexto, soledad, cierre | Escala inversa | 112 → 100 % |
| **Truck / lateral** | Recorrido, descubrimiento | Traslación X | ≤ 3–5 % del ancho por segundo |
| **Pedestal / crane** | Grandeza, revelado vertical | Traslación Y + leve escala | Easing largo |
| **Pan / tilt** | Seguir, explorar | Paneo sobre una foto ancha | Velocidad constante con ease de 0.3–0.5 s en los extremos |
| **Orbit / arco** | Protagonismo del objeto o persona | Solo con 3D o parallax 2.5D | — |
| **Parallax 2.5D** | Profundidad en fotos (inmobiliario) | Capas (fondo, medio, frente) a velocidades 1×, 1.5×, 2× | Desplazamiento total ≤ 2–4 % |
| **Whip pan** | Energía, cambio de lugar | Transición: 6–10 f de blur direccional + whoosh | Pico del whoosh en el frame de corte |
| **Crash zoom** | Comedia, impacto | Escala rápida de 4–6 f | Usar poco |
| **Rack focus** | Cambiar la atención | Solo en cámara (o blur por capas en HyperFrames) | — |
| **Dolly zoom (vertigo)** | Vértigo, shock | Solo en cámara | — |
| **Handheld** | Documental, urgencia, verdad | Shake sintético sutil (0.5–2 px, 0.5–2 Hz) | Nunca sobre gráficos anclados |
| **Gimbal / steadicam** | Fluidez, lujo, recorrido | Estabilización (sección 6) | — |
| **Drone reveal / FPV** | Escala, ubicación, "wow" | — | Abrir o cerrar la pieza |
| **Speed ramp** | Énfasis rítmico en un momento | Remapeo de tiempo (3.4) | — |

- **Límite de zoom digital:** los píxeles de la fuente deben ser ≥ los de salida. De 4K a 1080 se puede llegar hasta 200 %. De 1080 a 1080, como mucho 105–110 %. Pasar de ahí ablanda la imagen y delata el truco.
- **Nunca** se aplica el mismo Ken Burns (misma dirección y velocidad) a todas las fotos. Se alternan dirección y tipo, y en algunas se deja la foto quieta.

### 3.4 Speed ramps (curvas)

- [CRITERIO DE OFICIO] Para slow motion limpio hace falta fuente de al menos 60 fps si se quiere llegar a 30–40 %, y de 120 fps para llegar a 20 %. El slow motion "nativo" de una fuente es fps_salida / fps_fuente: 24/60 = 40 %; 24/120 = 20 % ([Filmora](https://filmora.wondershare.com/video-editing-tips/speed-ramping.html)).
- **Curva típica de "impacto":** 100 % → 20–30 % en 6–12 f con ease out rápido (decelera fuerte), se sostiene en lento 0.5–1.5 s y vuelve a 100 % en 4–8 f con ease in, justo sobre un acento musical. En el editor se dibuja como una curva en S (Bézier).
- **Ramp de transición:** acelerar a 300–800 % durante 6–10 f antes del corte (efecto whoosh visual) y desacelerar en el plano entrante. Se apoya con un whoosh cuyo pico cae en el corte.
- No se hacen ramps en cada plano: 1–3 por minuto en promos, 0–1 en brand films sobrios.

### 3.5 Lenguaje de lentes

[CRITERIO DE OFICIO]

| Focal (full frame) | Sensación | Uso |
|---|---|---|
| 14–24 mm | Espacio amplio, distorsión en bordes | Interiores inmobiliarios. Mantener verticales rectas: corregir con `lenscorrection`/`perspective`. |
| 28–35 mm | Natural y documental | Recorridos, entorno de marca |
| 50 mm | Cercano a la visión humana | Retrato ambiental |
| 85–135 mm | Compresión, fondo desenfocado, favorece rostros | Testimonios, clínica estética, beauty |
| Macro | Textura, cuidado | Detalle de piel, producto, instrumental |

- La profundidad de campo reducida (fondo desenfocado) lee como "cine" y como "caro". El desenfoque sintético de celular (modo cine) tiene bordes delatores en pelo y gafas: no se usa en planos héroe.
- En piezas médicas se evitan las ópticas extremas sobre rostros: 24 mm cerca de la cara deforma. Queda poco profesional y es éticamente problemático en un antes/después.

### 3.6 Emulación de película (sutil)

[CRITERIO DE OFICIO] Rangos para salida a 1080p. En 4K, los radios en píxeles se multiplican ×2.

| Efecto | Rango sutil | Implementación en ffmpeg | Nota |
|---|---|---|---|
| **Grano** | Luma solamente, fuerza baja, temporal | `noise=c0s=4:c0f=t+u` (rango útil de c0s: 3–8) | Se aplica **después** de escalar a la resolución final y justo antes del encode. El ruido de croma se ve digital: no usar `alls`. Las plataformas lo comprimen: en redes, usar el extremo bajo o nada. |
| **Halación** | Glow rojo-anaranjado alrededor de altas luces | `split` → aislar luces > 85–90 % (`curves`/`lutyuv`) → `gblur=sigma=6..15` → teñir (R 1.0, G 0.35, B 0.1 con `colorchannelmixer`) → `blend=all_mode=screen:all_opacity=0.06..0.15` | Debe notarse solo en bordes de alto contraste (ventanas, luces prácticas). |
| **Bloom** | Glow neutro, amplio | Igual que la halación sin tinte: umbral > 80 %, `gblur=sigma=20..60`, opacidad de 0.05 a 0.12 | Lujo, spa, beauty. Nunca en planos de producto con texto. |
| **Gate weave** | 0.2–0.6 px, 0.5–2 Hz, sobre todo vertical | `crop` con expresión aleatoria suavizada sobre una fuente escalada ×1.01 | Solo en looks "vintage" deliberados. |
| **Viñeta** | −0.2 a −0.5 stops en esquinas | `vignette=angle=PI/6` (el valor por defecto PI/5 ya es notorio) | [VERIFICADO] El ángulo por defecto es π/5 ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#vignette)). Si se nota como "círculo", está pasada. |
| **Aberración cromática** | 0.5–1 px en bordes | `rgbashift=rh=-1:bh=1` | Casi nunca. |
| **Negros "film"** | Levantar el negro 2–4 % como máximo | `curves` con el punto negro en 0.02–0.04 | Un negro lavado de más del 5 % se ve "filtro de Instagram". |
| **Roll-off de altas luces** | Hombro suave, nunca clipping duro | `curves` con hombro en 0.85–1.0 | El clipping blanco en ventanas o piel delata cámara barata. |

[VERIFICADO] Referencias de ffmpeg:

- `noise`: flags `t` (temporal), `u` (uniforme), `a` (promediado) y `p` (patrón); fuerza de 0 a 100.
- `vignette`: el ángulo por defecto es π/5.
- Fuente: [documentación de filtros de ffmpeg](https://ffmpeg.org/ffmpeg-filters.html).

### 3.7 Destellos anamórficos

[CRITERIO DE OFICIO] Un flare horizontal azul encaja con fuentes de luz reales dentro del plano: faros, lámparas, sol. Como máximo, 1–2 en una pieza de 60 s. Tiene que seguir a la fuente y durar lo que dura la fuente. Un flare "pegado" a la pantalla, sin fuente que lo justifique, es de las señales más claras de edición amateur o de plantilla. Si se hace en HyperFrames, va anclado por tracking a la luz.

### Cómo lo aplica nuestro agente (sección 3)

1. **`project.aspect`** acepta `16:9 | 2.39 | 1.85 | 4:5 | 9:16`.
   - El letterbox se aplica al final con `drawbox=x=0:y=0:w=iw:h=138:color=black:t=fill,drawbox=x=0:y=ih-138:w=iw:h=138:color=black:t=fill` (para 2.39 en 1080p), o con `crop` + `pad`.
   - El letterbox está prohibido si `aspect ∈ {9:16, 4:5}`.
2. **Chequeo de frame rate:** `ffprobe` de cada fuente. `project.fps` = fps de la fuente mayoritaria. En Colombia se sugiere 24 o 30 fps con 1/60 en la ficha de rodaje.
3. **Movimientos virtuales en HyperFrames** (transform subpíxel, sin temblor) cuando la fuente es una foto o un clip corto. Si se hacen en ffmpeg con `zoompan`, primero se escala ×4 para evitar el jitter del redondeo entero. Límite de escala según la resolución de la fuente.
4. **Speed ramp** como keyframes en el EDL: `speed: [{t:0,v:1},{t:0.35,v:0.25,ease:"power3.out"},{t:1.4,v:0.25},{t:1.7,v:1,ease:"power2.in"}]`.
   - El render integra la curva para obtener el mapa tiempo de salida → tiempo de fuente, selecciona frames de la fuente de alta velocidad (`setpts` con expresión por tramos) y cierra con `fps=24`.
   - Si la velocidad baja de fps_salida/fps_fuente, usar `minterpolate=mi_mode=mci:mc_mode=aobmc:vsbmc=1` o rechazar la rampa en piezas premium.
5. **Preset "film sutil"** (opcional por proyecto): halación 0.08, grano c0s=4 en 1080p, viñeta PI/6, negro +2 %. Siempre desactivable. Por defecto **apagado** en médico e inmobiliario, **encendido suave** en brand o lujo.

---

## 4. Color

### 4.1 Flujo de trabajo (orden de operaciones)

[VERIFICADO] En Resolve, la práctica estándar es un CST al inicio (de log de cámara a un espacio de trabajo como DaVinci Wide Gamut / Intermediate) y otro al final (a Rec.709) ([Frame.io Insider](https://blog.frame.io/2024/01/08/color-management-nodes-davinci-resolve/)).

[CRITERIO DE OFICIO] Orden completo:

| Paso | Qué | Nodo típico en Resolve | Equivalente en ffmpeg |
|---|---|---|---|
| 0 | Leer metadatos: primarias, transferencia, matriz, rango, HDR o log | — | `ffprobe -show_streams` |
| 1 | **Normalización técnica / CST:** log → Rec.709 o trabajo; HDR → SDR | CST de entrada | `lut3d` con la LUT oficial del fabricante, o `zscale` + `tonemap` |
| 2 | Arreglos técnicos: ruido, lente, estabilización | NR temporal, lens correction | `hqdn3d`/`nlmeans`, `lenscorrection`, `vidstab*` |
| 3 | **Balance primario:** exposición, balance de blancos, contraste base | Lift/Gamma/Gain, Offset | `colorbalance`, `colortemperature`, `eq`, `curves`, `colorlevels` |
| 4 | **Match de planos** respecto al plano héroe de la escena | Shot match, galería | Métricas de `signalstats` y ajuste iterativo |
| 5 | **Secundarias:** piel, cielo, ventanas | Qualifier HSL, power windows | `huesaturation` (por rango de color), `selectivecolor`, máscaras con `maskedmerge` |
| 6 | **Look creativo** a nivel de grupo o timeline | Nodo de grupo o timeline | `lut3d` al 30–70 % (`blend` con opacidad) o `curves` |
| 7 | Textura: halación, bloom, grano | Nodos al final | Sección 3.6 |
| 8 | Transformación de salida, legalización, dither | CST de salida | `zscale`/`scale` a bt709 en rango tv, `format=yuv420p` |

### 4.2 Scopes y línea de piel

- [VERIFICADO] En el vectorscopio, la **línea de tono de piel** está entre el rojo y el amarillo, en el eje +I, a unos **123°**. Se usan fases de 116° a 126°. Los tonos de piel de cualquier etnia se agrupan alrededor de esa línea: cambia la saturación y la luminancia, no el tono ([Pixel Valley Studio](https://pixelvalleystudio.com/pmf-articles/the-skin-tone-line); [Frame.io](https://blog.frame.io/2020/10/05/skin-tones-in-davinci-resolve/)).
- [CRITERIO DE OFICIO] Cómo calcularlo sin monitor:
  - Muestrear los píxeles de piel (bbox de la cara) en YCbCr y calcular `ángulo = atan2(Cr−128, Cb−128)` en grados.
  - En esta convención, el rojo cae hacia 103° y el amarillo hacia 167°. La piel sana debe quedar en **123° ±5°**.
  - Si da < 115°, la piel está magenta o rojiza. Si da > 130°, está amarilla o verdosa.

### 4.3 Disciplina de contraste y saturación

[CRITERIO DE OFICIO] Se miden con el filtro `signalstats` de ffmpeg (YMIN, YLOW, YAVG, YHIGH, YMAX, SATAVG, HUEAVG).

| Métrica | Rango sano (Rec.709, 8 bits, rango limitado) |
|---|---|
| Negro más profundo (YLOW, percentil 10) | Cerca de 16–24. Hay negro real, pero no grandes áreas aplastadas en 16. |
| Blancos (YHIGH, percentil 90) | 180–225. Los especulares pueden tocar 235 (clip legal). |
| Piel clara | 45–65 % IRE aproximadamente |
| Piel morena o trigueña (muy común en Colombia) | 35–55 % IRE |
| Piel oscura | 25–45 % IRE, con detalle y brillo cuidados, sin aplastar |
| Diferencia entre planos de la misma escena | Piel: tono ±3°, luminancia ±5 % |
| Saturación | Que ninguna traza pase los targets del 75 % del vectorscopio. La piel, moderada. |

- Contraste: se añade con curva en S suave y se protegen los extremos. El contraste "de más" aplasta la piel en las sombras de la cara.
- **Vibrance antes que saturación:** en ffmpeg `vibrance=intensity=0.1..0.25`, que protege lo ya saturado.

### 4.4 Looks: cuándo y por qué

[CRITERIO DE OFICIO]

| Look | Qué hace | Cuándo | Cuándo NO |
|---|---|---|---|
| **Teal & orange** | Sombras y fondo hacia cian-verde (~180–200°), piel naranja en la línea de piel | Acción, promos enérgicas, tráileres | Médico, inmobiliario neutro. Evitar blancos teñidos de cian y el look "de YouTube 2015". |
| **Limpio / neutro** | Blancos neutros, contraste medio, piel natural | **Clínicas médicas** (confianza, higiene), corporativo | — |
| **Luminoso suave (clean beauty)** | Negros ligeramente elevados, altas luces suaves, calidez leve, bloom mínimo | **Clínicas estéticas**, spa, skincare | Sin suavizar la piel en un antes/después |
| **Cálido / hogar** | Interiores a 3200–4300 K, ventanas sin quemar, verticales rectas | **Inmobiliario** residencial | Look frío en interiores: se ven vacíos |
| **Crepuscular (twilight)** | Cielo azul profundo con luces interiores cálidas | Fachada inmobiliaria (hero) | — |
| **Bleach bypass / desaturado** | Poca saturación, alto contraste | Deporte, industrial, masculino | Salud, alimentos |
| **Film print (PFE)** | Curva y cruce de color de película | Brand, lujo, moda | Si choca con los colores de marca |

**Regla ética y legal de oficio:** en contenido médico o estético, **el color y el retoque no pueden alterar el resultado clínico** entre antes y después. Ambos planos llevan el mismo grade, sin suavizado de piel ni cambios de forma. Hacerlo engaña al público y expone al cliente a problemas regulatorios con la publicidad en salud.

### 4.5 Trampas con las LUTs

[CRITERIO DE OFICIO]

1. **Una LUT técnica espera una entrada concreta.** Una "S-Log3/S-Gamut3.Cine → 709" aplicada a footage Rec.709 o a HLG da una imagen rota.
2. **Las LUTs creativas recortan** (clipping) y no se pueden deshacer. Se aplican *después* del balance, y al 30–70 %.
3. **Una LUT no es gestión de color.** No sabe de metadatos ni de rangos.
4. **En 8 bits, una LUT fuerte crea banding.** Hay que procesar en `format=gbrp16le` o `rgb48le` antes del `lut3d` y volver a 4:2:0 al final.
5. [VERIFICADO] `lut3d` de ffmpeg admite .cube, .3dl, .dat, .m3d y .csp, con interpolación nearest, trilinear, tetrahedral, pyramid o prism ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#lut3d-1)). Se usa `interp=tetrahedral`.
6. Una LUT de 33 puntos es el estándar. Una de 65 da más precisión en looks críticos.

### 4.6 Gestión de color

- [VERIFICADO] Transferencias:
  - **Rec.709 no define la gamma del monitor.** BT.1886 define la EOTF de referencia con una potencia de **2.4**, pensada para entorno oscuro.
  - **sRGB** asume **2.2**, pensada para oficina iluminada.
  - Fuente: [Wikipedia: BT.1886](https://en.wikipedia.org/wiki/ITU-R_BT.1886).
- [VERIFICADO] Componentes de **ACES** ([Frame.io Workflow Guide](https://workflow.frame.io/guide/aces)):
  - IDT: de cámara a ACES lineal.
  - Espacios de trabajo ACEScct o ACEScc (log, para grading) y ACEScg (lineal, para CG).
  - RRT + ODT: transformación de salida al display.
  - ACES 2.0 se publicó en 2025.
- [CRITERIO DE OFICIO] En nuestro pipeline no hace falta ACES completo. Basta con un espacio de trabajo Rec.709 bien definido y CSTs de entrada correctos. ACES tiene sentido si se integra CG 3D.

**Fuentes log y HDR frecuentes:**

| Fuente | Curva / gamut | Conversión recomendada | Tipo |
|---|---|---|---|
| iPhone 15 Pro y posteriores: Apple Log (ProRes) | Apple Log / **primarias Rec.2020** | LUT oficial de Apple "Apple Log → Rec.709" (Apple Developer) | [VERIFICADO] [Prolost](https://prolost.com/blog/applelog) |
| iPhone con modo "HDR Video" (por defecto) | **HLG, BT.2020, 10 bits, HEVC**, con metadatos Dolby Vision perfil 8.4 | Tone mapping a SDR (4.8) o grabar en SDR | [VERIFICADO] [Dolby FAQ](https://professionalsupport.dolby.com/s/article/Dolby-Vision-for-video-sharing-services-FAQs?language=en_US) |
| iPhone recientes con "Apple Log 2" | Variante nueva | Usar la LUT o CST oficial específica; no mezclar con la de Apple Log 1 | [CRITERIO DE OFICIO] — verificar con metadatos |
| Sony (FX3, A7S III, etc.) | S-Log3 / S-Gamut3.Cine | CST o LUT oficial de Sony a 709 | [VERIFICADO] [Pixflow](https://pixflow.net/blog/color-match-cameras-davinci-resolve/) |
| Canon (R5, C70…) | C-Log3 / Cinema Gamut o BT.2020 según el cuerpo | CST o LUT oficial de Canon | [VERIFICADO] (misma fuente) |
| DJI (drones para inmobiliario) | D-Log / D-Log M | LUT oficial de DJI según el modelo | [CRITERIO DE OFICIO] |

- Exposición y balance **en log**: se corrigen *antes* de la LUT técnica con offset o ganancia por canal, en pasos pequeños.
- Si hay que corregir después de la LUT, la latitud ya está recortada.

### 4.7 El problema clásico del video "lavado" o con gamma corrida

- [VERIFICADO] En macOS, QuickTime y las apps que usan ColorSync muestran el Rec.709 etiquetado 1-1-1 con una **gamma efectiva de 1.96** en lugar de 2.4. Resultado: medios tonos más claros y menos saturación ("lavado") comparado con el visor del editor ([digitalfilms](https://digitalfilms.wordpress.com/2023/10/12/premiere-pro-tackles-the-gamma-bug/); [CineD](https://www.cined.com/quicktime-gamma-shift-bug-what-is-it-and-how-to-combat-it/)).
  - Resolve ofrece "Rec.709-A" para exportar con otra etiqueta que Mac interpreta distinto ([Creative Video Tips](https://creativevideotips.com/tutorials/best-youtube-settings)).
  - Premiere añadió "Viewer Gamma" (2.4 o 1.96) para *ver* como verá el cliente, sin cambiar el export ([Adobe Community](https://community.adobe.com/announcements-732/released-now-in-beta-selectable-viewer-gamma-313438)).
  - "Es imposible crear un archivo universal que se vea idéntico en todos los sistemas" (digitalfilms).
- [VERIFICADO] YouTube recomienda BT.709 (valor H.273 = 1) en primarias, transferencia y matriz para SDR ([YouTube Help](https://support.google.com/youtube/answer/1722171?hl=en)).
- [CRITERIO DE OFICIO] Causas reales en pipelines automáticos, ordenadas por frecuencia:
  1. **Matriz equivocada al pasar de RGB a YUV.** Al convertir PNG o WebM de HyperFrames (RGB) a `yuv420p`, swscale puede usar la **matriz BT.601** si no se especifica. Rojos y verdes se corren y los colores de marca no coinciden con el hex.
  2. **Rango mezclado.** Material full range (capturas de pantalla, `yuvj420p`, imágenes) tratado como limitado, o al revés. Da negros lavados o aplastados.
  3. **Etiquetas ausentes o incoherentes.** Un archivo sin `colr`/VUI hace que cada reproductor adivine.
  4. **HDR tratado como SDR.** Un clip HLG de iPhone sin tone mapping se ve gris y lavado.
  5. **Gamma de visualización (el bug de Mac).** Afecta a cómo lo *ve* el cliente, no al archivo.
- **Colores de HTML (sRGB) en video Rec.709:** la práctica de la industria es usar los valores RGB de sRGB directamente como valores codificados de Rec.709. Solo se aplica la **matriz** BT.709 y el rango limitado, sin reconvertir la transferencia. Así el hex de marca se reproduce como se diseñó en los reproductores web.

### 4.8 HDR de celular a SDR

- [VERIFICADO] Desde el iPhone 12, el iPhone graba por defecto en Dolby Vision perfil 8.4: HEVC de 10 bits con transferencia **HLG** y metadatos dinámicos, sobre una capa base HLG compatible ([Dolby FAQ](https://professionalsupport.dolby.com/s/article/Dolby-Vision-for-video-sharing-services-FAQs?language=en_US); [Apple Support](https://support.apple.com/en-us/102241)).
- [VERIFICADO] Meta hace tone mapping en el dispositivo en iOS (con APIs de Apple) y genera en el servidor versiones HDR y SDR. La SDR usa el operador **Hable**. Meta advierte que un mal tone mapping produce desvíos de color, "árboles que se ven azules" ([Meta Engineering 2023](https://engineering.fb.com/2023/07/17/video-engineering/hdr-video-reels-meta/)). Desde 2025, Instagram iOS conserva los metadatos Dolby Vision de punta a punta ([Meta Engineering 2025](https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/)).
- [VERIFICADO] Receta con zscale ([DEV.to, 2026](https://dev.to/masonwritescode/ffmpeg-hdr-to-sdr-tone-mapping-that-doesnt-look-washed-out-2026-24ie)):
  ```
  zscale=tin=arib-std-b67:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p
  ```
  **Algunas builds de ffmpeg (por ejemplo, ciertas de Homebrew) no traen `zscale`.** La alternativa es `libplacebo`, que requiere Vulkan (misma fuente).
- [CRITERIO DE OFICIO]
  - Hable aplana el contraste. Después del tone mapping se suele recuperar con `eq=contrast=1.04..1.08:saturation=1.05..1.12`, o probar `tonemap=mobius`.
  - Se revisan cielos y verdes: el desvío a azul es típico.
  - **Lo mejor es evitar el problema en origen:** para contenido de redes que se va a editar, grabar con "Video HDR" desactivado (SDR). Para grading serio, usar Apple Log.
  - **Nunca se mezclan** en la misma línea de tiempo clips HDR sin convertir con clips SDR.

### Cómo lo aplica nuestro agente (sección 4)

1. **Ingesta:** `ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt,color_range,color_space,color_transfer,color_primaries,r_frame_rate,avg_frame_rate`. Cada clip se clasifica como `sdr709 | hlg | pq | applelog | slog3 | clog3 | dlog | unknown`. Si es `unknown`, se asume 709 limitado y se avisa.
2. **Normalización a un único espacio de trabajo** (Rec.709, rango limitado; intermedio en 10 bits `yuv422p10le` o `gbrp16le` para procesar):
   - HLG/PQ → receta de 4.8 (primero se comprueba `ffmpeg -filters | grep -E "zscale|libplacebo"`).
   - Log → `lut3d=file=<LUT_oficial>.cube:interp=tetrahedral`.
3. **Grade como datos en el EDL:** `grade: {wb:{temp:+200}, exposure:+0.15, contrast:1.05, sat:1.0, vibrance:0.12, look:{lut:"x.cube", mix:0.5}, skin_protect:true}`. Se traduce a `colortemperature`, `eq`, `vibrance`, `lut3d` + `blend`.
4. **QC automático por plano con `signalstats`:** YLOW/YHIGH en rango, piel a 123° ±5° (bbox de cara), variación entre planos de la escena (tono ±3°, Y ±5 %). Se generan PNG de `waveform` y `vectorscope` para inspección visual.
5. **RGB → YUV siempre explícito:** `scale=out_color_matrix=bt709:out_range=tv` (o `zscale=m=bt709:r=limited`), y en la salida `-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv`. Después se verifica con ffprobe que salen 1-1-1 y tv.
6. **Composición de gráficos con alfa:** se compone en RGB o `yuv444p` (`overlay=format=yuv444` o `gbrp`) y se convierte a 4:2:0 **una sola vez** al final. Así se evitan bordes con fringing de croma en el texto.
7. **Banding:** degradados de HyperFrames o cielos en 8 bits reciben dither o grano mínimo (`noise=c0s=1:c0f=t`) antes del encode, o se entregan en 10 bits cuando el destino lo admite.

---

## 5. Diseño y mezcla de sonido

### 5.1 Capas

[CRITERIO DE OFICIO] Se organizan en buses:

| Bus | Contenido | Nivel de referencia (short-term, en mezcla de −14 LUFS) |
|---|---|---|
| **DIA** | Diálogo, voz en off, testimonios | −14 a −16 LUFS-S mientras se habla |
| **MUS** | Música (idealmente en stems: drums, bass, melodía, pads) | Bajo voz: −26 a −32 LUFS-S. Sin voz: −14 a −18. |
| **SFX** | Whooshes, hits, risers, foley, UI | Acentos: −18 a −24 LUFS-S. Los hits pueden llegar al máximo de la mezcla. |
| **AMB** | Ambiente o room tone, fondo de locación | −35 a −45 LUFS-S. Nunca silencio digital bajo el diálogo. |

- El **room tone** es obligatorio: sin él, cada corte de diálogo "hueco" delata la edición. Se graban 30 s en cada locación, o se extrae de las pausas limpias del propio clip y se hace loop con crossfades.

### 5.2 Cadena de voz

[CRITERIO DE OFICIO] Orden y parámetros de partida. Los filtros son de ffmpeg.

| # | Etapa | Parámetros | Filtro ffmpeg |
|---|---|---|---|
| 1 | Limpieza de clics y ruido | Reducción de 6–12 dB como máximo; más produce voz "acuática" | `adeclick`, `afftdn=nr=10:nf=-40`, `anlmdn`, `arnndn=m=<modelo.rnnn>` (mezcla del 50–80 % para no robotizar) |
| 2 | Paso alto (HPF) | 70–90 Hz en voces graves, 90–120 Hz en agudas; 12 dB/oct | `highpass=f=80:poles=2` |
| 3 | EQ sustractiva | Barro: −2 a −4 dB en 200–400 Hz (Q ≈ 1). Caja: −2 dB en 400–600 Hz si hace falta. | `equalizer=f=300:t=q:w=1:g=-3` |
| 4 | Compresión | Ratio 2:1–4:1, ataque 5–20 ms, release 50–150 ms, reducción de 3–6 dB | `acompressor=threshold=0.1:ratio=3:attack=10:release=120:makeup=2` (0.1 ≈ −20 dBFS) |
| 5 | EQ de presencia | +2 a +4 dB en 2.5–5 kHz; aire +1 a +3 dB en shelf de 10–12 kHz | `equalizer=f=4000:t=q:w=1.2:g=2.5`, `highshelf=f=10000:g=2` |
| 6 | De-esser | 5–8 kHz (voces agudas, 6–9 kHz); reducción de 3–6 dB | `deesser=i=0.4:m=0.5:f=0.5` |
| 7 | Nivelación | Un compresor lento o automatización para igualar frases | `dynaudnorm=f=250:g=15:p=0.9` (suave), o automatización con `volume` |
| 8 | Limitador (en el bus master, no en la voz) | Techo −1.5 a −2 dBFS | Sección 5.6 |

[VERIFICADO] En ffmpeg, los umbrales de `acompressor` y `sidechaincompress` son **lineales**: 0.125 ≈ −18 dBFS, que es el valor por defecto de sidechaincompress ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress)).

### 5.3 Ducking

- [VERIFICADO] `sidechaincompress`, valores por defecto ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress)):
  - Rangos: threshold 0.00098–1; ratio 1–20; attack 0.01–2000 ms; release 0.01–9000 ms.
  - Por defecto: threshold 0.125, ratio 2, attack 20 ms, release 250 ms, detection rms, link average.
  - Necesita dos entradas: la señal a comprimir y la clave (sidechain).
- [CRITERIO DE OFICIO] **Cuánto bajar:** la música bajo la voz queda **12–18 dB** por debajo de su nivel "solo". El objetivo práctico es que la voz quede 10–15 LU por encima de la música en short-term.
- **Preferir automatización a sidechain.** Tenemos timestamps por palabra, así que se puede dibujar la curva de volumen:
  - **Pre-duck** que empieza 150–250 ms antes de la primera palabra, con rampa de 200–400 ms.
  - **Release** 400–800 ms después de la última palabra.
  - **No se sube la música** en huecos de voz menores de 1.2 s. Si no, la música "bombea" (pumping), un error típico de lo automático.
- Sidechain de respaldo: `threshold=0.03..0.06` (−30 a −24 dBFS), ratio 6–10, attack 20–80 ms, release 300–600 ms.
- **Con stems:** solo se baja la melodía o los pads, que compiten en 1–4 kHz con la voz. Batería y bajo se quedan casi intactos y la energía se mantiene.

### 5.4 Temporización de efectos (SFX)

- [VERIFICADO] Umbrales de sincronía audiovisual ([Wikipedia: Audio-to-video synchronization](https://en.wikipedia.org/wiki/Audio-to-video_synchronization)):
  - ITU-R BT.1359: umbral de **detección** de +45 ms (audio adelantado) a −125 ms (audio atrasado); umbral de **aceptabilidad** de +90 a −185/−190 ms.
  - EBU R37 exige de +40 a −60 ms.
  - El oído perdona mucho más el audio *atrasado* que el *adelantado*.
- [CRITERIO DE OFICIO] Equivalencia a 24 fps: +45 ms ≈ 1 frame de adelanto; −125 ms ≈ 3 frames de atraso.

| SFX | Colocación respecto a la imagen | Duración típica |
|---|---|---|
| **Impacto / hit** (golpe, portazo, cartela) | En el frame exacto del contacto o de la entrada (0 f). Se tolera −1 f (audio 1 frame antes). **Nunca más de 2 f tarde.** | 0.2–2 s con cola |
| **Whoosh** (transición, whip pan, texto que cruza) | El **pico** coincide con el corte o con la velocidad máxima del movimiento. Empieza 6–15 f antes. | 0.3–1.0 s |
| **Riser** | Crece 2–8 s y **termina en el hit**. A menudo queda un hueco de silencio de 2–12 f antes del golpe (la "succión"), y a veces un reverse. | 2–8 s |
| **Sub-drop / boom** | En el hit (título, revelado). 30–60 Hz. | 0.5–2 s |
| **Braam** | Cambio de acto, revelado mayor. Máximo 1–3 por tráiler. | 1.5–4 s |
| **UI (pops, clicks, ticks)** | Sincronizado con la entrada de un elemento. Se pone en unos pocos, no en todos. | 50–300 ms |
| **Foley** (pasos, telas, manos) | Sincronía exacta. Da realismo al B-roll mudo. | — |

- **Densidad:** en una promo, un SFX de transición en el 25–50 % de los cortes; en un brand film sobrio, en el 10–25 %. **Un whoosh en cada corte es firma de edición automática.**
- **Celulares:** los parlantes de teléfono casi no reproducen por debajo de 100–150 Hz. Un sub-drop necesita una capa de medios (100 Hz–2 kHz) o un "click" de ataque para que se note en el teléfono.
- **B-roll mudo:** siempre se sonoriza con ambiente o foley. Un plano de mar sin mar suena falso.

### 5.5 Edición de música

[CRITERIO DE OFICIO]

- **Cortar en el downbeat:** los cortes estructurales (cambio de sección, cartela, logo) caen en el primer tiempo de un compás o de una frase de 4 u 8 compases. Los cortes internos caen en tiempos o contratiempos, **no en todos los beats**. Se alterna: cortes cada 2 beats, cada 4, y alguno en síncopa.
- **Ajuste fino:** el corte de imagen va **0 a 2 frames antes** del transiente. La percepción visual es más lenta y así el corte "cae" a tiempo.
- **Edición interna de la música** para acortar o alargar un tema:
  - Se corta justo antes del ataque del downbeat, con un crossfade corto de **5–20 ms** en el transiente.
  - En pasajes sostenidos (pads, cuerdas) se usa un crossfade de **0.5–2 s** con curva de potencia constante.
  - Se empalman secciones de la misma tonalidad y con la misma instrumentación en el punto de corte, y con el mismo número de compases.
- **Backtiming:** para que la música **termine** exactamente con el último frame o el logo, se alinea el final real del tema (su último golpe y la cola) con el final de la pieza y se edita hacia atrás. **Nunca se termina con un fade-out genérico** de un tema que sigue, salvo en contenido largo de YouTube.
- **Stems:** si hay stems, en el acto 1 se quita la batería y entra en el acto 2. Así se construye el arco con la misma canción.
- **Licencias:** la música tiene que tener licencia para el uso (publicidad o redes). Content ID de YouTube reclama música no licenciada.

### 5.6 Objetivos de loudness por plataforma

| Destino | Integrado | True peak | Tipo y fuente |
|---|---|---|---|
| **YouTube** | Referencia ~**−14 LUFS**. Solo baja lo que está más alto; **no sube** lo más bajo. | ≤ −1 dBTP | [VERIFICADO] de facto, medido: [Production Advice](https://productionadvice.co.uk/stats-for-nerds/); [Wikipedia R128](https://en.wikipedia.org/wiki/EBU_R_128) |
| **Spotify** (música, video podcast) | **−14 LUFS** (modos: fuerte −11, normal −14, silencioso −19) | ≤ −1 dBTP; ≤ −2 dBTP si el master pasa de −14 | [VERIFICADO] [Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/) |
| **Apple Podcasts** | **−16 LKFS ±1** | ≤ −1 dBFS TP | [VERIFICADO] [Apple](https://podcasters.apple.com/support/893-audio-requirements) |
| **Broadcast EBU R128** | **−23 LUFS ±0.5** (±1 en vivo) | ≤ −1 dBTP | [VERIFICADO] [EBU R128](https://tech.ebu.ch/docs/r/r128.pdf); [Wikipedia](https://en.wikipedia.org/wiki/EBU_R_128) |
| **Broadcast ATSC A/85** (EE. UU.) | **−24 LKFS** | ≤ −2 dBTP | [VERIFICADO] [Fora Soft](https://www.forasoft.com/learn/audio-for-video/articles-audio/loudness-normalization-ebu-r128-bs1770-atsc-a85) |
| **Netflix** | −27 LKFS ±2, medido con dialog gating | ≤ −2 dBTP | [VERIFICADO] [Netflix Partner Help](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-6) |
| **Instagram / Facebook Reels** | Sin objetivo público. Entregar **−14 LUFS** | ≤ −1 dBTP | [CRITERIO DE OFICIO] |
| **TikTok** | Sin objetivo público. Entregar **−14 LUFS** | ≤ −1 dBTP | [CRITERIO DE OFICIO] |
| **WhatsApp** | Sin normalización. Entregar −14 a −16 LUFS | ≤ −1.5 dBTP (el AAC de bajo bitrate genera picos) | [CRITERIO DE OFICIO] |
| **TV en Colombia** | No verificado. **Pedir la ficha técnica del canal.** Suelen pedir −23 LUFS o −24 LKFS. | −1 / −2 dBTP | [CRITERIO DE OFICIO] |

- [CRITERIO DE OFICIO] **LRA** (rango de loudness): 4–8 LU en short-form; 6–10 LU en YouTube largo y brand films; hasta 15 LU en cine.
- **Muestreo:** siempre **48 kHz**. [VERIFICADO] YouTube pide 48 kHz ([YouTube Help](https://support.google.com/youtube/answer/1722171?hl=en)).
  - Si se mezcla música de 44.1 kHz, se remuestrea una vez con `aresample=48000:resampler=soxr` (si la build lo trae).
  - Intermedios en PCM de 24 bits.

### 5.7 Loudnorm en dos pasadas

- [VERIFICADO] Referencia de `loudnorm` ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#loudnorm)):
  - Valores por defecto: I = −24, LRA = 7, TP = −2.
  - `measured_I/LRA/TP/thresh` + `offset` + `linear=true` aplican **una sola ganancia lineal**.
  - Si no se puede alcanzar el objetivo sin pasar el TP, **vuelve al modo dinámico**.
  - En modo dinámico **remuestrea a 192 kHz**.
- Receta:
  1. Pasada 1, medición: `-af loudnorm=I=-14:TP=-1:LRA=9:print_format=json -f null -`
  2. Pasada 2, aplicación: `-af loudnorm=I=-14:TP=-1:LRA=9:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true,aresample=48000`
- [CRITERIO DE OFICIO] Pasos adicionales:
  - Antes de loudnorm, limitar el master con `alimiter=limit=0.8:attack=5:release=50:level=disabled` (0.8 ≈ −2 dBFS de pico de muestra). `alimiter` aplica auto-level por defecto: hay que desactivarlo.
  - Con eso, la pasada 2 queda en lineal y no aplica compresión dinámica escondida.
  - **Medir siempre el archivo final codificado** (AAC), con `ebur128=peak=true`: el encoder cambia el true peak.

### Cómo lo aplica nuestro agente (sección 5)

1. **Roles de audio en el EDL:** cada pista tiene `role: DIA | MUS | SFX | AMB`. El render arma buses con `amix=inputs=N:normalize=0:weights=...`.
   - [VERIFICADO] `amix` **normaliza por defecto** (baja el volumen al sumar), así que `normalize=0` es obligatorio ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#amix)).
2. **Micro-fades en todo corte de audio:** `afade` de 5–10 ms en la entrada y la salida de cada segmento. Los crossfades de diálogo son de 10–20 ms (`acrossfade=d=0.015:c1=tri:c2=tri`). Nunca hay clics.
3. **Room tone automático:** se detectan las pausas limpias del clip de diálogo, se extrae y se hace loop del tono de sala (`aloop` o concat con crossfades de 50 ms) bajo toda la pista DIA en −35 a −45 LUFS-S. Nunca hay silencio digital entre frases.
4. **Ducking por automatización** con los timestamps de palabra (pre-duck de 200 ms, release de 600 ms, sin re-subir en huecos de menos de 1.2 s). Se genera como `volume` con expresión por tramos, o como curva con `enable`. Sidechain solo como respaldo.
5. **SFX con reglas de sincronía:** hits en 0/−1 f, whoosh con el pico en el corte y el inicio 6–15 f antes, riser que termina en el hit con 2–12 f de silencio previo. El validador rechaza SFX atrasados más de 2 f y whooshes en más del 50 % de los cortes.
6. **Master:** bus → `alimiter` (level=disabled) → loudnorm en dos pasadas según el perfil de destino (`-14/-1` para web y redes, `-16/-1` para podcast, `-23/-1` para R128, `-24/-2` para A/85) → `aresample=48000` → AAC → se mide el archivo final.

---

## 6. Técnicas de Premiere, After Effects y DaVinci Resolve con su equivalente en nuestro pipeline

[VERIFICADO] Referencias: Morph Cut de Premiere combina seguimiento facial y optical flow para suavizar jump cuts en entrevistas; funciona mejor con poco movimiento ([Adobe](https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-overview.html)). Smooth Cut de Resolve es el equivalente con el optical flow de DaVinci ([4K Shooters](https://www.4kshooters.net/2015/08/29/enhance-your-interview-editing-workflow-by-using-the-smooth-cut-in-davinci-resolve-12/)). Los filtros de ffmpeg están documentados en [ffmpeg-filters](https://ffmpeg.org/ffmpeg-filters.html).

| Técnica (programa) | Qué es | Equivalente en nuestro pipeline |
|---|---|---|
| **Proxies** (Pr/Resolve) | Copias livianas para editar | Proxies de 960×540 o 1280×720, H.264 all-intra (`-g 1`), para análisis, ASR y previews. **El render final siempre sale de los originales** (conform). |
| **Multicam sync por waveform** (Pr "Synchronize", Resolve "Auto Sync Audio") | Alinear cámaras por su audio | Se extrae audio mono de 8–16 kHz con ffmpeg y se calcula la correlación cruzada por FFT (numpy). `sync_offset_s` va al EDL. Con grabaciones largas de celular (VFR, deriva) se mide la correlación al inicio y al final y se corrige la deriva con `atempo` o `asetrate`. |
| **Adjustment layers** (Pr/AE) | Un efecto aplicado a un rango de tiempo sobre todo lo de abajo | "Pistas de ajuste" en el EDL. En ffmpeg, la opción de timeline `enable='between(t,a,b)'` de los filtros, o una capa de HyperFrames. |
| **Nest / precomp** (Pr/AE), **Compound clip** (Resolve) | Agrupar una sub-secuencia | Sub-timeline renderizado a un intermedio: ProRes 4444 con alfa (`-c:v prores_ks -profile:v 4 -pix_fmt yuva444p10le`) o FFV1. Se cachea por hash de la definición. |
| **Time remapping / optical flow** (Pr), **Speed Warp** (Resolve, neural) | Velocidad variable con frames interpolados | `setpts` + `fps` para rampas desde fuente de alta velocidad; `minterpolate=mi_mode=mci:mc_mode=aobmc:vsbmc=1:scd=fdiff` para interpolar; `framerate` para blending. **Sin fuente de alta velocidad no se promete slow motion premium.** |
| **Warp Stabilizer** (Pr/AE), **Stabilizer** (Resolve) | Estabilización | Dos pasadas: `vidstabdetect=shakiness=5:accuracy=15` → `vidstabtransform=smoothing=15:optzoom=1:interpol=bicubic,unsharp=5:5:0.8:3:3:0.4`. La documentación recomienda combinarlo con unsharp. Recorte ≤ 10 %. Suavizado de 10–30, no más: con más aparece el "jello" del rolling shutter. Alternativa: `deshake`. |
| **Lumetri** (Pr), **nodos de Color** (Resolve) | Corrección primaria y secundaria, looks | Cadena: `lut3d`, `colortemperature`, `colorbalance`, `eq`, `curves`, `vibrance`, `huesaturation`, `selectivecolor`, `colorlevels`. Las máscaras se hacen con `maskedmerge` o `alphamerge`. |
| **Scopes** (Lumetri/Resolve) | Waveform, vectorscopio, parade | `waveform`, `vectorscope`, `histogram` como imagen, y `signalstats` para métricas numéricas por frame |
| **Morph Cut** (Pr), **Smooth Cut** (Resolve) | Suavizar un jump cut de talking head | No hay equivalente fiable. Opciones por orden de calidad: 1) cubrir con B-roll o cutaway; 2) punch-in alternado (110–120 %); 3) disolvencia de 2–4 f ("soft jump"); 4) `minterpolate` en 4–8 f solo si casi no hay movimiento. |
| **Track Matte Key** (Pr), **track mattes** alfa o luma (AE) | Usar una capa como máscara de otra | ffmpeg: `alphamerge`, `maskedmerge`, `overlay` con alfa. HyperFrames: `mask-image`, `clip-path`, `mix-blend-mode`. El texto detrás del sujeto necesita un matte de segmentación (modelo externo) exportado como video de máscara. |
| **Essential Graphics / MOGRTs** (Pr/AE) | Plantillas de gráficos parametrizables | Plantillas HyperFrames con `data-slot` y props en JSON, más los tokens de marca. El EDL referencia `template_id` y `props`. |
| **Essential Sound** (Pr): etiquetas Diálogo/Música/SFX/Ambiente, auto-ducking, loudness | Mezcla asistida | Roles `DIA/MUS/SFX/AMB` en el EDL, ducking por automatización y loudnorm en dos pasadas (sección 5). |
| **Buses de Fairlight** (Resolve) | Enrutamiento pista → bus → master | Grafo: DIA, MUS, SFX y AMB en buses (`amix normalize=0`), con procesos por bus (EQ o compresión); un pre-master y el master con `alimiter` y `loudnorm`. |
| **Voice Isolation** (Resolve), **Enhance Speech** (Pr) | Aislar la voz del ruido | `arnndn` (con modelo RNNoise), `afftdn`, `anlmdn`, o modelos externos (Demucs o DeepFilterNet). Mezcla wet del 50–80 % para evitar artefactos. |
| **Scene cut detection** (Resolve) | Detectar cortes en material ya editado | `scdet=threshold=10` o `select='gt(scene,0.3)'` |
| **Motion blur** (AE, 180°, fase −90°) | Blur de movimiento en gráficos | HyperFrames renderizado a N× fps y promediado de subframes: por ejemplo, render a 120 fps → `tmix=frames=3` → `fps=24`, que se aproxima a 180°. Lo detalla el documento de motion graphics. |
| **Expressions / wiggle** (AE) | Movimiento procedural | GSAP con semilla fija para que sea determinista |
| **Render in place / smart render** | Cachear segmentos | Cache por hash de segmento del EDL; concat con `-c copy` cuando los parámetros coinciden |
| **XML/EDL/AAF export** | Pasar el proyecto a otro editor | Exportar FCPXML u OTIO desde nuestro EDL, para que un humano termine en Premiere o Resolve |
| **Transitions** (Pr/Resolve) | Disolvencias, dips | `xfade` (fade, fadeblack, fadewhite, dissolve, wipes, slides, zoomin, hblur…). [VERIFICADO] Exige entradas CFR con la misma resolución, formato de píxel y timebase ([ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#xfade)). En audio: `acrossfade`. |
| **Lens correction** (Resolve/AE) | Distorsión de gran angular | `lenscorrection=k1=..:k2=..` y `perspective` para enderezar verticales en inmobiliario |
| **Noise reduction** (Resolve temporal y espacial) | Reducir ruido | `hqdn3d=2:1.5:3:3` (ligero) o `nlmeans` (mejor y más lento). **Antes** de afilar. |
| **Sharpening** | Nitidez | `cas=strength=0.2..0.4` o `unsharp=5:5:0.3`. Más de eso crea halos: amateur. |

[CRITERIO DE OFICIO] Transiciones: en piezas premium, el 90 % o más son **cortes directos**. Las disolvencias sirven para el paso del tiempo o para la emoción. Los "dip to black" marcan un cambio de acto. Las transiciones de plugin (zooms, glitch, spin) deben ser escasas y con motivación rítmica, y **nunca se repite la misma** más de 2–3 veces por pieza.

### Cómo lo aplica nuestro agente (sección 6)

1. **Pre-vuelo de capacidades:** al iniciar, `ffmpeg -hide_banner -filters` para saber si están `zscale`, `libplacebo`, `vidstabdetect`, `arnndn`, `lut3d` y `minterpolate`. Se guarda en `capabilities.json`. Si falta algo, se usa la alternativa documentada y se avisa.
2. **Conform:** el EDL referencia los archivos originales. Los proxies solo se usan para análisis.
3. **Precomps cacheadas:** cada sub-timeline o bloque de HyperFrames se renderiza a ProRes 4444 o PNG con alfa y se reutiliza mientras su hash no cambie.
4. **Handoff humano:** se exporta FCPXML u OTIO para que un editor humano pueda terminar.

---

## 7. Especificaciones de entrega

### 7.1 Tabla por plataforma

| Destino | Resolución y aspecto | fps | Video | Bitrate | Audio | Notas | Fuente |
|---|---|---|---|---|---|---|---|
| **YouTube SDR** | 1920×1080 o 3840×2160 (16:9) | El de grabación (24/25/30/48/50/60) | H.264 High, progresivo, 4:2:0, CABAC, 2 B-frames, **GOP cerrado de la mitad del fps** | 1080p: 8 Mbps (24–30 fps) / 12 Mbps (48–60). 4K: 35–45 / 53–68. 1440p: 16 / 24. | AAC-LC 48 kHz; estéreo 384 kbps, mono 128, 5.1 512 | MP4 con **moov al inicio (faststart)**, sin edit lists; BT.709 (1-1-1) | [VERIFICADO] [YouTube](https://support.google.com/youtube/answer/1722171?hl=en) |
| **YouTube HDR** | Igual que SDR | Igual | 10 bits, **BT.2020 + PQ o HLG**. En PQ: metadatos SMPTE ST 2086 + MaxCLL/MaxFALL. | 1080p: 10 / 15 Mbps. 4K: 44–56 / 66–85. | Igual | 8 bits no activa HDR; YouTube genera la bajada a SDR | [VERIFICADO] [YouTube HDR](https://support.google.com/youtube/answer/7126552?hl=en), [bitrates](https://support.google.com/youtube/answer/1722171?hl=en) |
| **YouTube Shorts** | **Vertical o cuadrado**, recomendado 1080×1920 | El de grabación | Igual que YouTube SDR | Igual a 1080p | Igual | **Hasta 3 minutos** | [VERIFICADO] [YouTube](https://support.google.com/youtube/answer/15424877?hl=en) |
| **Instagram Reels (anuncio)** | 9:16. Meta recomienda **1440×2560** para anuncios; 1080×1920 es suficiente en orgánico. | **Fijo (CFR)** | H.264, **píxeles cuadrados** | — (entregar 12–20 Mbps) [CRITERIO DE OFICIO] | **AAC estéreo ≥ 128 kbps** | MP4/MOV, ≤ 4 GB, 0 s–15 min; zona segura 14 % arriba, 35 % abajo, 6 % a los lados | [VERIFICADO] [Meta Ads Guide](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) |
| **Feed de Instagram / LinkedIn vertical** | **4:5 = 1080×1350** | 30 recomendado (LinkedIn) | H.264 | — | AAC | LinkedIn acepta 4:5, 9:16, 1:1 y 16:9 | [VERIFICADO] [LinkedIn](https://business.linkedin.com/advertise/ads/sponsored-content/video-ads/specs) |
| **TikTok (anuncio)** | 9:16 ≥ 540×960 (se entrega 1080×1920); 16:9 ≥ 960×540; 1:1 ≥ 640×640 | 24–30 (60 si la fuente lo es) | H.264 | **≥ 516 kbps** como mínimo (entregar 10–15 Mbps) | AAC (TikTok no lo especifica) | .mp4/.mov/.mpeg/.3gp/.avi, **≤ 500 MB**, hasta 10 min | [VERIFICADO] [TikTok Ads](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads) |
| **LinkedIn** | Ancho y alto entre 360 y 1920 px; relaciones de 9:16 a 16:9 | 30 recomendado | MP4 | — (entregar 8–12 Mbps en 1080p) | AAC o MPEG4, frecuencia de muestreo < 64 kHz (48 kHz es válido) | 75 KB–500 MB; 3 s–30 min | [VERIFICADO] [LinkedIn](https://business.linkedin.com/advertise/ads/sponsored-content/video-ads/specs) |
| **X (Twitter)** | Recomendado 1280×720, 720×1280 o 720×720 (1080p para Premium); relación entre 1:3 y 3:1 | ≤ 60 | **H.264 High**, progresivo, PAR 1:1, **sin GOP abierto** | **≥ 5,000 kbps** | **AAC-LC ≥ 128 kbps, mono o estéreo** (no 5.1) | Hasta 20 min y 8 GB por defecto (más para Premium) | [VERIFICADO] [X Docs](https://docs.x.com/x-api/media/quickstart/best-practices) |
| **WhatsApp (versión liviana)** | 720p (1280×720 o 720×1280) | 30 | **H.264 Main sin B-frames, o Baseline** (Android no soporta High con B-frames) | Calculado para ≤ 16 MB (7.2) | AAC, **una sola pista de audio** | MP4 con `faststart`; límite de **16 MB** (Cloud API) | [VERIFICADO] [Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/media) |

[CRITERIO DE OFICIO] Notas de entrega:

- Se sube por encima del mínimo publicado: en YouTube 1080p, 12–20 Mbps. Las plataformas recodifican, y un master con más calidad sobrevive mejor.
- Subir en 4K a YouTube un contenido terminado en 1080p suele obtener un códec o bitrate de reproducción mejor. Es práctica común de creadores y no está documentada por YouTube.
- Instagram y TikTok recomprimen mucho: el grano fino y los degradados sufren. Conviene un grade con un poco más de contraste local y sin grano fino.

### 7.2 Aspectos técnicos transversales

- **CFR vs VFR:**
  - [CRITERIO DE OFICIO] Los celulares graban con **frame rate variable**. Si se edita en VFR se desincroniza el audio, los cortes caen en frames equivocados y `xfade` falla ([VERIFICADO] `xfade` exige CFR).
  - En la ingesta se convierte a CFR: `-fps_mode cfr -r <fps>`.
  - [VERIFICADO] `-fps_mode` reemplaza al obsoleto `-vsync`, duplica o descarta frames para mantener CFR y **no repara** una deriva de audio ya existente ([FFmpeg Cookbook](https://ffmpeg-cookbook.com/en/articles/variable-framerate-to-constant/)).
  - Detección: si `r_frame_rate` ≠ `avg_frame_rate` en ffprobe, el clip es VFR probable.
- **8 bits 4:2:0 vs 10 bits:**
  - Las entregas SDR a redes van en **8 bits 4:2:0** (`yuv420p`): es lo que todas aceptan.
  - Masters e intermedios van en **10 bits 4:2:2**: ProRes 422 HQ (`prores_ks -profile:v 3`) o DNxHR HQX.
  - Las entregas HDR van en 10 bits (`yuv420p10le`, HEVC Main10 con `-tag:v hvc1` para compatibilidad con Apple).
- **faststart:** `-movflags +faststart` en todo MP4 web (YouTube lo pide; WhatsApp lo recomienda).
- **Audio:** AAC-LC a 48 kHz. Estéreo a 320–384 kbps para YouTube y masters web; 192–256 kbps para redes; 128 kbps para WhatsApp.
- **Presupuesto para 16 MB (WhatsApp):** kbps totales ≈ (16 × 8192 × 0.95) / duración_s. Por ejemplo, 60 s → unos 2,075 kbps en total → video a 1,900k + audio a 128k en 720p. Se hace en dos pasadas x264 (`-pass 1/2`) para clavar el tamaño.

### 7.3 Recetas de ffmpeg

**Master (intermedio de archivo):**
```
-c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le -c:a pcm_s24le -ar 48000
```

**YouTube 1080p24 SDR:**
```
ffmpeg -i master.mov -vf "scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p" \
 -c:v libx264 -preset slow -profile:v high -crf 16 -maxrate 20M -bufsize 40M \
 -g 12 -keyint_min 12 -sc_threshold 0 -bf 2 \
 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
 -c:a aac -b:a 384k -ar 48000 -movflags +faststart youtube_1080p24.mp4
```

**Reels / TikTok / Shorts 1080×1920 a 30 fps:**
```
... -c:v libx264 -preset slow -profile:v high -crf 17 -maxrate 16M -bufsize 32M -g 15 -bf 2 \
 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
 -fps_mode cfr -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart reel.mp4
```

**WhatsApp 720p, ≤ 16 MB:**
```
... -vf "scale=-2:720:flags=lanczos,format=yuv420p" -c:v libx264 -profile:v main -bf 0 -b:v 1900k -pass 1|2 \
 -c:a aac -b:a 128k -ac 2 -ar 48000 -movflags +faststart wa.mp4
```

### Cómo lo aplica nuestro agente (sección 7)

1. **Perfiles de entrega en el EDL:** `deliver: [{target:"youtube",res:"1080p"},{target:"reels"},{target:"whatsapp"}]`. Cada perfil fija resolución, fps, códec, perfil H.264, GOP, bitrate, audio, loudness y etiquetas de color.
2. **Todo sale de un único master** ProRes 422 HQ o 4444, ya mezclado a −14 LUFS. Nunca se recodifica un derivado a partir de otro derivado.
3. **QC de entrega automático** con ffprobe:
   - CFR.
   - `pix_fmt=yuv420p`.
   - Etiquetas 1-1-1 y rango tv.
   - Audio a 48 kHz, AAC, con el número de pistas correcto (una sola en WhatsApp).
   - `moov` al inicio.
   - Tamaño ≤ límite.
   - Loudness del archivo final ±1 LU del objetivo y TP ≤ techo.
   - Dimensiones exactas del destino.
   - Sin frames negros ni flash frames en los cortes (`blackdetect=d=0.04`, frames de 1 f aislados).

---

## 8. Amateur o "autoeditado por IA" frente a profesional humano

[CRITERIO DE OFICIO] Checklist. Cada ítem se puede detectar o prevenir.

### Corte y ritmo
- [ ] **Duraciones uniformes** (CV < 0.2). Todo dura 2 s o todo sale de la misma plantilla.
- [ ] **Cortes sin motivo:** no están en acción, ni en fin de idea, ni en beat, ni en mirada.
- [ ] **Corte en cada beat** de la música, de forma mecánica, sin frases ni síncopas.
- [ ] **Ningún split edit.** Audio e imagen cortan siempre juntos.
- [ ] **Jump cuts involuntarios:** mismo plano con cambio de tamaño menor de 1.5× o de ángulo menor de 30°.
- [ ] **Respiraciones y palabras cortadas** a la mitad; consonantes finales comidas.
- [ ] **No se sostiene nada:** ningún plano héroe, ningún silencio después del clímax.
- [ ] **B-roll literal:** la voz dice "dinero" y aparecen billetes de stock. Un humano ilustra la idea, no la palabra.
- [ ] **Hook con el logo** o con "Hola, soy…" en short-form.
- [ ] Planos que cortan un movimiento de cámara a la mitad de la aceleración, o que terminan justo cuando el movimiento para.

### Música y sonido
- [ ] **La música no está editada a la imagen:** empieza y termina donde cae, o acaba con un fade genérico.
- [ ] **Un whoosh en cada corte**, o SFX de "pop" en cada texto.
- [ ] **Ducking que bombea** (sube y baja entre palabras) o música a nivel constante bajo la voz.
- [ ] **Sin room tone:** silencio digital entre frases, o cambios bruscos de ambiente en cada corte.
- [ ] **Clics** en los cortes de audio (sin micro-fades).
- [ ] **Saltos de nivel** entre clips de diálogo, o loudness final fuera del objetivo.
- [ ] **SFX atrasados** respecto al impacto visual, más de 2 frames.
- [ ] **B-roll mudo**, sin ambiente ni foley.
- [ ] Reducción de ruido excesiva que deja la voz "acuática" o robótica.

### Color e imagen
- [ ] **Sobre-grading:** saturación alta, teal-orange en todo, blancos teñidos.
- [ ] **Piel aplastada** en sombras, piel fuera de la línea (magenta o verde), o piel "de plástico" por denoise o beauty excesivos.
- [ ] **Planos sin igualar** dentro de una escena.
- [ ] **Sobre-nitidez** con halos, o denoise de cera.
- [ ] **Look "lavado" o corrido de gamma:** matriz 601/709 equivocada, rango mezclado, HDR sin tone mapping.
- [ ] **Banding** en cielos y degradados.
- [ ] **Letterbox en vertical** o barras inconsistentes.
- [ ] **Flares, light leaks y quemados de película** sin fuente ni motivo.
- [ ] Zoom digital excesivo (imagen blanda), o Ken Burns idéntico en todas las fotos.
- [ ] Flicker por obturación de 50 Hz bajo luz de 60 Hz (Colombia).

### Gráficos y técnica
- [ ] Texto fuera de la zona segura (tapado por la interfaz).
- [ ] La misma transición de plugin repetida.
- [ ] Gráficos sin easing y sin motion blur en movimientos rápidos.
- [ ] Subtítulos palabra a palabra rebotando, con emojis, en una pieza premium de clínica o de marca.
- [ ] Stutter por VFR, frames negros o flash frames de 1 frame en los cortes.
- [ ] Frame rate mezclado (clips de 30 en un timeline de 24 sin tratar, con judder).

**Lo que hace un profesional humano:** cada corte tiene intención, el ritmo varía y respira, el sonido se construye (ambiente, foley, split edits, música editada con backtiming), el color es consistente y sobrio con la piel natural, y los efectos son escasos y motivados. **El mejor efecto es el que nadie nota.**

### Cómo lo aplica nuestro agente (sección 8)

1. El checklist se implementa como **`lint-edit`**: un validador que corre sobre el EDL (ritmo, splits, SFX, ducking, motivos de corte) y sobre el render (signalstats, ebur128, blackdetect, ffprobe) y produce `QC.md` con PASS o FAIL por ítem.
2. **Revisión visual:** se generan tiras de fotogramas en cada corte (±0.5 s) y PNG de scopes para inspección. Siguiendo el patrón de la página de revisión HTML de EDL de `02-hyperframes-student-kit.md`.

---

## 9. Glosario EN / ES

| EN | ES | Nota breve |
|---|---|---|
| Cut / hard cut | Corte directo | El 90 % o más de una edición premium |
| Cut on action | Corte en movimiento | Esconde el corte dentro del gesto |
| Match cut | Corte por coincidencia | Gráfico, de acción o de sonido |
| J-cut / L-cut / split edit | Corte en J / en L / edición partida | El audio se adelanta o se retrasa respecto a la imagen |
| Jump cut | Corte en salto | Mismo plano o encuadre, discontinuidad temporal |
| Punch-in | Reencuadre de acercamiento | Escala del 110–120 % para cubrir un salto |
| Cutaway / insert | Plano de corte / inserto | Cubre saltos y añade información |
| Coverage | Cobertura | Conjunto de planos de una escena |
| ASL (average shot length) | Duración media de plano | — |
| Pacing / rhythm | Ritmo / cadencia | — |
| Beat | Beat, golpe o pulso (música); momento dramático (guion) | — |
| Downbeat | Tiempo fuerte (primer tiempo del compás) | — |
| Backtiming | Sincronizar la música desde el final | La música termina con la pieza |
| Stems | Stems / pistas separadas de la mezcla | Batería, bajo, melodía… |
| Ducking | Atenuación de música bajo la voz | — |
| Sidechain | Cadena lateral | Una señal controla el compresor de otra |
| Room tone | Tono de sala / ambiente de sala | Nunca silencio digital |
| Riser / hit / braam / sub-drop / whoosh | Subida / golpe / braam / caída de subgrave / barrido | — |
| Button | Remate final | El último beat tras el título |
| Cold open | Apertura en frío | — |
| Title card | Cartela / intertítulo | — |
| Hook / re-hook / payoff / loop | Gancho / re-gancho / recompensa / bucle | — |
| Eyeline match | Raccord de mirada | — |
| 180° rule / 30° rule | Regla del eje (180°) / regla de los 30° | — |
| Screen direction | Dirección de pantalla | — |
| Push-in / pull-out / dolly / truck / pedestal / orbit | Acercamiento / alejamiento / travelling / travelling lateral / grúa vertical / órbita | — |
| Whip pan / crash zoom / rack focus | Barrido rápido / zoom de choque / cambio de foco | — |
| Speed ramp / time remapping | Rampa de velocidad / remapeo de tiempo | — |
| Optical flow / frame blending | Flujo óptico / fusión de fotogramas | — |
| Shutter angle | Ángulo de obturación | 180° = 1/(2×fps) |
| Motion blur | Desenfoque de movimiento | — |
| Letterbox / pillarbox | Barras horizontales / barras verticales | — |
| Aspect ratio | Relación de aspecto | — |
| Grade / color correction | Etalonaje / corrección de color | Primero se corrige, después se estiliza |
| CST / IDT / ODT | Transformación de espacio de color / de entrada / de salida | — |
| Log footage | Material en perfil logarítmico | Necesita CST o LUT |
| LUT | Tabla de consulta (LUT) | — |
| Lift / gamma / gain | Sombras / medios / altas luces | — |
| Qualifier / power window | Calificador (selección por color) / ventana | Secundarias |
| Vectorscope / waveform / parade | Vectorscopio / forma de onda / desfile RGB | — |
| Skin tone line (I-line) | Línea de piel | ~123° |
| Halation / bloom / grain / gate weave | Halación / resplandor / grano / vaivén de ventanilla | — |
| Clipping / crushed blacks | Recorte de altas luces / negros aplastados | — |
| Banding | Bandas en degradados | — |
| Full / limited (TV) range | Rango completo / limitado (16–235) | — |
| HDR / SDR / HLG / PQ | Alto / estándar rango dinámico; curvas HLG y PQ | — |
| Tone mapping | Mapeo tonal | HDR → SDR |
| VFR / CFR | Frame rate variable / constante | — |
| Proxy / conform | Proxy / conformado | — |
| Nest / precomp / compound clip | Anidar / precomposición / clip compuesto | — |
| Adjustment layer | Capa de ajuste | — |
| Track matte | Mate de pista (máscara por capa) | — |
| LUFS / LKFS / LU / dBTP / LRA | Loudness integrado / unidad de loudness / pico real / rango de loudness | — |
| True peak | Pico real (entre muestras) | — |
| Faststart (moov atom) | Inicio rápido (índice al comienzo) | — |
| GOP (closed/open) | Grupo de imágenes (cerrado/abierto) | — |
| Safe zone | Zona segura | — |

---

## 10. Reglas duras (el agente nunca las rompe)

1. **Cada corte tiene un motivo registrado** (`cut.reason`). La emoción y la historia mandan sobre la continuidad (Murch: 51 % + 23 %).
2. **No se entregan duraciones de plano uniformes:** CV ≥ 0.35 por sección, salvo montaje métrico declarado. Después de cada clímax va un hold o un silencio.
3. **En piezas con diálogo, entre el 30 % y el 60 % de los cortes son split edits (J/L).** Nunca se cortan respiraciones ni palabras a la mitad. Colchones de 30–80 ms antes y 60–120 ms después de cada palabra.
4. **La música se edita a la imagen:** los cortes estructurales caen en downbeats, los finales se hacen con backtiming, las ediciones internas llevan crossfades de 5–20 ms y no se termina con fade genérico en piezas cortas.
5. **Nunca hay silencio digital bajo el diálogo:** siempre room tone o ambiente. Micro-fades de 5–10 ms en todo corte de audio. Cero clics.
6. **Ducking por automatización** con pre-duck de unos 200 ms y release de unos 600 ms, 12–18 dB bajo la voz. Nunca con bombeo entre palabras.
7. **Sincronía de SFX:** hits en 0/−1 f, nunca más de 2 f tarde. Los whooshes llevan el pico en el corte y están en como mucho el 50 % de los cortes.
8. **Loudness por destino, medido en el archivo final:** −14 LUFS / −1 dBTP para web y redes; −16 para podcast; −23 / −1 para R128; −24 / −2 para A/85. Siempre 48 kHz. `amix` con `normalize=0`.
8b. **La voz se nivela; nunca se normaliza solo en bloque.** Pasa por `herramientas/dfn/nivelar.py` (rider por frase, compresor suave y limitador). Todo lo que se pegue después (cierre, intro, música) se iguala al cuerpo. **Antes de cada entrega** se corre `herramientas/sonido/nivel_parejo.py`, que debe dar ✓ (rango a corto plazo ≤ 4,5 dB y ningún salto > 4 dB), y luego `earshot critique`. Lección C1058 v3 (13-nov-2026): la voz de la cámara se apagaba de −12 a −19 y el cierre entraba 9 dB más fuerte. El cliente lo publicó así: «el audio se baja y se sube».
9. **Todo clip se convierte a CFR en la ingesta.** El frame rate de entrega es el de la fuente principal y no se convierte 30 a 24 sin motivo. En Colombia, obturación de 1/60 o 1/120 bajo luz artificial.
10. **Se normaliza el color antes de gradear:** HDR/HLG → tone mapping a SDR, y log → LUT o CST oficial. Nunca se mezclan HDR y SDR sin convertir en la misma línea de tiempo.
11. **Toda conversión RGB → YUV especifica matriz BT.709 y rango tv.** Toda entrega SDR se etiqueta bt709/bt709/bt709/tv y se verifica con ffprobe. Los hex de marca se usan tal cual como valores Rec.709.
12. **La piel va en la línea de 123° ±5°**, sin negros aplastados en la cara y sin suavizado plástico. **En antes/después médicos o estéticos, jamás se alteran los resultados:** mismo grade, sin retoque.
13. **Las LUTs creativas van después del balance y al 30–70 %.** Las LUTs técnicas solo se aplican a la fuente para la que se diseñaron. Se procesa en 16 bits y se reduce a 4:2:0 una sola vez al final.
14. **Nunca se hace letterbox en 9:16 ni en 4:5.** Las barras en 16:9 son negro puro, constantes y con dimensiones exactas (2.39 en 1080p = 1920×804).
15. **El texto crítico en 9:16 va dentro de la zona segura** (x 65–1015, y 269–1248 en 1080×1920). En short-form, el logo nunca aparece antes de 1 s y hay hook con propuesta antes de los 3 s.
16. **Los efectos de look son sutiles y motivados:** grano de luma solamente y después del escalado; halación y bloom ≤ 15 % de opacidad; flares solo con una fuente de luz real, como máximo 1–2 por minuto. Por defecto están apagados en piezas médicas e inmobiliarias.
17. **Zoom digital solo si los píxeles de la fuente son ≥ los de salida.** Sin slow motion "premium" por debajo de fps_salida/fps_fuente sin flujo óptico aceptable.
18. **Todo sale de un master único** (ProRes 10 bits, audio PCM de 24 bits a 48 kHz). Los derivados se hacen siempre desde el master, con `faststart`, y pasan el QC de ffprobe y loudness antes de entregarse.
19. **WhatsApp:** H.264 Main sin B-frames (o Baseline), una sola pista AAC y ≤ 16 MB.
20. **Si falta una capacidad** (zscale, vidstab, etc.), no se improvisa en silencio: se usa la alternativa documentada y se registra en `QC.md`.

---

## Fuentes principales

- Murch, Regla de Seis: [No Film School](https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch) · [Artlist](https://artlist.io/blog/eye-trace-and-rule-of-six-editing/) · [PremiumBeat (parpadeo)](https://www.premiumbeat.com/blog/cutting-on-the-blink-editing-tips-from-walter-murch/)
- ASL: [Cutting et al. 2011, i-Perception](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803/)
- Continuidad y montaje: [30-degree rule](https://en.wikipedia.org/wiki/30-degree_rule) · [Kuleshov effect](https://en.wikipedia.org/wiki/Kuleshov_effect) · [J cut](https://en.wikipedia.org/wiki/J_cut) · [StudioBinder: Soviet montage](https://www.studiobinder.com/blog/soviet-montage-theory/)
- Tráiler: [Derek Lieu, pacing](https://www.derek-lieu.com/blog/2020/11/16/how-to-think-about-pacing-in-a-trailer) · [Violet Recording](https://violetrecording.com/sound-design-for-trailers/) · [Duende Sounds](https://duendesounds.com/trailer-sound-design-elements/)
- Plataformas: [YouTube encoding](https://support.google.com/youtube/answer/1722171?hl=en) · [YouTube HDR](https://support.google.com/youtube/answer/7126552?hl=en) · [YouTube Shorts 3 min](https://support.google.com/youtube/answer/15424877?hl=en) · [YouTube key moments](https://support.google.com/youtube/answer/9314415?hl=en) · [Meta Reels ads](https://www.facebook.com/business/ads-guide/update/video/instagram-reels) · [TikTok specs](https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads) · [TikTok creative](https://ads.tiktok.com/help/article/creative-best-practices?lang=en) · [LinkedIn](https://business.linkedin.com/advertise/ads/sponsored-content/video-ads/specs) · [X](https://docs.x.com/x-api/media/quickstart/best-practices) · [WhatsApp media](https://developers.facebook.com/documentation/business-messaging/whatsapp/business-phone-numbers/media)
- Loudness: [EBU R128](https://tech.ebu.ch/docs/r/r128.pdf) · [Wikipedia R128](https://en.wikipedia.org/wiki/EBU_R_128) · [Spotify](https://support.spotify.com/us/artists/article/loudness-normalization/) · [Apple Podcasts](https://podcasters.apple.com/support/893-audio-requirements) · [Netflix](https://partnerhelp.netflixstudios.com/hc/en-us/articles/360001794307-Netflix-Sound-Mix-Specifications-Best-Practices-v1-6) · [Production Advice (YouTube)](https://productionadvice.co.uk/stats-for-nerds/) · [Fora Soft (A/85)](https://www.forasoft.com/learn/audio-for-video/articles-audio/loudness-normalization-ebu-r128-bs1770-atsc-a85) · [A/V sync](https://en.wikipedia.org/wiki/Audio-to-video_synchronization)
- Color: [BT.1886](https://en.wikipedia.org/wiki/ITU-R_BT.1886) · [digitalfilms, gamma bug](https://digitalfilms.wordpress.com/2023/10/12/premiere-pro-tackles-the-gamma-bug/) · [CineD](https://www.cined.com/quicktime-gamma-shift-bug-what-is-it-and-how-to-combat-it/) · [Frame.io, CST](https://blog.frame.io/2024/01/08/color-management-nodes-davinci-resolve/) · [Frame.io ACES](https://workflow.frame.io/guide/aces) · [Línea de piel](https://pixelvalleystudio.com/pmf-articles/the-skin-tone-line) · [Prolost, Apple Log](https://prolost.com/blog/applelog) · [Dolby Vision FAQ](https://professionalsupport.dolby.com/s/article/Dolby-Vision-for-video-sharing-services-FAQs?language=en_US) · [Meta HDR 2023](https://engineering.fb.com/2023/07/17/video-engineering/hdr-video-reels-meta/) · [Meta Dolby Vision 2025](https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/) · [HDR→SDR en ffmpeg](https://dev.to/masonwritescode/ffmpeg-hdr-to-sdr-tone-mapping-that-doesnt-look-washed-out-2026-24ie)
- Cámara: [180° shutter, StudioBinder](https://www.studiobinder.com/blog/what-is-the-180-degree-shutter-rule/) · [Colombia 60 Hz](https://www.worldstandards.eu/electricity/plug-voltage-by-country/colombia/) · [AE motion blur](https://www.evercast.us/blog/after-effects-motion-blur)
- Herramientas: [ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) · [VFR→CFR](https://ffmpeg-cookbook.com/en/articles/variable-framerate-to-constant/) · [Adobe Morph Cut](https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-transitions/morph-cut-overview.html) · [Resolve Smooth Cut](https://www.4kshooters.net/2015/08/29/enhance-your-interview-editing-workflow-by-using-the-smooth-cut-in-davinci-resolve-12/)

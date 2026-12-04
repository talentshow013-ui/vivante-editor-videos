# 04 — Playbooks por nicho: Inmobiliario, Clínica estética, Clínica médica y Cine/Hollywood (+ cumplimiento publicitario)

> **Para qué sirve este documento.** Es la base de conocimiento que el agente editor carga cuando el brief pertenece a uno de estos cuatro nichos. No repite teoría general de edición, color, sonido, motion graphics ni tipografía (eso vive en otros documentos): aquí está **lo que cada nicho necesita**, qué formatos funcionan, cómo se estructuran segundo a segundo, qué material pedir, qué look y qué gráficos usar, qué hace que se vea amateur o "hecho por IA" y **qué no se puede publicar**.
>
> **Fecha de corte de la investigación:** 27 de septiembre de 2026. **Jurisdicción principal:** Colombia. México, España y EE. UU. van como notas secundarias.
>
> **Leyenda de confianza**
> - **[VERIFICADO — fuente]**: dato contrastado en una fuente oficial o primaria (URL al lado o en §7).
> - **[REPORTADO — fuente]**: dato publicado por prensa, agencias o terceros especializados que no pude contrastar en la fuente primaria. Hay que confirmarlo antes de basar en él una decisión de cumplimiento.
> - **[CRITERIO DE OFICIO]**: práctica profesional de edición o producción. Es criterio experto, no una norma.
>
> ⚠️ **AVISO LEGAL: esto no es asesoría legal.** Es un resumen operativo para que el agente detecte riesgos. Las normas cambian y se interpretan caso a caso. **Verifíquelo con un abogado** (idealmente uno con experiencia en derecho sanitario, del consumidor o inmobiliario, según el caso) antes de publicar o pautar.

---

## 0. Principios transversales (aplican a los cuatro nichos)

1. **Verdad visual antes que espectacularidad** [CRITERIO DE OFICIO]. En estos nichos el video promete algo verificable (un inmueble, un resultado clínico, un producto). Todo retoque que cambie *lo que el cliente va a recibir* es un riesgo legal y reputacional. Corregir exposición, balance de blancos, verticales y recorte está bien. Cambiar la realidad (agregar muebles, reemplazar vistas, suavizar piel en un resultado) no, salvo que se declare de forma explícita.
2. **El gancho (hook) es visual y está en los primeros 1–2 s** [CRITERIO DE OFICIO]. En lujo el gancho es la imagen más fuerte **en movimiento**, no un texto gritón. En salud el gancho es una pregunta o un mito, nunca una afirmación sobre el cuerpo del espectador (ver §5.6, "atributos personales" de Meta).
3. **Zonas seguras en 9:16** [REPORTADO — guías de agencias sobre Meta, p. ej. coinis.com, billo.app]: no poner texto ni logos en el **14 % superior**, en el **20–35 % inferior** ni en el **6 % de cada lado**. Meta ofrece un "Safe Zone Guardrail" en Ads Manager. El agente debe renderizar una capa de guía y validar que ningún texto crítico caiga fuera.
4. **Parpadeo de luces según el país** [CRITERIO DE OFICIO]. Colombia y México usan red de **60 Hz**: con obturador a 1/60 o 1/120 se evita el parpadeo de las luminarias. España usa **50 Hz**: 1/50 o 1/100. Si el material llega con parpadeo, el agente lo marca (se puede atenuar con deflicker, pero no se elimina del todo).
5. **Todo gráfico con datos (precio, m², registro médico, fechas) se toma de una fuente escrita del cliente**, nunca se infiere. El agente guarda la procedencia en el JSON del timeline (`source: "ficha_cliente_v2.pdf"`).
6. **"No parecer IA" es un estándar de oficio, no una excusa para ocultar IA.** Buscamos que el trabajo tenga calidad humana: ritmo intencional, color consistente, tipografía cuidada, sonido con textura. Si una pieza incluye contenido sintético fotorrealista (amoblado virtual, cielo reemplazado, persona o voz generadas), **se declara** según las reglas de cada plataforma (§5.8).

---

## 1. INMOBILIARIO

### 1.1 Subnichos y lo que cada uno vende de verdad

| Subnicho | Qué compra el espectador | Emoción dominante | Objetivo del video |
|---|---|---|---|
| **Lujo residencial** | Identidad, estilo de vida, privacidad, escasez | Deseo, aspiración | Lograr una **visita privada** calificada (el video vende la visita, no la casa) |
| **Proyectos / preventa sobre planos** | Confianza en la constructora, valorización de la ubicación, financiación | Seguridad + oportunidad | Captar leads para la sala de ventas o el apartamento modelo |
| **Arriendo / Airbnb / vivienda turística** | La experiencia de la estadía, comodidad, cercanía | Antojo, practicidad | Reservas; responder "¿tiene lo que necesito?" en 15 s |
| **Comercial (locales, oficinas, bodegas)** | Números: flujo de gente, m², accesos, uso de suelo, logística | Racionalidad | Agendar visita técnica o recibir el dossier |

[CRITERIO DE OFICIO] **Psicología de confianza.** El comprador de lujo desconfía de lo que parece "vendido a la fuerza". Transmiten confianza el silencio, el ritmo pausado, los detalles de material y un agente sobrio en cámara. En preventa, la confianza viene de mostrar la obra real (avance), la trayectoria de la constructora y la transparencia de los datos. En Airbnb viene de mostrar el inmueble tal cual es (fotos honestas = menos reseñas negativas).

**KPIs** [CRITERIO DE OFICIO]: *hook rate* (retención a 3 s), retención media y ThruPlays, **guardados y compartidos** (en lujo pesan más que los likes), DMs o leads y costo por lead, solicitudes de visita, CTR a la ficha, días en el mercado. En Airbnb: conversión a reserva, ocupación y tarifa media. Para la marca personal del agente: citas de captación de inmuebles.

### 1.2 Catálogo de formatos

| Formato | Duración | Relación de aspecto | Uso |
|---|---|---|---|
| Teaser de lujo | 15–30 s | 9:16 (+ 4:5) | Orgánico y pauta, genera la visita |
| Película del inmueble (listing film) | 60–120 s | 16:9 + versión 9:16 de 45–60 s | Web, YouTube, envío por WhatsApp a prospectos |
| Recorrido guiado por el agente | 2–6 min (ultra lujo: 10–30 min en YouTube) | 16:9 | Autoridad, SEO en YouTube |
| "Recién listado / Vendido / Reservado" | 6–15 s | 9:16 | Prueba social del agente |
| Barrio / estilo de vida | 45–90 s | 9:16 y 16:9 | Vender la zona, captar compradores de otras ciudades |
| Presentación del agente | 30–60 s | 9:16 | Marca personal, confianza |
| Actualización del mercado | 45–90 s | 9:16 | Autoridad (talking head + datos) |
| Lanzamiento de proyecto (preventa) | 60–90 s | 16:9 + 9:16 | Evento de lanzamiento, pauta |
| Avance de obra | 20–40 s mensual | 9:16 | Retención de compradores y referidos |
| Recorrido del apartamento modelo | 45–90 s | 9:16 | Leads de preventa |
| Airbnb "quédate aquí" | 15–30 s | 9:16 | Reservas; lista visual de amenidades |
| Comercial / industrial | 45–90 s | 16:9 | Dossier para inversionistas |
| Anuncios en cortes | 6 / 15 / 30 s | todos | Pruebas A/B de hooks |

### 1.3 Beat sheets (estructura segundo a segundo)

**A) Teaser de lujo, 25 s, 9:16** [CRITERIO DE OFICIO]

| Tiempo | Imagen | Texto / gráfico | Sonido |
|---|---|---|---|
| 0,0–1,5 | La imagen más fuerte **en movimiento**: dron que avanza sobre la piscina hacia el mar, o puerta que se abre y revela la sala a doble altura | Nada, o un microtexto: "Casa · El Poblado" | Primer golpe de la música o whoosh ambiental. Sin logo |
| 1,5–4 | Fachada al atardecer o la llegada | Ubicación | La música arranca |
| 4–12 | 4 a 6 planos de los espacios estrella (sala, cocina, suite principal con vista, detalle de baño), 1,2–2 s cada uno, **cortados en el tiempo fuerte** | — | Ritmo |
| 12–18 | Pausa sensorial: macros de materiales (vetas de mármol, madera), una mano que abre la cava, cortinas que se corren. Planos de 2–3 s | — | *Breakdown* musical, foley sutil |
| 18–22 | Remate: dron que se aleja al atardecer y muestra el entorno | — | Crescendo |
| 22–25 | Tarjeta final con datos (hab / baños / m² / precio o "Precio a consulta"), agente y CTA "Agenda tu visita privada" | Mínimo 2,5–3 s en pantalla | Cierre musical limpio |

**B) Película del inmueble, 90 s, 16:9** [CRITERIO DE OFICIO]

| Tiempo | Bloque | Notas |
|---|---|---|
| 0–5 | Apertura en frío: detalle o dron | Promete calidad desde el primer plano |
| 5–12 | Ubicación: dron del barrio + animación de mapa con pin | Tiempos a puntos de interés **verificados** |
| 12–20 | Llegada, fachada y entrada | Revelación de la puerta |
| 20–55 | Interior siguiendo el **recorrido lógico** de una visita: entrada → zona social → cocina → terraza → zona privada → suite principal → baños | Mantener la dirección del movimiento entre cortes (si el plano anterior avanza hacia la derecha, el siguiente continúa hacia la derecha) |
| 55–70 | Exteriores y amenidades | Piscina, BBQ, gimnasio, zonas comunes |
| 70–80 | Atardecer + estilo de vida | Luces interiores encendidas, luz azul de la hora azul |
| 80–90 | Tarjeta final: datos, destello del plano, agente | Plano arquitectónico animado 2–3 s |

Variante con presentador: 5–10 s del agente al inicio ("Bienvenidos a…") y voz en off breve por bloques.

**C) Anuncio de preventa, 30 s, 9:16** [CRITERIO DE OFICIO + requisitos VERIFICADOS en §5.2]

| Tiempo | Bloque | Texto obligatorio o recomendado |
|---|---|---|
| 0–2 | Hook: dron del lote o ciudad + oferta | "Desde $XXX millones COP · Entrega 2028" |
| 2–8 | Valor de la ubicación: mapa con ruta y tiempos | Tiempos reales y verificables |
| 8–18 | Renders o apartamento modelo | Rótulo **"Imagen de referencia / ilustrativa"** en cada render |
| 18–24 | Confianza: obra real, proyectos entregados, fiducia | Datos del cliente, con fuente |
| 24–30 | Oferta + CTA + línea legal | **Área privada construida, precio de referencia en COP y ubicación exacta** (Circular SIC 004/2024) |

### 1.4 Lista de planos para pedir al cliente o al videógrafo

[CRITERIO DE OFICIO]
- **Exterior principal:** de día y al atardecer, a 2–3 alturas.
- **Dron** (solo con piloto certificado, ver §5.2):
  - *reveal* con tilt-up desde el piso;
  - órbita lenta de 360°;
  - avance hacia la fachada;
  - cenital de piscina o terraza;
  - alejamiento que revela el entorno (mar, montaña, ciudad);
  - vuelo bajo.
- **Revelación de la entrada:** la puerta se abre y el gimbal atraviesa el umbral.
- **Cada espacio:** (1) un plano general desde la esquina, con lente de 16–20 mm y cámara a 1,2–1,5 m, verticales rectas; (2) un movimiento lento (slider o gimbal, parallax alrededor de un objeto en primer plano); (3) 1–2 detalles.
- **Cocina:** electrodomésticos, grifo corriendo, isla. **Sala:** chimenea encendida, cortinas que se abren. **Suite principal:** cama con vista, vestier. **Baños:** tina llenándose, ducha encendida, toallas.
- **Amenidades:** piscina con luces, gimnasio, BBQ, terraza, lobby, parqueaderos, portería o seguridad.
- **Atardecer / hora azul:** todas las luces interiores encendidas.
- **Estilo de vida con talento** (pareja, familia, anfitrión) en acciones naturales: servir vino, leer, lanzarse a la piscina. Pedir la **autorización de imagen** firmada.
- **Macros:** herrajes, texturas, vetas de piedra.
- **Hyperlapse o timelapse:** atardecer sobre la vista, tráfico de la ciudad.
- **Barrio:** café, parque, playa, vía de acceso.
- **Especificaciones técnicas:** 4K a 24/25 fps para lo principal y 50/60 fps para cámara lenta. 10 bits log si es posible, obturador a 180°, filtros ND, balance de blancos fijo por escena (nada de exposición automática "bombeando"). Para 9:16: pases verticales dedicados o encuadres centrados en 4K para recortar.

**Plan B si falta material** [CRITERIO DE OFICIO]

| Falta | Qué hace el agente | Qué NO hace |
|---|---|---|
| Dron | Animación de mapa o ruta en HyperFrames. Plano de establecimiento de stock **de la ciudad o la zona** (licenciado), rotulado como zona, nunca como el inmueble | Hacer pasar stock por el inmueble. Generar con IA un "dron" del inmueble |
| Atardecer | Usar lo que hay. Si el cliente pide un "atardecer virtual", aplicarlo **con rótulo "imagen editada digitalmente"** | Reemplazar el cielo o la vista sin declararlo |
| Estilo de vida | Macros + diseño sonoro de ambiente (el sonido crea la vida) | Insertar personas generadas por IA |
| Solo hay fotos | Parallax 2,5D sutil (escala máxima de 5–8 %), cortes al ritmo | Rellenos generativos que "extienden" la foto con espacio que no existe |
| Plano arquitectónico | Pedirlo. Si no llega, omitirlo | Dibujar un plano aproximado |
| Agente en cámara | Voz en off + tipografía cinética con los datos reales | Avatar sintético del agente |

### 1.5 Edición

[CRITERIO DE OFICIO]
- **Duración media de plano (ASL):** teaser de lujo 1,5–2,5 s (el lujo corta más lento que el mercado masivo); listing film 2,5–4 s; recorrido guiado 4–8 s; Airbnb 0,8–1,5 s (enérgico); comercial 2–3 s.
- **Cortar en la métrica:** a 120 BPM, un tiempo dura 0,5 s y 4 tiempos duran 2 s por plano. Alternar planos de 2 y 4 tiempos evita la sensación de metrónomo.
- **Vocabulario de cámara que encaja:** avance lento, desplazamiento lateral con parallax de primer plano, subida vertical que revela, órbita, alejamiento que revela y *match moves* (continuar la dirección del movimiento en el plano siguiente).
- **Transiciones:** entre el 80 y el 90 % deben ser cortes directos en el tiempo fuerte. Además: *match cut* (puerta → puerta, agua → agua), barrido orgánico (la cámara pasa detrás de una columna o una pared), disolvencia **solo** para indicar paso del tiempo (día → atardecer) y fundido a negro solo al final.
- **Evitar:** whip pan en cada corte, presets de zoom, spin o glitch, *page turn*, *speed ramps* en todo, el bamboleo del warp stabilizer, el giro rápido del dron (*yaw*) y las rotaciones 3D.
- **Música:**

| Subnicho | Géneros | BPM |
|---|---|---|
| Lujo | Cinemático moderno minimalista (piano + cuerdas), deep house / lounge "mediterráneo o Tulum", electrónica ambiental | 80–100 (ambient) · 100–122 (house) |
| Preventa | Corporativo cinemático optimista | 100–120 |
| Airbnb | Tropical house, indie pop | 105–125 |
| Comercial | Electrónica minimalista, corporativo | 90–110 |

- **Diseño sonoro:** tono de ambiente de cada espacio, la puerta, el agua, pájaros, olas, viento muy sutil en los planos de dron, hielo en el vaso, tela. En lujo, **el silencio con detalles sonoros** vende más que la música a todo volumen.
- **Voz en off:** grave, calmada y segura, con frases cortas y pausas de 0,5 s. Cero hipérboles ("¡increíble!", "¡espectacular!"). Español neutro o con acento local según el público.

### 1.6 Color y look

[CRITERIO DE OFICIO]
- **Luminoso y aireado sin quemar:** blancos neutros, sin dominantes amarillas o verdes de luces mezcladas.
- **Ventanas recuperadas:** exponer para la ventana y levantar el interior con máscaras o *power windows*, o recuperar altas luces. Una ventana quemada es el sello del amateur.
- **Verticales rectas:** corrección de lente + keystone. Una pared inclinada arruina un plano de USD 5 millones.
- **Interiores cálidos (3200–4000 K de ambiente) contra exteriores fríos** en la hora azul. Ese contraste cálido/frío es la firma del atardecer inmobiliario.
- **Lujo:** saturación ligeramente baja, medios tonos ricos, contraste suave y grano fino opcional. **Airbnb:** más cálido y vibrante. **Comercial:** neutro y limpio.
- **Consistencia entre espacios:** igualar planos. El mismo blanco de pared debe verse igual en la cocina y en el pasillo.
- **Evitar:** teal & orange saturado, halos HDR, negros aplastados, cielos cian irreales y reducción de ruido excesiva (texturas "plásticas").

### 1.7 Gráficos y tipografía

- **Tarjeta de datos:** precio (o "Precio a consulta"), m² (**en proyectos de vivienda en Colombia, "área privada construida"**), habitaciones, baños, parqueaderos, barrio y ciudad. Una o dos líneas, en el tercio inferior izquierdo dentro de la zona segura, con entrada suave de 300–500 ms en *ease-out* [CRITERIO DE OFICIO].
- **Plano arquitectónico animado:** dibujo de líneas + resaltado del espacio que se está viendo.
- **Mapa y ruta:** mapa estilizado (claro u oscuro según la marca), caída del pin, trazo de la ruta y chips del tipo "8 min · Aeropuerto". Los tiempos deben ser reales.
- **Marca del agente:** lower third con nombre + inmobiliaria + logo pequeño. "Recién listado / Vendido": versalitas con línea fina, no stickers.

| Se ve barato | Se ve premium |
|---|---|
| Texto 3D brillante, degradados dorados, sombras duras | Mucho espacio negativo, grilla consistente |
| Clipart de iconos, 4 o más tipografías | 1 serif elegante + 1 sans, versalitas con tracking de +50 a +100 |
| Precio a pantalla completa parpadeando, emojis | Datos pequeños, bien alineados, movimiento sutil |
| Sello rojo de "VENDIDO" | "Vendido" en versalitas con una línea fina y el color de la marca |

### 1.8 Referencias para estudiar (el estilo observable, no para copiar)

- **Enes Yilmazer** (YouTube): recorridos largos de mansiones con gimbal continuo, gran angular, el anfitrión narra y el formato es informativo. Referencia de retención en piezas largas [REPORTADO — luxurypresence.com].
- **Sotheby's International Realty / Christie's International Real Estate:** películas de marca editoriales, estilo de vida, ritmo pausado.
- **SERHANT. (Ryan Serhant):** entretenimiento con personalidad, cortes rápidos, humor, el agente como protagonista.
- **Architectural Digest "Open Door":** recorridos conversacionales guiados por el dueño.
- **Aman / Rosewood (hotelería):** silencio, textura, planos largos. Es la mejor escuela para Airbnb de alto nivel.
- **The Luxury Level / Halstead Media:** estudios de "lifestyle cinematic" con actores, 60 fps lentos y guion [REPORTADO — luxlvl.com, imagen-ai.com].

### 1.9 Errores que delatan al amateur o a la IA

[CRITERIO DE OFICIO]
- Verticales torcidas y distorsión de 12 mm que estira los muebles. Ventanas quemadas. Temperaturas de color mezcladas.
- Movimientos de dron rápidos o con giro. Handheld tembloroso. La misma transición en todos los cortes.
- Música de stock sobreusada o que no está cortada al ritmo.
- **Errores tipográficos en el precio o los m²** (el más grave).
- Material reescalado con IA "empastado". Amoblado virtual con reflejos imposibles o sombras que no coinciden. Vistas regeneradas (esto además es engaño).
- Parpadeo de las luminarias (obturador equivocado para 60 Hz).
- Tarjeta final de menos de 2 s.

### 1.10 Cómo lo aplica nuestro agente — preset `inmobiliario`

| Parámetro | `lujo` | `preventa` | `airbnb` | `comercial` |
|---|---|---|---|---|
| Duraciones objetivo | 25 s / 90 s / 6 s | 30 s / 60–90 s | 15–30 s | 45–90 s |
| ASL | 1,5–2,5 s (teaser), 2,5–4 s (film) | 1,5–2,5 s | 0,8–1,5 s | 2–3 s |
| Corte | En el tiempo fuerte, bloques de 2 o 4 tiempos | Igual | Cada 1–2 tiempos | Libre, apoyado en la VO |
| Transiciones | Corte 85 %, match cut, barrido orgánico, disolvencia día→noche | Corte + barridos | Corte + whip emparejado (máx. 3) | Corte |
| Música | Cinemático minimalista / lounge 80–122 BPM | Corporativo optimista 100–120 | Tropical / indie 105–125 | Electrónica minimalista 90–110 |
| Look | `airy_luxury`: sat −10, contraste suave, cálido interior / frío exterior | `clean_bright` | `warm_vibrant` | `neutral_clean` |
| Tipografía | Serif elegante + sans, versalitas | Sans geométrica | Sans redondeada | Sans técnica |
| Módulos HyperFrames | `data_card`, `floorplan_draw`, `map_route`, `agent_lower_third`, `end_card` | + `render_label`, `progress_bar_obra`, `legal_line_CO` | + `amenity_chips`, `rnt_badge` | + `kpi_overlay` (m², accesos) |
| Bloqueos de cumplimiento | Datos con fuente; ¿edición digital? → rótulo; permiso del dron; autorizaciones de imagen | **CO:** área privada construida + precio en COP + ubicación exacta; "imagen de referencia" en renders | **CO:** RNT activo verificado | Cifras con fuente |

---

## 2. CLÍNICA ESTÉTICA (medicina estética, cirugía plástica, spa / dermatología)

### 2.1 Objetivos y psicología

[CRITERIO DE OFICIO]
- **Miedos del paciente:** al riesgo (en Colombia, las muertes en centros clandestinos son noticia nacional, ver §5.1), al dolor, a verse "operada" o artificial, a caer en manos de alguien que no es especialista, al precio.
- **Deseo:** "yo, pero descansada o mejor", seguridad en sí misma, naturalidad.
- **Qué genera confianza:**
  1. credenciales visibles y verificables;
  2. el médico como persona (voz, manos, criterio);
  3. transparencia sobre riesgos y recuperación;
  4. resultados naturales, sin retoque;
  5. instalaciones limpias y habilitadas;
  6. reseñas reales.
- **Ciclo de decisión:** la cirugía se decide en semanas o meses (el contenido nutre ese proceso); los inyectables tienen ciclos cortos; en spa y dermatología la compra es por impulso.
- **Público:** mayoritariamente mujeres de 25 a 55 años, con un segmento masculino en crecimiento. **Nunca menores** (ver §5.1).
- **KPIs:** valoraciones agendadas, costo por lead, tasa de asistencia, conversaciones de WhatsApp iniciadas, guardados y compartidos, retención en los explicativos, sentimiento de los comentarios y **cero anuncios rechazados** (rechazos repetidos degradan la cuenta publicitaria).

### 2.2 Catálogo de formatos

| Formato | Duración | Notas |
|---|---|---|
| Presentación del médico y credenciales | 30–60 s | La pieza que más confianza genera. Obligatoria para cada médico |
| Explicativo de procedimiento | 45–90 s | Qué es, para quién, cómo es, recuperación, riesgos |
| Viaje del paciente | 60–120 s | Con consentimiento escrito. Nada gráfico |
| Testimonio | 30–90 s | Paciente real, en sus palabras, sin prometer resultados. Si hay compensación, se declara |
| Mitos y preguntas frecuentes | 20–45 s | El formato de mayor alcance orgánico |
| Tour de las instalaciones | 30–60 s | Muestra la habilitación, la limpieza y la tecnología |
| Tecnología o equipo | 30–45 s | Sin prometer resultados del equipo |
| Antes / después | 10–20 s | **Solo** con el protocolo de §2.4 y la política de la plataforma (§5.6) |
| Promoción de temporada | 15–30 s | Alto riesgo: ver §5.1 (promociones y banalización) |
| Rutina de cuidado de la piel (derma / spa) | 30–60 s | Educativo |
| Un día con el doctor | 45–90 s | Humaniza |

### 2.3 Beat sheets

**A) Explicativo de procedimiento, 60 s, 9:16 (médico en cámara + B-roll)** [CRITERIO DE OFICIO + reglas VERIFICADAS]

| Tiempo | Bloque | Contenido |
|---|---|---|
| 0–2 | Hook | Mito o pregunta **sobre el procedimiento**, no sobre el espectador: "3 mitos del ácido hialurónico" ✅ / "¿Tienes arrugas?" ❌ (atributos personales, §5.6) |
| 2–8 | Credencial | Lower third: **Dr(a). Nombre · Especialidad · Universidad · N.º de registro** (Ley 23/1981, art. 56) |
| 8–40 | 3 puntos de 8–10 s | B-roll: consulta, marcación, macro del equipo, **diagrama anatómico animado** |
| 40–50 | Riesgos y recuperación | "Como todo procedimiento médico tiene riesgos. Los resultados varían según cada paciente." |
| 50–60 | CTA | "Agenda tu valoración médica" + sede + texto legal |

**B) Presentación del médico, 45 s** [CRITERIO DE OFICIO]
0–3: apertura en frío trabajando (manos, concentración). 3–8: rostro + nombre + credencial. 8–25: filosofía ("resultados naturales", "la seguridad primero") en sus palabras. 25–35: formación, años de experiencia, sociedades científicas (**solo** las que el cliente acredite por escrito). 35–40: vistazo de las instalaciones. 40–45: CTA.

**C) Testimonio / viaje del paciente, 75 s** [CRITERIO DE OFICIO + reglas VERIFICADAS]

| Tiempo | Bloque |
|---|---|
| 0–10 | La motivación, en sus palabras (sin guion leído) |
| 10–25 | Valoración y plan con el médico |
| 25–40 | El día del procedimiento: llegada, preparación, **nada gráfico** |
| 40–55 | La recuperación honesta: inflamación, tiempos, cuidados |
| 55–68 | Cómo se siente hoy (+ antes/después solo si cumple el protocolo y la política de la plataforma) |
| 68–75 | Texto legal: "Experiencia individual. Los resultados varían. La paciente autorizó el uso de su imagen." |

### 2.4 Protocolo de antes y después (lo aplica el agente, no es opcional)

[CRITERIO DE OFICIO + reglas VERIFICADAS en §5]
1. **Misma luz, mismo ángulo, misma distancia y focal, misma expresión y mismo fondo neutro.** Sin maquillaje o con el mismo maquillaje, y la misma ropa y peinado si influyen.
2. **Cero retoque en la zona tratada:** nada de suavizado, *liquify*, filtros de belleza o nitidez selectiva. Solo se permite un ajuste global idéntico de exposición y balance de blancos en las dos imágenes.
3. **Rótulo de tiempo:** "Antes" / "3 meses después", con el procedimiento y el número de sesiones.
4. **Transición:** corte o cortina lateral (*slider*). **Prohibido el morphing**, porque sugiere un resultado instantáneo y fabrica fotogramas intermedios que no existen.
5. **Texto legal:** "Resultados individuales. Pueden variar." + "Imagen publicada con autorización de la paciente."
6. **Chequeo de plataforma:** TikTok lo prohíbe en tratamientos estéticos. Meta lo permite a mayores de 18 si no hay mensajes de autopercepción negativa. En los anuncios de Google Ads está reportado como prohibido (§5.6).
7. **Documentación:** el agente exige el ID del consentimiento firmado (Ley 1581, dato sensible, §5.1) y la confirmación de que el paciente es mayor de edad.

### 2.5 Lista de planos para pedir

[CRITERIO DE OFICIO]
- Fachada y aviso (IPS habilitada), recepción ordenada y cálida, sala de espera **sin pacientes identificables** o con su consentimiento.
- Consulta: médico escuchando, marcación o *face mapping* (con consentimiento).
- Macros de manos y herramientas: guantes, bandeja estéril, cánula. **Las agujas nunca apuntando a cámara ni en extremo primer plano penetrando la piel** en los anuncios (activa las políticas de contenido impactante y ahuyenta al público aprensivo).
- Tecnología: láser, equipos (cuidado con los logos del fabricante).
- Retrato del médico: luz principal suave, lente de 85 mm, fondo con profundidad.
- El equipo humano. Momentos tranquilos del paciente (con consentimiento; el rostro es opcional). Texturas de producto (sérums, cremas).
- **Evitar siempre:** sangre, incisiones, heridas abiertas, drenajes.

**Plan B:** si no hay material de pacientes, diagramas animados + el médico explicando + B-roll de texturas. Si el médico no quiere salir en cámara, tipografía cinética con su credencial real. **Nunca** un avatar de IA del médico ni "pacientes" generados.

### 2.6 Edición

[CRITERIO DE OFICIO]
- **ASL:** B-roll de 1,5–3 s. En el talking head, un corte cada 3–6 s con *punch-in* al 110–120 %, sin abusar.
- **Ritmo calmado.** Transiciones: corte, disolvencia suave, barrido de luz.
- **Evitar:** glitch, flashes, exceso de whooshes, efectos de "brillo mágico" o destellos sobre la piel (sugieren resultados irreales), morphing y zooms agresivos sobre "defectos".
- **Música:** pop suave, lo-fi o piano ambiental a 80–110 BPM, siempre por debajo de la voz. En cirugía, más sobrio (piano + pads).
- **Diseño sonoro:** clics suaves, whoosh leve para el texto, ambiente de spa. Nada de sonidos de jeringa o de bisturí.
- **Tono de la voz en off:** cálido, experto y claro. **Palabras vetadas por el agente:** "garantizado", "sin riesgo", "sin dolor", "perfecto", "milagroso", "el mejor de Colombia", "resultados permanentes" (si no lo respalda el médico por escrito) y "sin cirugía" usado como promesa.

### 2.7 Color y look

[CRITERIO DE OFICIO]
- **Contenido clínico** (resultados, procedimientos, explicativos): blancos neutros (5000–5600 K), **piel natural sobre la línea de piel del vectorscopio, textura visible**. La textura real *es* la credibilidad.
- **Prohibido el suavizado de piel en contenido clínico.** Solo se permiten ajustes globales.
- **Marca o lifestyle de spa:** más cálido, suave, pasteles, halación leve. Se permite en planos de ambiente, **nunca en resultados**.
- **Cirugía plástica:** neutro frío premium (clínico, pero no hospitalario).
- **Dermatología:** luminoso y fiel a la realidad.

### 2.8 Gráficos y tipografía

- **Credencial del médico** (obligatoria en todas las piezas donde aparece): nombre, especialidad, universidad y número de registro profesional, + sociedad científica si está acreditada.
- **Diagramas de pasos:** line art anatómico, nunca gore. **Chips del tratamiento:** duración · anestesia · recuperación.
- **Textos legales:** legibles, mínimo 3 s o el tiempo de lectura (≈ 3 palabras por segundo), contraste AA.
- **Precios y promociones:** ver §5.1 (Ley 1480, art. 33, y proyectos de ley).

| Se ve barato | Se ve premium |
|---|---|
| "50 % OFF" en estallido neón, rosa fucsia saturado | Serif suave + sans limpia, paleta apagada |
| Flechas rojas y círculos sobre los "defectos" | Etiquetas finas, mucho aire |
| Destellos y brillos de stock sobre la piel | Luz real y textura real |
| Fotos de stock de "doctora sonriendo" | El médico real, con sus manos reales |

### 2.9 Referencias (estilo observable)

- **Dr. Anthony Youn** (cirujano plástico, YouTube): educativo, cercano, desmonta mitos, B-roll mínimo.
- **Dra. Shereene Idriss** (dermatóloga): talking head franco, humor seco, sin sobreproducir. Demuestra que la autenticidad supera a la producción.
- **Dr. Muneeb Shah** (dermatólogo, TikTok): formatos de tendencia (duetos, reacciones) con rigor.
- **Dr. Daniel Barrett** (cirujano plástico): viaje del paciente en formato vlog.
- **Campañas institucionales de la Sociedad Colombiana de Cirugía Plástica:** mensaje de seguridad ("verifica que tu cirujano sea especialista"). Es un ángulo que en Colombia genera enorme confianza.

### 2.10 Errores comunes

[CRITERIO DE OFICIO]
- Piel suavizada tipo filtro, que además es un problema ético y legal en clínica.
- Avatares de IA, testimonios guionizados y leídos, stock de doctores.
- Agujas en primer plano en la pauta.
- Audio con eco del consultorio (pedir micrófono de solapa).
- Fondo desordenado (cajas, cables, camilla sin tender).
- Antes y después inconsistentes.
- Rifas o promociones que banalizan la cirugía.
- Hashtags y emojis en exceso. Promesas en el copy.

### 2.11 Cómo lo aplica nuestro agente — preset `estetica`

| Parámetro | `medicina_estetica` | `cirugia_plastica` | `spa_derma` |
|---|---|---|---|
| Duraciones | 30–60 s (explicativo), 20–45 s (mitos) | 45–90 s, testimonio 60–120 s | 15–45 s |
| ASL | 1,5–3 s B-roll, 3–6 s talking head | 2–4 s | 1–2 s |
| Música | Pop suave / lo-fi 85–110 BPM | Piano + pads 70–95 BPM | Lo-fi / chill 90–110 BPM |
| Look | `clinical_natural` (sin suavizado) | `clinical_premium_cool` | `soft_warm_spa` (solo ambiente) |
| Tipografía | Serif suave + sans | Sans sobria + serif en titulares | Sans redondeada |
| Módulos | `doctor_credential_CO`, `procedure_steps`, `treatment_chips`, `disclaimer_block`, `consent_note` | + `recovery_timeline`, `risk_line` | + `routine_steps` |
| **Bloqueos de cumplimiento** | Credencial completa · lista de palabras vetadas · riesgos + "resultados varían" · sin nombres comerciales de medicamentos de venta con fórmula · consentimiento de imagen y de dato sensible · **modelos mayores de 18** · antes/después solo según el protocolo de §2.4 y la política de la plataforma · testimonio pagado = declarado | Igual + sin imágenes gráficas + mensaje de "especialista" solo si está acreditado | Igual (sin afirmaciones terapéuticas no respaldadas) |

---

## 3. CLÍNICA MÉDICA (medicina general, odontología, especialistas)

### 3.1 Objetivos y psicología

[CRITERIO DE OFICIO] El paciente médico busca **competencia + empatía + acceso**: ¿me van a entender?, ¿es para mí?, ¿cuánto espero?, ¿reciben mi prepagada o mi póliza?, ¿dónde queda? En odontología pesan también el miedo al dolor y al costo. El diseño de sonrisa se cruza con la estética: aplicar el preset de estética en esas piezas. Se genera confianza con: explicar claro (sin jerga), mostrar al equipo real, contar qué pasará en la cita y no usar el miedo como gancho.

**KPIs:** solicitudes de cita, llamadas o WhatsApp, costo por cita agendada, reseñas, retención en el contenido educativo y alcance local.

### 3.2 Catálogo de formatos

| Formato | Duración | Notas |
|---|---|---|
| Mito vs realidad / pregunta frecuente | 20–45 s | Motor orgánico |
| "¿Cuándo consultar?" (señales de alarma) | 30–60 s | Educativo, **no** diagnóstico |
| Presentación del especialista | 30–60 s (9:16) / 90 s (16:9) | Entrevista documental |
| Explicativo de especialidad | 60–120 s (YouTube: 3–8 min) | Autoridad y SEO |
| "Qué esperar en tu primera cita" | 30–45 s | Reduce la ansiedad y la inasistencia |
| Tour de las instalaciones | 30–60 s | Accesibilidad, tecnología, limpieza |
| Historia de paciente | 60–120 s | Consentimiento escrito, sin datos clínicos identificables |
| Equipo y cultura | 30–60 s | Humaniza |
| Campaña de prevención (días mundiales) | 15–30 s | Alcance |
| Odontología: procedimiento en typodont o modelo | 20–45 s | Evita mostrar pacientes |

### 3.3 Beat sheets

**A) Mito vs realidad, 35 s** [CRITERIO DE OFICIO]
0–2: "MITO: …" en pantalla + reacción del médico. 2–5: credencial. 5–25: explicación con 1–2 apoyos visuales (diagrama, radiografía **anonimizada**). 25–30: lo práctico ("qué hacer"). 30–35: CTA suave + "Contenido educativo. No reemplaza la consulta médica."

**B) "Qué esperar en tu primera cita", 45 s** [CRITERIO DE OFICIO]
Un recorrido en POV: llegada (0–5) → recepción y documentos (5–12) → sala de espera (12–18) → consulta: el médico saluda y explica (18–35) → salida con el plan claro (35–40) → CTA (40–45). Tono de tranquilidad.

**C) Presentación del especialista, 90 s, 16:9 (documental)** [CRITERIO DE OFICIO]
0–8: B-roll trabajando + la primera frase en off (por qué eligió la especialidad). 8–15: nombre y credencial. 15–60: entrevista intercalada con B-roll (consulta con paciente actor o que consiente, equipos, equipo humano). 60–80: un caso tipo **anonimizado** o su enfoque de atención. 80–90: sede, cómo agendar y logo.

### 3.4 Lista de planos + privacidad en el set

[CRITERIO DE OFICIO] Igual que en estética (fachada, recepción, médico trabajando, equipos, manos, equipo humano, señalización). **Chequeo de privacidad obligatorio antes de grabar y en la revisión:**
- monitores con historias clínicas;
- tableros y carpetas;
- manillas de pacientes;
- pantallas de rayos X con nombre y fecha;
- agendas en la recepción;
- rostros de pacientes en las salas de espera.

El agente pasa un filtro de detección de texto y rostros sobre el material y **difumina o descarta** todo lo que no tenga consentimiento (Ley 1581, §5.1; HIPAA en EE. UU., §5.5).

### 3.5 Edición, color y gráficos

[CRITERIO DE OFICIO]
- **ASL:** 2–4 s. Subtítulos al 100 %: mucho público ve sin sonido y hay usuarios mayores.
- **Música:** corporativo ligero o ambiental a 80–105 BPM. Sin stingers de miedo ni efectos de "alarma".
- **Voz:** clara, pausada, en segunda persona, sin afirmar atributos de salud del espectador.
- **Color:** neutro y limpio, **ligeramente cálido** para no transmitir frialdad hospitalaria. Corregir la dominante verde de los fluorescentes. Nada de LUTs pesados.
- **Gráficos:** credencial, iconografía simple de línea, diagramas anatómicos, listas de pasos, chips de "¿qué incluye?", mapa de la sede, franja de texto legal educativo.
- **Barato:** cruces médicas de clipart, estetoscopios de stock, azul "hospital" saturado. **Premium:** paleta de la marca, mucho blanco, iconos coherentes y fotografía real del equipo.

### 3.6 Referencias

- **Mayo Clinic:** explicativos claros e historias de pacientes con estética documental.
- **Cleveland Clinic, "Empathy: The Human Connection to Patient Care" (2013):** película de marca emocional basada en la mirada del paciente. Estudiar cómo la empatía vende sin mostrar procedimientos.
- **Doctor Mike (Mikhail Varshavski):** divulgación con producción alta, ritmo de YouTube y humor.
- **One Medical / Tend (EE. UU., atención primaria y odontología de diseño):** estética de marca cálida, minimalista, "no hospital".

### 3.7 Errores comunes

[CRITERIO DE OFICIO] Jerga sin explicar, marketing del miedo, datos de pacientes visibles en pantalla, audio con reverberación, introducciones largas (el valor tiene que llegar antes de 3 s), médicos de stock o avatares de IA, textos legales ilegibles y promesas de curación.

### 3.8 Cómo lo aplica nuestro agente — preset `medica`

| Parámetro | `general_especialista` | `odontologia` |
|---|---|---|
| Duraciones | 20–45 s (mitos), 45 s (primera cita), 90 s (especialista) | 20–45 s |
| ASL | 2–4 s | 1,5–3 s |
| Música | Ambiental / corporativo ligero 80–105 BPM | Pop ligero 90–110 BPM |
| Look | `clinical_warm_neutral` | `clinical_bright` (blancos dentales reales, **sin blanquear digitalmente**) |
| Módulos | `doctor_credential_CO`, `myth_fact_card`, `steps_list`, `location_map`, `edu_disclaimer` | + `typodont_demo_labels` |
| **Bloqueos** | Filtro de privacidad (texto y rostros) · credencial · sin promesas de curación · "No reemplaza la consulta" · consentimiento para pacientes · menores solo con autorización del representante y en su interés superior | Igual + si es diseño de sonrisa → aplicar además el preset `estetica` |

---

## 4. CINE / HOLLYWOOD (películas de marca, tráilers, promos de lanzamiento)

### 4.1 Objetivos, audiencia y KPIs

[CRITERIO DE OFICIO] Aquí no se vende un dato: se vende una **emoción y una promesa de mundo**. El espectador tiene que sentir que "esto es grande y me lo voy a perder si no lo veo o lo compro". Una marca que usa lenguaje de cine pide ser percibida como premium, segura y con autoría. **KPIs:** tasa de visionado completo, *brand lift*, compartidos y comentarios, retención en el minuto clave, registros en la lista de espera o preventas, y ventas o boletas de lanzamiento.

### 4.2 Catálogo de formatos

| Formato | Duración |
|---|---|
| Película de marca / manifiesto | 60–180 s |
| Tráiler | 90–150 s (el de cine suele rondar 2:00–2:30) |
| Teaser | 30–60 s |
| Promo de lanzamiento | 15–30 s |
| Bumper | 6 s |
| Secuencia de títulos | 30–90 s |
| Detrás de cámaras | 60–180 s |
| Cortes 15/6 s y adaptación vertical | — |

### 4.3 Beat sheets

**A) Tráiler de 90 s en tres actos** [REPORTADO — Derek Lieu (editor de tráilers), derek-lieu.com; StudioBinder; + CRITERIO DE OFICIO]. La industria describe el tráiler en 3 actos (a menudo 4, si se cuenta la apertura en frío como acto aparte). Ley de ritmo: arrancar fuerte, bajar y construir de nuevo; si todo es energía alta, nada se siente alto.

| Tiempo | Bloque | Montaje | Sonido |
|---|---|---|---|
| 0–5 | Apertura en frío / hook | 1–2 planos contundentes | Golpe o silencio abrupto |
| 5–10 | Tarjeta de marca o estudio | Logo sobrio | Tono bajo |
| 10–35 | Acto 1: mundo, protagonista, deseo | Planos de 2–4 s | Música escasa, diálogo o VO |
| 35–40 | Giro (*stopdown*) | Corte seco | **Silencio → golpe** |
| 40–70 | Acto 2: escalada | Planos de 1–2 s + tarjetas de texto intercaladas | Risers, percusión en aumento |
| 70–82 | Acto 3: clímax en montaje | Cortes de 0,3–0,8 s en los golpes | Braams, hits (casi siempre SFX puestos por el editor, no parte de la música) |
| 82–85 | Silencio de ~2 s → título | Tarjeta de título | Golpe final |
| 85–90 | **Button** (el remate) | Último momento breve: frase, gag, mirada | + fecha / CTA |

**B) Película de marca / manifiesto, 60 s** [CRITERIO DE OFICIO]
0–5: apertura poética (primera línea en off sobre una imagen íntima). 5–40: montaje en construcción (momentos humanos, producto en contexto, nunca "en vitrina"). 40–50: la imagen emocional cumbre. 50–55: la frase o tagline. 55–60: logo + logo sonoro.

**C) Teaser de lanzamiento, 20 s** [CRITERIO DE OFICIO]
0–12: misterio (macros, siluetas, barridos de luz sobre el producto). 12–16: revelación. 16–20: fecha y CTA.

### 4.4 Lista de planos y vocabulario visual

[CRITERIO DE OFICIO] Travellings lentos hacia el sujeto, contraluz y siluetas, luz práctica en cuadro, poca profundidad de campo, macro a alta velocidad (60–120 fps), compresión de teleobjetivo, cenitales, composiciones simétricas, planos de "respiro" (paisaje o textura).

- **En montaje:** *match cut*, *smash cut*, cortes J y L (el sonido anticipa la imagen), *speed ramp* muy puntual, whip pan solo emparejado.
- **Evitar:** LUT "cinemático" encima de material corporativo plano; overlays de destellos anamórficos falsos; tarjetas de texto cada 3 s; la música "épica" de stock sin historia; el braam cliché cada 5 s; todo en cámara lenta.

### 4.5 Música y sonido

[CRITERIO DE OFICIO]
- **Tráiler:** música híbrida orquestal en tres actos (con puntos de corte, *stopdowns*, risers y drops). Sensación de 60–90 BPM a medio tiempo, que sube a 120–140 en el clímax.
- **Película de marca:** piano, cuerdas o electrónica minimalista (80–100 BPM), o una **versión lenta de una canción conocida**. Esto exige licencia de sincronización de la obra (editorial) **y** del máster o una regrabación. Nunca se "toma" la canción.
- **Diseño sonoro:** whooshes, risers, golpes, sub drops, reverb invertida y **el silencio como herramienta**.
- **VO:** íntima o documental. Evitar la "voz de tráiler" de parodia salvo que sea el chiste.

### 4.6 Color y look

[CRITERIO DE OFICIO]
- Contraste alto con la piel protegida. Negros profundos sin perder detalle. Teal & orange contenido, no saturado.
- **Emulación de película:** respuesta de copia de proyección, halación sutil en las altas luces, grano de 35 mm fino y **uniforme** (no un overlay granulado de YouTube).
- **24 fps (23,976) con obturador a 180°.** 30 fps "huele a TV". No sobreenfocar.
- **Letterbox 2,39:1 solo en entregables 16:9** (área activa de 1920×804). En 9:16 **no** se pone letterbox (desperdicia pantalla y se ve "falso"): usar el cuadro completo con un etalonaje cinematográfico y composición central, o, como mucho, un marco 4:5 interior en piezas de feed.

### 4.7 Gráficos y tipografía

[CRITERIO DE OFICIO]
- **Tarjetas de título:** centradas, mayúsculas con tracking amplio, tamaño **pequeño** respecto al cuadro, serif clásica o sans condensada. Revelado con fundido lento o barrido de luz; texto sobre negro con grano.
- **Billing block:** sans ultracondensada, jerarquía de créditos.
- **Tarjetas de fecha:** "ESTE OTOÑO", "SOLO EN CINES", o su equivalente de marca: "DISPONIBLE EL 12.11".
- **Barato:** texto cromado 3D, biseles, destellos sobre las letras, títulos gigantes que tiemblan. **Premium:** contención, microtipografía, tiempos de lectura generosos.

### 4.8 Referencias (estilo observable)

- **Casas de tráilers:** Mark Woollen & Associates (tráilers elegantes guiados por la música, con mucho uso del silencio), Trailer Park Group, AV Squad, Buddha Jones.
- **Marcas:** Apple (películas de producto con macro, barridos de luz, texto mínimo; y películas de autor como "Welcome Home" de Spike Jonze para HomePod, 2018), Nike con Wieden+Kennedy (manifiestos narrados, p. ej. "Dream Crazy"), Rolex y Omega (herencia, precisión), perfumes de Chanel y Dior (el director como autor), anuncios de Wes Anderson (simetría, paleta cerrada).
- **Blog de Derek Lieu:** didáctico sobre la estructura del tráiler (útil para entrenar reglas del agente).

### 4.9 Errores que delatan

[CRITERIO DE OFICIO] Grano falso excesivo, teal & orange de preset, letterbox en una relación de aspecto equivocada o puesto sobre 9:16, cadencias mezcladas (tartamudeo al pasar 30→24), SFX de librería reconocibles, música épica sobre un producto trivial, ausencia de historia (solo "planos bonitos"), todo en cámara lenta, planos generados por IA con manos o texto deformados, objetos que se transforman entre fotogramas y reflejos incoherentes.

### 4.10 Cómo lo aplica nuestro agente — preset `cine`

| Parámetro | `trailer` | `brand_film` | `launch_promo` |
|---|---|---|---|
| Duraciones | 90–150 s + teaser de 30–60 s | 60–180 s | 15–30 s + bumper de 6 s |
| ASL | Acto 1: 2–4 s · Acto 2: 1–2 s · Acto 3: 0,3–0,8 s | 2–5 s | 1–2 s |
| Estructura | 3 actos + button (la tabla de §4.3A como plantilla) | Apertura → construcción → cumbre → tagline → logo | Misterio → revelación → fecha |
| Música | Híbrida orquestal de tráiler con *stems* | Piano / cuerdas / cover licenciado | Pulso electrónico + hits |
| Look | `film_contrast` + grano 35 mm + halación, 24 fps, 2,39:1 en 16:9 | `film_soft` | `film_contrast` |
| Tipografía | Serif clásica o sans condensada, tracking amplio | Serif editorial | Sans condensada |
| Módulos | `title_card_cinema`, `billing_block`, `date_card`, `studio_logo_reveal` | `tagline_card`, `logo_resolve` | `countdown_minimal`, `date_card` |
| **Bloqueos** | Licencias de música (sincronización + máster) · permisos de talento y locaciones · declaración de IA si hay contenido sintético realista (§5.8) · sin letterbox en 9:16 | Igual | Igual |

---

## 5. CUMPLIMIENTO PUBLICITARIO

> ⚠️ **No es asesoría legal; verificar con abogado.** Lo que sigue permite al agente **detectar y frenar** riesgos. No reemplaza la revisión de un profesional. Las URLs están al lado de cada dato y en §7.

### 5.1 COLOMBIA — Salud y estética (jurisdicción principal)

**a) Ética médica y anuncios — Ley 23 de 1981**
- [VERIFICADO — Función Pública, Ley 23/1981: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=68760] **Art. 55:** "Los métodos publicitarios que emplee el médico para obtener clientela deben ser éticos."
- **Art. 56:** el anuncio profesional contiene el **nombre del médico, la especialidad (si le ha sido reconocida legalmente), la universidad que le otorgó el título, el número de registro** y la dirección y el teléfono. Si se trata de un centro médico, además el nombre del director o responsable. El Colegio Médico respectivo puede ordenar modificar o retirar el anuncio.
- → **Aplicación del agente:** el módulo `doctor_credential_CO` exige 4 campos (nombre, especialidad, universidad, n.º de registro profesional o ReTHUS) y no renderiza un "especialista" sin especialidad acreditada.
- [VERIFICAR — el texto exacto está en la misma URL] La Ley 23 también regula el **secreto profesional** y la **reserva de la historia clínica**. Ningún dato clínico del paciente se usa en publicidad sin su autorización.
- [VERIFICADO — Decreto 3380 de 1981 (reglamentario), SUIN: https://www.suin-juriscol.gov.co/viewDocument.asp?ruta=Decretos/1525998] Existe un reglamento con un capítulo sobre publicidad y propiedad intelectual. **No pude extraer sus artículos: revisar con el abogado.**

**b) Odontología — Ley 35 de 1989**
- [VERIFICADO — Normograma Supersalud: https://normograma.supersalud.gov.co/compilacion/docs/ley_0035_1989.htm] Los **arts. 49 y 50 fueron declarados INEXEQUIBLES**. El **art. 51** (la clientela debe basarse en la capacidad y la honorabilidad; la "propaganda" afecta la imagen de la profesión), el **art. 52** (no divulgar trabajos científicos de forma directa y prematura por medios masivos) y el **art. 53** (no patrocinar publicaciones sin base científica o que induzcan a error) siguen en el texto.
- → Tono sobrio, educativo y sin comparaciones con colegas. **Verificar con el abogado la vigencia e interpretación actual.**

**c) Menores — Ley 1799 de 2016**
- [VERIFICADO — SUIN / INS: https://www.suin-juriscol.gov.co/viewDocument.asp?id=30021740] Prohíbe los procedimientos médicos y quirúrgicos estéticos en **menores de 18 años**, con excepciones (nariz y orejas, reconstructivas, peelings superficiales, depilación láser, patologías acreditadas). La Corte Constitucional condicionó el art. 3 (C-246/17) en cuanto a los adolescentes de 14 a 18 años.
- **La prohibición publicitaria es la que importa aquí:** "Prohíbase la promoción publicitaria dirigida a menores de edad de procedimientos médicos y quirúrgicos estéticos" y "Prohíbase el uso de modelos menores de edad en campañas de promoción de cirugías estéticas, consultorios y clínicas de cirugía estética, y procedimientos estéticos de cualquier tipo."
- → **Bloqueo duro del agente:** nadie que parezca menor en piezas estéticas. Se exige la confirmación escrita de mayoría de edad de cada persona que aparece. Segmentación de pauta solo a 18+.

**d) Estatuto del Consumidor — Ley 1480 de 2011** [VERIFICADO — Función Pública: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=44306 ; Secretaría del Senado: http://www.secretariasenado.gov.co/senado/basedoc/ley_1480_2011.html]
- **Publicidad engañosa (definición):** aquella "cuyo mensaje no corresponda a la realidad o sea insuficiente, de manera que induzca o pueda inducir a error, engaño o confusión".
- **Art. 29, fuerza vinculante:** "las condiciones objetivas y específicas anunciadas en la publicidad obligan al anunciante".
- **Art. 30:** prohíbe la publicidad engañosa. El anunciante responde por los perjuicios; el medio, solo si hay dolo o culpa grave.
- **Art. 33, promociones y ofertas:** las condiciones de **tiempo, modo, lugar y requisitos** deben informarse en la publicidad. Si no se indica la fecha de inicio, rige desde que se da a conocer. El artículo aclara que no puede ir en contravía de las leyes que prohíben publicidad de productos que afectan la salud.
- → El módulo `promo_terms` es obligatorio si aparece un precio o un descuento: vigencia, condiciones y cupos.
- [VERIFICADO — Ámbito Jurídico: https://www.ambitojuridico.com/noticias/civil/civil-y-familia/obligaciones-del-medico-dentro-de-la-cirugia-estetica-no-siempre-son] **Riesgo jurisprudencial:** la Corte Suprema (Sala Civil) sostiene que, por regla general, la obligación del médico en cirugía estética es **de medio**, salvo que se pacte o prometa un resultado determinado. [CRITERIO] Una pieza que "promete" un resultado ("te quedará así") alimenta el argumento de una obligación **de resultado**, y el art. 29 hace vinculante lo anunciado. **Nuestro agente nunca promete resultados.**
- [REPORTADO — El Colombiano / Vanguardia, 2015] La SIC ha sancionado publicidad engañosa en servicios odontológicos (implantes). [VERIFICADO — SIC, boletín 2017] También condenó a la Sociedad Colombiana de Odontología Estética por información y publicidad engañosa.

**e) Influenciadores y testimonios pagados — SIC**
- [VERIFICADO — SIC, "Guía de buenas prácticas en la publicidad a través de influenciadores" (2020): https://www.sic.gov.co/content/gu%C3%ADa-de-buenas-pr%C3%A1cticas-en-la-publicidad-trav%C3%A9s-de-influenciadores] Pide **revelar la relación comercial** entre el anunciante y el influenciador con un aviso explícito, y no disfrazar la publicidad de experiencia espontánea.
- → Si un testimonio fue pagado, canjeado o hecho por alguien con vínculo con la clínica, el agente agrega "Publicidad" / "Colaboración pagada".
- [VERIFICADO — Senado / Infobae, sept. 2026] Hay un **proyecto de ley** para regular a los creadores de contenido. **No está vigente.**

**f) INVIMA — medicamentos y dispositivos**
- [VERIFICADO — INVIMA, control de publicidad de medicamentos: https://www.invima.gov.co/productos-vigilados/medicamentos-y-productos-biologicos/control-de-publicidad/consumidores/formula ; Resolución 1896 de 2023] Los **medicamentos de venta con fórmula médica** solo pueden anunciarse en publicaciones científicas o técnicas o en canales de acceso restringido a los profesionales que prescriben. Su propaganda en medios masivos está prohibida.
- [CRITERIO / VERIFICAR con abogado] La toxina botulínica es un medicamento de prescripción. **El agente no pone nombres comerciales** (p. ej. "Botox") ni presenta el medicamento como protagonista en piezas al público: habla del **procedimiento médico** y de la valoración.
- [VERIFICADO — INVIMA, guía de publicidad de dispositivos médicos: https://www.invima.gov.co/biblioteca/guia-digital-publicidad-dispositivos-medicos-equipos-biomedicos] Los dispositivos de **clases IIa, IIb y III de uso exclusivo profesional** solo pueden anunciarse en publicaciones técnico-científicas. [CRITERIO] Los rellenos y muchos equipos de láser o energía son dispositivos médicos: mostrarlos en uso por el médico es distinto a *promocionar el producto*. Evitar logos y afirmaciones de desempeño del fabricante.
- [VERIFICADO — Consultorsalud / INVIMA] El INVIMA ha emitido alertas por **toxinas botulínicas fraudulentas** vendidas en redes y WhatsApp. → Si el cliente no puede acreditar que opera como IPS habilitada con productos que tienen registro sanitario, el agente alerta y no produce la pieza.

**g) Datos personales, imagen y confidencialidad — Ley 1581 de 2012**
- [VERIFICADO — Secretaría del Senado: http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html] **Art. 5:** los datos relativos a la **salud** y los **biométricos** son **datos sensibles**. **Art. 6:** su tratamiento está prohibido salvo **autorización explícita** del titular, informándole cuáles datos son sensibles y la finalidad. **Art. 7:** derechos prevalentes de niños, niñas y adolescentes (reglamentado en el Decreto 1377 de 2013).
- → Un antes y después o un testimonio **revela un dato de salud** (que la persona se hizo el procedimiento). El agente exige una **autorización escrita, específica (qué piezas, qué canales, pauta sí o no, por cuánto tiempo) y revocable**.
- [VERIFICADO — Corte Constitucional, T-634/13: https://www.corteconstitucional.gov.co/relatoria/2013/t-634-13.htm] **Derecho a la propia imagen:** la imagen no puede publicarse ni comercializarse sin consentimiento, la autorización debe cubrir **la finalidad**, y la jurisprudencia admite que puede **revocarse**. → Si un paciente revoca, se retira la pieza. El agente guarda en el JSON el ID del consentimiento y la fecha de vencimiento.

**h) Proyectos de ley en curso (NO vigentes, pero marcan la dirección)**
- [VERIFICADO — Congreso Visible / vLex / Cámara] **PL 311/2023 Cámara – 237/2024 Senado** ("procedimientos médicos y quirúrgicos con fines estéticos"). Según los reportes, proponía:
  - identificar al especialista en la publicidad;
  - no dirigirla a menores;
  - prohibir **las promociones tarifarias que induzcan la demanda**, las campañas que sugieran éxito o aceptación social, la publicidad engañosa, **las rifas** y las promociones que banalicen los riesgos.
- **No confirmé su sanción.** [VERIFICADO — Infobae / El Heraldo, mayo de 2026] Tras la muerte de Yulixa Toloza (13 de mayo de 2026) en un centro clandestino de Bogotá, el Gobierno anunció una nueva "Ley Yulixa" y las sociedades científicas pidieron una ley específica. Eso indica que aún **no hay una ley especial vigente**.
- → **Nuestro preset aplica estas reglas como "modo estricto" por defecto**: no hay rifas, no hay descuentos agresivos y no se usan mensajes de "éxito social". Es buena práctica y anticipa la regulación.

### 5.2 COLOMBIA — Inmobiliario y drones

- [VERIFICADO — SIC, Circular Externa 004 de 2024: https://sedeelectronica.sic.gov.co/noticias/la-superintendencia-expidio-circular-externa-sobre-la-promocion-publicidad-y-comercializacion-de-proyectos-constructivos-destinados-vivienda ; resumen PGP Abogados: https://www.pgplegal.com/blog/boletin-informativo-circular-externa-no-004-del-12-de-noviembre-de-2024] Las piezas que promueven **proyectos de vivienda** deben incluir, como mínimo, el **área privada construida**, el **precio de referencia en pesos colombianos** y la **ubicación exacta** del proyecto. Si el área anunciada no se identifica con claridad, se presume que es la privada construida. La información debe ser "adecuada, clara, completa, veraz, transparente, oportuna, suficiente, verificable, comprensible, precisa e idónea". En la etapa precontractual se informan la cuota de administración estimada, el estrato proyectado, las áreas comunes, los acabados y la fecha estimada de entrega.
  - → El módulo `legal_line_CO` de preventa es obligatorio: sin esos tres datos, la pieza no se renderiza.
- [VERIFICADO — Ley 1480, arts. 29–30] **Renders, amoblado virtual y cielos reemplazados** entran en la regla general de publicidad engañosa. [CRITERIO] Rótulo "Imagen de referencia / ilustrativa" en cada render y "Imagen editada digitalmente" en cualquier alteración que cambie la representación del inmueble. Colombia no tiene una norma tan específica como la californiana (§5.5), pero la usamos como estándar de oficio.
- [VERIFICADO — Ley 2068 de 2020 y Decreto 1836 de 2021: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=172558 ; Con Toda Propiedad] Las plataformas digitales de servicios turísticos deben **no publicar o retirar los anuncios de prestadores sin Registro Nacional de Turismo (RNT) activo**. → Antes de editar un video para **arriendo turístico o Airbnb**, el agente pide el número de RNT. [CRITERIO] Mostrarlo en la pieza (`rnt_badge`) aporta confianza. **Verificar** si la norma vigente exige mostrarlo en cada anuncio.
- [VERIFICADO — Aerocivil, preguntas frecuentes sobre drones: https://www.aerocivil.gov.co/preguntas-frecuentes/18/drones-y-movilidad-urbana-aerea/ ; RAC 100] La foto y el video **comerciales** con dron van en la **categoría específica**: registro del dron ante la Aerocivil (en esta categoría, sin importar el peso), **certificado de idoneidad del piloto** (curso, examen y certificado médico) y **autorización del vuelo**. La categoría abierta es para recreación.
  - → El agente pregunta si el material aéreo lo grabó un operador certificado. Si el cliente no puede confirmarlo, registra la advertencia en el reporte de entrega (el riesgo es del operador y del anunciante, pero lo documentamos).
- [VERIFICADO — Ley 1581/2012] Las grabaciones de dron o de barrio que capten **personas identificables** (vecinos, bañistas) o placas son datos personales: difuminar o usar planos sin personas reconocibles.

### 5.3 MÉXICO (nota secundaria)

- [VERIFICADO — Ley General de Salud, arts. 83, 272 Bis y 272 Bis 2: https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf] Los profesionales deben mostrar la **institución que expidió el título, el número de cédula profesional y, en su caso, el certificado de especialidad vigente**, también **en su publicidad**. La publicidad de cirugía plástica, estética y reconstructiva debe contener con claridad esos requisitos.
- [VERIFICADO — Reglamento de la LGS en Materia de Publicidad, art. 79 fr. VI: https://juristas.mx/en/laws/reglamento-de-la-ley-general-de-salud-en-materia-de-publicidad/articulo-79] Requiere **permiso** la publicidad de "servicios y procedimientos de embellecimiento" (y de servicios de salud, salvo la prestación individual). [REPORTADO — ordenjuridico.gob.mx] **Arts. 64–65:** la publicidad de embellecimiento se limita a **resultados reales comprobados** técnica y científicamente, y debe advertir los **riesgos, contraindicaciones y efectos secundarios**.
- [VERIFICADO — COFEPRIS, Autorización publicitaria: https://www.gob.mx/cofepris/acciones-y-programas/autorizacion-publicitaria] El **aviso de publicidad** es un trámite autogestionado y gratuito (en la práctica, para consultorios de un solo profesional). El **permiso de publicidad** requiere aprobación (servicios de salud en clínicas y embellecimiento).
  - [REPORTADO — bemy.com.mx] El número de aviso o permiso debe verse en la publicación. En agosto de 2026 la COFEPRIS informó 31.155 anuncios irregulares suspendidos en el año, la mayoría en Facebook, Instagram y TikTok.
- [VERIFICADO — DOF 20/03/2025] Nueva **Ley Federal de Protección de Datos Personales en Posesión de los Particulares** (vigente desde el 21/03/2025). Los datos de salud siguen siendo sensibles: pedir el consentimiento expreso por escrito.
- [VERIFICADO — Infobae / Milenio, 2026] **"Ley Nicole" (CDMX, mayo de 2026)** y **Jalisco (septiembre de 2026)** prohíben las cirugías estéticas en menores a nivel local.
- **Inmobiliario:** [VERIFICADO — DOF, NOM-247-SE-2021: https://www.dof.gob.mx/nota_detalle.php?codigo=5646251&fecha=22%2F03%2F2022] La publicidad de vivienda debe ser veraz, comprobable y clara, sin imágenes ni textos que induzcan a error. **Drones:** [VERIFICADO — NOM-107-SCT3-2019] registro ante la AFAC y requisitos según el peso y el uso comercial (incluido el seguro).

### 5.4 ESPAÑA (nota secundaria)

- [VERIFICADO — BOE, RD 1907/1996: https://www.boe.es/buscar/act.php?id=BOE-A-1996-18085] Para productos, actividades o servicios **con pretendida finalidad sanitaria**, el **art. 4** prohíbe, entre otras cosas:
  - "proporcionar seguridades de alivio o curación cierta" (apdo. 4);
  - "aportar testimonios de profesionales sanitarios, de personas famosas o conocidas por el público o de pacientes reales o supuestos" (apdo. 7);
  - atribuir efectos sin pruebas suficientes (apdo. 16).
- El **art. 5** impide a los profesionales sanitarios avalar esa publicidad. El **art. 6** exige que la publicidad de los centros se ajuste a su autorización sanitaria (el resto requiere autorización previa).
- [VERIFICADO — Comunidad de Madrid: https://www.comunidad.madrid/salud/vigilancia-publicidad-sanitaria] RD 1277/2003, art. 6.2: la publicidad de los centros sanitarios debe incluir el **número de registro de autorización sanitaria**.
- [VERIFICADO — medicosypacientes.com] Código de Deontología Médica 2022, **arts. 89–90:** la publicidad médica tiene un carácter estrictamente informativo y no debe fomentar falsas esperanzas.
- **Drones:** RD 517/2024 + registro de operador en AESA.
- **Datos:** RGPD (los datos de salud son categoría especial).

### 5.5 EE. UU. (nota secundaria)

- [VERIFICADO — FTC, 16 CFR Part 255 (revisión vigente desde el 26/07/2023): https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255] Las **Endorsement Guides** exigen revelar las conexiones materiales y que los testimonios reflejen resultados que el anunciante pueda sustentar. [CRITERIO] Un "results not typical" no basta: se comunica lo que el público puede esperar en general.
- [VERIFICADO — FTC, 16 CFR Part 465 (vigente desde el 21/10/2024): https://www.ftc.gov/legal-library/browse/federal-register-notices/16-cfr-part-465-trade-regulation-rule-use-consumer-reviews-testimonials-final-rule] Prohíbe **reseñas y testimonios falsos**, comprarlos y los indicadores falsos de influencia. Multas civiles de hasta **USD 51.744 por infracción**.
- [VERIFICADO — HHS, HIPAA Marketing: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/marketing/index.html ; 45 CFR 164.508] Usar la información de salud protegida (incluidas las **fotos de rostro completo**) en marketing requiere una **autorización escrita** del paciente. Caso: **Complete P.T.** pagó **USD 25.000** por publicar testimonios con nombres y fotos sin autorización [VERIFICADO — HHS: https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/complete-pt/index.html].
- [VERIFICADO — 42 U.S.C. §3604(c); 24 CFR 100.75: https://www.law.cornell.edu/cfr/text/24/100.75] **Fair Housing:** ningún anuncio de vivienda puede indicar preferencia o limitación por raza, color, religión, sexo, discapacidad, estatus familiar u origen nacional. Se juzga desde la óptica del "lector ordinario". La **selección de modelos** en los videos puede constituir una violación. → Diversidad en el talento y un copy sin "ideal para parejas jóvenes sin hijos".
- [VERIFICADO — California AB 723: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB723] Desde el **1/1/2026**, las imágenes de inmuebles **alteradas digitalmente** (amoblado virtual, eliminación de cables, pasto agregado) llevan una declaración visible junto a la imagen y un **acceso al original**. Los ajustes de luz, balance de blancos, enderezado y recorte no requieren declaración.
- [VERIFICADO — FAA: https://www.faa.gov/uas/commercial_operators] El dron inmobiliario es uso **comercial** y exige Part 107 (Remote Pilot Certificate) + **Remote ID**.

### 5.6 Políticas de plataformas publicitarias

**Meta (Facebook / Instagram)** [VERIFICADO — https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness , actualizada el 23/07/2026]
- Los anuncios de **productos, procedimientos o cirugías estéticas** deben segmentarse a **mayores de 18 años**. Se permite representar la **transformación de antes y después** en procedimientos estéticos generales para 18+.
- Prohibidas las afirmaciones de "inferioridad" sobre la apariencia (términos, descripciones o preguntas negativas que ataquen la apariencia, partes del cuerpo o la higiene).
- [REPORTADO — auditsocials.com y otras agencias] Siguen restringidos los antes y después de **pérdida de peso** y de **antiedad o arrugas**. **Verificar en la página oficial antes de pautar.**
- [VERIFICADO — https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes] **Atributos personales:** no afirmar ni insinuar condiciones de salud del espectador. "Consejería para la depresión" ✅ / "¿Tienes diabetes?" ❌.
  - → El agente reescribe los hooks del tipo "¿Tienes papada?" como "Lo que debes saber de la lipopapada".

**TikTok** [VERIFICADO — https://ads.tiktok.com/help/article/tiktok-ads-policy-healthcare-pharmaceuticals]
- La **cirugía electiva no se permite** en varios mercados europeos (incluida **España**).
- Los **tratamientos estéticos** "pueden permitirse" trabajando con un representante de ventas de TikTok, sin afirmaciones exageradas, **sin testimonios prohibidos ni imágenes de antes y después**, con segmentación 18+ y con prueba de habilitación ante la autoridad local.
- Latinoamérica (incl. Colombia y México) está agrupada en un régimen propio: medicamentos de prescripción no permitidos y otros productos con aprobación local.
- [REPORTADO — ads.tiktok.com, "Update to Cosmetic Surgery (March 2026)"] Hay una actualización para EE. UU. que permite la cirugía estética con precalificación.
- → **Por defecto, el agente no pone antes y después en piezas destinadas a TikTok.**

**Google Ads** [VERIFICADO — https://support.google.com/adspolicy/answer/176031]
- La política de "Healthcare and medicines" restringe los tratamientos no probados, exige **certificaciones** en varias categorías y restringe los términos de medicamentos de prescripción según el país.
- [REPORTADO — geekpoweredstudios.com, aestheticmedguide.com] Las imágenes de antes y después de cirugía estética en unidades de anuncio se desaprueban (se dejan para la landing). "Botox" y otros términos tienen restricciones.
- [CRITERIO] Tampoco se segmenta por condiciones de salud (política de publicidad personalizada). **Verificar en el centro de ayuda.**

### 5.7 Música, stock y licencias en videos comerciales

- [REPORTADO — Soundstripe; página oficial: https://ads.tiktok.com/help/article/commercial-music-library] Las **cuentas de empresa de TikTok** solo ven la **Commercial Music Library** (música con licencia comercial previa). **Esa licencia cubre TikTok y nada más**: si el video se reutiliza en Instagram, YouTube o TV, la pista deja de estar licenciada. Los sonidos virales del catálogo general son para uso personal no comercial. Se han reportado retiros masivos por DMCA de UMG y WMG contra cuentas de marca.
- [REPORTADO — Meta Business Help: https://www.facebook.com/business/help/402084904469945] Las cuentas de empresa en Instagram tienen restringida la biblioteca musical general. La **Meta Sound Collection** es de uso comercial en Facebook e Instagram, pero en **anuncios pagados** hay que verificar la licencia de cada pista.
- [VERIFICADO — Artlist: https://artlist.io/help-center/privacy-terms/artlist-license/ ; Epidemic Sound: https://www.epidemicsound.com/our-plans/] **Artlist Social:** para creadores personales, **no cubre anuncios ni clientes**. **Artlist Pro:** clientes, anuncios pagados, contenido de marca. **Epidemic Creator:** un canal por plataforma, marca personal. **Epidemic Pro:** freelancers con **derecho a sublicenciar a clientes** y publicidad online. **Business:** equipos o agencias.
  - → El agente registra en el timeline `music.license = {proveedor, plan, id_pista, cubre_pauta: bool, plataformas}` y **bloquea el render para pauta** si el plan no cubre clientes y anuncios.
- [CRITERIO] **Trending audio en anuncios = riesgo alto**: silenciamientos, retiros, reclamos de Content ID y demandas. Para los clientes se usan librerías con licencia para clientes y pauta, o música original.
- [CRITERIO] **Stock de video:** una licencia estándar no es una licencia editorial (lo editorial no sirve para publicidad). Verificar las **autorizaciones de modelo y de propiedad** (model/property release) cuando aparezcan personas o inmuebles reconocibles, y no usar stock para "hacerse pasar" por el inmueble o la clínica del cliente.
- [CRITERIO] Si Google Earth Studio u otras vistas satelitales se usan para mapas, revisar los términos de atribución y de uso comercial.

### 5.8 Contenido generado con IA: rótulos y honestidad

- [VERIFICADO — YouTube Blog: https://blog.youtube/news-and-events/disclosing-ai-generated-content/] YouTube exige declarar el contenido **realista alterado o sintético** (una cara reemplazada, una voz sintética de una persona real, lugares o eventos reales alterados, escenas realistas que no ocurrieron). Lo evidentemente animado o fantástico y el uso de IA para guiones no requieren declaración.
- [VERIFICADO — TikTok Support: https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content] TikTok exige etiquetar el contenido generado por IA que muestre escenas o personas realistas, y puede etiquetarlo de forma automática (C2PA). [REPORTADO] En Ads Manager existe un interruptor de "AI disclosure" para anuncios.
- [VERIFICADO — Meta Newsroom, feb. 2025: https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/] Meta pone el rótulo "AI info" a los anuncios editados de forma significativa con sus herramientas de IA generativa, con más visibilidad si hay humanos fotorrealistas. [REPORTADO] Desde junio de 2026 aplica detección automática.
- [VERIFICADO — Comisión Europea: https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act] **AI Act, art. 50 (aplicable desde el 2/8/2026):** quien despliega *deepfakes* (contenido que se parece a personas, lugares u objetos reales y parece auténtico) debe declararlo. Relevante si el cliente pauta en la UE (España).
- **Colombia:** no encontré una norma vigente específica sobre el rotulado de IA en publicidad. Aplican la Ley 1480 (engaño) y las reglas de cada plataforma. **Verificar con el abogado.**
- → **Regla del agente:** cualquier elemento sintético **fotorrealista** que represente el inmueble, la clínica, un resultado o una persona real se **declara** en la plataforma y, en inmobiliario o salud, también en pantalla. El objetivo de "no parecer IA" nunca se cumple ocultando IA: se cumple **no usando IA donde miente** y editando con oficio.

### 5.9 Reglas éticas innegociables del agente (bloqueos duros)

1. **Nunca alterar resultados clínicos.** Nada de suavizado, *liquify*, relleno o nitidez selectiva, ni de morphing en un antes y después, ni de "mejorar" dientes, piel o contornos en contenido de resultados.
2. **Nunca fabricar testimonios**, reseñas, pacientes, voces de pacientes ni avatares de médicos.
3. **Nunca inventar ni "completar" credenciales**: registro, especialidad, universidad o membresías. Todo sale de un documento del cliente.
4. **Nunca inventar datos inmobiliarios** (m², precio, tiempos de trayecto, amenidades) ni presentar un render, un stock o una imagen editada como si fuera la realidad sin rotularlo.
5. **Nunca menores** en piezas estéticas. En la médica, solo con la autorización del representante y en su interés superior.
6. **Sin consentimiento documentado no hay rostro ni dato de salud** (paciente, empleado o tercero identificable).
7. **Sin licencia adecuada no hay música para pauta.**
8. Ante la duda legal, el agente **entrega la pieza marcada "PENDIENTE REVISIÓN LEGAL"** con la lista de los riesgos detectados, en lugar de publicarla.

### 5.10 Checklist de cumplimiento por pieza (lo ejecuta el agente antes del render final)

```yaml
compliance_gate:
  comun:
    - datos_con_fuente: true              # precio, m², credenciales, tiempos
    - consentimientos_imagen: ids[]       # por persona identificable
    - musica_licencia_cubre_uso: true     # orgánico / pauta / plataformas
    - ia_sintetica_realista: false|declarada
    - textos_legales_legibles: ">=3s y contraste AA"
    - zonas_seguras_9x16: ok
  salud_estetica_CO:
    - credencial_ley23_art56: [nombre, especialidad, universidad, registro]
    - palabras_vetadas: none              # garantizado, sin riesgo, sin dolor, perfecto, milagroso...
    - riesgos_y_resultados_varian: presente
    - mayores_de_18_en_cuadro: confirmado  # Ley 1799/2016
    - antes_despues: protocolo_2_4 && plataforma_permite
    - dato_sensible_autorizacion_explicita: id   # Ley 1581 arts. 5-6
    - testimonio_pagado_declarado: true|n/a      # Guía SIC influenciadores
    - sin_marca_medicamento_formula: true        # INVIMA
    - promo_terms_ley1480_art33: presente|n/a
    - hook_sin_atributo_personal: true           # Meta
  inmobiliario_CO:
    - preventa_area_privada_precio_COP_ubicacion: presente  # Circular SIC 004/2024
    - renders_rotulados: true
    - edicion_digital_rotulada: true|n/a
    - rnt_verificado: id|n/a                     # Ley 2068/2020
    - dron_operador_certificado: confirmado|advertido  # RAC 100
    - terceros_identificables_difuminados: true
```

---

## 6. Tabla maestra de presets (resumen para cargar)

| Preset | Entregables | ASL | Transiciones | Música / BPM | Look | Tipografía | Gráficos clave | Chequeos críticos |
|---|---|---|---|---|---|---|---|---|
| `inmobiliario.lujo` | 25 s 9:16 · 90 s 16:9 · 6 s | 1,5–2,5 / 2,5–4 s | Corte en el tiempo fuerte, match cut, barrido orgánico | Cinemático minimalista / lounge 80–122 | `airy_luxury` | Serif + sans, versalitas | data_card, floorplan, map_route, end_card | Datos con fuente, edición rotulada, dron, autorizaciones |
| `inmobiliario.preventa` | 30 s · 60–90 s · avance de obra de 20–40 s | 1,5–2,5 s | Corte + barridos | Corporativo optimista 100–120 | `clean_bright` | Sans geométrica | render_label, progress, legal_line_CO | **Área privada + precio COP + ubicación** |
| `inmobiliario.airbnb` | 15–30 s | 0,8–1,5 s | Corte, whip emparejado (máx. 3) | Tropical / indie 105–125 | `warm_vibrant` | Sans redondeada | amenity_chips, rnt_badge | **RNT** |
| `inmobiliario.comercial` | 45–90 s 16:9 | 2–3 s | Corte | Electrónica minimalista 90–110 | `neutral_clean` | Sans técnica | kpi_overlay, map_route | Cifras con fuente |
| `estetica.medicina` | 30–60 s · 20–45 s | 1,5–3 s | Corte, disolvencia suave | Pop suave / lo-fi 85–110 | `clinical_natural` | Serif suave + sans | doctor_credential_CO, steps, chips, disclaimer | Credencial, vetadas, 18+, consentimientos, antes/después |
| `estetica.cirugia` | 45–90 s · 60–120 s | 2–4 s | Corte, disolvencia | Piano + pads 70–95 | `clinical_premium_cool` | Sans sobria | + recovery_timeline, risk_line | Igual + nada gráfico + especialista acreditado |
| `estetica.spa_derma` | 15–45 s | 1–2 s | Corte, barrido de luz | Chill 90–110 | `soft_warm_spa` (solo ambiente) | Sans redondeada | routine_steps | Sin afirmaciones terapéuticas |
| `medica.general` | 20–45 s · 45 s · 90 s | 2–4 s | Corte | Ambiental 80–105 | `clinical_warm_neutral` | Sans humanista | myth_fact, steps, map, edu_disclaimer | **Filtro de privacidad**, sin promesas |
| `medica.odontologia` | 20–45 s | 1,5–3 s | Corte | Pop ligero 90–110 | `clinical_bright` (sin blanquear) | Sans humanista | typodont_labels | Si es estética → + `estetica` |
| `cine.trailer` | 90–150 s · 30–60 s | 2–4 → 0,3–0,8 s | Smash / match cut, J/L, silencio | Híbrida de tráiler | `film_contrast` 24 fps, 2,39:1 solo en 16:9 | Serif clásica o condensada | title_card, billing_block, date_card | Licencias de sincronización y máster, talento, IA declarada |
| `cine.brand_film` | 60–180 s | 2–5 s | Match cut, disolvencia poética | Piano / cuerdas / cover licenciado | `film_soft` | Serif editorial | tagline_card, logo_resolve | Igual |
| `cine.launch` | 15–30 s · 6 s | 1–2 s | Corte en el golpe | Pulso + hits | `film_contrast` | Sans condensada | countdown, date_card | Igual |

**Ejemplo de preset cargable (JSON abreviado):**

```json
{
  "preset": "estetica.medicina",
  "deliverables": [{"ar":"9:16","dur":[30,60]},{"ar":"4:5","dur":[30,45]}],
  "pacing": {"asl_broll":[1.5,3.0],"asl_talking":[3,6],"punch_in_max":1.2},
  "transitions": {"allow":["cut","soft_dissolve","light_wipe"],"deny":["glitch","morph","flash","spin","sparkle_fx"]},
  "music": {"genres":["soft_pop","lofi","ambient_piano"],"bpm":[85,110],"license_required":["client","paid_ads"]},
  "look": {"id":"clinical_natural","skin_smoothing":false,"wb_kelvin":[5000,5600],"global_adjust_only_on_results":true},
  "type": {"pair":["soft_serif","clean_sans"],"min_disclaimer_seconds":3},
  "graphics": ["doctor_credential_CO","procedure_steps","treatment_chips","disclaimer_block","consent_note"],
  "compliance": ["ley23_art56_credential","banned_words_es","risk_line","age18_confirmed","ley1581_explicit_consent","before_after_protocol","platform_policy_check","sic_paid_disclosure","invima_no_rx_brand","ley1480_promo_terms"],
  "on_fail": "flag_PENDIENTE_REVISION_LEGAL"
}
```

---

## 7. Fuentes principales

**Colombia**
- Ley 23 de 1981 (ética médica): https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=68760
- Decreto 3380 de 1981: https://www.suin-juriscol.gov.co/viewDocument.asp?ruta=Decretos/1525998
- Ley 35 de 1989 (ética odontológica): https://normograma.supersalud.gov.co/compilacion/docs/ley_0035_1989.htm
- Ley 1799 de 2016: https://www.suin-juriscol.gov.co/viewDocument.asp?id=30021740
- Ley 1480 de 2011: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=44306 · http://www.secretariasenado.gov.co/senado/basedoc/ley_1480_2011.html
- Ley 1581 de 2012: http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html
- Corte Constitucional T-634/13 (propia imagen): https://www.corteconstitucional.gov.co/relatoria/2013/t-634-13.htm
- Cirugía estética, obligación de medio o de resultado: https://www.ambitojuridico.com/noticias/civil/civil-y-familia/obligaciones-del-medico-dentro-de-la-cirugia-estetica-no-siempre-son
- SIC, Guía de influenciadores: https://www.sic.gov.co/content/gu%C3%ADa-de-buenas-pr%C3%A1cticas-en-la-publicidad-trav%C3%A9s-de-influenciadores
- SIC, Circular Externa 004/2024 (vivienda): https://sedeelectronica.sic.gov.co/noticias/la-superintendencia-expidio-circular-externa-sobre-la-promocion-publicidad-y-comercializacion-de-proyectos-constructivos-destinados-vivienda
- SIC, sanción a la Sociedad Colombiana de Odontología Estética: https://www.sic.gov.co/boletin-juridico-octubre-2017/la-superintendencia-de-industria-y-comercio-condeno-y-multo-a-la-sociedad-colombiana-de-odontologia-estetica-por-haber-incurrido-en-informacion-y-publicidad-enganosa
- INVIMA, publicidad de medicamentos de fórmula: https://www.invima.gov.co/productos-vigilados/medicamentos-y-productos-biologicos/control-de-publicidad/consumidores/formula
- INVIMA, guía de dispositivos médicos: https://www.invima.gov.co/biblioteca/guia-digital-publicidad-dispositivos-medicos-equipos-biomedicos
- Ley 2068 de 2020 (RNT): https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=172558
- Aerocivil, drones (RAC 100): https://www.aerocivil.gov.co/preguntas-frecuentes/18/drones-y-movilidad-urbana-aerea/
- PL de cirugías estéticas: https://congresovisible.uniandes.edu.co/proyectos-de-ley/ppor-la-cual-se-regulan-los-procedimientos-medicos-y-quirurgicos-con-fines-esteticos-y-se-dictan-otras-disposiciones-regula-los-procedimientos-medicos-y-quirurgicos-esteticos/13478/
- "Ley Yulixa" (anuncio, 2026): https://www.infobae.com/colombia/2026/05/29/gobierno-propondra-proyecto-de-ley-yulixa-para-restringir-las-cirugias-esteticas-en-colombia-asi-lo-anuncio-el-presidente-petro/

**México**
- LGS: https://www.diputados.gob.mx/LeyesBiblio/pdf/LGS.pdf
- RLGSMP, art. 79: https://juristas.mx/en/laws/reglamento-de-la-ley-general-de-salud-en-materia-de-publicidad/articulo-79
- COFEPRIS: https://www.gob.mx/cofepris/acciones-y-programas/autorizacion-publicitaria
- NOM-247-SE-2021: https://www.dof.gob.mx/nota_detalle.php?codigo=5646251&fecha=22%2F03%2F2022
- NOM-107-SCT3-2019: https://www.gob.mx/cms/uploads/attachment/file/602732/nom-107-sct3-2019-201119.pdf

**España**
- RD 1907/1996: https://www.boe.es/buscar/act.php?id=BOE-A-1996-18085
- Comunidad de Madrid, publicidad sanitaria: https://www.comunidad.madrid/salud/vigilancia-publicidad-sanitaria

**EE. UU.**
- FTC 16 CFR 255: https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255
- FTC 16 CFR 465: https://www.ftc.gov/legal-library/browse/federal-register-notices/16-cfr-part-465-trade-regulation-rule-use-consumer-reviews-testimonials-final-rule
- HHS, marketing: https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/marketing/index.html
- HHS, caso Complete P.T.: https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/complete-pt/index.html
- 24 CFR 100.75: https://www.law.cornell.edu/cfr/text/24/100.75
- CA AB 723: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB723
- FAA: https://www.faa.gov/uas/commercial_operators

**Plataformas**
- Meta, salud y bienestar: https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness
- Meta, atributos personales: https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes
- TikTok, salud y farmacéuticos: https://ads.tiktok.com/help/article/tiktok-ads-policy-healthcare-pharmaceuticals
- Google Ads, salud: https://support.google.com/adspolicy/answer/176031
- TikTok, Commercial Music Library: https://ads.tiktok.com/help/article/commercial-music-library
- Artlist: https://artlist.io/help-center/privacy-terms/artlist-license/
- Epidemic Sound: https://www.epidemicsound.com/our-plans/
- YouTube, contenido alterado o sintético: https://blog.youtube/news-and-events/disclosing-ai-generated-content/
- TikTok, contenido de IA: https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content
- Meta, IA en anuncios: https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/
- AI Act, art. 50: https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act

**Oficio**
- Estructura de tráiler (Derek Lieu): https://www.derek-lieu.com/blog/2017/9/10/the-matrix-is-a-trailer-editors-dream
- StudioBinder, cómo hacer un tráiler: https://www.studiobinder.com/blog/how-to-make-a-movie-trailer/
- Videografía inmobiliaria (Luxury Presence): https://www.luxurypresence.com/blogs/everything-you-should-know-about-real-estate-videography/
- Zonas seguras de Meta Reels (guía de agencia): https://coinis.com/how-to/design-facebook-reels-ad

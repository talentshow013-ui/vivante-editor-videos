# Feature Specification: Núcleo del editor — proyecto, ingesta, transcripción y línea de tiempo

**Feature Branch**: `001-nucleo-editor`

**Created**: 2026-09-27

**Status**: Draft

**Input**: User description: "Fase 1 — Núcleo del editor (proyecto, ingesta, transcripción y línea de tiempo). Base de todas las fases del Editor de Videos Pro. Proyectos por cliente reanudables con perfil de marca y estilo de grabación; ingesta segura (huella, datos técnicos, frame rate constante, HDR/log a SDR, proxies, originales intactos); transcripción local en español palabra por palabra con silencios, muletillas y retomas como candidatos; línea de tiempo como fuente de verdad con cortes justificados, tiempos de origen y de edición, recálculo automático e historial; render básico determinista y aislado sin internet con micro-fundidos; informe de verificación de cada render."

## User Scenarios & Testing *(mandatory)*

Actores:

- **Dueño de la agencia** (el usuario): crea clientes, sube material, aprueba.
- **Agente editor**: la IA que trabaja en el Mac del usuario.

### User Story 1 - Proyecto de cliente que se puede retomar (Priority: P1)

El dueño de la agencia da de alta un cliente (por ejemplo, una clínica estética) con su perfil de marca y su estilo de grabación, y abre un proyecto de video para él. Puede cerrar todo, apagar el equipo y, días después, retomar el proyecto exactamente donde quedó, aunque la conversación con el agente sea nueva.

**Why this priority**: todo lo demás (ingesta, edición, render) vive dentro de un proyecto. Sin proyectos reanudables no hay forma de trabajar varios días ni con varios clientes sin mezclar material.

**Independent Test**: crear un cliente y un proyecto, registrar decisiones, cerrar la sesión, reiniciar el equipo, abrir el proyecto en una conversación nueva y comparar el estado con una instantánea previa. Debe coincidir al 100 %.

**Acceptance Scenarios**:

1. **Given** no existe el cliente "Clínica Aurora", **When** el usuario lo crea con colores, tipografías con licencia válida, personalidad de motion, formatos habituales y notas de cómo graba, **Then** existe su carpeta con las subcarpetas de brutos, referencias, marca y entregas, y el perfil queda guardado.
2. **Given** un proyecto con material importado y una línea de tiempo en su versión 7, **When** el usuario lo retoma una semana después en una conversación nueva, **Then** el agente recupera la versión 7, las transcripciones, los candidatos pendientes y las aprobaciones, sin pedir información ya dada.
3. **Given** el perfil de marca pide la tipografía SF Pro o la fuente del sistema, **When** se guarda el perfil, **Then** se rechaza con una explicación en español y se ofrecen alternativas con licencia válida.
4. **Given** dos clientes distintos, **When** se trabaja en ambos, **Then** ningún archivo, copia, proxy o transcripción de uno aparece en el otro.

---

### User Story 2 - Ingesta segura y normalizada del material (Priority: P1)

El usuario deja grabaciones en la carpeta de brutos del cliente, sincronizada desde Google Drive: clips de celular con frame rate variable, videos HDR de iPhone, material log de cámara o audios. El sistema registra cada archivo con su huella y sus datos técnicos y prepara copias de trabajo normalizadas y proxies ligeros, sin tocar nunca los originales.

**Why this priority**: el material de celular (frame rate variable) y el HDR mal convertido son la causa número uno de desincronización y de videos "lavados". Si la ingesta falla, todo lo posterior falla.

**Independent Test**: importar un clip de celular con frame rate variable de 10 minutos, un clip HDR de iPhone, un clip log y un audio. Revisar el informe de ingesta de cada uno y comprobar que la huella de los originales no cambió.

**Acceptance Scenarios**:

1. **Given** un clip de celular con frame rate variable, **When** se importa, **Then** el informe lo marca como variable y se genera una copia de trabajo con frame rate constante estándar cuyo desfase audio–video al final es como máximo de un cuadro.
2. **Given** un clip HDR de iPhone, **When** se importa, **Then** la copia de trabajo queda en SDR Rec.709 correctamente etiquetada y el informe incluye cuadros de muestra para compararla con el original.
3. **Given** el mismo archivo se importa dos veces (misma huella), **When** se intenta la segunda importación, **Then** el sistema lo detecta como duplicado y reutiliza el registro existente.
4. **Given** un archivo que aún se está sincronizando desde Drive o que solo existe "en línea", **When** se intenta importar, **Then** el sistema no importa un archivo parcial: espera a que termine o avisa en español qué hacer.
5. **Given** un archivo corrupto, sin pistas legibles o en un formato no soportado, **When** se importa, **Then** se rechaza con un mensaje claro en español y el proyecto no queda en un estado inválido.

---

### User Story 3 - Transcripción local en español, palabra por palabra (Priority: P1)

Por cada grabación con voz, el sistema produce en el propio equipo una transcripción en español con el tiempo exacto de cada palabra. Marca los silencios y las respiraciones, y señala como candidatas las muletillas típicas del español y las posibles retomas. No decide ningún corte.

**Why this priority**: la transcripción palabra por palabra es el "mapa" con el que se edita: cortes precisos, subtítulos, anclas de gráficos. Además, es un dato de salud cuando el material es de una clínica, así que debe quedarse en el equipo.

**Independent Test**: importar una grabación a cámara de 10 minutos en español colombiano, con muletillas y una retoma. Verificar los tiempos por palabra frente a una referencia manual, que los candidatos aparezcan con su contexto y que no hubo tráfico de red durante el proceso.

**Acceptance Scenarios**:

1. **Given** una grabación a cámara en español, **When** se transcribe, **Then** cada palabra tiene texto, inicio, fin y confianza, y se conservan exactamente tildes, ñ y signos ¿ ¡.
2. **Given** la frase "este producto es… este… el mejor", **When** se analizan las muletillas, **Then** solo el segundo "este" se marca como candidato. El primero es un demostrativo y no se marca.
3. **Given** el hablante repite una frase porque se equivocó, **When** se analizan las retomas, **Then** se marca un candidato de retoma con la toma descartable, la toma buena y una confianza, sin aplicar ningún corte.
4. **Given** el equipo está sin conexión a internet, **When** se transcribe, **Then** el proceso se completa igual. La transcripción no depende de la red en ningún momento.

---

### User Story 4 - Línea de tiempo como fuente de verdad (Priority: P2)

Todo lo que se decide sobre la edición vive en un documento de línea de tiempo del proyecto, independiente de cualquier programa de render: pistas, clips, cortes justificados y palabras con su tiempo de origen y su tiempo editado. Al aprobar, cambiar o deshacer un corte, todos los tiempos dependientes se recalculan solos y queda un historial para volver a cualquier versión.

**Why this priority**: es lo que permite que el proyecto sea reanudable, auditable y coherente. Así un cambio de corte no rompe los subtítulos ni los gráficos de las fases siguientes.

**Independent Test**: sobre una línea de tiempo con una transcripción y anclas de prueba (bloques de subtítulo y marcadores de gráficos), aprobar tres cortes, cambiar uno y deshacer otro. Verificar que todos los tiempos editados coinciden con el cálculo esperado y que las anclas que quedaron dentro de un corte aparecen señaladas.

**Acceptance Scenarios**:

1. **Given** un corte aprobado de 2,4 s al minuto 1, **When** se consulta una palabra del minuto 3 del original, **Then** su tiempo editado es 2,4 s menor que su tiempo de origen.
2. **Given** un corte propuesto que empieza en medio de una palabra, **When** se registra, **Then** su borde se ajusta al límite de palabra o silencio más cercano y el ajuste queda registrado.
3. **Given** un marcador de gráfico anclado a una palabra que queda dentro de un corte aprobado, **When** se recalcula, **Then** el marcador queda señalado como "ancla eliminada" para revisión. No se mueve en silencio.
4. **Given** la versión 12 de la línea de tiempo, **When** el usuario pide volver a la versión 9, **Then** el estado es idéntico al de la versión 9 y la versión 12 sigue disponible.
5. **Given** el usuario modificó a mano un corte, **When** el agente propone cambios nuevos, **Then** el cambio manual del usuario no se sobrescribe.

---

### User Story 5 - Render básico, determinista y aislado del corte (Priority: P2)

A partir de una versión de la línea de tiempo, el sistema genera el video del corte (todavía sin gráficos): audio sin clics gracias a micro-fundidos en cada corte, sin cortes dentro de palabras y con el loudness de destino. Todo se procesa en un entorno aislado sin acceso a internet. Si se renderiza dos veces la misma versión, se obtiene el mismo resultado verificable.

**Why this priority**: es la primera salida visible para el cliente y la prueba de que la línea de tiempo funciona de punta a punta.

**Independent Test**: renderizar dos veces la misma versión de la línea de tiempo con cinco cortes y comparar las huellas. Revisar los puntos de corte en busca de clics y medir el loudness del archivo final.

**Acceptance Scenarios**:

1. **Given** una línea de tiempo con cortes aprobados, **When** se renderiza, **Then** cada punto de corte tiene un micro-fundido de audio y ninguno presenta clics.
2. **Given** la misma versión de la línea de tiempo y las mismas versiones de herramientas, **When** se renderiza dos veces, **Then** las huellas de los cuadros y el audio decodificados son idénticas.
3. **Given** el entorno aislado no está disponible, **When** se intenta renderizar, **Then** el render se niega y explica cómo resolverlo. Nunca renderiza fuera del aislamiento.
4. **Given** un render interrumpido a mitad, **When** se vuelve a lanzar, **Then** el proyecto no queda corrupto y el render se completa correctamente.

---

### User Story 6 - Informe de verificación de cada render (Priority: P2)

Cada render produce un informe en español y en formato legible por máquina. Incluye la huella del archivo, sus datos técnicos verificados, el loudness medido, la sincronía audio–video, las versiones de las herramientas y de la línea de tiempo, y la lista de chequeos con su resultado. Un render con un chequeo obligatorio fallido queda marcado como "no entregable".

**Why this priority**: la constitución exige que nada se declare terminado sin evidencia. Este informe es esa evidencia y la base del control de calidad de la fase 4.

**Independent Test**: renderizar un corte correcto y uno con un problema provocado (por ejemplo, loudness fuera de objetivo) y comprobar que el segundo queda marcado como no entregable, indicando el motivo.

**Acceptance Scenarios**:

1. **Given** un render terminado, **When** se genera su informe, **Then** incluye huella, resolución, fps, códec, etiquetas de color, duración, pistas de audio, loudness integrado, true peak y resultado de cada chequeo.
2. **Given** un render cuyo true peak supera −1 dBTP, **When** se verifica, **Then** queda marcado "no entregable" con el chequeo fallido y su valor medido.

---

### Edge Cases

- **Archivo aún sincronizándose o solo "en línea" en Drive:** nunca se importa un archivo parcial (US2).
- **Nombres de archivo** con tildes, ñ, espacios o emojis: se manejan sin errores y sin perder el nombre original en los registros.
- **Video vertical de celular con metadatos de rotación:** la orientación se respeta en copias, proxies y render.
- **Clip sin audio, audio mudo o solo música:** se importa y se marca "sin voz". La transcripción se omite o queda vacía sin error.
- **Grabaciones largas** (2 horas o más): la ingesta y la transcripción se completan sin agotar la memoria del equipo y muestran progreso.
- **Mezcla de español con palabras en inglés** (marcas, términos técnicos): se transcriben sin traducirse.
- **Varios hablantes en un mismo clip:** en esta fase se asume un hablante principal y el informe advierte si detecta más de una voz.
- **Cortes solapados o contradictorios**, un corte que elimina todo el contenido o tiempos fuera de rango: la línea de tiempo los rechaza con un mensaje claro.
- **Un medio referenciado desaparece o cambia de huella** (alguien lo reemplazó en Drive): el proyecto lo detecta y bloquea el render hasta resolverlo.
- **Disco lleno durante la ingesta o el render:** el proceso falla limpio, sin dejar archivos a medias como si fueran válidos.
- **HDR Dolby Vision o log de una cámara no reconocida:** se marca para revisión en vez de convertirse con una curva equivocada.
- **Se edita la línea de tiempo mientras un render está en curso:** el render usa la versión con la que empezó y así lo indica su informe.

## Requirements *(mandatory)*

### Functional Requirements

**Clientes y proyectos**

- **FR-001**: El sistema DEBE permitir crear un cliente con carpeta propia y subcarpetas de brutos, referencias, marca y entregas.
- **FR-002**: El sistema DEBE guardar por cliente un perfil de marca y estilo de grabación:
  - colores (hex);
  - tipografías con licencia declarada;
  - personalidad de motion elegida de un catálogo;
  - formatos habituales (9:16, 16:9, 4:5, 1:1);
  - nicho;
  - notas de cómo graba la empresa (cámara, micrófono, luz, tipo de tomas).
- **FR-003**: El sistema DEBE rechazar en el perfil las tipografías sin licencia válida para video comercial, incluidas SF Pro, SF Compact, New York y la fuente del sistema, y DEBE sugerir alternativas válidas.
- **FR-004**: El sistema DEBE guardar en disco el estado completo del proyecto después de cada cambio. Al reabrirlo DEBE restaurar exactamente la versión de la línea de tiempo, las transcripciones, los candidatos, las decisiones y las aprobaciones.
- **FR-005**: El sistema DEBE aislar a cada cliente: sin cachés compartidas y sin que material, copias, proxies o transcripciones de un cliente aparezcan en otro.
- **FR-006**: El sistema DEBE registrar por proyecto si el material contiene datos de salud y, en ese caso, el identificador, el alcance y el vencimiento del consentimiento del titular.

**Ingesta**

- **FR-007**: El sistema DEBE tomar los medios desde la carpeta local del cliente, sincronizada con Google Drive. DEBE detectar los archivos que no están completamente disponibles en el equipo y no importarlos hasta que lo estén.
- **FR-008**: El sistema DEBE calcular la huella SHA-256 de cada original y detectar duplicados por huella.
- **FR-009**: El sistema DEBE extraer y registrar los datos técnicos de cada medio:
  - duración, resolución y rotación;
  - frame rate promedio y real, y si es variable;
  - códec y profundidad de bits;
  - primarios, transferencia, matriz y rango de color, y tipo de HDR;
  - canales, frecuencia de muestreo y duración del audio.
- **FR-010**: El sistema NUNCA DEBE modificar, mover ni recodificar los originales. Todo derivado es una copia aparte.
- **FR-011**: El sistema DEBE generar, para material con frame rate variable, una copia de trabajo con frame rate constante estándar. El desfase audio–video al final del clip DEBE ser como máximo de un cuadro.
- **FR-012**: El sistema DEBE convertir el material HDR (HLG, PQ) y log reconocido a una copia de trabajo SDR Rec.709 correctamente etiquetada, y marcar para revisión los perfiles HDR o log no reconocidos.
- **FR-013**: El sistema DEBE generar proxies ligeros, sincronizados cuadro a cuadro con la copia de trabajo, para revisar y previsualizar rápido.
- **FR-014**: El sistema DEBE producir una pista de audio de trabajo a 48 kHz sin alterar el audio original.
- **FR-015**: El sistema DEBE generar un informe de ingesta por archivo, en español legible y en formato legible por máquina, con cuadros de muestra cuando hubo conversión de color.
- **FR-016**: El sistema DEBE rechazar con un mensaje claro en español los archivos corruptos, ilegibles o no soportados, sin dejar el proyecto en estado inválido.

**Transcripción**

- **FR-017**: El sistema DEBE transcribir en el propio equipo, sin enviar audio, texto ni metadatos por la red.
- **FR-018**: El sistema DEBE registrar cada palabra con su texto, inicio, fin y confianza, además de la puntuación y la segmentación en frases.
- **FR-019**: El sistema DEBE preservar exactamente tildes, ñ y signos ¿ ¡, con el texto normalizado a una forma Unicode única.
- **FR-020**: El sistema DEBE detectar como regiones los silencios iguales o mayores a un umbral configurable (0,3 s por defecto) y las respiraciones.
- **FR-021**: El sistema DEBE marcar como candidatas las muletillas del español a partir de un catálogo editable (este, eh, em, mmm, o sea, pues, bueno inicial, digamos, tipo, ¿sí?, ¿cierto?, ¿vale?, ¿me entiendes?). DEBE usar el contexto para no marcar usos con significado, como "este producto".
- **FR-022**: El sistema DEBE marcar como candidatas las posibles retomas (frases repetidas y falsos arranques) con la toma descartable, la toma que se conserva y una confianza.
- **FR-023**: El sistema NO DEBE aplicar ningún corte automáticamente en esta fase. Todo candidato queda pendiente de decisión.

**Línea de tiempo**

- **FR-024**: El sistema DEBE mantener un documento de línea de tiempo por proyecto, independiente del motor de render. Contiene pistas de video, audio, música, gráficos y subtítulos, y clips que referencian medios por su huella con puntos de entrada y salida.
- **FR-025**: Cada corte DEBE registrar el rango que quita en el material original, el motivo (categoría y texto libre), la confianza, el origen (usuario o agente) y el estado (candidato, aprobado o rechazado).
- **FR-026**: Cada palabra DEBE conservar su tiempo de origen y su tiempo editado. El tiempo editado se calcula de forma determinista a partir de los cortes aprobados.
- **FR-027**: Al aprobar, cambiar, rechazar o deshacer un corte, el sistema DEBE recalcular solo los tiempos de todos los elementos dependientes (palabras, bloques de subtítulo, anclas de gráficos y marcadores de efectos). Los elementos cuya ancla quedó dentro de un corte DEBEN quedar señalados para revisión.
- **FR-028**: El sistema DEBE ajustar los bordes de los cortes para que nunca caigan dentro de una palabra, llevándolos al límite de palabra o silencio más cercano, y DEBE registrar el ajuste.
- **FR-029**: El sistema DEBE guardar un historial de versiones de la línea de tiempo (autor, fecha y descripción del cambio) y permitir volver a cualquier versión sin perder las posteriores.
- **FR-030**: El sistema DEBE validar la línea de tiempo y rechazar, con un mensaje claro, los estados inválidos: cortes contradictorios, contenido vacío, medios inexistentes o con huella distinta, y tiempos fuera de rango.
- **FR-031**: El sistema NUNCA DEBE sobrescribir cambios hechos a mano por el usuario al aplicar propuestas del agente.

**Render**

- **FR-032**: El sistema DEBE renderizar un corte a partir de una versión concreta de la línea de tiempo, en modo previsualización (desde proxies) o máster (desde copias de trabajo).
- **FR-033**: El sistema DEBE aplicar un micro-fundido de audio de 5 a 30 ms en cada punto de corte para evitar clics.
- **FR-034**: El render DEBE ser determinista: la misma versión de la línea de tiempo y las mismas versiones de herramientas producen cuadros y audio decodificados con huellas idénticas.
- **FR-035**: El render DEBE ejecutarse en un entorno aislado sin acceso a red. Si el aislamiento no está disponible, el render DEBE negarse.
- **FR-036**: El render DEBE mantener la sincronía audio–video con un desfase máximo de un cuadro.
- **FR-037**: El máster DEBE entregarse en un formato compatible con redes y web, con etiquetas de color correctas, audio a 48 kHz y loudness normalizado al objetivo del destino (−14 LUFS integrados y −1 dBTP por defecto).
- **FR-038**: Un render interrumpido NO DEBE corromper el proyecto y DEBE poder relanzarse hasta completarse.

**Verificación**

- **FR-039**: Cada render DEBE producir un informe de verificación en español y en formato legible por máquina con:
  - huella del archivo;
  - datos técnicos verificados;
  - loudness integrado, true peak y rango de loudness;
  - resultado de la verificación de sincronía;
  - chequeos con su resultado y evidencia;
  - versiones de las herramientas y de la línea de tiempo.
- **FR-040**: Un render con algún chequeo obligatorio fallido DEBE quedar marcado como "no entregable", con el motivo.

**Seguridad y privacidad (transversal)**

- **FR-041**: La ingesta, la transcripción y el render NO DEBEN realizar conexiones de red. Todo intento DEBE bloquearse y registrarse.
- **FR-042**: El sistema NO DEBE enviar telemetría de ningún tipo.
- **FR-043**: Los registros técnicos (logs) NO DEBEN contener texto de transcripciones, nombres de pacientes ni otros datos personales.
- **FR-044**: El sistema DEBE permitir borrar de forma segura los derivados de un proyecto (copias de trabajo, proxies, transcripciones y renders intermedios) al cerrarlo, conservando o no las entregas según elija el usuario.

### Key Entities *(include if feature involves data)*

- **Cliente**: empresa para la que se editan videos. Tiene carpeta propia, nicho y perfil de marca.
- **Perfil de marca y estilo de grabación**: colores, tipografías con licencia, personalidad de motion, formatos habituales y notas de cómo graba la empresa. Pertenece a un cliente.
- **Proyecto**: una pieza o campaña de video de un cliente. Contiene medios, transcripciones, línea de tiempo, renders, informes y el registro de consentimiento.
- **Medio original**: archivo aportado por el cliente, identificado por su huella. Es inmutable.
- **Derivado**: copia de trabajo normalizada, proxy o pista de audio de trabajo, vinculada a su medio original.
- **Informe de ingesta**: datos técnicos, conversiones aplicadas, advertencias y cuadros de muestra de un medio.
- **Transcripción**: palabras (texto, tiempos, confianza), frases, silencios, respiraciones y candidatos (muletillas y retomas) de un medio.
- **Línea de tiempo**: pistas, clips, cortes, anclas y palabras con tiempo de origen y tiempo editado. Versionada.
- **Corte**: rango quitado, motivo, confianza, origen, estado y ajustes aplicados.
- **Ancla**: punto de un elemento dependiente (subtítulo, gráfico, efecto) atado a una palabra o a un tiempo de origen.
- **Versión**: instantánea de la línea de tiempo con autor, fecha y descripción.
- **Render**: archivo producido desde una versión concreta, en modo previsualización o máster.
- **Informe de verificación**: evidencia técnica y chequeos de un render, con estado "entregable" o "no entregable".
- **Consentimiento**: identificador, alcance y vencimiento de la autorización del titular sobre datos de salud o imagen.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: El 100 % de los proyectos cerrados y reabiertos (incluso tras reiniciar el equipo y en una conversación nueva) restauran exactamente su estado, verificado contra una instantánea previa.
- **SC-002**: El 100 % de los originales conserva la misma huella antes y después de la ingesta.
- **SC-003**: Un clip de celular de 10 minutos con frame rate variable termina con un desfase audio–video máximo de un cuadro.
- **SC-004**: En grabaciones a cámara en español con audio limpio, al menos el 90 % de los límites de palabra quedan a menos de 100 ms de una referencia manual.
- **SC-005**: En un conjunto de referencia de grabaciones en español, la detección de muletillas alcanza al menos 85 % de exhaustividad y 80 % de precisión, con cero cortes aplicados automáticamente.
- **SC-006**: Una grabación de 10 minutos queda lista para editar (copia de trabajo, proxy y transcripción) en menos de 20 minutos en el equipo del usuario.
- **SC-007**: Cambiar un corte en un proyecto de 30 minutos actualiza todos los tiempos dependientes en menos de 2 segundos, sin ningún elemento con tiempos desactualizados.
- **SC-008**: Renderizar dos veces la misma versión produce huellas de verificación idénticas el 100 % de las veces.
- **SC-009**: Durante la ingesta, la transcripción y el render de las pruebas de aceptación, el tráfico de red saliente del proceso es de 0 bytes, verificado con un monitor de red.
- **SC-010**: El 100 % de los renders tiene informe de verificación y ninguno queda marcado como entregable con un chequeo fallido.
- **SC-011**: El loudness integrado del máster queda a ±1 LU del objetivo y el true peak no supera −1 dBTP.
- **SC-012**: El 100 % de los puntos de corte pasa la detección de clics, sin discontinuidades audibles.

## Assumptions

- Un solo usuario (el dueño de la agencia) trabaja con el agente. La edición simultánea por varias personas queda fuera de esta fase.
- El equipo es un Mac con Apple Silicon, macOS 26 y 16 GB de RAM, con el entorno aislado de contenedores ya instalado y verificado (2026-09-27).
- El material llega por una carpeta local sincronizada con Google Drive para escritorio. Los archivos deben estar marcados como "disponibles sin conexión" para poder importarse.
- En esta fase se asume un hablante principal por clip. La separación de varios hablantes (diarización) llega en una fase posterior.
- El idioma principal es el español de Colombia y Latinoamérica, con palabras sueltas en inglés. Otros idiomas quedan fuera de esta fase.
- Formatos de entrada soportados: los habituales de cámara y celular (H.264, H.265 y ProRes en MOV o MP4) y audio WAV, MP3 o M4A. Los formatos RAW de cámara quedan fuera de esta fase.
- Por defecto, los derivados se conservan hasta que el usuario cierra el proyecto y decide borrarlos.
- El consentimiento de los titulares se registra en esta fase. El texto legal de la autorización queda pendiente de validación con un abogado, según la constitución.
- Según la constitución (Principio II), el modelo del agente procesa el texto y los fotogramas que lee para razonar. Esa excepción está declarada y se minimiza. Ningún archivo de medios sale del equipo.
- Si el cliente no aporta una tipografía con licencia, se usan por defecto Inter y Geist.
- Los umbrales de rendimiento (SC-006, SC-007) se miden en el equipo del usuario descrito arriba.

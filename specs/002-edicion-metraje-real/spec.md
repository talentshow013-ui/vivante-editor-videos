# Feature Specification: Edición de metraje real — el editor propone el corte y el sonido

**Feature Branch**: `002-edicion-metraje-real`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 2 — Edición de metraje real. El editor DECIDE y arma el primer corte a partir de los candidatos de la fase 1: silencios recortados dejando una respiración natural según el estilo, muletillas, retomas conservando la mejor toma. Página local de revisión de cortes (original frente a editado, saltar a cada corte, aprobar o rechazar) sin servidor ni red. Oficio de audio: cortes J/L, room tone bajo el diálogo, cadena de voz, música con licencia editada a la imagen (backtiming, cortes en tiempo fuerte) con ducking por automatización, B-roll y punch-in para cubrir saltos. Siempre aprueba el humano. Probado con material sintético; el material real de Drive queda para el final."

## User Scenarios & Testing *(mandatory)*

Actores: el **dueño de la agencia** (usuario, decide y aprueba) y el **agente editor** (propone).

### User Story 1 - El editor propone el primer corte completo (Priority: P1)

Con un proyecto ya transcrito, el usuario pide un primer corte en un estilo (redes, YouTube o premium). El agente arma una propuesta completa: recorta los silencios dejando la respiración justa para ese estilo, quita muletillas, retomas y falsos arranques (se queda con la toma buena) y explica cada decisión. Nada queda aplicado: todo son cortes propuestos.

**Why this priority**: es lo que convierte al editor en editor. Sin propuesta automática, el usuario tendría que decidir corte por corte a mano.

**Independent Test**: sobre la grabación sintética con muletillas, una retoma, un falso arranque y silencios conocidos, pedir la propuesta en los tres estilos y comprobar qué se quita, qué respiración queda y que ningún corte cae dentro de una palabra.

**Acceptance Scenarios**:

1. **Given** una grabación transcrita con silencios de 1,5 s, **When** se pide la propuesta en estilo redes, **Then** cada silencio queda reducido a una respiración de 0,14–0,24 s según el contexto (más larga tras un punto o tras una pausa larga) y en estilo premium a 0,45–0,9 s.
2. **Given** una retoma y un falso arranque detectados, **When** se genera la propuesta, **Then** se quita la toma mala y se conserva la última toma completa, con el motivo escrito.
3. **Given** una muletilla con significado ("este producto"), **When** se genera la propuesta, **Then** no se propone cortarla.
4. **Given** una propuesta ya generada con cortes que el usuario aprobó, rechazó o editó, **When** se vuelve a generar, **Then** esas decisiones se respetan: no se re-proponen rangos rechazados ni se tocan cortes del usuario.
5. **Given** cualquier propuesta, **When** termina, **Then** el agente muestra "lo que pediste / lo que decidí yo" con la duración antes y después y los cortes por categoría, y ningún corte queda aprobado.

---

### User Story 2 - Revisión de cortes en una página local y aprobación humana (Priority: P1)

El usuario abre una página en su navegador que muestra el video original y el editado lado a lado, una barra de línea de tiempo (verde lo que queda, rojo lo que se quita, ámbar lo pendiente) y la lista de cortes con su motivo, confianza y el texto alrededor. Un clic salta a medio segundo antes del corte. Puede aprobar o rechazar cada corte, escuchar la edición al instante saltando lo cortado, y exportar sus decisiones. El agente aplica esas decisiones como decisiones del usuario.

**Why this priority**: la constitución exige que el humano apruebe el primer corte. Revisar en una página es mucho más rápido que leer una lista en la terminal.

**Independent Test**: generar la página de una propuesta, validar que no contiene ninguna referencia de red (CSP y ausencia de `http(s)://`), simular la exportación de decisiones y aplicarlas: los cortes quedan aprobados o rechazados con origen usuario.

**Acceptance Scenarios**:

1. **Given** una propuesta, **When** se genera la página de revisión, **Then** es un archivo local que funciona sin servidor y sin internet, con una política de seguridad que bloquea toda conexión.
2. **Given** decisiones exportadas desde la página, **When** se aplican, **Then** cada corte queda aprobado o rechazado con origen usuario y bloqueado para el agente.
3. **Given** un archivo de decisiones de otra propuesta, alterado o con cortes inexistentes, **When** se aplica, **Then** se rechaza completo con un mensaje claro y no se cambia nada.
4. **Given** que el usuario dice en el chat "aprueba todo menos el corte 12", **When** el agente lo aplica, **Then** solo cambian los cortes de esa propuesta y queda registrado que lo aprobó el usuario.

---

### User Story 3 - Sonido de diálogo profesional (Priority: P2)

El corte suena editado por una persona: sin huecos de silencio digital en los cortes (room tone de la propia grabación), con cortes J/L donde hay margen (la respiración de la frase siguiente entra un poco antes de la imagen, o la cola de la anterior sigue sobre la imagen nueva) y una cadena de voz suave y natural.

**Why this priority**: el sonido es lo que más delata una edición automática: huecos, clics y cortes todos rectos.

**Independent Test**: sobre una grabación sintética con ruido de sala, renderizar la propuesta aprobada y medir que en ningún punto de corte el nivel cae por debajo del ruido de sala y que entre el 30 y el 60 % de los cortes de diálogo con margen son J/L sin perder sincronía.

**Acceptance Scenarios**:

1. **Given** una grabación con ruido de sala, **When** se renderiza un corte, **Then** en cada punto de corte hay room tone: el nivel no cae más de 10 dB por debajo del ruido de sala.
2. **Given** cortes de diálogo con margen de al menos 2 cuadros, **When** se arma la propuesta, **Then** entre el 30 y el 60 % son J o L, y ninguna palabra se pierde ni se duplica.
3. **Given** un corte J/L, **When** se renderiza, **Then** la sincronía labios–voz se mantiene en todo el resto del segmento (desfase máximo de un cuadro).

---

### User Story 4 - Música con licencia editada a la imagen (Priority: P2)

El usuario aporta una pista con licencia. El editor la analiza (tempo, tiempos fuertes, final), la edita para que su final real coincida con el final del video, quita o repite compases enteros en los tiempos fuertes con fundidos cortos, y la baja bajo la voz por automatización (sin bombeo entre palabras).

**Why this priority**: la música "que empieza y termina donde cae" o que bombea bajo la voz es la segunda firma de lo automático.

**Independent Test**: con una pista sintética de tempo conocido, renderizar piezas más cortas y más largas que la pista y comprobar que el final coincide con el último cuadro, que los empalmes caen en tiempos fuertes y que la curva de ducking no sube en huecos menores de 1,2 s.

**Acceptance Scenarios**:

1. **Given** una pista sin licencia registrada, **When** se intenta agregar, **Then** se rechaza (constitución VI).
2. **Given** una pista a 120 BPM, **When** se analiza, **Then** el tempo detectado queda a ±1 BPM y los tiempos fuertes a menos de 30 ms.
3. **Given** un video de 40 s y una pista de 70 s, **When** se renderiza, **Then** la cola de la pista termina con el último cuadro y todos los empalmes están en tiempos fuertes.
4. **Given** voz con huecos de 0,8 s, **When** se aplica el ducking, **Then** la música no sube en esos huecos y queda 12–18 dB por debajo de su nivel solo mientras hay voz.

---

### User Story 5 - Cubrir saltos con B-roll y punch-in (Priority: P3)

El usuario (o el agente, con aprobación) pone planos de apoyo (B-roll) sobre la voz, atados a palabras, para que se muevan solos si cambia un corte. Si el material tiene resolución de sobra, los saltos de un mismo plano se disimulan alternando un acercamiento sutil (punch-in).

**Why this priority**: en inmobiliario y clínicas casi todo el diálogo va cubierto con B-roll; los saltos sin cubrir se ven amateur en piezas premium.

**Independent Test**: agregar un B-roll atado a una palabra, cambiar un corte anterior y comprobar que el B-roll se mueve con la palabra; activar punch-in con material 1080p hacia una salida 720p y comprobar la alternancia; con material 720p hacia 720p, el punch-in se niega.

**Acceptance Scenarios**:

1. **Given** un B-roll atado a la palabra "tratamiento", **When** se aprueba un corte anterior, **Then** el B-roll empieza donde ahora cae esa palabra.
2. **Given** un B-roll, **When** se renderiza, **Then** la voz del plano principal sigue sonando y el ambiente del B-roll entra bajo, sin letterbox.
3. **Given** punch-in activo y material sin resolución de sobra, **When** se renderiza, **Then** no se hace zoom digital (regla de oficio 17) y se avisa qué saltos quedaron sin cubrir.

### Edge Cases

- Grabación sin pausas limpias para sacar room tone: se avisa y el chequeo de huecos queda "no aplica" con el motivo.
- Material con silencio digital real (micrófono con puerta): el chequeo de huecos se evalúa contra ese piso y queda "no aplica".
- Propuesta que quitaría más del 60 % del material: se avisa antes de proponerla.
- Tramos conservados de menos de 0,5 s sin palabras entre dos cortes: se fusionan en un solo corte.
- Pista de música más corta que el video: se repiten compases de la parte central; si ni así alcanza, se avisa.
- Pista sin pulso claro (ambiental): no se fuerza la rejilla; se usa un fundido de entrada y el final natural, y se avisa.
- B-roll cuya palabra ancla fue cortada: queda "para revisar" y no se renderiza hasta resolverlo.
- Dos B-roll solapados o un B-roll más corto de 1,2 s: se rechaza.
- Decisiones exportadas de una propuesta vieja: se rechazan (la propuesta cambió).

## Requirements *(mandatory)*

### Functional Requirements

**Propuesta de corte (US1)**

- **FR-201**: El sistema DEBE generar, a partir de las transcripciones y candidatos de la fase 1, una propuesta de edición completa en uno de tres estilos: `redes`, `youtube` o `premium`.
- **FR-202**: Cada silencio mayor que el umbral del estilo DEBE reducirse a una respiración que depende del contexto: base, tras fin de frase y tras pausa larga (redes 0,14/0,20/0,24 s; YouTube 0,26/0,36/0,45 s; premium 0,45/0,65/0,90 s). La respiración se reparte 55 % tras la palabra anterior y 45 % antes de la siguiente.
- **FR-203**: Ningún corte DEBE quitar el colchón de las palabras que se conservan: 40 ms antes del inicio y 80 ms después del final (configurables).
- **FR-204**: Una respiración (inhalación) detectada justo antes de una frase DEBE conservarse entera o quitarse entera; nunca se corta a la mitad.
- **FR-205**: Las muletillas con confianza ≥ 0,6 DEBEN proponerse como corte, junto con la pausa que las acompaña, dejando la respiración del estilo.
- **FR-206**: Las retomas y falsos arranques DEBEN proponerse quitando la toma descartable y conservando la toma buena completa.
- **FR-207**: Los cortes solapados o contiguos DEBEN fusionarse en uno solo con los motivos combinados. Un tramo conservado de menos de 0,5 s sin palabras entre dos cortes DEBE absorberse.
- **FR-208**: Todo corte propuesto DEBE quedar en estado `candidato`, con origen agente, categoría, motivo, confianza y el identificador de la propuesta.
- **FR-209**: Al regenerar una propuesta, el sistema DEBE reemplazar solo los cortes `candidato` del agente, sin tocar los aprobados, rechazados o del usuario, y sin volver a proponer rangos que el usuario rechazó.
- **FR-210**: Cada propuesta DEBE producir un resumen con "lo que pediste / lo que decidí yo", duración antes y después, porcentaje quitado, cortes por categoría, cortes J/L y saltos sin cubrir. Si se quitaría más del 60 %, DEBE avisar.

**Revisión y aprobación (US2)**

- **FR-211**: El sistema DEBE generar una página de revisión como archivo local autocontenido, sin servidor, que funcione sin internet y con una política de contenido que bloquee toda conexión de red.
- **FR-212**: La página DEBE mostrar el original y el editado, la barra de línea de tiempo con lo que queda, lo que se quita y lo pendiente, y la lista de cortes con motivo, confianza y contexto. Un clic salta 0,5 s antes del corte.
- **FR-213**: La página DEBE permitir aprobar o rechazar cada corte, previsualizar la edición saltando lo cortado y exportar las decisiones a un archivo que no contiene texto de la transcripción.
- **FR-214**: Al aplicar decisiones, el sistema DEBE verificar que corresponden a la propuesta vigente (identificador y huella), que todos los cortes existen y siguen `candidato`, y aplicarlas todas o ninguna, con origen usuario.
- **FR-215**: El sistema DEBE permitir aplicar en bloque "aprobar todos (menos estos)" de una propuesta, siempre con origen usuario y solo por instrucción explícita del usuario.

**Sonido de diálogo (US3)**

- **FR-216**: El sistema DEBE extraer room tone de las pausas limpias de cada grabación y rellenar con él cada punto de corte, de modo que nunca haya silencio digital introducido por la edición.
- **FR-217**: El sistema DEBE proponer cortes J/L en los cortes de diálogo con margen suficiente (≥ 2 cuadros sin voz a ambos lados), apuntando al 30–60 %: J cuando hay inhalación antes de la frase siguiente y L tras un fin de frase. El desfase de cada corte queda en la línea de tiempo y el usuario puede cambiarlo.
- **FR-218**: Un corte J/L NUNCA DEBE hacer sonar una palabra quitada ni silenciar una conservada, y la sincronía del resto del segmento no cambia.
- **FR-219**: El sistema DEBE ofrecer cadenas de voz `ninguna`, `natural` (paso alto, compresión suave y presencia) y `limpieza` (además, reducción de ruido de 8 dB como máximo), con `natural` por defecto.
- **FR-220**: La mezcla final DEBE sumar sin normalizar (sin bajar niveles al mezclar), pasar por un limitador sin nivelación automática y después por el loudness en dos pasadas de la fase 1.

**Música (US4)**

- **FR-221**: El sistema DEBE rechazar toda pista sin licencia registrada (texto, usos permitidos y prueba) en el registro de licencias del cliente.
- **FR-222**: El sistema DEBE analizar localmente la pista: tempo, tiempos, tiempos fuertes (compás de 4) y final natural (último golpe y cola).
- **FR-223**: El sistema DEBE editar la música a la imagen: el final natural coincide con el final del video (backtiming), los empalmes quitan o repiten compases enteros en tiempos fuertes con fundidos de 5 a 20 ms, y no se termina con un fundido genérico salvo que se pida.
- **FR-224**: El ducking DEBE hacerse por automatización con los tiempos editados de las palabras: pre-duck que termina 200 ms antes de la voz, rampas de 300 ms, liberación a los 600 ms y sin subir en huecos menores de 1,2 s. Profundidad de 12–18 dB (14 por defecto).
- **FR-225**: Si el pulso no es claro, el sistema NO DEBE forzar la rejilla y DEBE avisar.

**B-roll y punch-in (US5)**

- **FR-226**: El sistema DEBE permitir insertar B-roll sobre el plano principal, atado a una palabra o a un tiempo de origen, con duración de 1,2 a 8 s, sin solapes, llenando el cuadro sin letterbox.
- **FR-227**: Durante un B-roll, la voz del plano principal DEBE seguir y el sonido propio del B-roll DEBE entrar como ambiente bajo (−20 dB por defecto) o en silencio, a elección.
- **FR-228**: Si hay música, los bordes del B-roll DEBERÍAN ajustarse al tiempo más cercano a ±0,25 s sin romper la duración mínima.
- **FR-229**: El sistema DEBE ofrecer punch-in alterno (110–120 %) en los saltos del mismo plano solo si la resolución de origen es ≥ la de salida por la escala. Si no, DEBE negarse y listar los saltos sin cubrir.

**Transversal**

- **FR-230**: Todo lo nuevo DEBE vivir en la línea de tiempo (fuente de verdad) y recalcularse solo cuando cambian los cortes: B-roll, música, ducking y J/L.
- **FR-231**: El render DEBE seguir siendo determinista, aislado y sin red. Los análisis de audio del orquestador solo leen WAV PCM producidos por el propio sistema dentro del aislamiento; los contenedores de los clientes se decodifican solo dentro del aislamiento.
- **FR-232**: Los análisis reutilizables (ritmo de la música, room tone) DEBEN guardarse en una caché por proyecto, direccionada por la huella del medio y la versión del algoritmo, y borrarse al cerrar el proyecto con borrado de derivados.
- **FR-233**: El informe de verificación DEBE añadir: huecos de room tone en los cortes, ausencia de bombeo, licencia de la música, final de la música y porcentaje de cortes J/L. Los tres primeros son obligatorios cuando aplican.

### Key Entities

- **Propuesta de edición**: identificador, estilo, parámetros, cortes que propuso, resumen y huella. Una por generación.
- **Decisiones de revisión**: identificador y huella de la propuesta, y lista de (corte, aprobado o rechazado). No contiene texto.
- **Licencia de música o stock**: medio, título, texto de la licencia, usos permitidos, prueba y fecha. Pertenece al cliente.
- **Música de la línea de tiempo**: medio, modo (backtiming), inicio, profundidad de ducking, nivel relativo y tipo de final. Los empalmes concretos se calculan.
- **Inserción de B-roll**: medio, entrada, ancla (palabra o tiempo), duración, audio (ambiente o silencio), origen y estado.
- **Ajustes de audio y de imagen**: cadena de voz, room tone, J/L automáticos, punch-in (activo y escala) y resolución de salida.
- **Análisis en caché**: ritmo (tempo, tiempos, tiempos fuertes, final) y room tone (tramos limpios, nivel), por huella.

## Success Criteria *(mandatory)*

- **SC-201**: En el material sintético, el 100 % de los silencios, muletillas marcadas, retomas y falsos arranques reciben una propuesta correcta, y el 0 % de los cortes cae dentro de una palabra.
- **SC-202**: El 100 % de las respiraciones conservadas queda dentro del rango del estilo (±1 cuadro).
- **SC-203**: El 100 % de las decisiones exportadas y aplicadas termina con el estado correcto y origen usuario. El 100 % de los archivos de decisiones manipulados se rechaza sin cambiar nada.
- **SC-204**: La página de revisión contiene 0 referencias de red y la política de contenido bloquea `connect-src`.
- **SC-205**: En el render, el 100 % de los puntos de corte queda sin huecos por debajo del ruido de sala (−10 dB).
- **SC-206**: Con margen disponible, entre el 30 y el 60 % de los cortes de diálogo son J/L, y la sincronía queda a un cuadro o menos.
- **SC-207**: El tempo se detecta a ±1 BPM y los tiempos fuertes a menos de 30 ms en las pistas sintéticas.
- **SC-208**: El final de la música coincide con el final del video a un cuadro o menos, y el 100 % de los empalmes cae a menos de 20 ms de un tiempo fuerte.
- **SC-209**: 0 subidas de la música en huecos de voz menores de 1,2 s.
- **SC-210**: Generar la propuesta de un proyecto de 30 min tarda menos de 5 s. Renderizar un máster de 10 min con música y room tone tarda menos de 10 min.
- **SC-211**: Las pruebas de la fase 1 siguen pasando (sin regresiones) y el render mantiene huellas idénticas entre dos ejecuciones.

## Assumptions

- Un hablante principal por grabación, como en la fase 1.
- El compás de la música es de 4 tiempos. Otros compases se tratan como "pulso no claro".
- La música la aporta el usuario con su licencia. No se usan APIs de música ni catálogos en la nube.
- La previsualización de la página salta lo cortado en el original: sirve para decidir, no para juzgar el sonido final. El sonido final se juzga en el render de previsualización.
- El reencuadre 16:9 → 9:16 con seguimiento de caras llega en la fase 6; aquí el B-roll se recorta al centro.
- Los niveles de oficio (respiraciones, colchones, ducking, J/L) salen de `investigacion/conocimiento/01-edicion-cinematografica.md` §1.4, §1.10 y §5, y se calibrarán con el material real del usuario al final.

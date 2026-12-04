# Feature Specification: Plantillas por nicho y reencuadre vertical que sigue a la persona

**Feature Branch**: `006-plantillas-nicho`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 6 — Plantillas por nicho en 9:16 y 16:9 (inmobiliario, clínica estética, clínica médica, cine) con los beat sheets de conocimiento/04, y reencuadre de 16:9 a vertical que sigue a la persona como un camarógrafo, sin franjas negras."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Arrancar un video desde la plantilla del nicho (Priority: P1)

El usuario dice «un teaser de lujo para este apartamento» o «un explicativo de procedimiento de 60 s». El agente elige la plantilla del nicho (beat sheet al segundo de `conocimiento/04`: bloques, qué se ve, texto, sonido, ASL, música, personalidad y chequeos legales) y la usa para pre-llenar el brief. Todo lo que sale de la plantilla queda **inferido** (pendiente de confirmar). El esqueleto del storyboard trae las sugerencias de cada beat.

**Why this priority**: es el oficio de cada nicho empaquetado; evita partir de cero y evita errores legales típicos.

**Independent Test**: listar plantillas por nicho; aplicar una a un proyecto y comprobar que el brief queda con los beats y la duración de la plantilla, todo inferido; el esqueleto del storyboard trae imagen, texto y sonido sugeridos.

**Acceptance Scenarios**:

1. **Given** un proyecto inmobiliario, **When** se aplica `inmobiliario.teaser_lujo`, **Then** el brief tiene 6 beats de 0 a 25 s, formato 9:16, personalidad `lujo_editorial` o `arquitectonico`, y ningún campo confirmado.
2. **Given** una plantilla de otro nicho, **When** se aplica, **Then** se acepta con aviso `PLANTILLA_DE_OTRO_NICHO`.
3. **Given** un brief ya confirmado, **When** se aplica una plantilla, **Then** se niega salvo `--reemplazar` (no pisa lo que el usuario confirmó).

---

### User Story 2 - Versión vertical que sigue a la persona (Priority: P1)

Del mismo corte grabado en 16:9, el editor saca la versión 9:16, 4:5 o 1:1 recortando la ventana que sigue a la persona principal (caras de la fase 4), como un camarógrafo: la cámara virtual se queda quieta mientras la persona está en la zona central y, si sale, se mueve con suavidad (sin temblores ni saltos). Nunca franjas negras. Si el material no tiene resolución suficiente, avisa.

**Why this priority**: el 80 % del consumo del usuario es vertical; grabar dos veces no es viable.

**Independent Test**: con caras sintéticas que se mueven, el centro del recorte sigue a la cara titular (error medio < 8 % del ancho del recorte), queda quieto cuando la cara está quieta (0 px de movimiento en los tramos sin movimiento) y no acelera más de lo permitido.

**Acceptance Scenarios**:

1. **Given** una toma 16:9 con la persona a la izquierda, **When** se renderiza en 9:16 con reencuadre, **Then** la persona queda centrada y no hay barras negras.
2. **Given** una persona que camina de izquierda a derecha, **When** se renderiza, **Then** el recorte la acompaña con un paneo suave, sin saltos entre cuadros.
3. **Given** una salida 9:16 sin reencuadre, **When** se renderiza, **Then** avisa `REENCUADRE_RECOMENDADO` (no se deja pasar la franja negra en silencio).
4. **Given** texto detrás de la persona o caras difuminadas, **When** se reencuadra, **Then** la silueta y el difuminado siguen coincidiendo con la persona.

---

### User Story 3 - Ritmo de la plantilla medido en el resultado (Priority: P2)

La verificación compara el ritmo del resultado (duración media de plano) con el de la plantilla y avisa si se aleja.

**Independent Test**: un programa con un ASL fuera del rango de la plantilla produce el aviso informativo `ritmo_plantilla`.

### Edge Cases

- Dos personas en cuadro: sigue a la titular (la de más presencia × área); si no hay detección, avisa y usa el centro.
- Persona que sale del cuadro: el recorte se queda donde la vio por última vez (no persigue al vacío).
- Material vertical con salida vertical: el reencuadre no hace nada.
- Punch-in activo en vertical: el recorte se estrecha alrededor de la persona.
- B-roll: se recorta al centro (no hay persona que seguir).

## Requirements *(mandatory)*

- **FR-601**: El sistema DEBE traer plantillas para los nichos inmobiliario (teaser de lujo 25 s 9:16, película 90 s 16:9, preventa 30 s 9:16), estética (explicativo 60 s, testimonio 75 s), médica (mito 35 s, primera cita 45 s, especialista 90 s 16:9) y cine (tráiler 90 s 16:9, película de marca 60 s, teaser de lanzamiento 20 s), con beats al segundo, ASL, música, personalidad y chequeos legales.
- **FR-602**: Aplicar una plantilla DEBE llenar el brief con todo como `inferido` y NO pisar campos confirmados sin `--reemplazar`.
- **FR-603**: El esqueleto del storyboard DEBE traer la imagen, el texto y el sonido sugeridos por la plantilla en cada bloque.
- **FR-604**: La línea de tiempo DEBE tener `reencuadre` (activo, pista a seguir, zona muerta, velocidad máxima), y el render DEBE recortar la ventana del formato de salida siguiendo a la persona, sin franjas negras.
- **FR-605**: La cámara virtual DEBE quedarse quieta mientras la persona esté en la zona muerta y moverse con aceleración limitada cuando salga.
- **FR-606**: La privacidad (difuminado) y el texto detrás de la persona DEBEN usar el mismo recorte.
- **FR-607**: El sistema DEBE avisar `REENCUADRE_CON_POCA_RESOLUCION` si el recorte se amplía más de 1,5× y `REENCUADRE_RECOMENDADO` si la salida es vertical, el material horizontal y no hay reencuadre.
- **FR-608**: La verificación DEBE avisar (informativo) si el ASL del resultado sale del rango de la plantilla ±25 %.

## Success Criteria *(mandatory)*

- **SC-601**: Con caras sintéticas en movimiento, el centro del recorte queda a menos del 8 % del ancho del recorte del centro de la cara (error medio).
- **SC-602**: En tramos con la persona quieta, el recorte se mueve 0 px.
- **SC-603**: El 100 % de los renders verticales con reencuadre no tienen franjas negras (sin columnas negras en los bordes).
- **SC-604**: Las 11 plantillas cargan y sus beats cubren su duración sin solapes.

## Assumptions

- Las caras vienen de `evp privacidad detectar` (YuNet, 4 muestras por segundo). Si faltan, el reencuadre las pide o las calcula.
- Los «módulos» gráficos de `conocimiento/04` (data_card, map_route, floorplan…) se traducen a los gráficos que ya existen (rótulo, título, cifra, legal). Los módulos nuevos llegan en fases posteriores.
- El look de color de cada preset (`airy_luxury`, `clinical_natural`…) queda como nota del storyboard. La corrección de color automática no es parte de esta fase.

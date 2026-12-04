# Feature Specification: Motion graphics y subtítulos que no se ven "IA"

**Feature Branch**: `003-motion-graphics`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 3 — Motion graphics con el modelo de composición de HyperFrames (HTML + GSAP) y anti-IA: subtítulos en español con estándar profesional, rótulos (lower thirds), títulos y cifras (precios en COP), con tokens de motion y 5 personalidades de marca, render con alfa aislado y sin red, determinista, compuesto sobre el metraje con color exacto, grano y motion blur coherentes. Todo atado a palabras para que se recalcule con los cortes. Chequeos automáticos de '¿se ve IA?' antes de renderizar."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Subtítulos profesionales en español (Priority: P1)

El usuario activa los subtítulos. El editor los arma con las palabras editadas: frases bien cortadas (nunca termina una línea en "de", "la" o "y"), como máximo 42 caracteres por línea y 2 líneas, 17 caracteres por segundo, entre 0,83 y 7 s, dentro de la zona segura de la plataforma, con la tipografía de la marca. Si cambia un corte, los subtítulos se mueven solos. También entrega el archivo `.srt`.

**Why this priority**: más del 80 % del video en redes se ve sin sonido; los subtítulos son el gráfico que más se usa y el que más delata el trabajo barato (karaoke con rebote y emojis).

**Independent Test**: sobre la transcripción sintética, generar los subtítulos y medir líneas, caracteres por segundo, duraciones y cortes prohibidos; cambiar un corte y comprobar que cada bloque sigue a sus palabras.

**Acceptance Scenarios**:

1. **Given** una frase de 90 caracteres, **When** se generan los subtítulos, **Then** se divide en bloques de ≤ 2 líneas de ≤ 42 caracteres, y ninguna línea termina en artículo, preposición o conjunción.
2. **Given** una pieza 9:16 para Reels, **When** se renderiza, **Then** el subtítulo queda dentro de la caja segura (arriba 270 px, abajo 672 px, lados 72/140 px en 1080×1920).
3. **Given** un corte aprobado nuevo, **When** se vuelve a renderizar, **Then** los subtítulos coinciden con las palabras que quedan (desfase ≤ 1 cuadro) y no aparece texto de lo cortado.
4. **Given** el estilo "palabra clave" (social), **When** se renderiza, **Then** los grupos son de 2–4 palabras con una palabra resaltada, sin rebotes ni emojis.

---

### User Story 2 - Rótulos, títulos y cifras con oficio (Priority: P1)

El usuario pide un rótulo con nombre y cargo (por ejemplo "Dra. Laura Gómez · Dermatóloga · RM 12345"), un título o un precio ("$1.850.000"). El editor lo anima con los tokens de la personalidad de la marca: la barra entra primero, el nombre 3 cuadros después con máscara y el cargo 2 cuadros después, con un hold que da tiempo a leer, y sale más rápido de lo que entró. Cada animación tiene su motivo escrito.

**Why this priority**: son los gráficos que más se piden en clínicas e inmobiliarias. En clínicas, el rótulo con la credencial es además una obligación legal (Ley 23 de 1981).

**Independent Test**: agregar un rótulo, un título y una cifra; renderizar; comprobar en los cuadros el escalonado, el hold mínimo, la tipografía con licencia, el formato COP y el color de marca exacto en el archivo final.

**Acceptance Scenarios**:

1. **Given** un rótulo en personalidad clínico-sereno, **When** se renderiza, **Then** entra en 0,6–1,0 s con curva de marca (nunca lineal ni por defecto), se sostiene al menos max(1,5 s, 2× lectura) y sale en el 65–85 % de lo que tardó en entrar.
2. **Given** una cifra de 1850000 COP, **When** se renderiza, **Then** se lee "$1.850.000" con cifras tabulares.
3. **Given** un color de marca #1F6FEB, **When** se compone sobre el video, **Then** el color decodificado del archivo final queda a ±3 niveles de ese hex (sin cambio de matriz de color).
4. **Given** una tipografía sin licencia o del sistema, **When** se intenta usar, **Then** se rechaza (fase 1) y nunca llega a una composición.

---

### User Story 3 - Chequeos "¿se ve IA?" antes de renderizar (Priority: P1)

Antes de gastar tiempo de render, el editor revisa la animación: curvas lineales o por defecto, una misma curva en más del 50 % de las animaciones, rebotes, holds cortos, varios protagonistas a la vez, tiempos fuera de la rejilla, animaciones sin motivo, ocupación del cuadro y texto fuera de la zona segura. Si algo falla, no renderiza y explica qué cambiar.

**Why this priority**: es la línea roja estética de la constitución (principio I). Un chequeo que nunca falla no es un chequeo: cada uno tiene su control negativo.

**Independent Test**: construir especificaciones de animación que violan cada regla y comprobar que cada una falla con su código; la especificación por defecto de cada personalidad pasa.

**Acceptance Scenarios**:

1. **Given** una animación con curva lineal en posición, **When** se revisa, **Then** falla Q4 y no se renderiza.
2. **Given** los gráficos por defecto de cualquier personalidad, **When** se revisan, **Then** pasan todos los chequeos.
3. **Given** un rótulo que ocupa más del 30 % del cuadro en clínico-sereno, **When** se audita el cuadro renderizado, **Then** falla la ocupación.

---

### User Story 4 - Render de gráficos aislado, determinista y sin red (Priority: P2)

Los gráficos se renderizan en un navegador sin interfaz, dentro de una mini VM sin red, con GSAP y las fuentes incrustados en la composición. Dos renders de la misma versión dan los mismos cuadros. Los cuadros quietos no se vuelven a dibujar.

**Why this priority**: seguridad (principio II) y reproducibilidad (principio III). La auditoría de HyperFrames encontró telemetría, autoactualización, `--no-sandbox` fijo y descargas desde CDN: por eso el renderizador es propio y compatible con su modelo de composición.

**Independent Test**: renderizar dos veces la misma composición y comparar las huellas de los cuadros; revisar que la composición no tiene ninguna referencia de red y que el contenedor corre con `--network none`.

**Acceptance Scenarios**:

1. **Given** la misma versión de la línea de tiempo, **When** se renderiza dos veces, **Then** las huellas decodificadas del video coinciden.
2. **Given** una composición, **When** se inspecciona, **Then** no tiene `http(s)://` y su política de contenido bloquea toda conexión.
3. **Given** una excepción de JavaScript en la composición, **When** se renderiza, **Then** el render falla con un mensaje claro y no se entrega nada a medias.

### Edge Cases

- Palabras muy largas ("desparasitación") que no caben con otras en 42 caracteres: van solas en su línea.
- Habla muy rápida (> 17 cps aunque se estire el bloque): se avisa `SUBTITULO_RAPIDO`; nunca se inventa texto ni se resume.
- Rótulo cuyo ancla quedó dentro de un corte: queda "para revisar" y no se dibuja.
- Dos gráficos protagonistas a la vez: el segundo se retrasa al hold del primero o falla Q7.
- Material 16:9 con subtítulos y rótulo al mismo tiempo: el subtítulo sube por encima del rótulo.
- Personalidad sin motion blur (clínico): no se renderizan subcuadros.
- Texto con signos ¿ ¡ y tildes en mayúsculas: interlineado ≥ 1,1 en caja mixta y `case` activo.

## Requirements *(mandatory)*

### Functional Requirements

**Subtítulos**

- **FR-301**: El sistema DEBE generar subtítulos a partir de las palabras vigentes (tiempo editado), con bloques de ≤ 2 líneas de ≤ 42 caracteres, ≤ 17 cps y 0,83–7 s, con 2 cuadros de separación mínima.
- **FR-302**: Los cortes de bloque y de línea DEBEN preferir la puntuación, las pausas y la posición antes de una conjunción o preposición, y NUNCA terminar una línea en artículo, preposición o conjunción. Se prefiere la forma de pirámide (línea de arriba ≤ línea de abajo).
- **FR-303**: Cada bloque DEBE estar atado a sus palabras, así que se recalcula solo cuando cambian los cortes.
- **FR-304**: Estilos: `frase` (limpio profesional) y `palabra_clave` (2–4 palabras, una resaltada, sin rebote ni emojis).
- **FR-305**: El sistema DEBE exportar el `.srt` del render.

**Gráficos**

- **FR-306**: Tipos de gráfico: `rotulo` (nombre + cargo o credencial), `titulo` (1–2 líneas) y `cifra` (número animado con formato COP y cifras tabulares), atados a una palabra o a un tiempo de origen, con posición en una retícula y un motivo escrito.
- **FR-307**: La animación DEBE salir de los tokens de la personalidad de la marca (5 personalidades de `conocimiento/02` §6), escalada por plataforma (9:16 ×0,8), con tiempos en la rejilla de cuadros.
- **FR-308**: Los holds DEBEN cumplir max(hold de la personalidad, 2 × tiempo de lectura a 13 caracteres/s). La salida dura el 65–85 % de la entrada y acelera.
- **FR-309**: Las tipografías DEBEN venir del perfil de marca con licencia válida, incrustadas en la composición. Nunca la fuente del sistema.
- **FR-310**: Texto en español correcto: NFC, `lang="es"`, mayúsculas por `text-transform` (nunca se pierde una tilde), `font-synthesis: none` y `case` en mayúsculas.

**Chequeos anti-IA**

- **FR-311**: Antes de renderizar, el sistema DEBE revisar la especificación de animación: Q1 (curva y duración dominantes > 50 %), Q2 (curvas fuera de los tokens), Q4 (curva lineal), Q5 (curva por defecto), Q7 (más de un protagonista a la vez), Q8 (simultáneos > máximo de la personalidad), Q9 (hold corto), Q10 (títulos > 13 cps), Q11 (subtítulos > 17 cps o fuera de 0,83–7 s), Q13 (overshoot por encima del techo), Q29 (tiempos fuera de la rejilla), Q30 (azar o bucles infinitos) y Q33 (animación sin motivo).
- **FR-312**: Sobre los cuadros renderizados, el sistema DEBE auditar la ocupación máxima de la personalidad (Q19), el tamaño mínimo de texto (Q12), la zona segura y la carga real de las fuentes.
- **FR-313**: Cualquier chequeo fallido DEBE impedir el render (o marcarlo no entregable) con un mensaje en español y la regla que se rompió.

**Render y composición**

- **FR-314**: Los gráficos DEBEN renderizarse a PNG con alfa en un navegador sin interfaz, dentro de un contenedor sin red, desde una composición autocontenida (GSAP y fuentes incrustados) con una política de contenido que bloquee toda conexión.
- **FR-315**: El render DEBE ser determinista y reutilizar los cuadros idénticos (sin volver a dibujar lo que no cambia).
- **FR-316**: La composición DEBE seguir el contrato de HyperFrames (`data-composition-id`, `data-width`, `data-height`, `data-duration` y `window.__timelines`) para poder cambiar de motor a futuro.
- **FR-317**: La composición sobre el metraje DEBE convertir con matriz Rec.709 y rango tv (color de marca exacto), en 4:4:4 antes de bajar a 4:2:0.
- **FR-318**: Motion blur de 180° por subcuadros en las personalidades que lo usan (cine-épico y social-premium en movimientos) y grano por personalidad aplicado una sola vez sobre el compuesto final.
- **FR-319**: Una excepción de JavaScript o una fuente que no carga DEBE hacer fallar el render.

### Key Entities

- **Subtítulos (ajustes)**: activo, estilo, posición, máximo de caracteres por línea y de líneas.
- **Gráfico**: tipo, textos, ancla, desplazamiento, duración (automática si no se indica), posición en la retícula, motivo, origen y estado.
- **Motion (ajustes)**: personalidad (o la del perfil), grano y motion blur.
- **Especificación de animación**: lista de tweens (elemento, propiedades, inicio, duración, curva, rol y motivo). Es lo que revisan los chequeos.
- **Capa de gráficos**: secuencia de PNG con alfa, del largo del programa, con su plan de cuadros (renderizar, copiar o transparente).

## Success Criteria *(mandatory)*

- **SC-301**: El 100 % de los bloques de subtítulos cumple ≤ 2 líneas, ≤ 42 caracteres y 0,83–7 s. El 0 % de las líneas termina en palabra funcional.
- **SC-302**: Tras un cambio de corte, el 100 % de los bloques coincide con sus palabras (≤ 1 cuadro).
- **SC-303**: Cada chequeo anti-IA falla en su control negativo y los gráficos por defecto de las 5 personalidades pasan todos.
- **SC-304**: Dos renders de la misma versión con gráficos dan huellas decodificadas idénticas.
- **SC-305**: El color de marca en el archivo final queda a ±3 niveles (8 bits) del hex.
- **SC-306**: La composición tiene 0 referencias de red. El render corre con `--network none` y 0 bytes de red.
- **SC-307**: Un minuto de video con subtítulos se renderiza en menos de 3 minutos adicionales gracias a la reutilización de cuadros.

## Assumptions

- Las 5 personalidades y sus tokens son los de `investigacion/conocimiento/02-motion-graphics-anti-ia.md` §6. La tipografía y las zonas seguras son las de `03-tipografia.md` §2.
- "Texto detrás de la persona" necesita segmentación de personas: pasa a la fase 4, junto con la detección de caras del filtro de privacidad (la misma imagen de visión).
- El contraste por cuadro (4,5:1 contra la zona más clara del fondo) y los chequeos de imagen del render (Q16–Q18, Q22, Q27, Q28) llegan con el QA de la fase 4.
- El renderizador es propio (Chromium de Debian + CDP por tubería en Python). HyperFrames CLI no se usa por telemetría, autoactualización, `--no-sandbox` fijo, servidor en todas las interfaces y ~960 dependencias (ADR-0005).

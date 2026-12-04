# Feature Specification: QA automático — legal, imagen, privacidad y revisor independiente

**Feature Branch**: `004-qa-automatico`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 4 — QA automático: checklist legal por nicho (Colombia) que detecta y frena riesgos antes de entregar, chequeos de imagen del render (destellos, cuadros negros o fantasma, contraste del texto sobre el metraje), filtro de privacidad (caras de terceros difuminadas, todo local), texto detrás de la persona con segmentación local, y revisor independiente con contexto limpio antes del máster."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Checklist legal que frena riesgos (Priority: P1)

Antes de entregar, el editor revisa la pieza según el nicho: en salud, la credencial completa del médico (Ley 23/1981 art. 56), las palabras vetadas ("garantizado", "sin dolor", "milagroso"…), la leyenda "los resultados pueden variar", las marcas de medicamentos de fórmula (INVIMA), las condiciones de una promoción (Ley 1480 art. 33) y la mayoría de edad de quien aparece (Ley 1799/2016). En inmobiliario revisa el área privada, el precio en COP y la ubicación de la preventa (Circular SIC 004/2024). Todo dato (precio, m²) necesita su fuente. Lo que la máquina no puede saber (edad, renders rotulados, dron certificado) lo confirma el usuario, y queda registrado. Sin checklist completo no se entrega.

**Why this priority**: un error legal con una clínica cuesta más que cualquier mejora estética (constitución VI).

**Independent Test**: piezas sintéticas que violan cada regla fallan con su código; la pieza correcta pasa solo después de las confirmaciones del usuario.

**Acceptance Scenarios**:

1. **Given** una pieza de clínica cuya voz dice "sin dolor", **When** se verifica, **Then** falla `PALABRAS_VETADAS` con el tiempo exacto y la pieza no es entregable.
2. **Given** un rótulo médico sin universidad o sin registro, **When** se verifica, **Then** falla `CREDENCIAL_INCOMPLETA`.
3. **Given** un precio sin fuente o sin condiciones de la promoción, **When** se verifica, **Then** falla `DATO_SIN_FUENTE` o `PROMOCION_SIN_CONDICIONES`.
4. **Given** una pieza estética sin la confirmación de mayoría de edad, **When** se intenta entregar, **Then** se niega con `CHECKLIST_LEGAL_PENDIENTE` y explica qué confirmar.

---

### User Story 2 - Chequeos de imagen del render (Priority: P1)

Sobre el archivo final, el editor mide: destellos (más de 3 por segundo, WCAG 2.3.1), cuadros negros sueltos, cuadros "fantasma" de un solo cuadro en un corte y el contraste del texto contra el metraje que tiene debajo (4,5:1; 3:1 en texto grande).

**Why this priority**: son los errores técnicos que un espectador ve y que un editor humano nunca entrega.

**Independent Test**: señales sintéticas con destellos, un cuadro negro, un cuadro fantasma y texto sobre fondo claro; cada una falla y la señal limpia pasa.

**Acceptance Scenarios**:

1. **Given** un video con 5 destellos por segundo, **When** se verifica, **Then** falla `DESTELLOS`.
2. **Given** un cuadro negro suelto en medio del programa, **When** se verifica, **Then** falla `CUADRO_NEGRO` con su número de cuadro.
3. **Given** un subtítulo blanco sobre un cielo blanco, **When** se verifica, **Then** falla `CONTRASTE` con la razón medida.

---

### User Story 3 - Privacidad: caras de terceros difuminadas (Priority: P2)

En piezas con datos de salud (y en inmobiliario con personas identificables), el editor detecta las caras en el equipo, las agrupa por persona, propone cuál es el titular con consentimiento y difumina a los demás. El usuario puede marcar a alguien como "con consentimiento". Todo local, en una mini VM sin red.

**Why this priority**: Ley 1581 de 2012 (datos sensibles): un paciente o un tercero reconocible sin autorización es un riesgo legal y ético.

**Independent Test**: video sintético con dos "caras"; se detectan dos pistas; la no principal se difumina y la verificación pasa; sin difuminar, falla `CARA_SIN_CONSENTIMIENTO`.

**Acceptance Scenarios**:

1. **Given** un proyecto de clínica sin detección de caras, **When** se verifica, **Then** el chequeo de privacidad queda pendiente (no entregable).
2. **Given** dos personas y solo una con consentimiento, **When** se difumina la otra y se renderiza, **Then** su cara queda ilegible en cada cuadro donde aparece.

---

### User Story 4 - Texto detrás de la persona (Priority: P3)

En un título marcado "detrás de la persona", la silueta del sujeto tapa el texto, como en los títulos de las marcas premium. La silueta se calcula en el equipo.

**Why this priority**: es un efecto de oficio muy pedido. Mal hecho, se ve barato; bien hecho, se ve caro.

**Independent Test**: sobre un plano sintético con una "persona", el texto queda detrás de la silueta (sus píxeles no aparecen sobre ella) y delante del fondo.

---

### User Story 5 - Revisor independiente con contexto limpio (Priority: P2)

Antes de mostrar un máster, el editor prepara un paquete (hoja de contactos, tiras en cada corte, resumen del QA) y un revisor con contexto limpio lo evalúa y devuelve hallazgos con número de cuadro. El veredicto queda registrado en el render.

**Why this priority**: constitución VII: "antes de mostrar un máster, un revisor independiente con contexto limpio lo evalúa y aporta evidencia con número de frame".

**Independent Test**: se genera el paquete de un render; se registra un veredicto válido; uno sin evidencia de cuadro se rechaza.

### Edge Cases

- Palabra vetada dicha en un contexto negativo ("no te prometemos que sea sin dolor"): la máquina no entiende la negación, así que se marca igual y el usuario la confirma con una nota (la pieza queda "PENDIENTE REVISIÓN LEGAL" si él así lo decide).
- Destellos intencionales (flash de cine ≤ 3/s): pasan; más de 3 por segundo, nunca.
- Fundido a negro deliberado de 12 cuadros o más: no es un cuadro negro suelto.
- Cara que aparece menos de 0,5 s: se incluye igual en la pista (mejor difuminar de más).
- Persona de espaldas o con cara parcial: la detección puede fallar. La confirmación del usuario "no hay terceros identificables" cubre ese caso.

## Requirements *(mandatory)*

**Legal (US1)**

- **FR-401**: El sistema DEBE ejecutar el checklist de `investigacion/conocimiento/04-nichos.md` §5.10 según el nicho del cliente: común, salud-estética o inmobiliario.
- **FR-402**: En salud, DEBE detectar en el texto conservado (palabras vigentes) y en los gráficos las palabras vetadas, las marcas de medicamentos de fórmula y las promociones sin condiciones. Cada hallazgo lleva su tiempo de programa.
- **FR-403**: DEBE exigir en salud un rótulo con credencial (nombre, especialidad, universidad y registro) cuando aparece un profesional, y la leyenda "resultados pueden variar" en estética.
- **FR-404**: Toda cifra DEBE tener su fuente. En preventa inmobiliaria DEBEN aparecer el área privada (m²), el precio en COP y la ubicación.
- **FR-405**: Las confirmaciones humanas (mayoría de edad, antes y después, testimonio pagado, renders rotulados, dron, pantallas y documentos) DEBEN registrarse con fecha y nota, y caducan si cambia la versión de la línea de tiempo.
- **FR-406**: `entregar` DEBE negarse mientras haya fallos o confirmaciones pendientes. Si el usuario acepta un riesgo con nota, la entrega queda marcada "PENDIENTE REVISIÓN LEGAL".

**Imagen (US2)**

- **FR-407**: El sistema DEBE detectar sobre el archivo final los destellos (> 3 en cualquier segundo, en ≥ 25 % del área), los cuadros negros sueltos (< 12 cuadros, fuera del inicio y del final) y los cuadros fantasma (un cuadro que difiere de sus dos vecinos, iguales entre sí).
- **FR-408**: DEBE medir el contraste de cada texto contra el metraje que tiene debajo, en su hold: ≥ 4,5:1 (≥ 3:1 en texto grande).

**Privacidad (US3)**

- **FR-409**: El sistema DEBE detectar caras localmente (modelo con licencia comercial y SHA-256 fijado) sobre cuadros decodificados por nuestro FFmpeg. Nunca se decodifica video con la librería de visión.
- **FR-410**: DEBE agrupar las caras en pistas por persona, proponer como titular la de mayor presencia y difuminar las pistas elegidas en el render.
- **FR-411**: En proyectos con datos de salud, la verificación DEBE fallar si no se ejecutó la detección o si queda una pista sin difuminar y sin consentimiento marcado.

**Texto detrás de la persona (US4)**

- **FR-412**: Un título PUEDE marcarse `detras_de_persona`. La silueta se calcula localmente (MODNet, Apache-2.0) y la persona se compone por encima del texto.

**Revisor (US5)**

- **FR-413**: El sistema DEBE generar un paquete de revisión (hoja de contactos cada N segundos, tiras de 5 cuadros en cada corte, resumen del QA y verificación) y definir un subagente revisor de solo lectura.
- **FR-414**: El veredicto del revisor DEBE registrarse con hallazgos que citan número de cuadro. Un veredicto sin evidencia se rechaza.

## Success Criteria *(mandatory)*

- **SC-401**: Cada regla legal falla en su control negativo y la pieza correcta pasa tras las confirmaciones.
- **SC-402**: 100 % de detección de destellos, cuadros negros y fantasma en las señales sintéticas, sin falsos positivos en la señal limpia.
- **SC-403**: Las caras sintéticas se detectan (≥ 95 % de los cuadros muestreados) y la difuminada queda ilegible: su varianza de detalle cae al menos un 80 %.
- **SC-404**: El texto detrás de la persona no deja píxeles del texto sobre la silueta (≤ 2 %).
- **SC-405**: Todo en local: 0 bytes de red y modelos verificados por SHA-256.

## Assumptions

- Las reglas legales son las de `conocimiento/04` §5 y **no reemplazan a un abogado** (constitución VI). La validación con abogado sigue pendiente, de una sola vez.
- La detección de pantallas e historias clínicas queda como confirmación humana. Una detección automática fiable necesitaría OCR, y se evaluará con el material real.
- Caras: YuNet (OpenCV, MIT). Silueta: MODNet (Apache-2.0), convertido a ONNX por Xenova en Hugging Face. Ambos con revisión y SHA-256 fijados.

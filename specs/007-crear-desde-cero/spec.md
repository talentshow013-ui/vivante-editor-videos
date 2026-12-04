# Feature Specification: Crear desde cero — voz local en español latino y explicativos

**Feature Branch**: `007-crear-desde-cero`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 7 — Crear desde cero: voz local en español latino (sin APIs de pago ni nube), explicativos con motion graphics sobre un lienzo de marca, y B-roll con licencia. Declarando siempre lo sintético."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Narración con voz local en español latino (Priority: P1)

El usuario pasa un guion (o el agente lo escribe con él a partir del brief). El editor genera la narración con una voz en español latino **en el equipo, sin red**. Las respiraciones entre frases dependen del estilo y hay marca de agua inaudible (Perth) que la identifica como sintética. La narración queda como un medio del proyecto, marcado «sintético».

**Why this priority**: sin voz no hay explicativo; las APIs de pago están descartadas (clínicas y costo).

**Independent Test**: generar dos frases y comprobar: WAV a 48 kHz, voz presente (no silencio), pausa entre frases dentro del rango del estilo, ninguna conexión de red y el medio marcado como sintético.

**Acceptance Scenarios**:

1. **Given** un guion de 3 frases, **When** se genera con estilo `sereno`, **Then** hay 3 tramos de voz con pausas de 0,45–0,7 s entre ellos y el medio queda con `sintetico: true` y el modelo y la semilla registrados.
2. **Given** una voz de referencia de una persona, **When** no hay consentimiento registrado para clonarla, **Then** se niega (`VOZ_SIN_CONSENTIMIENTO`).
3. **Given** el mismo guion y la misma semilla, **When** se genera dos veces, **Then** el audio es idéntico (reproducible).

---

### User Story 2 - Explicativo sobre un lienzo de marca (Priority: P1)

Sin grabación: el editor arma un **lienzo** (fondo con el color de la marca, degradado muy sutil y grano, nunca un fondo plano de IA) con la narración, lo importa con la ingesta segura, lo transcribe y crea la línea de tiempo. A partir de ahí funcionan los subtítulos, rótulos, títulos, cifras, B-roll con licencia, música y las puertas, como en cualquier proyecto.

**Independent Test**: `evp crear explicativo` desde un guion produce un proyecto con la línea de tiempo lista; el render máster con subtítulos y un título pasa la verificación.

---

### User Story 3 - Lo sintético siempre declarado (Priority: P1)

Si el video tiene voz sintética, el checklist legal pide confirmar que se declarará como contenido generado con IA según la plataforma (`conocimiento/04` §5.8). La constancia de entrega registra qué es sintético.

**Independent Test**: un proyecto con narración sintética queda con el ítem humano `contenido_sintetico_declarado` pendiente hasta que el usuario lo confirme.

### Edge Cases

- Guion con cifras COP o siglas: se normalizan para leerlas bien («$1.850.000» → «un millón ochocientos cincuenta mil pesos») antes de generar.
- Frases de más de 300 caracteres: se parten en la coma más cercana.
- Voz generada con ruido o cortada: se detecta (energía, duración frente al texto) y esa frase se regenera con otra semilla (máx. 3 intentos) o se avisa.
- Nicho de salud: la voz sintética **no** puede hacerse pasar por un profesional real (sin clonación del médico salvo consentimiento).

## Requirements *(mandatory)*

- **FR-701**: La voz DEBE generarse en local, en una mini VM sin red, con pesos de licencia comercial verificados por SHA-256 y cargados solo desde safetensors (sin pickles, salvo la voz base, que se carga con `weights_only`).
- **FR-702**: Toda voz generada DEBE llevar la marca de agua Perth y quedar marcada como sintética en el proyecto (modelo, versión, semilla, voz).
- **FR-703**: Clonar una voz DEBE exigir un consentimiento registrado de esa persona. En esta versión la clonación está **bloqueada** (`CLONACION_NO_DISPONIBLE`, ADR-0006): solo hay voz base.
- **FR-704**: El guion DEBE normalizarse para el habla: cifras COP, porcentajes, siglas comunes y horas.
- **FR-705**: Las pausas entre frases DEBEN seguir el estilo (`sereno` 0,45–0,7 s, `natural` 0,3–0,45 s, `energico` 0,18–0,3 s).
- **FR-706**: `evp crear explicativo` DEBE producir el lienzo (color de marca + degradado sutil + grano), importarlo con la ingesta segura, transcribirlo y crear la línea de tiempo.
- **FR-707**: El checklist legal DEBE pedir `contenido_sintetico_declarado` cuando haya medios sintéticos.
- **FR-708**: Cada frase generada DEBE pasar un control de calidad (sin silencio, sin recorte, duración razonable para su texto) y regenerarse si falla.

## Success Criteria *(mandatory)*

- **SC-701**: 0 bytes de red durante la generación de voz.
- **SC-702**: Misma entrada y misma semilla → mismo audio (hash igual).
- **SC-703**: El explicativo de prueba pasa la verificación completa (loudness, sincronía, subtítulos, contraste, legal).
- **SC-704**: Whisper transcribe la narración generada con WER ≤ 15 % frente al guion (que se entienda).

## Assumptions

- **Modelo:** Chatterbox Multilingual (Resemble AI, MIT, 26,6k★), con el ajuste fino `es-mx-latam` (MIT). No hay un modelo específicamente colombiano; el latino neutro es el más cercano.
- **Por qué PyTorch en CPU dentro de la mini VM y no MLX en el Mac:** MLX necesita Metal, que no existe dentro de la VM Linux; correrlo en el host rompería el aislamiento (principio II). Queda en un ADR.
- La voz base es la del modelo (`conds.pt`, MIT). Una voz de persona real solo con su consentimiento.
- No se genera video con IA (sin GPU y sin pesos con licencia comercial adecuada). El B-roll es del cliente o de stock con licencia registrada.

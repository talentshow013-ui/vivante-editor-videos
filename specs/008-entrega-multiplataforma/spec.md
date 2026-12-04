# Feature Specification: Entrega multiplataforma y exportación a editores profesionales

**Feature Branch**: `008-entrega-multiplataforma`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 8 — Entrega multiplataforma (Reels, TikTok, Shorts, YouTube, WhatsApp ≤ 16 MB) desde el máster verificado, y exportación de la línea de tiempo a Premiere, DaVinci Resolve y Final Cut (OTIO, FCPXML y EDL) escrita sin dependencias nuevas, para que un editor humano pueda seguir el trabajo."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Un archivo listo para cada plataforma (Priority: P1)

Del máster ya verificado (y con las cuatro puertas), el editor saca una versión por plataforma, cada una con el códec, la tasa de bits, el tamaño máximo y el límite de duración que pide esa plataforma. Para WhatsApp el archivo queda por debajo de 16 MB. Cada versión se comprueba (dimensiones, fps, códec, peso, loudness y duración) y se nombra de forma clara. Nada sale a Drive sin `--confirmo`.

**Why this priority**: el usuario publica el mismo video en 3–5 lugares; hacerlo a mano es donde se cuelan errores (archivo pesado, audio bajo, formato equivocado).

**Independent Test**: exportar un máster 9:16 a reels, tiktok, shorts y whatsapp; cada archivo cumple su perfil y el de WhatsApp pesa ≤ 16 MB; pedir youtube (16:9) desde un máster vertical avisa que hace falta el render horizontal.

**Acceptance Scenarios**:

1. **Given** un máster 9:16 de 45 s verificado, **When** se exporta a `whatsapp`, **Then** el archivo pesa ≤ 16 MB y conserva el loudness del máster (±1 LU).
2. **Given** un máster sin las cuatro puertas vigentes, **When** se exporta, **Then** se niega (`PUERTAS_PENDIENTES`).
3. **Given** un máster de 4 min, **When** se exporta a `shorts`, **Then** avisa que supera la duración de la plataforma.

---

### User Story 2 - Seguir la edición en Premiere, DaVinci o Final Cut (Priority: P1)

El editor exporta la línea de tiempo tal como quedó (cortes con sus bordes de audio y video, J/L, B-roll en V2, música en A2, subtítulos como `.srt` y los gráficos como marcadores con su texto) en tres formatos: **OTIO** (OpenTimelineIO), **FCPXML** (Final Cut y DaVinci) y **EDL CMX3600** (Premiere y DaVinci). Los medios apuntan a los originales, que el editor ya tiene en Drive.

**Why this priority**: el oficio humano sigue siendo el estándar; el agente hace el 80 % y un editor puede afinar el 20 % en su NLE.

**Independent Test**: exportar una línea de tiempo con cortes, un J/L y un B-roll; comprobar que la suma de duraciones da el programa exacto (en cuadros), que el XML está bien formado y que la EDL cumple el formato CMX3600.

### Edge Cases

- Rutas con tildes, eñes y espacios: se codifican como URL en OTIO y FCPXML y se anotan en la EDL.
- 29,97 fps: timecode non-drop, con la nota en la EDL; FCPXML usa la base racional exacta (`1001/30000s`).
- Material sintético (fase 7): la exportación lo marca en las notas.

## Requirements *(mandatory)*

- **FR-801**: Perfiles de plataforma (reels, tiktok, shorts, youtube, whatsapp) con aspecto, resolución máxima, fps, códec, tasa de bits, tamaño máximo y duración máxima.
- **FR-802**: La exportación a plataformas DEBE partir de un máster verificado y con las cuatro puertas vigentes; nunca vuelve a mezclar el audio (conserva el loudness del máster).
- **FR-803**: WhatsApp DEBE quedar ≤ 16 MB, con la tasa de bits calculada por duración (dos pasadas). Si ni a la calidad mínima entra, se avisa.
- **FR-804**: Cada archivo exportado se verifica (códec, dimensiones, fps, peso, duración, loudness y etiquetas bt709) y queda con su huella SHA-256.
- **FR-805**: `entregar` DEBE poder llevar también las versiones por plataforma, solo con `--confirmo`.
- **FR-806**: Exportación de la línea de tiempo a OTIO, FCPXML y EDL sin dependencias nuevas, exacta al cuadro (y al sample en audio en OTIO y FCPXML).
- **FR-807**: Los gráficos y subtítulos viajan como marcadores con texto y `.srt`; el B-roll en V2 y la música en A2.

## Success Criteria *(mandatory)*

- **SC-801**: El archivo de WhatsApp de un máster de 45 s pesa ≤ 16 MB en el 100 % de los casos.
- **SC-802**: La suma de los eventos exportados coincide con la duración del programa (±0 cuadros).
- **SC-803**: El FCPXML y el OTIO se leen sin errores (XML bien formado, JSON válido, esquema OTIO mínimo).

## Assumptions

- Los límites de las plataformas cambian: se tratan como avisos, no como errores (salvo WhatsApp, cuyo peso se cumple por construcción).
- Sin auto-editor (licencia pendiente del usuario) y sin la librería OTIO (menos de 5.000★, ASWF): los formatos se escriben a mano siguiendo sus especificaciones públicas.

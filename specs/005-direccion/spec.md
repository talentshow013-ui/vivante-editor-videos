# Feature Specification: Dirección — brief, storyboard, puertas de aprobación, referencias y lecciones

**Feature Branch**: `005-direccion`

**Created**: 2026-09-28

**Status**: Draft

**Input**: User description: "Fase 5 — Dirección: entrevista de brief con lo inferido marcado 'pendiente de confirmar', storyboard con beats al segundo, las cuatro puertas de aprobación de la constitución (brief → storyboard → primer corte → máster) que el agente nunca salta, perfil y estilo de grabación por empresa alimentado por videos de referencia analizados en local, y un registro de lecciones aprendidas que el agente consulta antes de producir."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Brief del video con lo inferido a la vista (Priority: P1)

El agente entrevista al usuario y guarda un brief estructurado: objetivo, nicho, plataformas y formatos, duración, público, mensaje clave, llamada a la acción, personalidad de marca, beats con tiempos al segundo, material disponible y restricciones. Lo que el agente dedujo sin que se lo dijeran queda marcado «pendiente de confirmar». El usuario aprueba el brief (puerta 1).

**Why this priority**: sin brief, el editor adivina; la constitución exige la puerta 1 antes de producir.

**Independent Test**: guardar un brief incompleto (falla con los campos faltantes), uno con inferencias (queda con pendientes) y aprobarlo solo cuando no quedan pendientes.

**Acceptance Scenarios**:

1. **Given** un brief sin duración ni plataforma, **When** se guarda, **Then** se rechaza con la lista de campos que faltan, en español.
2. **Given** un brief con campos inferidos, **When** se intenta aprobar, **Then** se niega hasta que el usuario confirme cada inferencia.
3. **Given** un brief aprobado que después cambia, **When** se consulta la puerta, **Then** la aprobación ya no vale (está atada a la huella del brief).

---

### User Story 2 - Storyboard con beats al segundo (Priority: P1)

A partir del brief aprobado, el agente arma el storyboard: bloques con tiempos, qué se ve (tomas o B-roll), qué se dice, qué gráfico aparece (y por qué), la intención de la música y los puntos legales. Hay una página local para verlo con miniaturas de las tomas. El usuario lo aprueba (puerta 2).

**Why this priority**: el storyboard evita rehacer el corte; es la puerta 2.

**Independent Test**: generar el esqueleto desde el brief; validar que los bloques no se solapan y cubren la duración; aprobar.

---

### User Story 3 - Las cuatro puertas y el resumen de decisiones (Priority: P1)

El proyecto registra cuatro puertas (brief, storyboard, primer corte y máster), cada una aprobada por el usuario con fecha y atada a lo que aprobó. `entregar` exige las cuatro. En cada puerta el agente muestra «lo que pediste / lo que decidí yo».

**Why this priority**: constitución VII: «el agente se detiene en cada una; el silencio no es aprobación».

**Independent Test**: intentar entregar con puertas faltantes (falla indicando cuál) y con todas (pasa).

---

### User Story 4 - Estilo de la empresa aprendido de sus videos de referencia (Priority: P2)

El usuario deja videos de referencia en la carpeta del cliente. El editor los analiza en el equipo (ritmo de corte, duración media de plano, variación, loudness, formato, color general) y los guarda en el perfil. La propuesta de corte y el motion usan ese estilo (por ejemplo, sugiere el estilo «redes» si la marca corta cada 1,5 s).

**Why this priority**: es el puente con el material real de la empresa, que llega al final por Drive.

**Independent Test**: analizar un video sintético de cortes conocidos y comprobar ASL, número de cortes y la sugerencia de estilo.

---

### User Story 5 - Lecciones aprendidas (Priority: P3)

Cada corrección importante se registra como lección (síntoma, causa, solución), por cliente o global. El agente las consulta antes de producir y las muestra cuando aplican.

**Independent Test**: registrar lecciones, listarlas por cliente y rechazar lecciones sin causa o con datos personales evidentes.

### Edge Cases

- Brief en otra moneda o país: se acepta, pero se marca como fuera de la jurisdicción principal (Colombia) y se avisa.
- Duración final lejos de la del brief (± 10 %): se avisa en la verificación.
- Referencia sin cortes detectables (plano secuencia): ASL = duración total, y se sugiere «premium».
- Lección con un correo o un número de documento: se rechaza (no se guardan datos personales).

## Requirements *(mandatory)*

- **FR-501**: El sistema DEBE validar el brief contra un esquema (objetivo, nicho, plataformas, formatos, duración objetivo, público, mensaje clave, CTA, beats y restricciones), con cada campo marcado `confirmado` o `inferido`.
- **FR-502**: La puerta 1 (brief) DEBE negarse mientras haya campos inferidos sin confirmar.
- **FR-503**: El storyboard DEBE tener bloques ordenados, sin solapes y que cubran la duración objetivo (± 10 %), cada uno con imagen, audio, gráfico (con motivo) y notas legales.
- **FR-504**: Cada puerta DEBE registrar el aprobador (siempre el usuario), la fecha y la huella de lo aprobado. Un cambio posterior invalida la aprobación.
- **FR-505**: `entregar` DEBE exigir las cuatro puertas vigentes. La del máster debe ser del render que se entrega.
- **FR-506**: Cada puerta DEBE producir el resumen «lo que pediste / lo que decidí yo».
- **FR-507**: El sistema DEBE analizar localmente los videos de referencia del cliente (en la mini VM y sin red): cortes, ASL, CV de duraciones, cortes por minuto, loudness integrado, formato y color medio. El resultado se guarda en el perfil, con una sugerencia de estilo.
- **FR-508**: Las lecciones DEBEN tener síntoma, causa y solución; pueden ser por cliente o globales; y se rechazan si contienen correos, teléfonos o números de documento.
- **FR-509**: La verificación DEBE avisar si la duración final se aleja más de un 10 % del brief.

## Success Criteria *(mandatory)*

- **SC-501**: El 100 % de los intentos de entregar sin las cuatro puertas vigentes se rechaza e indica cuál falta.
- **SC-502**: En una referencia sintética con cortes conocidos, los cortes detectados coinciden ±1 y el ASL queda a ±10 %.
- **SC-503**: Ninguna aprobación queda vigente después de cambiar lo aprobado.

## Assumptions

- La entrevista la conduce el agente en el chat. La CLI valida y guarda; no sustituye la conversación.
- Las plantillas de storyboard por nicho (beat sheets de `conocimiento/04`) llegan en la fase 6. Aquí el esqueleto sale de los beats del brief.
- Los videos de referencia se toman de `02-referencias` del cliente y pasan por la ingesta segura de la fase 1: huella, sin tocar el original y proxy.

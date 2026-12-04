# Implementation Plan: Dirección — brief, storyboard, puertas, referencias y lecciones

**Branch**: `005-direccion` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

El agente deja de «adivinar» y trabaja como un director:

1. **Brief** (`direccion/brief.py`): cada campo lleva `valor`, `estado` (`confirmado` | `inferido`) y `origen` (`usuario` | `agente`). Lo inferido queda a la vista hasta que el usuario lo confirma.
2. **Storyboard** (`direccion/storyboard.py`): bloques al segundo que salen de los beats del brief, con imagen, audio, gráfico (con motivo) y notas legales. Página local estática con miniaturas de las tomas.
3. **Cuatro puertas** (`direccion/puertas.py`): `brief → storyboard → primer_corte → master`, en cadena. Cada aprobación queda atada a la huella de lo aprobado y a la nota del usuario. `entregar` exige las cuatro vigentes.
4. **Referencias** (`direccion/referencias.py`): análisis local de los videos de `02-referencias` (cortes, ASL, CV, cortes por minuto, loudness, formato y color medio) → estilo sugerido para la propuesta de corte.
5. **Lecciones** (`direccion/lecciones.py`): síntoma, causa y solución, por cliente o globales, sin datos personales.

Arreglos que salieron de la suite al cerrar la fase 4 (se hacen al inicio de esta fase):

- Propuesta junto a cortes del usuario: ya no deja islas de 3–7 cuadros (las palabras que el usuario quitó cuentan como quitadas y los rangos nuevos se pegan a su corte).
- **Velo de contraste adaptativo** (`graficos/velo.py`): mide el fondo real detrás de cada texto y pone un velo suave SOLO donde hace falta (FR-408). Opción `evp motion --velo no`. Línea de tiempo 1.4.0.

## Technical Context

- **Sin dependencias nuevas** (ni en el host ni en las imágenes). El análisis de referencias usa `evp-media` (FFmpeg 9.0.2, `--network none`) y numpy en el host.
- Los videos de referencia se leen **en solo lectura** desde Drive (se comprueba que no estén «solo en línea») y se identifican por SHA-256. El análisis se cachea por huella.
- Almacenamiento:
  - por proyecto, en `<proyecto>/direccion/`: `brief.json`, `storyboard.json`, `puertas.json` y `storyboard.html`;
  - por cliente: `<cliente>/estilo_referencias.json` y `<cliente>/lecciones.json`;
  - global: `EVP_HOME/lecciones.json`.

## Constitution Check

| Principio | Cumplimiento |
|---|---|
| I | El estilo de la empresa (ASL, ritmo) alimenta la propuesta; el velo solo aparece donde el texto no se lee y entra y sale con el texto |
| II | Todo local; referencias en solo lectura y sin red; lecciones sin correos, teléfonos ni documentos; la página del storyboard sin red (CSP por hash, sin scripts) |
| III | Brief, storyboard y puertas viven en archivos del proyecto con huellas; la línea de tiempo sigue siendo la fuente de verdad del corte |
| IV | Beats al segundo, estilo de corte medido de las referencias, «lo que pediste / lo que decidí yo» en cada puerta |
| V | Brief en español; moneda y país distintos de COP/Colombia se aceptan con aviso |
| VI | El storyboard lleva las notas legales por bloque; la entrega sigue exigiendo el checklist legal |
| VII | Cuatro puertas en cadena, aprobadas SOLO por el usuario con su nota; un cambio invalida la aprobación; el silencio no aprueba |

## Complexity Tracking

| Decisión | Por qué |
|---|---|
| Puertas en cadena (cada una exige la anterior vigente) | Si cambia el brief, el storyboard y el corte aprobados sobre él ya no valen |
| Huella del primer corte = clips + cortes aprobados + inserciones | Cambiar gráficos o mezcla no invalida el corte; cambiar el corte sí |
| Detección de cortes propia (diferencia de luminancia + histograma sobre cuadros de 64×36) | Determinista y comprobable con cortes conocidos (SC-502); sin dependencias |
| Aprobación con `--nota` obligatoria | Deja la constancia literal de lo que dijo el usuario; el agente no aprueba en silencio |

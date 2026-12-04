# Checklist de requisitos — Fase 5

| Requisito | Dónde se cumple | Prueba |
|---|---|---|
| FR-501 brief con esquema y `confirmado`/`inferido` | `direccion/brief.py` | `test_brief` (faltantes en español, campos desconocidos, bidi) |
| FR-502 puerta 1 se niega con inferidos | `puertas.aprobar` (`BRIEF_CON_INFERIDOS`) | `test_puertas` |
| FR-503 storyboard ordenado, sin solapes ni huecos, ±10 %, gráfico con motivo | `direccion/storyboard.py` | `test_storyboard` (5 controles negativos) |
| FR-504 aprobador, fecha y huella; un cambio invalida | `direccion/puertas.py` (cadena) | `test_puertas` (SC-503) |
| FR-505 `entregar` exige las cuatro, con el máster del render que se entrega | `informe.entregar` (`PUERTAS_PENDIENTES`) | `test_verificacion`, `test_revisor`, `test_puertas` |
| FR-506 «lo que pediste / lo que decidí yo» en cada puerta | `brief.decisiones`, `storyboard.decisiones`, propuesta y `_decisiones_master` | `test_brief`, `test_puertas` |
| FR-507 referencias locales → perfil + estilo sugerido | `direccion/referencias.py` | `test_referencias`, `test_fase5` (SC-502) |
| FR-508 lecciones sin datos personales | `direccion/lecciones.py` | `test_lecciones` (6 controles negativos + 4 falsos positivos) |
| FR-509 aviso si la duración se aleja >10 % del brief | chequeo informativo `duracion_brief` | `test_chequeos` |
| SC-501 100 % de entregas sin puertas rechazadas, diciendo cuál | `puertas.faltantes` | `test_verificacion` |
| SC-502 cortes ±1 y ASL ±10 % | detección con compensación de movimiento | `test_fase5`, `test_referencias` |
| SC-503 ninguna aprobación vigente tras un cambio | huellas + cadena | `test_puertas` |

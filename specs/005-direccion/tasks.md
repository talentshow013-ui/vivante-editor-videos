# Tasks: Dirección

Pruebas primero, con controles negativos. `[X]` = hecha y probada (2026-09-28).

## Arreglos al cerrar la fase 4

- [X] T500a Propuesta junto a cortes del usuario sin islas (`propuesta._pegar`, `edicion._restar_aprobados`) + pruebas de regresión
- [X] T500b Velo de contraste adaptativo (`graficos/velo.py`, composición, plan de cuadros, render) + `tests/unit/test_velo.py`; `Motion.velo_contraste`, esquema 1.4.0 y contrato
- [X] T500c Pruebas de fases 2 y 3 al día con las puertas de la fase 4 (caras buscadas y leyenda de estética)

## Fase 5

- [X] T501 `direccion/brief.py` (modelo de campos, validación en español, avisos de jurisdicción, huella, confirmar) + `tests/unit/test_brief.py`
- [X] T502 `direccion/storyboard.py` (esqueleto desde beats, validación, página estática con miniaturas) + `tests/unit/test_storyboard.py`
- [X] T503 `direccion/puertas.py` (cadena de cuatro puertas, huellas, «lo que pediste / lo que decidí yo») + `tests/unit/test_puertas.py`
- [X] T504 Puerta `PUERTAS_PENDIENTES` en `entregar` + pruebas de integración al día (verificación y revisor)
- [X] T505 Chequeo informativo `duracion_brief` en la verificación
- [X] T506 `direccion/referencias.py` (detección de cortes pura + análisis en evp-media + estilo sugerido) + `tests/unit/test_referencias.py`
- [X] T507 Fixture `--solo fase5` (referencia con cortes conocidos) + `tests/integration/test_fase5.py` (SC-502)
- [X] T508 `editar proponer` con estilo sugerido por las referencias
- [X] T509 `direccion/lecciones.py` (rechazo de datos personales) + `tests/unit/test_lecciones.py`
- [X] T510 CLI (`brief`, `storyboard`, `puerta`, `referencias`, `leccion`), skill, quickstart y memoria

## Hallazgos durante la fase (corregidos)

- [X] T511 `detras.reconstruir` pedía N cuadros y devolvía menos: cada pieza de 1 cuadro quedaba con duración 0 y la salida CFR descartaba duplicados. Ahora hay `split` por entrada, `setpts=N/FR/TB` tras el concat, `-fps_mode passthrough` y un control estricto del número de cuadros (`PROGRAMA_FALLIDO`).
- [X] T512 El render principal se retemporiza en secuencia tras el concat de video: una pieza de 1 cuadro ya no puede desfasar audio y video.
- [X] T513 Forma del velo de motion designer: degradado desde el borde (abajo o arriba) u óvalo suave al centro, con curva suavizada. Verificado a ojo sobre barras de color: los 10 textos pasan el contraste.

# Research — Fase 4

## R401 — Legal
Se implementó `conocimiento/04` §5.10 tal cual. En la voz se busca con ventanas de 5 palabras vigentes (en tiempo de programa); en los gráficos, en su texto completo. Las comparaciones van sin tildes y conservan la ñ.

- **Falla**: palabras vetadas, marcas de medicamentos, credencial incompleta, promoción sin condiciones, cifra sin fuente, preventa incompleta y ausencia de la leyenda de resultados en estética.
- **Pendiente**: superlativos (necesitan sustento) y las confirmaciones humanas.

Una confirmación caduca si cambian los medios o los textos de los gráficos (huella del contenido). **No es asesoría legal.**

## R402 — Imagen
- **Destellos**: aproximación a WCAG 2.3.1 sobre luminancia relativa de cuadros de 64×36. Cuenta cambios opuestos ≥ 0,1 con el estado oscuro < 0,8 en ≥ 25 % del área; falla con > 3 por segundo.
- **Cuadros negros sueltos**: tramos negros de menos de 12 cuadros, fuera de los márgenes de 0,5 s del inicio y del final.
- **Cuadros fantasma**: diferencia > 0,08 con los dos vecinos mientras estos se parecen (< 0,025).
- **Contraste**: p90 de luminancia en un anillo de 20–48 px alrededor de la caja del texto frente al color del texto. Umbral 4,5:1 (títulos y cifras 3:1).
- **Tramos muy cortos**: piezas del plano principal de menos de 4 cuadros.

## R403 — Privacidad
- **Detección**: YuNet sobre el proxy a 4 cuadros por segundo con el lado largo a 640 px.
- **Pistas**: IoU ≥ 0,25; una pista se pierde tras 1 s sin coincidencia.
- **Titular propuesto**: la pista con mayor presencia × área.
- **Render**: caja de tamaño fijo por pista (máximo + 30 % de margen) que se mueve con `sendcmd` a la posición interpolada de cada cuadro de programa, tanto en el plano principal como en los B-roll. `boxblur` fuerte con máscara ovalada suave (`geq`).
- **Prueba**: caras dibujadas, ninguna persona real. YuNet las detecta con confianza de 0,89 y MODNet las segmenta.

## R404 — Texto detrás de la persona
MODNet se aplica a los cuadros del programa reconstruidos, de 640 px de ancho. En el render, la persona es el cuadro base con esa silueta como alfa. Orden de las capas: base → gráficos → título «detrás» → persona → subtítulos.

## R405 — Revisor independiente
- **Paquete**: hoja de contactos de hasta 24 cuadros, tiras de 5 cuadros en cada transición de audio (hasta 40) e índice con los números de cuadro y el resumen del QA, sin texto de la transcripción.
- **Subagente de solo lectura** (`tools: Read`).
- **Veredicto**: validado con esquema estricto. «Corregir» exige hallazgos, y cada cuadro debe existir.

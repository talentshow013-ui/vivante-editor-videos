# Research — Fase 5 (Dirección)

## R501 · Campos del brief

- **Decisión:** cada campo es `{valor, estado, origen}`.
  - Obligatorios: objetivo, nicho, plataformas, formatos, duración objetivo, público, mensaje clave, CTA y beats.
  - Opcionales: personalidad, material disponible, restricciones, moneda (COP) y país (CO).
- **Por qué:** `conocimiento/04` (beat sheets por nicho) y la constitución VII exigen que las decisiones implícitas queden visibles. Con `origen` se arma «lo que pediste / lo que decidí yo» sin reconstruir la charla.
- **Alternativa descartada:** un solo texto libre. No se puede validar ni comparar por huella.

## R502 · Validez de las puertas

- **Decisión:** huella SHA-256 del JSON canónico (claves ordenadas, sin fechas) de lo aprobado:
  - **brief:** el brief;
  - **storyboard:** el storyboard, más la puerta del brief vigente;
  - **primer corte:** clips, cortes aprobados (bordes de audio y video, split) e inserciones de B-roll de la versión renderizada; además, el storyboard vigente;
  - **máster:** el render (id y SHA-256 del archivo verificado) y el primer corte vigente para su versión.
- **Por qué:** SC-503 exige que ningún cambio posterior deje una aprobación vigente. Con la cadena, un brief nuevo invalida todo lo que se aprobó encima.

## R503 · Detección de cortes en referencias

- **Método:**
  1. FFmpeg (evp-media, sin red) entrega los cuadros en RGB24 a 64×36 al fps de origen.
  2. Por cuadro se calcula la diferencia media absoluta de luminancia con el anterior (`d`) y la distancia del histograma de luminancia (16 bins, `h`).
  3. Hay corte cuando `max(d/0,08, h/0,35) ≥ 1`, es el máximo local en ±2 cuadros y supera 3× la mediana de su entorno (±15 cuadros).
  4. Entre dos cortes hay al menos 4 cuadros.
- **Métricas:** planos, ASL (duración/planos), CV de la duración de los planos, cortes por minuto, loudness integrado (ebur128), formato (9:16, 16:9, 4:5 o 1:1 por la relación de aspecto con la rotación aplicada) y color medio (hex, brillo y saturación).
- **Estilo sugerido** (`conocimiento/01` §ritmo): ASL < 2,2 s → `redes`; de 2,2 a 4,5 s → `youtube`; > 4,5 s o sin cortes → `premium`. Con varias referencias se usa la mediana de los ASL.
- **Por qué:** los fundidos largos no disparan el umbral (la diferencia por cuadro es baja), y un destello de un solo cuadro no cuenta dos cortes gracias a la separación mínima.

## R504 · Datos personales en las lecciones

- **Se rechazan:**
  - correos;
  - teléfonos (`+57`, celulares colombianos `3xx xxx xxxx` y secuencias de 7 o más dígitos);
  - documentos (CC/TI/CE/NIT seguidos de número, o 6–10 dígitos seguidos);
  - URLs con parámetros.
- **Por qué:** constitución II. Las lecciones se leen en cada sesión y no deben arrastrar datos de clientes.

## R505 · Velo de contraste

- **Medida:** el anillo de 20–48 px alrededor de cada caja de texto sobre los cuadros reconstruidos del programa, sin gráficos, a 480 px. Se toman una muestra por subtítulo y tres por cada otro elemento, y vale el peor caso.
- **Opacidad:** la mínima, en pasos de 0,05 y hasta 0,8, que lleva el texto a mínimo WCAG × 1,25.
- **Forma** (lo que haría un motion designer):
  - texto abajo (centro de la caja por debajo del 62 % del alto): degradado a lo ancho desde el borde inferior;
  - texto arriba (por encima del 30 %): desde el borde superior;
  - texto al centro: óvalo (`radial-gradient`), como una viñeta.
- **Detalle de la forma:** el degradado mide 240 px × la escala y sigue una curva suavizada (0 → 0,08 → 0,3 → 0,7 → 1), así que no deja banda ni borde duro. El anillo de medida siempre queda a opacidad plena (hay prueba).
- **Primera versión descartada:** rectángulo con `blur(16px)`. Se veía como una caja oscura y se cortaba en el borde del cuadro.
- **Rachas de subtítulos:** los bloques separados por menos de 1,5 s comparten un velo. Así no se prende y apaga entre frases.
- **Por qué:** un texto claro sobre un fondo claro no se lee. Oscurecer todo el cuadro o poner cajas duras se ve barato, y el QA de la fase 4 ya exige 4,5:1.
- **Error encontrado al probarlo a ojo:** solo se medían 2 de 10 textos. Los cuadros de 1 cuadro de duración se perdían en el concat de FFmpeg (ver T511 y T512).

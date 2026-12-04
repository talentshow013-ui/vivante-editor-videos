# Vivante Medicina Estética · ficha del cliente (única verdad · al 1-dic-2026)

## 1. Quién es y qué vende
- Clínica de medicina estética regenerativa en Barranquilla (Riomar). Instagram @vivantemedicinaestetica.
- Lema: «Sin cirugías. ¡Regeneramos, no rellenamos!».
- Vende UltraHifu, láseres, radiofrecuencia, criolipólisis y depilación láser 3D.
- Cliente desde el 1-dic. Juan: «quiero ayudarle mucho a esa empresa, que rompa los estándares».

## 2. Video base aprobado
- **`VIVANTE_Ultrahifu_v4.mp4` APROBADO** (Juan, 1-dic noche: «este video me gustó demasiado, como le diste los toques»). Código: `motion_kit/biblioteca/vivante-hifu/` (piezas, prep, sonido). Receta completa: skill `reel-impacto`.
- **Al activar** («vamos a editar un video de estética Vivante»), se cargan:
  - esta ficha;
  - las piezas de cámara propias (`herramientas/motion_kit/componentes/recetas_camara.js`) y los sonidos por papel CC0 (`MATERIAL/5_RECURSOS/efectos_sonido/roles/`, mismos nombres que usa `sonido.py`);
  - **la biblia de sus refs: `~/EditorVideosPro/herramientas/motion_kit/biblioteca/estudio_vivante/BIBLIA_VIVANTE.md`** (subtítulos de la Dra. Evelyn en 3 capas, 14 piezas de motion con su receta, cámara y lo que no se copia).

## 3. Colores y letra
- **Colores: BORGOÑA + BLANCO** (Juan, 1-dic: «el borgoña y blanco es de Vivante»; el magenta fue una confusión, NO va).
  - **Borgoña OFICIAL #6C1627**, medido en SU insignia «30 % Beneficio» (1-dic). Crema #F7F0E8 y oro fino de la insignia como apoyo. Constante `VV` en `motion_kit/componentes/recetas_vivante.js`.
- **Su estilo actual** (pantallazo «La depilación láser evolucionó…»):
  - título en serif de alto contraste (tipo Didone) borgoña, apretado;
  - debajo, una sans fina borgoña;
  - subtítulo blanco SF Pro pequeño, a media altura.
- **Letra: la de la Dra. Evelyn Bello = Esencia Dental, Neiva** (@esenciadental.clinic; «utiliza como tres tipos»).
  - Sus refs: Df3CRfUCmc0, DfKmqvsiIbf, De2Bvn7inCV, DeNdE-oi3h5, DeCkv81i5Fd y el carrusel De-a….
  - Vista a ojo: sans fina blanca + serif itálica en la palabra emotiva + una palabra de color.
  - Medido (1-dic): **SF Pro Display Medium/Semibold** (base y héroe) + **Instrument Serif Italic** (palabra-promesa, en el kit: `plantilla/comp/InstrumentSerif-Italic.ttf`) + SF Pro Bold/Black solo en palabras duras y cifras gigantes.

## 4. Subtítulos y palabras grandes
- Que «rompan», **copiando el sistema de la Dra. Evelyn** (Esencia Dental): palabra a palabra, mezcla de letras y una palabra de color. **Cada palabra suena con un clic de teclado de iPhone.**
  - **Sonidos elegidos por Juan (1-dic), «lo que más me interesa son la 1 y la 2»:**
    - **#1:** un toque suelto de `typing_phone.wav` por palabra, en las palabras que impresionan y salen palabra por palabra.
    - **#2:** el tecleo seguido de `typing_phone.wav` mientras un texto sale LETRA POR LETRA.
    - `click_01`, `tap_01` y `tap_02` van «muy poquito».
    - Cómo se recortan los toques: `cache/estudio_vivante/scripts/demo_sonidos.py`.
  - Volumen bajo, bajo la voz.
  - Efecto de letra por letra (tecleo) sí va: «cuando sale letra por letra, bien bonito».
- **⚠️ Pendiente de Juan:** la Dra. Evelyn hace aparecer y desvanecer el texto EN SU SITIO, y la regla «todo texto llega y se va con viaje» lo prohíbe. Se le muestran las dos versiones lado a lado; hasta entonces, la regla «llega y se va con viaje» NO se da por aplicada a Vivante.
- **«📍 Barranquilla» siempre arriba a la DERECHA** (como en su video; Juan lo confirmó el 1-dic).

## 5. Lo que siempre va
- **Motion graphics de verdad** (lo que más pesa): tarjeticas tipo iPhone, bolitas 1-2-3, notas de voz, vidrio, cosas en 3D que llegan por partes. No fotos en marcos. Ver `feedback_motion_graphics_de_verdad`.
- **Las recetas medidas de sus refs:** las 14 piezas de la biblia §3 (nota de voz, bolitas 1-2-3, tarjeta iPhone con precio, barra-carrito, contador detrás de la cabeza, antes/después, chips, encuesta tecleada, cierre «Seguir»…).

## 6. Lo que odia / rechazó
- **v1 del Ultrahifu (1-dic): «me gustó, pero mucho borgoña, métele un blanco».** La letra principal va BLANCA con sombra suave (más un leve oscurecido arriba, como la V8). El borgoña #6C1627 va solo en la palabra clave (serif) y en cápsulas.
- **«Usar también ese SF Pro en letras grandes… menos −1 en cada letra»:** palabras grandes en SF Pro Bold minúscula con `window.TRACK = -0.045`. La serif itálica solo para la palabra-promesa.
- **«No veo zoom, acercamientos, alejamientos»:** cada toma de ella abre con alejamiento (1,9 → 1) + doble destello de su silueta; patadas de zoom en las palabras que venden; acercamiento cuando sale una tarjeta; golpe de zoom en cada corte de B-roll.
- **La barra de bolitas «se ve muy IA»** (tarjeta crema opaca + borde dorado + discos con degradé). Va como la de la Dra. Evelyn: vidrio de verdad + bolitas de color plano que llegan en arco.
- **«¿Aplicaste todo lo aprendido de subtítulos?» / «se ve muy suave»:** nunca una sola entrada. Se alterna el arsenal: estela izquierda/derecha, tren, cae, sube, barrido, puerta, ola, letra a letra, detrás de su cabeza, par Glow que vuela y el blur-in de la Dra. Evelyn, con golpe de sonido al aterrizar.
- **v3 → «me gustó más la v2»** (letra más grande); la v3 era «súper breve, muy básico». Composición: la cámara se acerca y corre a la persona a un lado, y en el espacio libre salen los textos uno debajo de otro, alternando lados; abajo nunca (ver `feedback_composicion_con_camara`). Bolitas con ÍCONO de colores que brillan. Resultados GRANDES que giran (la jefe: «que los cambios se vean mucho más grandes»).
- **DuoAge v1 (4-dic): «los errores que corregimos en la constructora… mucho espacio en las letras»** (10 pantallazos). Las columnas tenían 35–70 px de aire entre líneas, tamaños parecidos y una línea que derivaba sola («para saber si» se corría 140 px y «este tratamiento» no). Ahora TODA columna o bloque se arma con `vvPila` (pila pegada medida con la tinta real: chica arriba ≈ 40–60 % de la grande, serif borgoña montada) y sus líneas van con `dir: [0, 0]` para que el margen no se tuerza.
- **DuoAge v3 (4-dic):** Juan preguntó «¿utilizaste algo de lo nuevo aprendido?» y escogió 4 técnicas del arsenal: latigazo entre tomas, tarjeta de vidrio con círculo sobre la mancha, «comenta» que nace de su boca y el hueco de música antes de los golpes. Desde ahora, en cada video se le PROPONEN 3–4 técnicas del arsenal desde el principio, no al final.
- **Guardia:** en `ensamblar.py`, todo proyecto `vivante-*` falla si falta TRACK −0,045, zoomGlow + patadaGlow en la cámara o al menos 5 entradas distintas, y desde el 4-dic si una línea de columna (`...DER` / `...IZQ`) lleva `y:` a mano en vez de salir de `vvPila`.

## 7. Material
- **Refs:**
  - videos en `MATERIAL/6_REFERENCIAS/descargadas/refs_vivante_dic01/`: 18 mp4, `lista.txt`;
  - DdU4lqZM3ZW no se pudo bajar (pide login): pedirle una grabación de pantalla.
- **Estudio (archivado):** `~/EditorVideosPro/herramientas/motion_kit/biblioteca/estudio_vivante/`: `BIBLIA_VIVANTE.md`, `analisis/grupo_A|B|C/` (ficha por ref + `_RESUMEN.md`), `tiras/`, `sonidos/prueba_sonidos_texto.mp4`. Las hojas a 6 cps (341 MB) quedan en `cache/estudio_vivante/hojas/` y se regeneran con `scripts/hojas.py`.
- **Su pantallazo:** `cache/estudio_vivante/vivante_propio/pantallazo_depilacion_barranquilla.png`.
- **Sus videos en bruto:** pendientes; él los manda.

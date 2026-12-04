---
name: reel-impacto
description: La receta APROBADA de un reel de persona hablando que impacta (Vivante «Ultrahifu» v4, 1-dic-2026, Juan: «este video me gustó demasiado, como le diste los toques»). Trae la cámara que compone el cuadro (se acerca y corre a la persona a un lado para que el texto salga en el espacio libre), el sistema de letra (blanca, SF Pro Bold grande −4,5 %, una palabra gigante por frase, acento de marca solo en la clave), el arsenal de entradas alternado, los motion graphics que le gustan (bolitas con íconos que brillan, tarjeta de resultados que gira, isla dinámica, encuesta de iPhone tecleada, botón con cursor), el sonido de teclado iPhone, el proceso con sus controles y las trampas. Úsala SIEMPRE junto a motion-pro al editar el reel de cualquier cliente (clínica, joyería, inmobiliaria, abogado…), sobre todo cuando Juan diga «sorpréndeme», «se ve muy suave», «no veo zoom», «más motion» o «como el de Vivante».
---

# reel-impacto: la receta que Juan aprobó (Vivante v4)

**Video base aprobado:** `MATERIAL/1_VIDEOS_ENTREGADOS/vivante/VIVANTE_Ultrahifu_v4.mp4`.
**Su código, de donde se arranca copiando:** `~/EditorVideosPro/herramientas/motion_kit/biblioteca/vivante-hifu/`
- `piezas/`: `esc.js`, `pintar.js`, `ui.html`;
- `prep_vivante.py`, `sonido.py`, `hoja_prueba.py`, `comparar.py`.

Las piezas nuevas del kit están en `motion_kit/componentes/recetas_vivante.js`.

**Qué manda:** la ficha del cliente (`motion-pro/clientes/`) manda en colores, letra y lo que odia. Esta skill manda en CÓMO se arma el reel. Si chocan, gana la ficha.

**Lo que llevó de 62/100 a «me gustó demasiado»** (crítico independiente → v4):
1. **La cámara arma la composición**, no solo hace zoom.
2. **Letra grande** con UN sistema coherente.
3. **Motion de UI real** (iPhone, tarjetas, íconos), nunca tarjetas de plantilla.
4. **Resultados GRANDES** que giran.


## 0 · ESTRUCTURA como la Dra (1-dic noche, Juan agotado: «siempre el mismo problema… no es colocar los subtítulos por colocarlos») — vale para TODOS los clientes
- **Cajita al LADO de la persona, a la altura de la cara, que va BAJANDO:** las líneas nuevas entran debajo mientras habla, alineadas a la misma margen y PEGADAS (sin aire). La cámara abre el espacio (se acerca y la corre a un lado). Nunca lejos arriba («¿a quién se le pasa por la cabeza dejar esa letra allá arriba?»).
- **Por frase se DISEÑA la estructura:** 1 por 1, 2 por 2, bloque compacto, grande arriba–chica abajo. Nada de líneas sueltas con espacios («tantos espacios se ven súper feos»).
- **Una letra principal** (SF Pro Bold) + UN énfasis en color o serif cursiva pegado a la línea de arriba («durante / *Todo un año*»). Nunca tres letras en una línea corta.
- **Los productos van en TARJETA blanca tipo la Dra** (`lxProducto`: su foto, nombre, tienda con ícono, entra y gira en 3D, sello) y no como lista de texto. Nunca precios ni materiales que él no dijo.
- **PILA PEGADA con `vvPila` (`recetas_vivante.js`), nunca `y` a mano** (Juan 4-dic, DuoAge v1: «los errores que corregimos en la constructora… mucho espacio en las letras»):
  - `const P = vvPila([{txt, fam, fs, ancho}, …], {y, ancla})` → cada línea con su `P[i].y` y `P[i].fs`; mide la tinta real, así que la línea nueva toca la de arriba sin aire;
  - grande/chica alternas (la chica ≈ 40–60 % de la grande); si la línea larga queda chiquita al ajustarla al ancho, se parte («para saber si este» chica / «tratamiento» grande);
  - las líneas de una columna van con `dir: [0, 0]`: la deriva de `estelaDer` corrió una línea 140 px y torció el margen;
  - guardia en `ensamblar.py` (proyectos `vivante-*`).
- Antes del render: hoja de prueba al lado de sus pantallazos de la ref. Memoria: `feedback_subtitulos_estructurados`.

## 1 · Composición CON la cámara (la regla más importante)

Juan: «acerca la imagen y en el espacio de la derecha van saliendo los subtítulos 1, 2, abajo, como el carrusel de la doctora… después alejas, después a mano izquierda, después al centro, detrás de ella, arriba; abajo no, porque se pierden; en el centro, debajo un poquito, que no tape la cara».
- **Por frase se elige primero el ENCUADRE y después el texto.** Nunca «siempre en la misma zona» y nunca disperso sin motivo.
- **Se acerca a 1,5× y la corre a la izquierda** → columna de texto a la DERECHA (x ≈ 565), un renglón debajo de otro, entrando uno tras otro. La espejo: la corre a la derecha → columna a la IZQUIERDA (x ≈ 50). Una palabra por renglón cuando es corta y grande («estás» / «listo»).
- **Alejado (1,0×)** → texto arriba o DETRÁS de su cabeza (se dibuja antes de `persona()`), o al centro debajo de la cara. El B-roll lleva el texto al centro. **Abajo del todo, nunca.**
- **Código:** en `esc.js`,
  - `ENC = [[t, zoom, x del lienzo que queda al centro], …]`;
  - `encuadre(t)` hace un empuje suave de 10 c entre encuadres;
  - `FOCO_P` devuelve `x` limitado a `[540/z, 1080 − 540/z]` para que nunca se vean bordes.
- **Sobre esa base:**
  - alejamiento al abrir cada toma (`zoomGlow 1,9 → 1` en 0,55 s);
  - patadas en las palabras que venden (`patadaGlow`);
  - acercamiento mientras sale una tarjeta (`camAcerca`);
  - golpe de zoom en cada corte de B-roll;
  - doble destello de la silueta al abrir la toma (`destelloDoble`);
  - sacudida en los 3–4 golpes grandes (`sacudidaGlow`).

## 2 · Letra

- **Blanca con sombra suave cálida** (`rgba(40,8,14,.52)`, blur 24, dy 5) + un leve oscurecido arriba (`cielo`) cuando va sobre pared clara. **Nunca halo oscuro pegado a la letra.**
- **El color de marca, SOLO en la palabra clave.** «Mucho borgoña, métele un blanco» (v1).
- **Palabras grandes en SF Pro Bold (`SLB`), minúscula, `window.TRACK = -0.045`.** Lo más grande que quepa: `FIT(txt, fam, fs, ancho)` (≈ 960 px; en columna, 430–470). «Me gustó más la v2, la letra un poquito más grande».
- **Palabra-promesa en Instrument Serif Italic (`ISI`)** con el color de marca y una aura clara. Una por frase («cambiarte», «contigo», «necesidades»).
- **Línea fina en SF Semibold Italic (`SLSI`).** La Ultralight (`SLUI`) no se lee sobre fondo claro.
- **UNA palabra gigante por frase.** Las frases de relleno van en base chica (SF Medium 66) con su propia entrada.
- **Si una serif va montada sobre la sans, interlineado ≥ 0,84:** con 0,66 el punto de la «i» cayó bajo la «s» y parecía cedilla.

## 3 · El arsenal de entradas (alternar; nunca una sola)

Juan: «¿aplicaste todo lo aprendido de subtítulos: de abajo hacia arriba, detrás de la persona, del lado derecho, izquierdo, olas, desvanecimiento?».
- **`animaTexto` (`animaciones.js`):**
  - entradas: `estelaIzq` / `estelaDer` (por los lados), `cae`, `sube`, `barrido`, `puerta`, `desdeCamara`, `dgp3Tren` / `dgp3TrenDer`;
  - vida: `ola` (letras en ola) y `deriva`;
  - salidas, de 3 a 5 distintas: `evapora`, `sube`, `baja`, `giro`, `tijera`, `dgp3Tijera`.
- **Par Glow** (`parGlow`, estilo `"vivante"` = blanco con bisel de marca): línea fina + palabra grande que vuelan juntas con estela.
- **`bloqueEscalera`:** kicker con estela + grande en tren.
- **Sistema de la Dra. Evelyn** (`vvFrase`): cada palabra nace en su sitio con blur-in de 4 c y sube 25–50 px. Va en las frases clave.
- **`vvTeclea`:** letra a letra (con el tecleo de sonido).
- **`vvTacha`:** raya a mano que tacha una palabra («no busca *cambiarte*»).
- **Detrás de la persona:** se dibuja antes de `persona()`. Si la cámara hace zoom, la palabra se pinta fuera de `enPlano`, porque si no se sale del cuadro.

## 4 · Motion graphics que le gustan (todos en `recetas_vivante.js`)

| Pieza | Función | Cuándo |
|---|---|---|
| Bolitas con ÍCONO de colores que brillan, en barra de VIDRIO real | `vvBolitas({items: [{ico, kick, txt, t, tTxt, col}]})` + `vvIcono` (firme / definido / alineado; agregar íconos nuevos ahí) | Enumeraciones de 3. «Si en vez de 1, 2, 3 colocas un ícono, la romperíamos» |
| Tarjeta de resultados GRANDE que GIRA (antes → después → antes → después) | `vvGiraAD({caras: [{im, rot, ajuste}], vueltas: [t…]})`, 1000×560 | Antes/después. La jefe: «que los cambios se vean mucho más grandes» |
| Isla dinámica de iPhone con la app del cliente (su logo, el nombre tecleado, botón) | `vvIsla({logo, logoRect, titulo, tTit, sub, boton})` | El nombre del cliente o la cita |
| Encuesta de iPhone que se responde tecleando | `vvEncuesta` | La pregunta final («¿Estás listo?») |
| Su botón o insignia que nace y se hunde con el cursor | `vvMarca({pulso})` + `cursorClic` | El CTA y el cierre |
| Pin de ciudad siempre visible | `vvPin` | Si el cliente lo pide (Vivante: «📍 Barranquilla» arriba a la derecha) |
| Antes/después en tarjeta chica con glitch | `vvAntesDespues` | Solo si no hay espacio para la que gira |
| **Del arsenal, escogidas por Juan (DuoAge v3, 4-dic):** latigazo con desenfoque entre tomas (TR-001) | `vvLatigazo(g, t, c, {lado})`, pasada final | Cambios de toma de la persona, máx. 4 por video, alternando el lado |
| Tarjeta de VIDRIO claro con la foto + círculo a mano + rótulo (UI-018, ref Dra. Evelyn) | `vvNotaVidrio({im, foco, circ, rot})` | Mostrar el detalle (la mancha, la zona tratada) encima del B-roll, sin taparle la cara |
| La palabra NACE DE SU BOCA en una esfera de vidrio líquido que revienta (3D-013) | `vvBurbujaBoca({boca, txt, tRev})` | UNA vez por video, en el llamado («comenta»). Quitar el destello de la toma si coinciden |

- **Prohibido el «look IA»:** tarjetas opacas crema con borde dorado, discos con degradé y aro, todo centrado, todo con la misma entrada. Vidrio de verdad (difumina lo que hay detrás), colores planos y medidas de la ref.
- **Cierre:** fondo crema de la marca con empuje lento 1 → 1,04, SU logo oficial entrando de 1,55 → 1 en 12 c, su botón pulsado por el cursor y su insignia. Si no está en el material, el logo se baja de su web pública.

## 5 · Sonido (`sonido.py` del video base)

- **Teclado iPhone** (`typing_phone.wav` en `MATERIAL/5_RECURSOS/efectos_sonido/roles/`: tecleo de celular CC0, elegido con Earshot para reemplazar al original), el estilo que eligió Juan:
  - **#1:** un toque suelto por palabra que impresiona (el blur-in de la Dra.);
  - **#2:** el tecleo seguido mientras un texto sale letra por letra.

  Los toques que no son clave van 4 dB más suaves.
- **Roles:**
  - estela, tren o par que vuela = `swoosh_02`;
  - palabra gigante que aterriza = `click_big`;
  - bolita que llega = `click_double`;
  - widget = `click_tone`;
  - cada giro de la tarjeta = swoosh + obturador;
  - destello = `charge_01`;
  - escena = whoosh;
  - check = `chime`;
  - isla = `button_tech`;
  - sub CC0 bajo las 3 revelaciones grandes;
  - **hueco de música** (arsenal SON-007, DuoAge v3): `HUECOS = [(t − 0,44, t − 0,04)]` antes de las 2–3 palabras gigantes; vuelve con el golpe.
- **Música:** CC0 o CC BY elegida con Earshot `rank` (Vivante: «Jazzy Hip-Hop Instrumental Beat», funk, CC BY: crédito en `_CREDITOS.txt`).
- **Control:** voz −12,5, nivel parejo ✓ y Earshot `critique` («launch-grade»; la densidad sale alta por el beat y los clics que él pidió).

## 6 · Proceso (sin enredarse)

1. `motion-pro` + ficha del cliente. Copiar `biblioteca/vivante-hifu/` como arranque (`nuevo_video.py` + copiar `piezas/`, `prep_vivante.py`, `sonido.py`).
2. `estudio.py` (whisper por palabra) → `prep` (master con su B-roll en cortes secos). Si hay un objeto feo fijo (su guion impreso en la mesa), se tapa clonando una zona limpia con `geq` + `overlay` en el master.
3. `caras.py` + `mates.py` en los tramos de la persona (para el texto detrás de ella).
4. Plan en una tabla corta (frase → encuadre → texto → motion → sonido) y a construir.
5. Prueba: `renderizar.py prueba t1,…` + `hoja_prueba.py t1,… hoja.jpg` (hoja grande, se ven los errores). Mirar bordes, cara tapada y texto que se sale con el zoom.
6. Crítico independiente con nuestras hojas a 6 cps contra las de las refs (nota 0–100 y 3 arreglos). `comparar.py` arma la hoja ref ↔ nuestro.
7. Render: `renderizar.py todo60 --de-nuevo` cuando cambió todo. **Trampa:** sin `--de-nuevo` se niega a pisar el render y el script de barrido igual sale con 0: leer el log. Para un detalle, `parcial.py a b`.
8. Controles (`cuadros_mp4.py` en las palabras clave, `nivel_parejo.py`, Earshot) → `_vK.mp4` + créditos + `pruebas/`. La anterior va a `versiones_anteriores/`.
9. Archivar (`biblioteca/archivar.py <proyecto>`), acta, memoria, panel.

## 7 · Trampas que ya costaron tiempo

- **`drawtext` de ffmpeg:** un «:» en el texto rompe el filtro sin avisar.
- **`color=` de ffmpeg sin `d=`** junto a `palettegen` nunca termina.
- **El borde inferior se pierde en Instagram:** nada importante por debajo de y ≈ 1650.
- **Gancho:** cuadro 0 nítido, alejamiento visible y primer texto en el cuadro 5–10. No cinco destellos iguales: se ven a plantilla.
- **Las líneas ultrafinas** desaparecen sobre pared clara.

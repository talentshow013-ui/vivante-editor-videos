# PLAYBOOK · Videos de Iteria (motion nivel After Effects)

Este es el estándar después de 7 videos. Primero lee las reglas de memoria (`feedback_reglas_edicion_iteria`): mandan sobre este archivo.

**Cómo se avanza:**
- Panel abierto: `~/EditorVideosPro/cache/panel` (`estado.json` → `generar.py`). Se actualiza en cada paso.
- Todo lo que se crea va a `EDITOR DE VIDEOS PRO/MATERIAL/`. Nunca a Descargas ni al Escritorio.


> **27-nov · biblioteca:** las rutas `iteria-vXX`, `abogado-…`, `sl-…` y `cache/<proyecto>` de este menú ahora viven en `motion_kit/biblioteca/<proyecto>/`: el código de cada video está guardado ahí y el caché se vacía al entregar. Las piezas nuevas del VIDEO 12 (inflada, selección, moneda, reseñas desde la luz, capas 3D, vuelo rasante, camino, punto→anillo, esfera, chat IG, DM) están en `biblioteca/iteria-v19/piezas/extra.js` §VIDEO 12. El 3D del abogado (`oro3D`, `quadV`/`quadH`, `libro3Dv2`, `carretera`, `cuadroPila3D`) está en `biblioteca/abogado-c1060/piezas/extra.js`. Antes de diseñar, carga el skill `motion-pro`.

## Proceso
-1. **Elegir 3 referencias como biblia del video** (lección del 20-nov: «¿por qué no aplicas nada de lo que te mandé?»).
   - Salen de `investigacion/conocimiento/07-biblia-113-referencias.md`, que tiene el menú por cliente.
   - Cada una se usa con su receta de `componentes/recetas_113.js`.
   - No se clona el «look» del video anterior.
0. **Repasar TODO el arsenal antes de diseñar** (Juan: «¿tú no revisas tu código?»): este menú, el catálogo 06 §1 (18 recetas: túnel 3D, mosaico, hiperespacio, odómetro, desenfoque de movimiento…), `componentes/` y las piezas del último video aprobado.
   - Elegir al menos 6–8 piezas fuertes para el video.
   - Que haya un golpe visual cada 1–2 s.
1. **Crear el proyecto:** `python3 ~/EditorVideosPro/herramientas/motion_kit/nuevo_video.py "VIDEO N" iteria-vXX VIDEON_tema`.
2. **Estudiar:** `estudio.py` saca la transcripción, las palabras numeradas y una hoja de cuadros. Revisa:
   - **Orientación:** si un texto se ve al revés, ¿es espejo o está de cabeza? El libro del VIDEO 7 estaba de cabeza, no en espejo, y no había que voltear nada.
   - **Tomas falsas** del inicio.
   - **Muletillas:** «obviamente», «bueno», «pues», «digamos», «como que», «no sé».
   - **«Gracias.» final:** casi siempre lo inventa whisper.
3. **Llenar `proyecto.json`:**
   - `inicio`: una palabra que venga DESPUÉS de un silencio real. El arranque fue su queja repetida: si `prep.py` avisa «ARRANQUE SIN SILENCIO», elige otra.
   - `quitar`: VACÍO. Nunca se cortan sus palabras ni sus muletillas (regla del 10-nov). Solo las retomas verificadas con whisper, en `cortes_mic` [[a, b]].
4. **Proponer antes de hacer:** una tabla corta con la idea y cada momento con su receta. Genera de una las **5 imágenes en blanco y negro** (Seedream 5.0 Pro, 2K, empezando el prompt con «Black and white photo, high contrast monochrome»), ábrelas para que él las descargue, muévelas a `MATERIAL/2_IMAGENES_IA/<tema>` y corre `imgs.py`.
5. **`prep.py`:**
   - sincroniza el micrófono (3 ventanas) y limpia la voz con DeepFilterNet;
   - corta solo pausas largas (nunca palabras ni muletillas), en el mínimo de energía;
   - arranca en silencio, quita el «Gracias» fantasma y re-sincroniza los subtítulos con la voz final (`retiempo.py`).
   - Verifica el arranque transcribiendo los primeros 6 s de `comp/voz.wav`.
   - **Sin micrófono** (VIDEO 4: solo el .mov): `estudio.py` y `prep.py` usan el audio del propio video (desfase 0) y avisan «sin micrófono».
     La voz pasa por DeepFilterNet (28 dB) y luego por `herramientas/dfn/realzar.py`: ecualizador que copia la curva de SU micrófono
     (`igualar.py`, ±6 dB; nunca corta arriba de 2,5 kHz), de-esser y compresión suave. Mide con `herramientas/dfn/medir_voz.py`
     y deja un antes/después al mismo volumen para que él lo escuche.
   - **Video de baja resolución** (< 1000 px de ancho): `prep.py` escala con `unsharp` automáticamente.
   - **Retomas:** si whisper muestra un hueco raro entre dos palabras, transcribe la voz final (`tmp/prog_palabras.txt`) y busca la frase repetida.
     Prueba las dos opciones de corte con whisper antes de elegir (`cortes_mic` en segundos del audio original).
6. **Caras y siluetas:** `caras.py`; `mates.py a-b` solo en los tramos con texto detrás de la cabeza.
7. **Piezas** (lo único que se escribe por video):
   - `esc.js`: escenas (`ESC`), `YC` (centro del subtítulo por escena), `BH` (texto detrás de la cabeza), `NOTI`, `CAPAS` y `NOTI_FIN`;
   - `fr.js`: frases con TODAS las palabras en orden. Las quitadas y las ocultas van con `-`; el ensamblado avisa si sobra o falta alguna;
   - `ui.html` y `pintar.js`: las escenas, con el **menú de recetas** de abajo.
8. **Probar:**
   - `python3 ensamblar.py`;
   - prueba en seco con node: si hay `stub`, revisa `seek` en todos los tiempos;
   - `renderizar.py prueba t1,t2,…`, que escribe en `salida_prueba/` y nunca borra el render;
   - mira 2 o 3 cuadros ampliados, no solo la hoja.
9. **Sonido:** `sonido.py`. Usa sus favoritos de CapCut más `sfx50/` y `paquete2/` (los sci-fi, solo para lo «IA»). Va un clic de teclado por letra en cada tecleo. La voz se NIVELA (`herramientas/dfn/nivelar.py`: rider + compresor + limitador) y queda a ≈ −13 LUFS: nunca por debajo de su micrófono crudo (−12,7). «No me lo bajes» (14-nov). Render con crf 14, preset slower y AAC 320k. Lección C1058 v3: «el audio se baja y se sube» = voz de cámara que se apaga + cierre pegado sin igualar.
10. **Render:** `./barrido_y_render.sh` revisa cada 0,25 s y, si está limpio, hace el render completo (unos 12–15 min por minuto de video).
    - Si sale un error: corregir y relanzar.
    - Si es un detalle de unos segundos: `parcial.py a b` re-renderiza solo ese tramo (unos 2 min).
11. **Entregar:**
    - **ANTES, el sonido (skill `sonido`, obligatorio):** `uv run python ~/EditorVideosPro/herramientas/sonido/nivel_parejo.py <final.mp4>` debe dar ✓ (rango ≤ 4,5 dB, saltos ≤ 4 dB) y `sonido.py earshot critique <final.mp4>` sin *major* de volumen; reporta la tabla corta.
    - `MATERIAL/1_VIDEOS_ENTREGADOS/iteria/VIDEON_tema_vK.mp4`; la versión anterior va a `versiones_anteriores/`;
    - actualiza el panel, `memoria.md` y la memoria si salió una regla nueva.

## Menú de recetas: «de todo un poco», nada repetido dos veces seguidas

| Lo que dice | Receta | Dónde está el código |
|---|---|---|
| Habla de WhatsApp, chats, clientes que escriben | **iPhone Pro 3D + WhatsApp + teclado iOS con teclitas** | kit `componentes/telefono.js` (`telefono`, `chat`) |
| Empresas o clientes que preguntan, llegan pedidos | **Notificaciones Apple en lista** | kit `componentes/notificaciones_capas.js` (`NOTI`, `pintarNotis`) |
| Humano contra IA, «la fina línea», comparaciones | **Pantalla partida IA \| Humano sobre la cara** (holograma de puntos / cine) | kit `componentes/split.js` (`E.linea`) |
| Cómo funciona por dentro, sistema, partes | **Capas isométricas 3D** | kit `notificaciones_capas.js` (`capaIso`, `CAPAS`) |
| Palabra fuerte o emoción | **Texto detrás de la cabeza** (necesita silueta) | `BH` en `esc.js` + `mates.py` |
| **Gancho con cifra** («escribimos a +1600 empresas») | **Contador GIGANTE detrás de la cabeza DESDE EL CUADRO 0** (Tusker ~370 px, ~90 % del ancho): corre mientras habla y cae EXACTO en la palabra de la cifra (destello + golpe), se queda ~1 s; `min: 262` en el `BH` para respetar la interfaz de Instagram. Detrás de su silueta, lluvia de notificaciones BLANCAS (vidrio iPhone) que salen por los LADOS, ≥ 700 px al acercarse. VIDEO 11 v2 (crítico: «el cuadro 0 sin nada grande = peor que la v1») | `iteria-v18` `piezas/extra.js` (`tormentaEnviados`, `notiEnviado`) + `tmp/pintar_esc.js` (`E.gancho`: `G2` que cambia el texto del `#bhTxt`) |
| UI real en el celular (Gmail, bandejas, contadores) | **iPhone 3D que entra OPACO** con giro de 70° y rebote, ya grande (~72 %), y la cámara empuja hacia el contador; con `st.app` se dibuja cualquier app dentro | kit `telefono.js` + `iteria-v18` `gmailApp11` |
| Pasos, beneficios, qué incluye | **Checklist Apple con spinner → ✓** | motor (`lista`, `pintarLista`) |
| Números, semanas, porcentajes | **Contador que golpea + barras** (6 · 7 · 8) | `iteria-v08` escena 12 (`#ord`, `BAR`) |
| Antes y después, lento contra rápido | **Carrera de barras** | `iteria-v08` escena 13 (`#carrera`) |
| Editar o procesos | **Línea de tiempo tipo Premiere** con cortes en vivo y BOOM | `iteria-v08` (`nle`, modos gancho/revela) |
| Críticas, odio, opiniones | **Lluvia de comentarios con pulgares** | `iteria-v08` escena 2 (`E.odio`) |
| Algo se rompe o afecta | **Grieta en la pantalla** | `iteria-v08` (`E.grieta`) |
| Camino, punto de partida | **Ruta A → B con un orbe** | `iteria-v08` (`#ruta`) |
| Contratar, equipo que crece | **Pared «Se busca → Contratado»** / **equipo +1** | `iteria-v08` (`E.contratar`) / `iteria-v07` (`E.equipo`) |
| Meta, coronar | **Barra de meta + corona** | `iteria-v07` escena 1 (`meta`, `corona`) |
| Gancho de dolor → solución | **Péndulo que barre** pregunta → respuesta (con `th` fijo al final el hilo se va y deja la respuesta; usado en VIDEO 4) | kit `componentes/recetas_pinterest.js` (`penduloBarrido`) |
| Frase clave, titular | **Frase en dos voces** (sans + serif cursiva, entra grande y borrosa) | kit `recetas_pinterest.js` (`fraseDosVoces`) |
| Comparar herramientas u opciones | **Ranking que se enfoca** (Top / Sirve / Evítala) | kit `recetas_pinterest.js` (`rankingRevela`) |
| CRM, leads, clientes atendidos | **Lista de vidrio que llega desde la cámara** | kit `recetas_pinterest.js` (`listaVidrio3D`) |
| CTA o gancho escrito | **Tecleo grande** con cámara que sigue al cursor y destello final | kit `recetas_pinterest.js` (`tecleoGrande`) |
| Series «N cosas…», capítulos | **Marco HUD 01/07** que late con la música | kit `recetas_pinterest.js` (`marcoHUD`) |
| Metáforas con objetos (tarro, balde, vaso…) | **Objeto de vidrio con borde de luz que se llena** (negativo de luminancia como alfa) + nivel % | `iteria-v12` `piezas/extra.js` (`tarro`, `tarro_luz.png`) |
| Incendio, caos, urgencia | **Foto B/N en llamas que respira + brasas + etiquetas que se queman** | `iteria-v12` (`E.fuego`, `brasas`) |
| Responder tarde, tiempos | **Cronómetros: lo que espera el cliente contra lo que tardas tú + sello TARDE** | `iteria-v12` (`E.rapido`, `crono`) |
| Números grandes (30, 40, 50…) | **Mosaico: el número lo forman burbujas o fotos que llegan desde la profundidad y se reacomodan** | `efectos_v3.js` (`mosaico`) |
| Rápido, velocidad, urgencia | **Hiperespacio: estelas que aceleran** (neural + cosmos para que se vean sobre pared blanca) | `efectos_v3.js` (`hiperespacio`) |
| Semana, historia, varios videos o casos | **Túnel 3D de tarjetas con fotos** (la cámara vuela entre ellas) | `efectos_v3.js` (`tunelSemana`) |
| Cifras que suben | **Odómetro** (la última cifra rueda) | `efectos_v3.js` (`odometro`) |
| Responder, escribir, WhatsApp | **iPhone 3D con teclado iOS** frente a él a pantalla completa (escala 0,64, abajo a la derecha) | kit `telefono.js` + `iteria-v12` (`E.iphone`) |
| Plata, banco, pagos, deudas | **iPhone 3D con app del banco**: saldo que cae, movimientos que entran, notificación y hoja roja «Tarjeta bloqueada» | kit `telefono.js` con `st.app` (pantalla propia) + `abogado-c1059` `piezas/extra.js` (`appBanco`) |
| CTA «contáctame», «llámanos» | **iPhone 3D que llama**: pantalla de llamada iOS con avatar y pulsos + ondas por pitido | `abogado-c1059` (`appLlamada`, escena `contacto`); `st.acento` cambia el color (Iteria turquesa · abogado dorado) |
| Algo íntimo o delicado (sin mostrar nada) | **Puerta 3D que se cierra** en un pasillo oscuro: la luz se angosta y queda la línea bajo la puerta | `abogado-c1059` `piezas/extra.js` (`puerta3D`) |
| Ciudad, región, «somos de…», sedes, cobertura | **Mapa 3D real de Colombia** (DANE, 1.125 municipios): la cámara baja e inclina el país, el departamento se levanta por municipios, pin, título editorial gigante (Tusker) + foto B/N real en tarjeta; ruta en arco 3D a otra ciudad que se levanta en otro color. NUNCA el mapa de puntos sobre azul (Juan 16-nov: «se ve muy IA») | `iteria-v14`: `web/geo_mapa.py` (GeoJSON → `piezas/geo_col.js`, lo incluye `ensamblar.py`) + `piezas/extra.js` §v2 (`camMapa`, `proyMapa`, `bloque`, `pin3D`, `tituloCiudad`, `fotoCiudad`, `mapa3D`) |
| Ubicación de un proyecto inmobiliario (barrio, «a X min de…») | **Mapa 3D tipo maqueta**: ciudad blanca generada sobre las cuadras REALES de OSM, monte en manchas con pasto, carros, luz de tarde con sombras, bruma; la cámara sigue la ruta roja, etiquetas que suben del piso, las torres se levantan y la cámara se clava en ellas → toma real o IA del proyecto. NUNCA mapa de puntos ni chips de minutos en tarjetas | `sl-colina`: `osm_mapa.py` (calles + rutas Dijkstra) + `osm_3d.py` (edificios, árboles, avenidas) + `comp/colina2.html` (`escenaMapa3D`, `cam3D`, `etiqueta3D`) · Juan lo pidió «más 3D, con más cosas» |
| «páginas web», «lo que hacemos», portafolio | **Abanico de webs REALES de Iteria** en ventanas de Safari (una por golpe de voz) con su dominio real | `iteria-v14` `web/capturar.mjs` (Playwright, navegador limpio) → `MATERIAL/5_RECURSOS/capturas_webs_iteria/` → `web/recursos_web.py` → `ventanaWeb`/`abanicoWebs`. Solo webs públicas del portafolio (NUNCA paneles ni NEXUS) |
| Edificio, proyecto, «lo que construimos» (dron) | **Remarco**: barrido de luz que vuelve el edificio un plano de líneas rojas brillantes (sus bordes reales) y otro que lo devuelve a la realidad | `sl-colina`: `dron_lineas.py` (ffmpeg `edgedetect`, PRECALCULADO: Chromium no deja leer píxeles de imágenes locales) + `colina.html` (`remarco`) |
| Cifra que crece con el dron subiendo (pisos, %, unidades) | **Letras detrás**: contador gigante en el cielo, recortado por la línea del techo (medida a mano en 6 cuadros e interpolada): el techo lo destapa al subir. Contar MIENTRAS se destapa, color oscuro sobre cielo claro | `sl-colina` `colina.html` (`TECHO`, `letrasDetras`) · ref. Manhattan Towers «FINISHED +70 %» |
| Chat de WhatsApp que «se ve suave» | iPhone 3D del kit + teclas que se hunden + palabra GIGANTE detrás del teléfono + golpe de zoom al mensaje clave. Nunca un chat plano a pantalla completa | `sl-colina` `colina.html` (`escenaChat`); otro cliente: copiar `telefono.js` y poner alias de fuentes SFB/SFM |
| Siempre en el render final | **Desenfoque de movimiento real**: `renderizar.py todo60` (60 muestras → `tmix` → 30 cps) | `plantilla/renderizar.py` |
| Fondo de cualquier escena oscura | **Aurora** cosmos + synapsis/neural, siempre detrás de algo | kit `recetas_pinterest.js` (`aurora`) |
| Perder, caer | **Gráfica que se desploma + destello rojo** | `iteria-v07` (`E.crash`) |
| «Instalar y ya», «el final» | **Instalador macOS + sello ¿FIN?** | `iteria-v07` (`#inst`, `sello`) |
| Suscripción contra parte del equipo | **Tarjeta que se voltea** | `iteria-v07` (`#susc`) |
| Lo que dice la gente | **Burbujas oscuras flotando** | `iteria-v07` (`E.gente`) |
| Crecer, escalar | **Escalera con orbe + flecha** | `iteria-v07` (`E.escalera`) |
| Opinión del público, CTA a comentar | **Encuesta tipo Instagram** con votos y comentarios | `iteria-v09` `piezas/pintar.js` (`E.encuesta`) |
| La IA habla o responde | **Ondas de voz + burbujas que salen + escribiendo…** | `iteria-v09` (`E.secre`) |
| Revelar algo | **Matriz de puntos** / **lupa** sobre un objeto real | `iteria-v09` (`E.puntos`) / `iteria-v07` (`lupa`) |
| Seguimiento a clientes | **Agente que persigue clientes**, gancho «Cliente enganchado ✓» | `iteria-v06` (`sAgente`, `sTel`) |
| Primera, segunda, tercera… | **Ordinales gigantes con sello rojo** | `iteria-v06` (`#ord`) |
| Gancho de noticia o empresa grande | **Estática TV + glitch entre escenas**, él en cajita `mini` al centro abajo | `iteria-v11` `piezas/extra.js` (`estatica`, `glitch`); copia en kit `componentes/efectos_extra.js` → `piezas/extra.js` |
| Alguien presume o se vuelve viral | **Post con likes y corazones que suben** | `iteria-v11` `pintar.js` (`E.gancho`) |
| Cifra de personas (700…) | **Rejilla de personitas que se encienden y se van a un orbe IA** | `iteria-v11` (`E.setec`) |
| Un CEO o una noticia | **Flashes de prensa + banner ÚLTIMA HORA + sello** | `iteria-v11` (`E.ceo`) |
| Costos contra calidad | **Tarjetas de vidrio con conteo, tachón y caída** | `iteria-v11` (`E.costos`) |
| Tareas que quita la IA | **Lista que vuela al orbe + horas libres + mira que fija** | `iteria-v11` (`E.tareas`) |
| Restaurante o club, menús | **Tablet con menú interactivo y toques** | `iteria-v11` (`E.menu`) |
| Ciudad o región | **Mapa con pin que cae y región que se ilumina** | `iteria-v11` (`E.mapa`) |
| Cierre | **Logo Iteria con barrido de luz + lema** | motor (`sLogo`), lema en `proyecto.json` → `cierre` |

## Reglas visuales (resumen; la memoria manda)
- **Subtítulos:**
  - **centrados**, dentro de la franja y 300–1400: ni pegados arriba ni abajo. El revisor rechaza una frase con top < 200 o bottom > 1420 (lo pidió en el VIDEO 3);
  - nunca uno encima de otro;
  - 3 letras (SF Pro Bold, SF Pro Medium, Instrument Serif Italic) e interlineado −1;
  - resaltado turquesa en las palabras grandes y caja roja en las fuertes.
- **Animación propia primero.** Las imágenes son en blanco y negro y siempre se mueven (zoom lento, deriva, algo encima). Cada 0,5–1 s pasa algo; sin tramos quietos al final.
- **Colores:** solo los de Iteria (#00E5CB, #7B5EA7, #FF2B3A, #0A0A1A, blanco). Los logos de terceros van tal cual y nunca más grandes que Iteria.
- **Él siempre presente:** pantalla completa, tarjeta arriba o a la derecha, o la cajita pequeña (`pip`) en las escenas de celular.

## Recetas nuevas: cómo probarlas (2026-11-11)
- **Sin video:** `uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/probar.py [receta …] [--t 0.2,0.5,…]` → `cache/demo_recetas/<receta>.png`.
- **En un video:** `ensamblar.py` ya incluye `recetas_pinterest.js`. Se llaman desde `pintar.js` con `fctx`, por ejemplo `penduloBarrido(fctx, t - E.a, {...})`.
- **Por qué existen y qué viene:** `investigacion/conocimiento/06-efectos-after-effects.md` §10.

## Estándar aprobado: VIDEO 4 v3 (2026-11-12, «del resto todo excelente»)
Antes, la v1 y la v2 fueron rechazadas («no aprendiste nada», «no hay zoom, no hay motions»). Ahora el estándar es este:
- **Letra:** sus fuentes virales (`clientes/iteria/marca/fuentes-titulos/Fontes Titulos Virais/`): Montserrat Black (MB) y Tusker Grotesk 4800 Super (TG).
  - Nunca cursiva en las palabras grandes.
  - Las palabras gigantes se ajustan solas al ancho (`golpeTxt` y `tx` con `maxW`).
- **Él a pantalla completa** con punch-in en cada frase (`ZOOM_P` 1,0 / 1,12 / 1,04 / 1,16). Subtítulos de 1–4 palabras en el pecho.
- **Lo que nombra, se muestra:**
  - la herramienta real en código: `adsManager()`, chat tipo iPhone, `bannerIOS()`;
  - la gente: `gente()`, con su foto B/N de celulares;
  - los objetos del banco: `objeto()`.
- **Banco Iteria 72 h:**
  - B-roll en `MATERIAL/videos/broll_iteria_72h/`: se extraen los cuadros a `comp/broll/<clip>/` (4 s, 30 fps, 1080×1920) y se pintan con `broll()`, que encadena con `espera`;
  - 40 objetos B/N en `banco_iteria_72h/objetos/`.
- **Insertos a pantalla completa de 1–2 s** con motion de código. Nunca un fondo de color «y ya» ni barras negras vacías.
- **Código:** `componentes/efectos_v3.js` (copiarlo a `piezas/extra.js`). Piezas completas de ejemplo en `cache/iteria-v12/piezas/`.

## Cambios del motor (18-nov)
- **Subtítulos centrados sobre lo ya dicho:** las palabras que aún no se dicen ya no corren la línea a un lado; cada línea se desliza suave al centro al entrar cada palabra (`pintarSubs`). Probado en el C1050 del abogado y en Iteria v14.
- **Fondos de motion:** NUNCA el degradado azul con anillos y rayos (Juan: «busquemos otro más profesional»). Materia + una luz: la oficina del cliente desenfocada + luz de persiana (`fondoPro`/`persiana` en `abogado-c1050/piezas/extra.js`), su escritorio real para objetos, negro con contraluz para golpes.
- **Cambio de cámara 2:** siempre en un corte o en un límite de escena (si no, partir la escena) para que lleve el desenfoque de zoom + `barridoBlanco`.


## Recetas de las 113 referencias (20-nov) · `componentes/recetas_113.js`
Estudio completo de las 113 referencias (qué muestran y cómo) en `investigacion/conocimiento/07-biblia-113-referencias.md`.
- Ficha por referencia: `cache/estudio_113/analisis/`.
- Ya vienen en todo video nuevo, porque `plantilla/ensamblar.py` las incluye.
- **Video de prueba:** `MATERIAL/5_RECURSOS/recetas_113/demo_recetas_113.mp4`. Se renderiza con `demo/clip.py video`, o con `demo/clip.py hoja <escena>` para ver una sola.
- **Letra por cliente:** cambiar `F113` (`pesada`, `fina`, `serif`). En el abogado, `900 px INT`; en Iteria, Montserrat Black o Tusker; en la constructora, SF.
- **Fuente de imagen:** puede ser una Image o una función `(g) => …` que pinta un cuadro de 1080x1920. Así entra el video de la persona cuadro a cuadro.

| Receta | Qué hace | Cliente típico |
|---|---|---|
| `palabraDetras(g,t,{fondo,mate,txt,eco,prof})` | palabra o cifra gigante DETRÁS de la persona (mate MODNet), con eco o en 3D | todos |
| `posterObjeto(g,t,{fondo,palabra,obj,etiqueta,sobre})` | materia + luz, palabra gigante detrás, objeto recortado delante, píldora | abogado (rey, balanza, estatua), Iteria (objetos del banco) |
| `antesDespues(g,t,{antes,despues,cta,palabraCta})` | dos tarjetas-teléfono crudo (B/N) vs. editado + CTA con cursor | Iteria (vender la edición) |
| `chatPantalla(g,t,{fondo,mensajes,notis})` | chat a pantalla completa, la palabra que dice resaltada, notificaciones de cierre | Iteria |
| `marcaMano(g,t,{tipo,x,y,w,h})` | círculo, subrayado, flecha, tachón o check hechos a mano | todos |
| `tarjetaHablante(g,t,{fuente,fondo,caja,etiqueta})` | el que habla se encoge a tarjeta sobre materia con UNA luz y vuelve | abogado, Iteria |
| `interludio(g,t,{txt,sub,modo,caja})` | 1–2 s: una palabra en hoja blanca con luz de ventana (o en negro), caja 3D | todos |
| `triada(g,t,{palabras,paso,fondo})` | 3 palabras seguidas con zoom progresivo, la última en acento | abogado |
| `fichaLey(g,t,{numero,ley,titulo,texto,resaltar})` | artículo en tarjeta + número gigante + resaltador + círculo a mano | abogado |
| `galeriaLampara(g,t,{pared,foto,anio,leyenda})` | foto en marco dorado bajo un cono de luz, año en la pared | la constructora 30 años, abogado |
| `pilaTarjetas(g,t,{items,total})` | tarjetas que caen y se apilan + total en pesos que cuenta | Iteria («equipo vs. agente») |
| `semitono(g,src,{celda,mate})` | puntos de periódico en B/N; la persona queda a color | abogado, la constructora |
| `pantallaCuarto(g,t,{fondo,esquinas,contenido,luz})` | contenido en la pantalla del portátil con perspectiva; su luz tiñe el cuarto | Iteria (webs, paneles) |

**Material nuevo (Higgsfield, 25 créditos):** está en `MATERIAL/2_IMAGENES_IA/biblia_113/`:
- fondos: mesa de nogal, pared con lámpara, portátil en el cuarto, lino con palma, corcho, bolsas de evidencia;
- objetos con alfa: estatua de la justicia, rey de ajedrez, balanza, expediente;
- las esquinas de la pantalla del portátil, en `pantalla.json`.


## Estudio total de las 140 refs (27-nov) · `componentes/recetas_140.js` · skill `motion-creativo`
Juan: «haz la tira PNG con TODOS los videos… aprende a ser creativo». 140 refs a 12 cps (1.525 tiras), 10 analistas, sonido de las 140 con Earshot y cámara medida cuadro a cuadro.
- **Qué hacer en cada frase:** `.claude/skills/motion-creativo/` (14 leyes, 12 ideas madre, 36 técnicas, palabras grandes, transiciones, cámara, sonido, 3D).
- **Estudio completo:** `biblioteca/estudio_total/` (149 fichas, métricas, sonido) · página visual `estudio_140.html` (cada técnica con su ref en bucle).
- **Recetas (incluidas por `ensamblar.py`):** `modoApagado`, `palabraBicolor`, `palabraSandwich`, `posterPalabras`, `palabraEnciende`, `cifraAterriza`, `notiTransforma`, `caosOrden`, `corteLente`, `portalDetalle`, `anilloTejido`, `luzTine`.
- **Demo con su toma del VIDEO 12:** `BANCO=140 uv run python demo/clip.py video` → `MATERIAL/5_RECURSOS/recetas_140/demo_recetas_140.mp4` (hoja: `… clip.py hoja <escena>`).
- **Lecciones de la prueba:** sobre su pared blanca + camisa blanca, el texto blanco se resuelve con el modo apagado (soloPared) o detrás de él; el bicolor va INVERTIDO (blanco en la pared apagada, COSMOS sobre la camisa); nada delante de la cara (los objetos delanteros a los lados o pasan por detrás); halos NEURAL suaves (≤ 0,5 de alfa) o el blanco se ve menta; el orden/síntesis va en lámina propia, nunca con la persona semitransparente.


## Inmobiliario · la constructora (28-nov) · `componentes/recetas_constructora.js` · skill `motion-constructora`
Juan: «aprender y crear skill para la constructora… ellos usan SF Pro delgada, gruesa y cursiva… le quitamos −1 entre letras». 30 reels de inmobiliaria a 12 cps (288 tiras), sonido y cámara medidos.
- **Qué hacer:** `.claude/skills/motion-constructora/` (14 leyes, letra de 3 voces −1, 34 técnicas, 14 formatos, recorrido, cámara, rodaje, sonido).
- **Estudio:** `biblioteca/estudio_constructora/` (fichas + página `estudio_constructora.html`).
- **Recetas:** `bloqueSL` (3 voces, gancho 2,4×→1 con el zoom out, karaoke), `textoPiso` (ubicación acostada + cápsula roja), `pinMinutos` (pin que cae + minutos en vidrio), `anilloAvance`, `fichaCambia`, `parpadeoDiaNoche`, `antesDespuesSL`, `ctaComentaSL` (+ WhatsApp de vidrio + logo y eslogan espaciado). Fuentes SLB/SLM/SLR/SLLI/SLTI/SLSI/SLHI de su `sf-pro-display.zip` (declarar los @font-face en el html del proyecto).
- **Demo con su material real** (dron de Altos de la Colina, sala, render, logo): `BANCO=constructora uv run python demo/clip.py video` → `MATERIAL/5_RECURSOS/recetas_constructora/demo_recetas_constructora.mp4`. Las cifras de la demo son DE EJEMPLO.
- **Material local:** `cache/sl_material/fuente/` (DJI_0061, DJI_0087 copiados de Drive: en streaming el contenedor da «Resource deadlock avoided» → copiar primero).

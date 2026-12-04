# Objetos 3D: qué hay, cómo se hace y qué falta

**En corto:**
- Aquí van los OBJETOS con volumen: teléfono, tarjetas que giran, capas, carruseles, mapas y maquetas. La cámara 3D, la profundidad de campo y los giros de TEXTO son de `camara-after-effects` y `efectos-texto`.
- Hoy todo es falso 3D en canvas (tiras con perspectiva, CSS 3D del iPhone) y alcanza para teléfono, tarjetas, mapa y torre en alambre.
- Aprobado por Juan: el mapa DANE 3D (VIDEO 2 v2: «todo me gustó»), el iPhone 3D y la maqueta OSM de la constructora.
- El 3D real (three.js) no entra a ningún video hasta pasar la prueba del orbe (§5).

## 1 · Reglas

1. **El 3D es corto y tiene disparador** (gesto, corte o palabra): se abre en ~7 c frenando, se asienta 10 c y se cierra en 2 c, o se lo lleva el corte. Duración total por peso: 16–28 c.
2. **Un solo rebote.** Los giros se asientan frenando, nunca elásticos.
3. **Lo grande va DETRÁS de la persona, de cuerpo entero** (27-nov: «no se ve DETRÁS mío»); lo chico, delante, nunca sobre la cara.
4. **Perspectiva de verdad:** un plano inclinado se pinta por tiras (40–140), no con una transformación afín, que deforma la textura.
5. **Material según el cliente:** widgets de vidrio oscuro en la constructora; vidrio transparente con borde de luz en Iteria. Los objetos, reales.
6. **Ya lo vio Juan** (no venderlo como nuevo): iPhone 3D, órbita de logos, mapa 3D, abanico de webs, libro en perspectiva, cuadros apilados.
7. **Iteria es tecnología:** ni paisajes ni mansiones ni mapa de puntos sobre azul (16-nov: «se ve muy IA»). Las vistas de dron son de la constructora.
8. **Rechazado:** letras infladas tipo sticker (27-nov: «horrible»).

## 2 · Catálogo

| Objeto | Receta (30 cps) | Ref | Cuándo | Estado |
|---|---|---|---|---|
| **iPhone 3D** | CSS 3D real: perspectiva de 2400 px, dos cantos de titanio y sombra en el piso · entra OPACO y ya grande (~72 %) con giro de 70° · giro al enviar: rotY 0 → 20° y rotZ 0 → −5° en 6 c, con 10 px de desenfoque en los 3 c centrales · con estela: salto de 1 c a rotY −20° y +12 % W, vuelta en 8 c · abanico de 1 a 7 teléfonos en 5 c, rotZ ±15° | V09 @22,63 · V12·ref1 @17,77 | WhatsApp, chats, apps, llamadas | ✔ `telefono`, `chat`, `tecladoIOS` · ✗ estela, abanico y Dynamic Island |
| **Tarjeta que da la vuelta** | nace 0,7 → 1 en 3 c; UN giro completo en Y en 10 c (dos pasos de canto); cae un poco más grande e inclinada ±2,2°; el contenido cambia cuando está de canto; brillo al caer de frente | DewTz C10 @0,07 | fichas, planos, opciones | ✔ `tarjetaGira` |
| Tarjeta que voltea con rebote | giro en Y 88 → 70 → 40 → 8 → −10 → 4 → 0° | segundo video | una foto | ✔ `fotoVidrio` con `volteo` |
| Tarjeta-puerta | gira sobre su borde y cambia en el canto: A 0 → −80° en 4 c acelerando, cambio, B +60 → 0° en 10 c frenando; desenfoque horizontal 10 → 25 → 15 → 6 → 0 cerca de ±90° | V12·930051 @1,60 | cambiar de ficha técnica | ✗ `tarjetaPuerta` |
| Giro de tarjeta por tiras (helper) | el borde lejano se encoge 10 % arriba y abajo y la tarjeta se angosta 22 % × giro, en tiras de 4 px | Glow | tarjetas del abanico | ✔ dentro de `abanicoGlow` |
| **Tarjetas desde la profundidad** | escala 0,15 → 0,45 → 0,75 → 0,95 → 1 con giro 30 → 0° (11 c) y desenfoque 6 → 0; el borde se ilumina al asentarse · en fila: una cada 15 c | V10·FRE @29,13 | CRM, leads, beneficios | ◐ `listaVidrio3D` (llega desde la cámara, sin giro real) |
| **Carrusel 3D con paso y pausa** | `flow`: 5 c de arranque + 8 c de frenada + 11 c de pausa; laterales con rotY ±40° y escala 0,8; la del centro se vuelve video vivo · `rueda`: arco de 150°, 22° por paso en 5 c, radio +4–6 % en el pico · `abanico`: laterales con rotY ±12° y rotZ ∓4°, que respiran ±1° | V12·930043 @0,55 · V10·RUE @1,47 | amenidades reales, casos, productos | ✗ `carruselPaso` · ◐ `carruselJoyas` (solo en caché), `abanicoWebs` (proyecto) |
| **Vista explotada por capas** | 5–6 láminas isométricas (rotX 55°, rotZ −35°) separadas 140 px que se ensamblan desde ±200 px en 8 c; borde de 2 px del acento con brillo; etiquetas 01–05 escalonadas cada 4–5 c; flotan ±0,5 %; se aplanan en 1 c | V12·ref1 @12,70 | «tu sistema por dentro» | ✔ `capaIso` |
| **Video abierto en capas** | el propio video se abre en capas de vidrio: rotY 0 → 20° y rotX 0 → 8° en 6 c; capas separadas 3 % de W en diagonal, cada una de vidrio oscuro al 15 % con borde emisivo; etiquetas «CAPA 0i · NOMBRE», 1 cada 2 c; cierre: todas a z = 0 en 2 c | V12·ref2 @10,63 | «así funciona por dentro», «el problema está en…» | ◐ `capasAgente` (proyecto iteria-v19) |
| Carpeta de vidrio | rotX 0 → −30° y ×1,35 en 32 c; las tarjetas salen en abanico (−20°, 0°, +20°) 3 c detrás | V08·590182726 | «tus archivos» | ✗ |
| **Anillo de íconos hacia la cámara** | 7 íconos: radio 12 → 62 % y escala 0,15 → 1 en 10 c; un satélite orbita a 6°/c | V08·704250460 @4,83 | integraciones | ◐ `anilloTejido`, `iconosOrbita` · `orbitaLogos` (proyecto) |
| **Torre en alambre** | pisos en perspectiva hacia un punto de fuga bajo el suelo; sube 14 pisos en 0,5 s | DfIP1 @19,0 | obra futura | ✔ `loteFantasma` |
| **Mapa DANE 3D** (aprobado) | la cámara baja e inclina el país; el departamento se levanta por municipios; cae el pin; foto B/N real en tarjeta; ruta en arco hasta otra ciudad | VIDEO 2 v2 | ciudad, región, sedes | ◐ `mapa3D`, `fotoCiudad`, `pin3D` (solo en iteria-v14: `web/geo_mapa.py` → `piezas/geo_col.js`) |
| **Maqueta de la ciudad** (la constructora) | ciudad blanca sobre cuadras REALES de OSM, con monte, carros y luz de tarde; la cámara sigue la ruta, las etiquetas suben del piso y las torres se levantan | Juan: «más 3D, con más cosas» | ubicación del proyecto | ◐ `escenaMapa3D` (sl-colina: `osm_mapa.py`, `osm_3d.py`, `comp/colina2.html`) |
| Contenido en un plano real | imagen pegada a 4 esquinas medidas (pantalla del portátil, fachada) | — | demo en pantalla | ✔ `_homografia113`, `pantallaCuarto` |
| Órbita de productos (joyería) | anillo de tarjetas que gira DETRÁS de él; nace con radio 0 desde su espalda y sale acelerando; las de atrás, más chicas y algo desenfocadas | la joyería v2 | sus productos | ◐ `carruselJoyas` (solo en caché) |
| Orbe de vidrio | esfera con transmisión, índice 1,4 y sombra de contacto; rueda, rebota una vez y teclea | V12·ref1 @7,8 | «el agente» | ✗ (es la prueba de three.js) |

El número 3D que emerge detrás de la cabeza, el precio que cae del cielo y la extrusión de letras son TEXTO: `efectos-texto`.

## 3 · Cómo se hace en canvas

- **Tiras con perspectiva:** `_glGiro` (dentro de `recetas_camara.js`) gira una tarjeta en Y por tiras de 4 px. Para un plano cualquiera, `_homografia113` + `_tri113` la pegan a 4 esquinas.
- **Giro simple de tarjeta:** escala X por el coseno del ángulo + un sesgo proporcional al seno (así lo hace `tarjetaGira`); el borde se engruesa cuando está de canto.
- **CSS 3D (iPhone):** un `div` con perspectiva y dos cantos desplazados en Z. Trampas: el envoltorio necesita conservar el 3D, y se oculta con `display`, no con `visibility`.
- **Capas en 3 ejes y planos acostados:** `carta3D`, `quadV` y `quadH` viven en proyectos (ver `kit.md` §6).
- **La persona delante:** se pinta lo de atrás y después la persona (`_encima113`).
- **Probar:** `renderizar.py prueba t1,t2,…`. Mira AMPLIADO el cuadro del giro cerca de ±90°: ahí se rompen las tiras.
- **Lienzos:** los temporales se limpian en cada llamada; lo que deba persistir va en un objeto propio.

## 4 · Qué falta construir (en este orden)

1. Tarjeta de perfil de Instagram que voltea (Juan la marcó dos veces el 30-nov).
2. Subir al kit el video abierto en capas, con etiquetas, bordes emisivos y cierre de 2 c.
3. `tarjetaPuerta` y `carta3D` en el kit.
4. Tarjetas desde la profundidad con giro real y borde que se enciende.
5. `carruselPaso` para las amenidades reales de la constructora.
6. iPhone: estela, abanico de 7 y Dynamic Island que suelta la notificación.
7. Mapa de Neiva con pines y relieve real.
8. three.js: el orbe de prueba.

## 5 · three.js: el plan

**Regla:** nada de three.js en un video de cliente hasta pasar la prueba y que Juan vea un cuadro de estilo.

**Dependencia** (seguridad, no negociable):
- UNA versión exacta del build ESM, descargada en un paso explícito y verificada con sha256.
- Registrada en `modelos/RECURSOS.lock` y `deps/INVENTARIO.md`, como GSAP. Servida en local desde `~/EditorVideosPro/recursos/`.
- Nunca CDN ni `npm install` en el host. El render corre con `--network none`. Cambiar banderas del contenedor exige una ADR en `docs/adr/`.

**Riesgos que se prueban ANTES de escribir la escena:**

| Riesgo | Por qué | Plan |
|---|---|---|
| WebGL sin GPU | el renderizador lanza Chromium con `--disable-gpu` | ver si da contexto con el rasterizador por software; si hay que cambiar banderas, primero la ADR |
| Textura «contaminada» | bajo `file://` las imágenes locales contaminan el lienzo | la escena 3D NO lee el video: el entorno se genera en código y la sombra sobre la persona se compone en 2D |
| Lentitud | transmisión a 1080×1920 por software, y `todo60` pide 60 muestras/s | medir el tiempo por cuadro; si pasa de ~1 s, renderizar a la mitad o precalcular la capa como PNG con alfa |
| Parpadeo | relojes, `requestAnimationFrame`, azar sin semilla | renderizar 2 veces el mismo `t` y comparar: deben salir los mismos píxeles |

**Encaje con el motor:** lienzo WebGL fuera de pantalla, de 1080×1920, que se renderiza con el MISMO `t` del motor (sin reloj, sin azar sin semilla) y se dibuja en su capa, detrás o delante de la persona.

**El orbe de prueba:** esfera de 64–90 px con material físico (transmisión 1, índice 1,4, rugosidad 0,03–0,08, tinte del acento); entorno generado en código, sin HDRI de internet; sombra de contacto 2D bajo el orbe, sobre su hombro. Rueda 8 c, salta en parábolas de 6 c y rebota UNA vez.

**Prueba de aceptación** (todo en ✓ o no entra):
- [ ] El orbe sobre SU pared, con la sombra de contacto en su hombro.
- [ ] Render en el contenedor sin red, en `todo60`, sin parpadeo.
- [ ] Tiempo por cuadro medido y anotado.
- [ ] El vidrio no tapa la cara ni la boca.
- [ ] Cuadro de estilo mostrado a Juan.
- [ ] Dependencia registrada y, si se tocó el contenedor, con su ADR.

**Después del orbe, por impacto:** vidrio líquido real → orbe-agente (el «personaje» de Iteria) → objetos que brotan o caen (el iPhone con la UI viva como textura) → estallido en vidrio → vista explotada con profundidad de campo → caos que se ordena. Para la constructora: maqueta y torre con material real, si la constructora entrega el modelo o el render.

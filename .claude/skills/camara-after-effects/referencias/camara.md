# Cámara: el detalle

Rutas desde `~/EditorVideosPro/herramientas/motion_kit/`. `c` = cuadros a 30 cps. `T(i)` = segundo en que empieza la palabra `i`.

## 1. Cómo mueve el motor la toma

- La toma («vivo») mide 1350×2400 px y el motor la dibuja a escala `0.8 * z` (`dibujarPers` en `motor_base.html`).
- **Sin `FOCO_P`** la cámara sigue la cara cuadro a cuadro (`caras.json`): la deja en el centro en x y al 42 % del alto. Eso es «seguir la cabeza».
- **Sin `ZOOM_P`** el motor alterna 1,0 y 1,14 por tramo del EDL.
- **El motor abre todo video de 1,35 a 1 en 0,6 s** y multiplica eso sobre tu `ZOOM_P`. Solo deja de hacerlo cuando `FOCO_P` devuelve `z`: entonces manda ese `z` (así lo hacen la V8 e Iteria v19). Si tu `FOCO_P` no devuelve `z`, cuenta con esa apertura de más.
- `ZOOM_P(t)` devuelve el zoom. `FOCO_P(t, f)` devuelve `{x, y, yp, z, k}`:
  - `x`, `y`: el punto de la toma (en px de 1350×2400) al que apunta la cámara;
  - `yp`: en qué y de la pantalla queda ese punto;
  - `k`: cuánto manda ese punto (0 = la cara, 1 = el punto);
  - `z`: el zoom.
- El motor deja en `window.__G = {dx, dy, s, f, full, t}` dónde quedó la toma en pantalla. `enPlano(g, fn)` (nov29) usa eso para pintar pegado a la toma: lo que va dentro se mueve y crece con la cámara.

## 2. La cámara de la V8 de Torre 3 (la constructora, aprobada)

Archivo: `biblioteca/sl-torre3/piezas/esc.js`. `ZOOM_P` es un producto de capas; cada una vale 1 cuando no actúa.

| Capa | Código | Números | Dónde va en la V8 |
|---|---|---|---|
| Vida | `1 + 0.008 * Math.max(0, t - E.a)` | +0,8 % por segundo desde que abre la escena | siempre |
| Apertura | `zoomGlow(t, c, 1.9, 0.55)` | 1,9 → 1 en 0,55 s, ease-out cúbico | cada escena de ella; el gancho abre en 1,6 y la vuelta desde la terraza real en 1,5 |
| Acercamiento | `camAcerca(t, a, b, z)` | sube en 8 c (ease-out), se queda hasta `b` y baja en 8 c | «deporte» 1,2 (sale el balón a su lado) · «mascotas» 1,1 · «familia → amigos» 1,06 |
| Patada | `patadaGlow(t, tk, amp, queda, baja)` | sube en 0,12 s, se sostiene `queda` y baja en `baja` | «cancha» 0,25 con 0,25 s sostenida y 0,45 s de bajada |
| Patadas de relleno | `patadaGlow(t, tk, 0.04–0.06)` | sin sostener, baja en 0,5 s | «vez», «tenis», «Torre», «disfrutes», «familia», «mascotas», «golfito»: puestas por el revisor para que no hubiera tramos quietos |
| Empuje que asienta | `camEmpuje(t, tA, 1.08, 9–11)` | 1 → 1,08 en 9–11 c | al aterrizar «torre 3» y «zona exclusiva» |
| Zoom out corto | `camZoomOut(t, tA, 1.18, 1, 9)` | 1,18 → 1 en 9 c | «niños» aterriza desde el lente |
| Dolly zoom | `vertigoSorpresa(t).zb` | sección 4 | «sorprenderlos» |

- Ancla: `FOCO_P` devuelve `{x: 675, y: C.y / 0.8, yp: C.y, z: ZOOM_P(t0), k: 1}`, con `C = CAB[E.toma]` (la mediana de la cara de esa toma). El zoom queda anclado a la ALTURA de su cabeza y a zoom 1 el encuadre no cambia. Con x centrado nunca muestra bordes.
- Densidad de la V8 en ~32 s: 6 aperturas, 3 acercamientos, 1 patada fuerte, 7 de relleno, 2 empujes, 1 zoom out corto, 1 dolly zoom y 3 sacudidas.
- Sacudidas (`sacudidaGlow` en `pintar.js`): `[[T(29) + 0.12, 9], [T(61) + 0.15, 10], [T(82) + 0.25, 10]]`. Van 0,12–0,25 s DESPUÉS de la palabra grande.
- Cuando un acercamiento hace que una palabra toque los bordes, se baja el acercamiento (1,06) o se encaja la letra al zoom. Nunca se deja la palabra cortada.

### Lo que cambió después (segundo video de la constructora, v4, sin veredicto todavía)

Juan, 30-nov noche: «no veo los zoom, acercamientos» y «no veo zoom en palabras importantes». La cámara es la misma de la V8 con las patadas más fuertes y sostenidas (`cache/sl-segundo/piezas/esc.js`):

- patadas de 0,08–0,25 con 0,15–0,3 s sostenidas y 0,45 s de bajada en «año», «gran proyecto», «ventaja», «última torre», «planos», «escoger», «mejor», «a ti», «10» y «2026»;
- acercamiento lento que se queda: `1 + 0.22 * eio(cl((t - tA) / 0.95))` en «colina» y `1 + 0.30 * eio(cl((t - 29.55) / 0.9))` en «ven y escoge» (el motion de «venir» es la cámara que se acerca);
- 6 sacudidas de amplitud 8–15;
- al volver de un inserto corto, apertura de 1,5 en 0,45 s en vez de 1,9 en 0,55 s.

## 3. Firmas de las funciones que existen

| Función | Archivo | Firma y valores por defecto |
|---|---|---|
| `zoomGlow` | `componentes/recetas_camara.js` | `(t, tA, de = 1.9, dur = 0.55)` → multiplicador |
| `patadaGlow` | glow | `(t, tk, amp = 0.07, queda = 0, baja = 0.5)` → multiplicador |
| `sacudidaGlow` | glow | `(t, [[ts, amp], …])`: 0,38 s, 11 Hz en x, 13 Hz en y, giro de 0,6°; mueve `document.body` y suma la escala justa para no mostrar bordes |
| `zoomBlurGlow` | glow | `(g, t, tA, dur = 0.55)`: se pinta al final, sobre todo |
| `camZoomOut` | `componentes/recetas_nov29.js` | `(t, tA, de = 1.40, a = 1, n = 6)`, ease-in-out |
| `camEmpuje` | nov29 | `(t, tA, a = 1.12, n = 11)`, ease-out |
| `camPunch` | nov29 | `(t, tA, a = 1.25, n = 3)`, ease-out |
| `enPlano` | nov29 | `(g, fn)` |
| `camAcerca` | `biblioteca/sl-torre3/piezas/esc.js` | `(t, a, b, z = 1.22)` |
| `vertigoSorpresa` | `biblioteca/sl-torre3/piezas/esc.js` | `(t)` → `{zb, zp}`; los tiempos van escritos adentro: al copiarla, cámbialos |
| `brollF` | `biblioteca/sl-torre3/piezas/extra.js` | `(n, t0, t, {max, z, vz, vel, desde, al, by, dy})`: cuadro `k` de `broll/<n>/`, con zoom `z + vz * (t - t0)` |

## 4. Dolly zoom (vértigo) con la capa de la persona

Juan pidió «una versión 7 que rompa los estándares… un zoom más». Va en la palabra sorpresa, una vez por video.

1. En la frase anterior la cámara sube de 1 a 1,14 (ease-in-out).
2. En 0,7 s (ease-in-out) el FONDO baja de 1,14 a 1 mientras ELLA sube de 1,14 a 1,30. `ZOOM_P` lleva el fondo (`zb`).
3. En `pintar.js`, su capa `#pers` se dibuja escalada `k = zp / zb` con el ancla en el pecho (540, 1300) y tapa su copia del fondo, sin halo. Si `k` ≤ 1,001 se usa `personaEncima` normal.
4. La palabra grande se encaja al tamaño que tendrá con el dolly (en la V8, `anchoMax: 780`).

## 5. B-roll: vida, Ken Burns y cámara lenta

- **Nunca quieto.** Cada toma de B-roll lleva un empuje o un alejamiento continuo:
  - V8: `latigazoV("terraza", tW, t, {max: 89, z: 1.02, vz: 0.03})` y `brollF("parque2", tP, t, {max: 95, z: 1.0, vz: 0.05})`, o sea +3–5 % por segundo;
  - segundo video: en las escenas de B-roll, `ZOOM_P` alterna por toma `lerp(1.07, 1.0, eio(u))` y `lerp(1.0, 1.07, eio(u))`, un Ken Burns del 7 % que cambia de sentido en cada corte.
- **Cámara lenta.** Se hace al armar el master, no en el motor: `setpts=(PTS-STARTPTS)/vel,fps=30` con `vel` de 0,4 a 0,6 (`biblioteca/sl-segundo/master.py`). En el segundo video la sesión son 10 tomas de 1,1–1,4 s cada una; los insertos sobre su voz van a velocidad 1 y duran 0,5–1,65 s.
- **Mientras va un B-roll real, la capa de la persona se apaga** (`#pers` con opacidad 0).
- **Estudio (no manda):** Ken Burns en fotos, paneo del 25 % del ancho en 6 s y asentamiento de 8° a 0° en 20 c. Ritmo de tour: 0,5–1,5 s por toma.
- Qué B-roll va y qué muestra cada imagen es de `motion-graficos`.

## 6. Iteria

Regla vigente (22-nov, VIDEO 9 v3): **un cambio de encuadre cada ≥ 2 s, al empezar una frase, con 0,3 s de suavizado y un empuje lento**. Juan: «desde el 40 los zoom se ven como cortes». Con frases de 1–3 palabras, el zoom por frase saltaba cada ~0,5 s.

Código de referencia, `biblioteca/iteria-v19/piezas/esc.js`:

- la lista de cambios toma el inicio de una frase solo si pasaron ≥ 2,0 s desde el cambio anterior;
- 4 niveles que rotan (1,42 / 1,52 / 1,46 / 1,56 sobre su plano 4K), con `eio` en 0,3 s;
- empuje de `1 + 0.01 * Math.min(dt, 3)`: 1 % por segundo, hasta 3 s;
- el gancho va más abierto (× 0,86) para que la cabeza no tape el título, y abre de 1,18 a 1 en 0,5 s SIN desenfoque: la cara queda nítida en el cuadro 0;
- `FOCO_P` corre la toma hacia un lado para abrirle hueco a un gráfico, y ese corrimiento cambia suave (0,35 s) al cambiar de escena: se ve como un movimiento de cámara, no como un salto.

Otras reglas de Iteria:

- **Título detrás de la cabeza:** `ZOOM_P` vuelve a 1,0 mientras el título está en pantalla. El punch-in hacía que la cabeza lo tapara (VIDEO 10, 23-nov).
- **Sin tramos quietos** (9-nov): la vida la ponen el empuje lento y los gráficos, no más cambios de encuadre.
- **Sacudida, flash y chispas** solo en los momentos de impacto.
- Historia: el estándar v5 (10-nov) era un punch-in en cada frase (1,0 / 1,12 / 1,04 / 1,16). La corrección del 22-nov es posterior y manda cuando las frases son cortas.

## 7. Abogado el abogado

Regla vigente (C1060 v2, 27-nov, «BUENO BROTHER ME GUSTA»): **zoom suave**. Juan sobre la v1: «siento que haces muchos zoom y muchos gestos raros».

Código de referencia, `biblioteca/abogado-c1060/piezas/esc.js`:

- base por escena (1,0 en el plano del libro, 1,10–1,18 en las demás);
- cambio de encuadre por frase del 6 % (1,0 / 1,06 alternados); antes era 12 %;
- entrada de cada frase: `1 + 0.035 * (1 - eo(cl(dt / 0.45)))`, +3,5 % que se asienta en 0,45 s; antes era +11 %;
- empuje lento de 1,2 % por segundo, hasta 3 s;
- tope 1,6;
- sin golpe en cada palabra dorada;
- `FOCO_P` puede apuntar a un objeto de la toma (el octágono impreso de su libro) y empujar hacia él.

Además:

- **Dos cámaras.** `hoja_camaras.py` saca recortes de cara de las DOS cámaras cada 0,25 s. Cuando en la Sony aparece volteado hacia el iPhone, va la cámara 2 (`cam2_tramos` + `cam2.py`). Juan: «¿por qué no colocas el otro video cuando él voltea a ver a los lados?». El cambio va siempre en un corte del EDL o en un límite de escena, con desenfoque de zoom + `barridoBlanco` («me gusta cómo cortas y pasas al otro ángulo»). Nunca un cambio pelado a mitad de escena.
- **Su emblema G se tiene que ver:** zoom base 1,0 en el plano abierto.
- **Cuadros 4K nativos** (2160×3840) para que el zoom no agrande píxeles.
- Historia: en el C1058 pidió MÁS zoom (cambio por frase × 1,14, +11 % de entrada, +8,5 % en cada palabra dorada, tope 1,95). El 27-nov lo corrigió. Manda lo último.

## 8. la joyería

Sin video aprobado todavía. Lo aprendido en el reel 1:

- la toma es cerrada: zoom ≤ 1,07 o se le corta la cara;
- nunca se tapa la mano que muestra el producto;
- su pared clara se queda clara (regla 6 del `SKILL.md`).

## 9. Zoom sin temblor cuando se hace en ffmpeg

Altos de la Colina film v4, 29-nov. Juan: «se ve como si temblara, no entiendo por qué».

- **Causa:** el empuje se hacía con `scale=w='…*t…':eval=frame` + `crop`. El ancho cambia de a 2 px enteros por cuadro y el centro salta 1 px.
- **Solución:** `perspective` con `interpolation=cubic:eval=frame` y las 4 esquinas en función de `in/FPS` (zoom Z y corrimiento S en subpíxel): `x0='W/2-W/(2*Z)+S':y0='H/2-H/(2*Z)'…`. Deja un zoom mínimo de 1,03 para que un latigazo (S = ±15 px) no muestre bordes.
- En el motor HTML no pasa: el lienzo dibuja en subpíxel.
- Código: `cache/sl-colina-film/prueba/armar.py` (`cadena(…, mov)`).

## 10. Lo que midieron los estudios (no manda)

Sirve para un cliente sin video aprobado. Donde choca con las secciones 2, 6 o 7, ganan esas.

- Plano medio de 2,75 s en las 139 refs; 2,2–3,6 s en creadores que hablan a cámara. Un corte cada ~4 s contando insertos.
- Reencuadre por corte: 100 / 115 / 130 %, a veces corrido ±8–12 % en x, cada 1–3 s.
- El golpe de escala cae en el MISMO cuadro en que entra la palabra grande. Escalera para listas: +10 % por ítem y se abre de golpe en 2 c.
- Empuje emocional (1–2 por video): 1,0 → 1,35 en 8–15 c en la frase de miedo o la íntima.
- Modo explicación: × 1,35 y x +12 % en 3–5 c para abrirle hueco a una pantalla.
- Golpe de salida: 1,0 → 1,2 en 2 c justo antes del corte, máximo 1 cada 10 s.
- Inmobiliario: empuje lento de 100 a 108–117 % en 1,5–2 s en el momento serio de una entrevista; rampa 1,00 ↔ 1,30 en ~15 c en plano fijo; punch-out a 0,86 en la palabra.
- En gráficos y láminas la cámara nunca está quieta: deriva de 0,2–0,5 % por cuadro o empuje de +3–6 % por plano.

## 11. Pendiente (no existe en el kit)

| Pieza | Receta medida (30 cps) |
|---|---|
| `camaraGrafico` (cámara virtual dentro del gráfico) | zoom 1 → 1,55 en 33 c (easeInOutSine) anclado a la zona que se nombra · paneo de 23 c (easeInOutCubic) con escala 1,55 → 1,24 · zoom out de 11 c. Lo que aterriza entra a MITAD del movimiento |
| `rackFocus` | la capa que llega: 10 → 0 px y brillo 1,3 → 1 en 14 c · la que se va: 0 → 14 px y brillo 1 → 1,2 · el enfoque termina ANTES que el movimiento (la posición sigue frenando 24–37 c) |
| Gancho de cámara | escala 1,8 → 1 y giro −9° → −3° en 75 c, expo-out |
| Parallax 2,5D | fondo +18 % y persona +8 % en 16 c · o cámara de 0 a 25° en Y en 12 c con la persona casi quieta |
| Sigue al objeto | la cámara lo sigue con 3–4 c de retraso |
| Color selectivo + empuje | todo en B/N × 0,35 salvo la cara (pluma de 30 px) + empuje 1 → 1,35 en 15 c |

Existen parientes por proyecto: `caminoPunteado` (iteria-v19) y `camMapa` (sl-colina). El 3D de objetos y los mapas son de `motion-graficos`.

## 12. De dónde sale cada número

- **V8 aprobada:** `biblioteca/sl-torre3/piezas/esc.js` y `pintar.js`. Es lo que manda en la constructora.
- **Segundo video (en curso):** `~/EditorVideosPro/cache/sl-segundo/piezas/`. Solo lectura mientras se renderiza.
- **Skill comprada (solo lectura; su motor nunca se ejecuta):** `~/EditorVideosPro/cache/terceros_revision/glow-caption-reels_v1.0.1/glow-caption-reels/SKILL.md`, fila «Camera», y `library/LIBRARY.md`, códigos C1–C4. De ahí salen el 1,9 → 1 en 0,55 s con desenfoque de zoom, el destello de la silueta entera, las patadas en la palabra clave y la sacudida amortiguada de amplitud 8–18.
- **Iteria:** `biblioteca/iteria-v19/piezas/esc.js`. **Abogado:** `biblioteca/abogado-c1060/piezas/esc.js`.
- **Estudios** (sección 10): 139 referencias con métricas de cámara y 30 reels de inmobiliario.

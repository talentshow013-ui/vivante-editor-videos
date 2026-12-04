# Research — Fase 3: Motion graphics

## R301 — Renderizador propio compatible con HyperFrames

- **Hallazgos** (investigación del 2026-09-28, solo lectura de registros y código público):
  - La CLI de HyperFrames es el paquete `hyperframes` 0.8.82, que se publica a diario. Arrastra `puppeteer` completo, cuyo `postinstall` descarga Chrome, y `esbuild`, también con `postinstall`.
  - Lanza Chrome siempre con `--no-sandbox` (fijo en el código) y su servidor local escucha en todas las interfaces.
  - Trae telemetría y autoactualización activadas por defecto.
- **Decisión**:
  - Se conserva el contrato de composición (`data-composition-id`, `data-width`, `data-height`, `data-duration` y `window.__timelines`).
  - El runtime es propio: `chromium-headless-shell` de Debian, manejado por `--remote-debugging-pipe` desde un script de Python con solo la biblioteca estándar. No hay WebSocket, ni puerto, ni Node.
- **Captura**:
  - Se usa `Page.captureScreenshot` con `Emulation.setDefaultBackgroundColorOverride` transparente, que es el mismo método que usa HyperFrames para obtener alfa.
  - Antes de cada captura, `window.__evp.seek(t)` fija el timeline pausado de GSAP con `totalTime(t)` y se esperan dos `requestAnimationFrame`.
  - No se usa BeginFrame porque no está garantizado que conserve el alfa.

## R302 — Composición autocontenida

- **Fuentes**: Chrome bloquea por CORS las fuentes cargadas desde `file://` en una página `file://`. Por eso las fuentes van incrustadas como `data:` en el `@font-face`, y GSAP va en línea.
- **Política de contenido**: `default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; font-src data:; img-src data:`.
  - `unsafe-inline` es aceptable aquí porque la composición la genera el sistema y no hay datos de terceros ejecutables: todo el texto va escapado dentro de un bloque JSON.
  - No hay `connect-src`, así que no puede haber conexiones.
- **Tercera barrera**: `--proxy-server=127.0.0.1:9`. Cualquier petición iría a un proxy muerto, además de `--network none`.

## R303 — Plan de cuadros

- Para cada capa y cada cuadro `n`, el host sabe qué elementos se ven y si hay algún tween activo. Con eso decide:
  - **transparente**: no hay nada visible;
  - **copiar el cuadro m**: el mismo conjunto visible y sin tweens activos desde m;
  - **renderizar**: en cualquier otro caso.
- Las copias son enlaces duros dentro de la misma carpeta de salida.
- **Capas**: `subtitulos` (sin motion blur) y `graficos` (con motion blur según la personalidad). El motion blur se hace a 4× fps, con `tmix=frames=3` sobre alfa premultiplicado y quedándose con 1 de cada 4 subcuadros. Equivale a un obturador de 180° (arrastre hacia atrás).

## R304 — Color exacto sobre el metraje

- Los PNG son sRGB con alfa sin premultiplicar. La conversión a YUV debe usar la matriz **BT.709 y rango tv** (`scale=out_color_matrix=bt709:out_range=tv`). Sin eso, swscale usa BT.601 y el color de marca cambia: es la lección del "video lavado" de R10.
- La composición se hace en `yuv444p` y se baja a `yuv420p` una sola vez al final.

## R305 — Segmentación de subtítulos en español

1. **Frases**: se cortan en `.`, `?`, `!` y en pausas de 0,7 s o más.
2. **Bloques**: se llena de forma voraz hasta 84 caracteres o 7 s. El punto de corte se elige por puntaje:
   - `+3` después de puntuación;
   - `+2` en una pausa de 0,4 s o más;
   - `+1` antes de una conjunción o preposición;
   - `−5` si el bloque terminaría en una palabra funcional;
   - `−2` si el bloque dura menos de 0,83 s.
3. **Líneas**: si pasa de 42 caracteres, se parte en 2. Se elige el corte con menor penalización: la palabra funcional al final de la línea 1 está prohibida y se premia la pirámide (línea 1 ≤ línea 2).
4. **Tiempos**: el bloque entra con su primera palabra y sale con su última palabra más 0,2 s. No puede superar el inicio del siguiente menos 2 cuadros. Se estira hasta 0,83 s si hay hueco. Si aun así supera 17 cps, se avisa (`SUBTITULO_RAPIDO`).
5. **Palabras funcionales**: el, la, los, las, lo, un, una, unos, unas, de, del, a, al, en, con, por, para, sin, sobre, entre, hacia, hasta, desde, que, y, e, o, u, ni, pero, si, mi, tu, su, sus, mis, tus, se, me, te, le, les, nos, no, muy, más, tan.

## R306 — Tokens y personalidades

Se toman tal cual de `conocimiento/02` §6.1–6.2:

- **Curvas** (`CustomEase`): `in-hero` 0.16,1,0.3,1 · `in` 0.25,1,0.5,1 · `out` 0.7,0,0.84,0 · `camera` 0.45,0,0.55,1 · `std` 0.2,0,0,1.
- **Duraciones**: la base de la personalidad × k, redondeada a la rejilla. 9:16 aplica ×0,8.
- **Nicho → personalidad** (§6.3): clínica médica → clínico-sereno; clínica estética → clínico-sereno; inmobiliario → arquitectónico; cine o marca → cine-épico; otro → social-premium. Si el perfil del cliente define otra, manda el perfil.

## R307 — Sandbox de Chromium en la mini VM

- Sin root, Chromium necesita user namespaces sin privilegios para su sandbox.
- Al construir la imagen se prueba lanzar Chromium sin `--no-sandbox`. Si la mini VM no lo permite, se usa `--no-sandbox` **dentro** de la VM. Esa VM ya aísla por hardware (virtualización), no tiene red, tiene la raíz en solo lectura y corre sin privilegios.
- Se documenta en ADR-0005, con el resultado real de la prueba.

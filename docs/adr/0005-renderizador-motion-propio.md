# ADR-0005 — Renderizador de motion propio, compatible con HyperFrames

- **Estado**: Aceptado técnicamente. **Pendiente de la aprobación del usuario** para la enmienda PATCH de la constitución (principio III: "HyperFrames o un renderizador compatible con su contrato de composición").
- **Fecha**: 2026-09-28
- **Reauditoría**: 2026-12-27, o con cada actualización de seguridad de Chromium en Debian.

## Contexto

La constitución (III) nombra HyperFrames (HTML + GSAP) como motor de motion graphics. La investigación del 2026-09-28 (solo lectura de registros y código público) encontró que la CLI `hyperframes` 0.8.82:

- se publica a diario;
- arrastra `puppeteer`, cuyo `postinstall` descarga Chrome, y `esbuild`, también con `postinstall`;
- lanza Chrome siempre con `--no-sandbox`, fijo en el código;
- abre un servidor local que escucha en todas las interfaces;
- trae telemetría y autoactualización activadas por defecto;
- suma unas 960 dependencias, con 24 avisos en su lock (`investigacion/04` §2.1).

## Decisión

- Se mantiene el **modelo de composición** de HyperFrames: HTML + GSAP con `data-composition-id`, `data-width`, `data-height`, `data-duration` y `window.__timelines[id]` como timeline pausado. Así se puede migrar a su motor si algún día es seguro.
- El **runtime es propio** (`contenedores/evp-motion/`):
  - `chromium-headless-shell` 154 del repositorio de seguridad de Debian, con versión fijada;
  - un script de Python con solo la biblioteca estándar que habla CDP por `--remote-debugging-pipe`, sin WebSocket, sin puertos y sin Node.
- **Sandbox**: al construir la imagen se prueba Chromium **sin** `--no-sandbox`. El resultado del 2026-09-28 fue `chromium_sandbox: true`: el sandbox de Chromium funciona dentro de la mini VM y se usa siempre. Si una versión futura lo impidiera, `IMAGENES.lock` lo registraría y este ADR se actualizaría antes de usar `--no-sandbox`.
- **Red**: tres barreras.
  1. El contenedor corre con `--network none`.
  2. Chromium va con `--proxy-server=127.0.0.1:9`.
  3. La composición es autocontenida: GSAP y las fuentes van en línea, con una CSP `default-src 'none'` y scripts y estilo permitidos solo por hash.
- **Determinismo**: la evaluación es sin estado. Cada cuadro depende solo de `t`, con las curvas `CustomEase` aplicadas a mano. Los `set` de un timeline GSAP guardan su estado inicial de forma perezosa y, al saltar hacia atrás, dejaban elementos ocultos: el bug se encontró en la prueba de punta a punta y se corrigió así.

## Alternativas

- **HyperFrames CLI** con las condiciones de `investigacion/04` §2.1: descartada por el sandbox desactivado sin opción, el servidor en todas las interfaces y la superficie de dependencias.
- **Puppeteer-core** (95k★): obliga a meter Node y un árbol npm en la imagen para hacer lo que ya hacen ~300 líneas de Python.

## Consecuencias

- **Superficie mínima**: Chromium de Debian + la biblioteca estándar de Python. Las actualizaciones de seguridad de Chromium llegan por apt: se reconstruye la imagen y el digest nuevo queda registrado.
- **Pruebas**: `tests/integration/test_graficos.py` y `test_fase3.py` cubren alfa, determinismo, excepción de JavaScript → fallo, zona segura, color exacto y motion blur.

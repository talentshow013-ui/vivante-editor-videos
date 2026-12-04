# Implementation Plan: Motion graphics y subtítulos que no se ven "IA"

**Branch**: `003-motion-graphics` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

Gráficos y subtítulos con oficio humano, medidos antes de renderizar:

- subtítulos en español con reglas de Netflix y cortes sintácticos, atados a palabras;
- rótulos, títulos y cifras COP con tokens de motion por personalidad;
- chequeos anti-IA sobre la especificación de animación (antes del render) y sobre los cuadros (auditoría en el navegador);
- render aislado y determinista en `evp-motion` (Chromium de Debian + renderizador propio por tubería CDP), composición autocontenida;
- composición sobre el metraje con matriz Rec.709 exacta, motion blur por subcuadros y grano de personalidad.

## Technical Context

**Language/Version**: Python 3.12 (host). En `evp-motion`: Python 3.13 de Debian (solo biblioteca estándar) y `chromium-headless-shell` 154 (trixie-security).

**Primary Dependencies**: nada nuevo en el host. Recursos: GSAP 3.15.0 (ADR-0001) y fuentes OFL (Inter, Geist y Source Serif 4, variables) fijados en `modelos/RECURSOS.lock` con sha512 de npm y sha256 propia. Se bajan con el mismo módulo con red de la fase 1 (`modelos/descargar.py`), sin ejecutar npm.

**Storage**: la composición y los PNG viven en la carpeta temporal del render (`renders/.tmp-rNNNN/graficos/`) y se borran al terminar. El registro guarda las huellas y la auditoría.

**Testing**: unitarias (segmentación de subtítulos, tokens, especificación, chequeos anti-IA con controles negativos, HTML sin red, plan de cuadros) e integración con `evp-motion` (render de cuadros, determinismo, alfa, color exacto, composición final con el metraje).

**Target Platform**: igual que las fases 1 y 2.

**Performance Goals**: un minuto de subtítulos en menos de 3 minutos adicionales (SC-307), gracias a la reutilización de cuadros quietos.

**Constraints**: 0 bytes de red, determinismo, color de marca exacto (±3 niveles), sin fuentes del sistema.

## Constitution Check

| Principio | Cómo lo cumple | Estado |
|---|---|---|
| **I. Calidad humana** | Tokens y personalidades de `conocimiento/02` §6, chequeos Q1–Q33 aplicables con controles negativos, holds de lectura, escalonado, sin rebotes ni curvas por defecto, motion blur y grano coherentes | ✅ |
| **II. Seguridad** | Sin Node ni npm. Chromium de Debian (seguridad) en un contenedor `--network none`, con proxy muerto como segunda barrera. Composición autocontenida con CSP `default-src 'none'`. Recursos verificados por doble huella. Excepción del sandbox de Chromium documentada (ADR-0005) si la mini VM no permite user namespaces | ✅ (ADR-0005) |
| **III. Línea de tiempo** | Subtítulos y gráficos en el JSON (esquema 1.2.0), atados a palabras y recalculados. Render determinista. Contrato de composición de HyperFrames | ✅ |
| **IV. Oficio** | Matriz bt709 y rango tv en la composición. Zonas seguras por plataforma. Tamaños mínimos de texto | ✅ |
| **V. Español** | Cortes sintácticos del español, NFC, `lang="es"`, tildes en mayúsculas, formato COP `$1.850.000` | ✅ |
| **VI. Legal** | Solo fuentes con licencia. El rótulo médico con credencial queda listo para el checklist legal de la fase 4 | ✅ |
| **VII. El humano manda** | Los gráficos del agente nacen `origen: agente`. Lo que edita el usuario queda bloqueado | ✅ |

**Desviación declarada**: la constitución (III) nombra "HyperFrames (HTML + GSAP)". Se mantiene el **modelo de composición** de HyperFrames (HTML + GSAP con su contrato), pero el **runtime** es propio. HyperFrames CLI trae telemetría activa, autoactualización, `--no-sandbox` fijo, un servidor que escucha en todas las interfaces y ~960 dependencias con 24 avisos. Queda en ADR-0005 y se informa al usuario para su aprobación (enmienda PATCH de la constitución: "HyperFrames o un renderizador compatible con su contrato").

## Project Structure

```text
contenedores/evp-motion/
├── Containerfile        # Debian trixie-slim (digest) + chromium-headless-shell 154 + python3
└── renderizar.py        # CDP por tubería, plan de cuadros, auditoría, excepciones = fallo

src/evp/graficos/
├── tokens.py            # curvas, duraciones, personalidades y escalado por plataforma
├── subtitulos.py        # segmentación en español + .srt
├── especificacion.py    # gráficos → tweens (con rol y motivo)
├── anti_ia.py           # chequeos Q1–Q33 aplicables (especificación y auditoría de cuadros)
├── composicion.py       # HTML autocontenido (GSAP y fuentes en línea, CSP, runtime __evp)
├── zonas.py             # zonas seguras por formato y plataforma
└── render.py            # plan de cuadros, ejecución en evp-motion, capas para la composición
src/evp/edicion/graficos.py   # CLI: subtitulos, grafico agregar|quitar|listar, motion ajustes
```

## Complexity Tracking

| Decisión | Por qué | Alternativa descartada |
|---|---|---|
| Renderizador propio (≈300 líneas) | Seguridad y control: sandbox de Chromium activo si la mini VM lo permite, sin telemetría, sin servidor, sin npm | HyperFrames CLI: ver arriba |
| Plan de cuadros calculado en el host | Reutiliza cuadros quietos (los subtítulos casi siempre lo están): ~10× más rápido | Capturar cada cuadro: 1 min de subtítulos ≈ 2–3 min más de render |
| Composición sobre el metraje en 4:4:4 | Bordes de texto nítidos y color exacto | Directo en 4:2:0: franjas de color en los bordes del texto |

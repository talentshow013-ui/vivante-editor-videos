# Implementation Plan: Crear desde cero — voz local y explicativos

**Branch**: `007-crear-desde-cero` | **Date**: 2026-09-28 | **Spec**: [spec.md](spec.md)

## Summary

1. **Imagen `evp-voz`** (ADR-0006): Chatterbox Multilingual + ajuste fino es-mx-latam, en CPU y dentro de la mini VM.
   - Código incorporado del commit auditado y pesos solo en safetensors verificados por SHA-256.
   - Marca de agua Perth siempre y verificada frase por frase.
2. **`voz/texto.py`:** normaliza el guion para el habla (cifras COP con apócope, porcentajes, horas, unidades, abreviaturas y ordinales) y lo parte en frases.
3. **`voz/generar.py`:**
   - control de calidad por frase (voz, recorte, duración y marca de agua), con reintentos con otra semilla;
   - pausas por estilo, piso de ruido de −72 dBFS y 48 kHz a 24 bits;
   - todo por huella de contenido.
4. **`voz/lienzo.py`:** fondo de marca (degradado sutil del color de la marca hacia casi negro, más grano) con la narración, en MOV con PCM.
5. **`voz/explicativo.py`:** `evp crear explicativo` = voz → lienzo → `importar_generado` (solo desde `generados/`, nunca Drive) → transcripción → línea de tiempo, y el WER frente al guion.
6. **Legal:** el ítem humano `contenido_sintetico_declarado` aparece siempre que haya medios sintéticos. **Ética:** nunca se sintetiza la voz de un paciente (plantilla de testimonio → `VOZ_SINTETICA_NO_PERMITIDA`).
7. **Hallazgos corregidos en el camino:**
   - subtítulos con miles «a la colombiana» (`$180.000`, no `$180,000`);
   - el fallo del segmentador de subtítulos que **perdía un grupo y duplicaba otro**.

## Constitution Check

| Principio | Cumplimiento |
|---|---|
| I | Pausas humanas por estilo, sin silencio digital, lienzo con textura y color de marca, subtítulos sin destellos |
| II | Voz 100 % local sin red; pesos en safetensors con hash; 0 avisos OSV; generados dentro del proyecto (nunca a Drive sin `--confirmo`) |
| III | La narración y el lienzo son medios normales (huella, ingesta, línea de tiempo) marcados `sintetico` |
| V | Normalización es-CO (pesos, horas, «veintiún mil»), acento latino neutro y miles con punto |
| VI | Lo sintético se declara (§5.8); nunca voces de pacientes ni avatares de médicos (§5.9) |
| VII | La plantilla y la voz son propuestas; las puertas siguen exigiendo al usuario |

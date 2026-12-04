# Quickstart — Fase 6

```sh
# Plantillas por nicho (conocimiento/04)
uv run evp plantilla listar --nicho clinica_estetica
uv run evp plantilla mostrar --id estetica.explicativo
uv run evp plantilla aplicar -p clinica-sol/acido-hialuronico --id estetica.explicativo
#   → borrador del brief (todo inferido) + «Falta preguntar: objetivo, público, mensaje clave»
uv run evp brief guardar -p clinica-sol/acido-hialuronico --archivo <borrador completado>
uv run evp storyboard esqueleto -p clinica-sol/acido-hialuronico   # trae imagen, sonido, gráfico y legal por beat

# Versión vertical que sigue a la persona
uv run evp lt ajustes -p casas/tour --resolucion 1080x1920
uv run evp reencuadre -p casas/tour --activo si            # por defecto sigue a la persona titular
uv run evp render -p casas/tour --modo master
```

**Pruebas:**

- Unitarias: `test_plantillas` y `test_reencuadre` (camarógrafo, expresión exacta y evaluador sin `eval`).
- Integración: `test_fase6`, con la cara dibujada que camina (seguimiento, quietud, sin franjas y difuminado sobre la persona reencuadrada).

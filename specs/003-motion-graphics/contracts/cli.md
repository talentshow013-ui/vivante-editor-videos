# Contrato de la CLI `evp` — Fase 3 (añadidos)

| Comando | Qué hace |
|---|---|
| `evp recursos descargar --confirmo` | **Paso con red** (instalación): baja GSAP y las fuentes OFL de `modelos/RECURSOS.lock`, verifica sha512 + sha256 y los deja en solo lectura |
| `evp recursos verificar` | Verificación sin red |
| `evp entorno construir-imagenes --solo evp-motion --confirmo` | **Paso con red**: construye solo la imagen de motion y prueba el sandbox de Chromium |
| `evp subtitulos -p <ref> [--desactivar] [--estilo frase\|palabra_clave] [--max-caracteres 42]` | Activa o desactiva los subtítulos |
| `evp grafico agregar -p <ref> --tipo rotulo\|titulo\|cifra --texto "…" [--texto "…"] (--palabra wNNNNNN \| --tiempo-origen T) [--desplazamiento-s 0] [--duracion-s N] --motivo "…"` | Agrega un gráfico y devuelve la revisión anti-IA al momento |
| `evp grafico quitar -p <ref> --grafico gNNNN` | Lo quita (el agente no puede quitar uno del usuario) |
| `evp grafico listar -p <ref>` | Gráficos con su tiempo de programa y hold |
| `evp grafico revisar -p <ref>` | Chequeos «¿se ve IA?» sin renderizar |
| `evp motion -p <ref> [--personalidad …] [--grano N] [--motion-blur si\|no]` | Ajustes de motion |

**Errores nuevos**:

- `GRAFICOS_SE_VEN_IA` (código 1): el render se niega antes de empezar.
- `FUENTE_NO_DISPONIBLE`, `RECURSOS_FALTAN` y `RECURSOS_ALTERADOS` (código 1).
- `GRAFICOS_FALLIDOS` (código 10): por ejemplo, una excepción de JavaScript en la composición.

**Verificación**: nuevo chequeo obligatorio `graficos_anti_ia` (auditoría de cuadros: ocupación, tamaño, zona segura, fuentes y visibilidad).

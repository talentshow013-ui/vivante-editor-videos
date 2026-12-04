# Contrato CLI — Fase 6

Todos los comandos aceptan `--json` y devuelven el sobre `{ok, comando, datos, advertencias, errores}`. **Ninguno usa red.**

| Comando | Qué hace | Errores y avisos |
|---|---|---|
| `evp plantilla listar [--nicho N]` | Las plantillas del catálogo | — |
| `evp plantilla mostrar --id ID` | Beats, ritmo, música, look y legal | `PLANTILLA_NO_EXISTE` |
| `evp plantilla aplicar -p REF --id ID [--reemplazar]` | Borrador del brief con todo `inferido`, lo que falta preguntar y lo que respetó | `PLANTILLA_NO_EXISTE`; aviso `PLANTILLA_DE_OTRO_NICHO` |
| `evp reencuadre -p REF --activo si\|no [--pista tNN] [--zona-muerta 0.10] [--velocidad-max 0.6]` | Configura el camarógrafo virtual | `REENCUADRE_FUERA_DE_RANGO`, `PISTA_NO_EXISTE` |

- **Formato de salida:** se fija con `evp lt ajustes -p REF --resolucion 1080x1920` (vertical) o `1080x1350` (4:5).
- **Avisos del render:**
  - `REENCUADRE_RECOMENDADO`: salida vertical, material horizontal y sin reencuadre (queda con franjas);
  - `REENCUADRE_CON_POCA_RESOLUCION`: el recorte se amplía más de 1,5×;
  - `REENCUADRE_SIN_CARAS`: no hay caras en el medio y recorta al centro;
  - `CARAS_DETECTADAS_PARA_REENCUADRE`: detectó las caras en el equipo porque faltaban.

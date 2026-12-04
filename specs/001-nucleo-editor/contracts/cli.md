# Contrato de la CLI `evp` — Fase 1

La usan los skills de Claude Code y el usuario. Todos los mensajes para personas están en español.

## Convenciones generales

- **Referencia de proyecto**: `-p <cliente>/<proyecto>`, por ejemplo `-p clinica-aurora/lanzamiento-botox`.
- **Salida legible por máquina**: `--json` en **todos** los subcomandos devuelve un único objeto por stdout:

  ```json
  { "ok": true, "comando": "ingesta importar", "datos": { }, "advertencias": [], "errores": [] }
  ```

  Cada error tiene la forma `{ "codigo": "MEDIO_NO_DISPONIBLE", "mensaje_es": "…", "detalle": { } }`.
- **Sin `--json`**: se imprime un resumen breve en español. Los logs técnicos van a un archivo del proyecto (JSON lines, sin datos personales) y nunca a stdout.
- **Códigos de salida**:

  | Código | Significado |
  |---|---|
  | 0 | Todo bien |
  | 1 | Error de validación o de uso |
  | 2 | Recurso pendiente o no disponible (por ejemplo, un archivo solo en línea) |
  | 3 | Rechazo de seguridad (sin aislamiento, consentimiento vencido, intento de red) |
  | 4 | Chequeo obligatorio fallido (render `no_entregable`) |
  | 10 | Error interno |

- **Red**: los subcomandos que tocan medios (`ingesta`, `transcribir`, `render`, `verificar`) activan la guardia de red irrevocable del orquestador y procesan solo en contenedores con `--network none`. Si no hay aislamiento, terminan con el código 3.
- **Pasos con red**: solo `entorno construir-imagenes` y `modelos descargar` usan la red. Los dos piden `--confirmo` explícito.

## Entorno

| Comando | Qué hace | Salida principal (`datos`) |
|---|---|---|
| `evp entorno verificar` | Revisa que todo esté en orden: contenedor activo, imágenes con el digest de `IMAGENES.lock`, prueba de `--network none` en un contenedor (debe fallar el acceso a red), modelos con el SHA-256 de `MODELOS.lock` y en solo lectura, FileVault activo, guardia de red operativa | `{chequeos: [{id, resultado, detalle}], listo: bool}` |
| `evp entorno construir-imagenes --confirmo` | Construye `evp-media` y `evp-alineador` desde `contenedores/` y registra los digests | `{imagenes: [{nombre, digest}]}` |
| `evp modelos descargar --confirmo` | Descarga los modelos de `MODELOS.lock`, verifica el SHA-256 y los deja en solo lectura. Si alguna huella no coincide, aborta | `{modelos: [{archivo, sha256, ok}]}` |

## Clientes y perfil

| Comando | Qué hace |
|---|---|
| `evp cliente crear --nombre "Clínica Aurora" --nicho clinica_estetica --carpeta <ruta Drive>` | Crea el cliente y las subcarpetas en Drive (`01-brutos … 04-entregas`) y en el espacio de trabajo |
| `evp cliente listar` | Lista los clientes |
| `evp perfil mostrar -c <cliente>` | Muestra el perfil de marca |
| `evp perfil guardar -c <cliente> --archivo perfil.json` | Valida y guarda el perfil. Rechaza SF Pro, la fuente del sistema y las tipografías sin prueba de licencia (código 1, `TIPOGRAFIA_NO_PERMITIDA` o `LICENCIA_SIN_PRUEBA`) |

## Proyectos

| Comando | Qué hace |
|---|---|
| `evp proyecto crear -c <cliente> --nombre <n> [--datos-salud] [--consentimiento-id X --titular COD --alcance "…" --vence AAAA-MM-DD]` | Crea el proyecto. En clínicas, `--datos-salud` viene activado por defecto y exige los datos de consentimiento |
| `evp proyecto estado -p <c>/<p>` | Muestra el estado completo: versión vigente, medios y sus estados, candidatos pendientes, renders y aprobaciones. Es lo que el agente lee al **retomar** |
| `evp proyecto cerrar -p <c>/<p> [--borrar-derivados] [--conservar-entregas]` | Cierra el proyecto. Con `--borrar-derivados` elimina copias de trabajo, proxies, transcripciones y renders intermedios (FR-044) |
| `evp proyecto reabrir -p <c>/<p>` | Reabre el proyecto y vuelve a verificar las huellas de los medios |

## Ingesta

| Comando | Qué hace | Errores típicos |
|---|---|---|
| `evp ingesta importar -p <c>/<p> <ruta>…` | Importa archivos o carpetas: huella, sonda técnica, normalización (VFR→CFR, HDR→SDR), proxy, audio de trabajo e informe. Es idempotente por huella | `MEDIO_NO_DISPONIBLE` (código 2, archivo *dataless* o en sincronización), `MEDIO_DUPLICADO` (advertencia, reutiliza el registro), `MEDIO_NO_SOPORTADO` / `MEDIO_CORRUPTO` (código 1) |
| `evp ingesta estado -p <c>/<p>` | Muestra el estado de cada medio y el resumen de su informe | — |

## Transcripción y candidatos

| Comando | Qué hace |
|---|---|
| `evp transcribir -p <c>/<p> [--medio <sha256> \| --todos] [--sin-alineador]` | Transcribe en local con whisper.cpp y la alineación CTC. Detecta silencios, respiraciones, muletillas y retomas. **Nunca crea cortes** |
| `evp candidatos listar -p <c>/<p> [--tipo muletilla\|retoma\|falso_arranque\|silencio_largo\|sonido_no_transcrito] [--estado pendiente]` | Lista los candidatos con su contexto (palabras antes y después), confianza y motivo |
| `evp candidatos descartar -p <c>/<p> --candidato <id>` | Marca un candidato como descartado |

## Línea de tiempo (`lt`)

Toda operación que cambia el estado crea una **versión nueva** y regenera la vista resuelta.

| Comando | Qué hace |
|---|---|
| `evp lt crear -p <c>/<p> --medios <sha256>…` | Crea la pista principal con los medios en orden |
| `evp lt mostrar -p <c>/<p> [--resuelta] [--version N]` | Muestra la fuente de verdad o su vista resuelta |
| `evp lt corte proponer -p … --clip <k> --inicio S --fin S --categoria <c> --motivo "…" [--desde-candidato <id>] [--confianza X] [--origen agente\|usuario]` | Crea un corte en estado `candidato`, con sus bordes ya ajustados (FR-028) y el ajuste registrado |
| `evp lt corte aprobar -p … --corte <id> [--origen usuario]` | Aprueba el corte y recalcula todo lo que depende de él |
| `evp lt corte rechazar -p … --corte <id> [--origen usuario]` | Rechaza el corte y recalcula |
| `evp lt corte editar -p … --corte <id> --inicio S --fin S --origen usuario` | Edición manual del usuario. El corte queda `bloqueado` |
| `evp lt deshacer -p …` | Crea una versión igual a la anterior |
| `evp lt versiones -p …` | Muestra el historial: número, autor, fecha, descripción y hash |
| `evp lt volver -p … --version N` | Crea una versión nueva con el contenido de la versión N |
| `evp lt validar -p …` | Aplica las reglas de [data-model.md §Reglas de validación](../data-model.md) |

**Protecciones** (FR-031):
- Con `--origen agente`, cualquier operación sobre un elemento `bloqueado` o con `origen: usuario` termina con código 1 y error `ELEMENTO_DEL_USUARIO`.
- Si `linea-de-tiempo.json` se editó a mano, primero se registra esa edición como versión del usuario.

## Render y verificación

| Comando | Qué hace |
|---|---|
| `evp render -p … --modo previsualizacion\|master [--version N] [--destino redes]` | Renderiza en el contenedor aislado (`--network none`) y genera el informe de verificación. Si el aislamiento o el consentimiento no son válidos, termina con código 3 |
| `evp verificar -p … --render <id>` | Vuelve a verificar un render existente: huellas, sonda, loudness, clics y chequeos |
| `evp entregar -p … --render <id> --confirmo` | Copia a `04-entregas` en Drive, lo que significa **subir a la nube**. Solo funciona con `--confirmo` y con un veredicto `entregable`. Registra quién aprobó y cuándo |

Las salidas de `render` y `verificar` tienen el formato de [informes.md](informes.md).

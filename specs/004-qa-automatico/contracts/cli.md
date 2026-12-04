# Contrato de la CLI `evp` — Fase 4 (añadidos)

| Comando | Qué hace |
|---|---|
| `evp legal revisar -p <ref>` | Checklist legal del nicho, con los hallazgos y su tiempo de programa |
| `evp legal confirmar -p <ref> --item <id> [--nota "…"]` | **Solo el usuario**: confirma un punto humano (`mayores_de_18`, `antes_despues_protocolo`, `testimonio_pagado_declarado`, `sin_pantallas_ni_documentos`, `profesional_con_credencial`, `renders_rotulados`, `dron_operador_certificado`) |
| `evp legal confirmar -p <ref> --item <id> --acepto-riesgo --nota "…"` | **Solo el usuario**: acepta un riesgo automático. La entrega sale «PENDIENTE-REVISION-LEGAL» |
| `evp privacidad detectar -p <ref> [--medio <sha>]` | Detecta caras localmente y propone al titular |
| `evp privacidad difuminar -p <ref> (--pista <medio>:<tNN> … \| --todas-menos-principal)` | Marca las pistas que se difuminan en el render |
| `evp privacidad consentir -p <ref> --pista <medio>:<tNN>` | **Solo el usuario**: esa persona tiene consentimiento |
| `evp grafico agregar … --tipo legal` | Texto legal (condiciones, «resultados pueden variar») |
| `evp grafico agregar … --fuente "…"` | Fuente del dato (obligatoria en cifras) |
| `evp grafico agregar … --tipo titulo --detras-de-persona` | Título detrás de la silueta |
| `evp revisor paquete -p <ref> --render rNNNN` | Prepara el paquete del revisor independiente |
| `evp revisor registrar -p <ref> --render rNNNN --archivo veredicto.json` | Registra el veredicto del subagente `revisor-video` |
| `evp entorno construir-imagenes --solo evp-vision --confirmo` | **Paso con red**: construye la imagen de visión |

**Verificación (chequeos nuevos)**:

- Obligatorios: `checklist_legal` (falla o pendiente), `sin_destellos`, `sin_cuadros_negros`, `sin_cuadros_fantasma`, `sin_tramos_muy_cortos`, `contraste_texto`, `privacidad_caras` (en proyectos con datos de salud) y `revision_independiente` (en máster; pendiente si no hay veredicto).

**`entregar`** se niega con:

- `FALTA_REVISION_INDEPENDIENTE` o `REVISION_CON_HALLAZGOS` (máster);
- `NO_ENTREGABLE_LEGAL`;
- `CHECKLIST_LEGAL_PENDIENTE`.

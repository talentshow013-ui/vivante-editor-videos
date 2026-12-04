# Origen del código de terceros de evp-voz

- **Proyecto:** resemble-ai/chatterbox (26.601★, MIT, empresa Resemble AI).
- **Commit auditado:** `5de7a54aa4e5e2baadb0182dde554908b48b85c2` (2026-07-21).
- **Verificación:** los 51 archivos de `src/chatterbox/` y `LICENSE` se descargaron por la API de GitHub y cada uno coincide con el hash git (blob) del árbol de ese commit. Lista completa en `terceros/arbol.txt`.
- **Cambios (mínimos, documentados):**
  1. Se borraron `tts.py`, `vc.py` y `tts_turbo.py`, que no se usan (menos superficie).
  2. `__init__.py` solo exporta el modelo multilingüe. El original importaba los módulos borrados y llamaba a `importlib.metadata.version("chatterbox-tts")`.
- **No se usa** `from_pretrained` ni `snapshot_download`: `evp-voz/voz.py` carga los pesos desde rutas locales, en safetensors, verificados por SHA-256 en `modelos/MODELOS.lock`.
- **Licencia:** MIT (`terceros/LICENSE`). Hay que conservar el aviso de copyright.

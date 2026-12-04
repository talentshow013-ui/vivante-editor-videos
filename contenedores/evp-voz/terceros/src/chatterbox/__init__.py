# Parche del Editor de Videos Pro (ver ../../ORIGEN.md): solo el modelo multilingüe. El original importaba también
# tts, vc y tts_turbo (no se usan) y leía la versión del paquete instalado.
from .mtl_tts import SUPPORTED_LANGUAGES, ChatterboxMultilingualTTS

__all__ = ["SUPPORTED_LANGUAGES", "ChatterboxMultilingualTTS"]

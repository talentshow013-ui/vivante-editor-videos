"""whisper.cpp en evp-media (sin red) → palabras con tiempos aproximados y segmentos (research R4).

Con el VAD activo, whisper.cpp da los segmentos en tiempo original pero los tokens en tiempo
"recortado" por el VAD. La tabla de correspondencia se lee de su log (vad_segment_info).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno
from evp.seguridad.contenedor import Montaje, por_defecto

MODELO = "/modelos/whisper-large-v3-turbo/ggml-large-v3-turbo.bin"
VAD = "/modelos/silero-vad/ggml-silero-v5.1.2.bin"
PROMPT_MULETILLAS = "Eh, este, o sea, mmm, pues, bueno, ¿sí?"
_VAD_RE = re.compile(r"orig_start:\s*([\d.]+),\s*orig_end:\s*([\d.]+),\s*vad_start:\s*([\d.]+),"
                     r"\s*vad_end:\s*([\d.]+)")


def preparar_audio_16k(audio_trabajo: Path, destino: Path) -> Path:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-hide_banner", "-y", "-i", f"/entrada/{audio_trabajo.name}",
        "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", "/salida/a16k.wav"],
        montajes=[Montaje(audio_trabajo.parent, "/entrada")], salida_rw=destino, timeout_s=3600)
    if r.codigo != 0:
        raise ErrorInterno("AUDIO_16K_FALLIDO", "No se pudo preparar el audio para transcribir.")
    return destino / "a16k.wav"


def ejecutar_whisper(carpeta: Path) -> tuple[dict, str]:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "whisper-cli", "-m", MODELO, "-l", "es", "-t", str(config.CONFIG.recursos.hilos_codificacion),
        "-ojf", "-of", "/salida/whisper", "--vad", "--vad-model", VAD,
        "--prompt", PROMPT_MULETILLAS, "/salida/a16k.wav"],
        montajes=[Montaje(config.carpeta_modelos(), "/modelos")], salida_rw=carpeta, timeout_s=6 * 3600)
    if r.codigo != 0 or not (carpeta / "whisper.json").exists():
        raise ErrorInterno("WHISPER_FALLIDO", "La transcripción local falló.", {"final": r.errores[-600:]})
    return json.loads((carpeta / "whisper.json").read_text(encoding="utf-8")), r.errores


def mapa_vad(log: str) -> list[tuple[float, float, float, float]]:
    """(vad_ini, vad_fin, orig_ini, orig_fin) ordenado por tiempo VAD."""
    filas = [(float(m[2]), float(m[3]), float(m[0]), float(m[1])) for m in _VAD_RE.findall(log)]
    return sorted(filas)


def vad_a_original(t: float, mapa: list[tuple[float, float, float, float]]) -> float:
    if not mapa:
        return t
    for i, (va, vb, oa, _ob) in enumerate(mapa):
        if t < va:
            if i == 0:
                return max(0.0, oa - (va - t))
            pva, pvb, poa, pob = mapa[i - 1]
            frac = (t - pvb) / (va - pvb) if va > pvb else 0.0
            return pob + frac * (oa - pob)
        if t <= vb:
            return oa + (t - va)
    va, vb, oa, ob = mapa[-1]
    return ob + (t - vb)


def palabras_y_segmentos(d: dict, mapa: list) -> tuple[list[dict], list[dict]]:
    palabras: list[dict] = []
    segmentos: list[dict] = []
    for seg in d.get("transcription", []):
        idx_ini = len(palabras)
        for tok in seg.get("tokens", []):
            txt = tok.get("text", "")
            if txt.startswith("[_") or not txt.strip():
                continue
            ini = vad_a_original(tok["offsets"]["from"] / 1000, mapa)
            fin = vad_a_original(tok["offsets"]["to"] / 1000, mapa)
            p = float(tok.get("p", 0.0))
            if txt.startswith(" ") or not palabras or len(palabras) == idx_ini:
                palabras.append({"texto": txt.strip(), "inicio_s": ini, "fin_s": max(fin, ini + 0.01),
                                 "_p": [p]})
            else:
                w = palabras[-1]
                w["texto"] += txt
                w["fin_s"] = max(w["fin_s"], fin)
                w["_p"].append(p)
        if len(palabras) > idx_ini:
            segmentos.append({"inicio_s": seg["offsets"]["from"] / 1000, "fin_s": seg["offsets"]["to"] / 1000,
                              "desde": idx_ini, "hasta": len(palabras)})
    for w in palabras:
        w["confianza"] = round(sum(w["_p"]) / len(w["_p"]), 4)
        del w["_p"]
    return palabras, segmentos

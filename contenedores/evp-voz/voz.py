"""evp-voz: narración en español latino con Chatterbox Multilingual (ajuste fino es-mx-latam). Sin red.

Uso (dentro del contenedor, siempre con --network none):
    python /app/voz.py /salida/pedido.json

pedido.json:
    {"modelos": {"base": "/modelos/chatterbox", "latam": "/modelos/chatterbox-es-latam"},
     "idioma": "es", "exageracion": 0.5, "cfg": 0.5, "temperatura": 0.8, "hilos": 8,
     "frases": [{"id": "f001", "texto": "…", "semilla": 1234}]}

Salida en la misma carpeta del pedido: <id>.wav (float32, 24 kHz, mono, con marca de agua Perth) e informe.json.
Los pesos se cargan SOLO desde rutas locales y en safetensors; la voz base (conds.pt) con weights_only=True.
Nunca se llama a from_pretrained ni a snapshot_download.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from chatterbox.models.s3gen import S3Gen
from chatterbox.models.t3 import T3
from chatterbox.models.t3.modules.t3_config import T3Config
from chatterbox.models.tokenizers import MTLTokenizer
from chatterbox.models.voice_encoder import VoiceEncoder
from chatterbox.mtl_tts import ChatterboxMultilingualTTS, Conditionals
from safetensors.torch import load_file

MAX_FRASES = 400
MAX_TEXTO = 400


def cargar(base: Path, latam: Path) -> tuple[ChatterboxMultilingualTTS, dict]:
    ve = VoiceEncoder()
    ve.load_state_dict(load_file(base / "ve.safetensors"))
    ve.eval()
    t3 = T3(T3Config.multilingual())
    t3.load_state_dict(load_file(latam / "t3_es_mx_latam.safetensors"))
    t3.eval()
    s3gen = S3Gen()
    faltan, sobran = s3gen.load_state_dict(load_file(latam / "s3gen_v3.safetensors"), strict=False)
    s3gen.eval()
    tokenizador = MTLTokenizer(str(latam / "grapheme_mtl_merged_expanded_v1.json"))
    conds = Conditionals.load(base / "conds.pt", map_location="cpu")   # weights_only=True dentro
    modelo = ChatterboxMultilingualTTS(t3, s3gen, ve, tokenizador, "cpu", conds=conds)
    return modelo, {"s3gen_claves_faltantes": list(faltan)[:20], "s3gen_n_faltantes": len(faltan),
                    "s3gen_claves_sobrantes": list(sobran)[:20], "s3gen_n_sobrantes": len(sobran)}


def main(ruta_pedido: str) -> int:
    ruta = Path(ruta_pedido)
    pedido = json.loads(ruta.read_text(encoding="utf-8"))
    frases = pedido["frases"]
    if not isinstance(frases, list) or not 0 < len(frases) <= MAX_FRASES:
        raise ValueError("frases: entre 1 y 400")
    salida = ruta.parent
    torch.set_num_threads(int(pedido.get("hilos", 8)))
    t0 = time.time()
    modelo, info = cargar(Path(pedido["modelos"]["base"]), Path(pedido["modelos"]["latam"]))
    informe = {"ok": True, "modelo": "chatterbox-multilingual-v3 + es-mx-latam", "sr": modelo.sr,
               "carga_s": round(time.time() - t0, 2), **info, "frases": []}
    for f in frases:
        texto = str(f["texto"])
        if not texto.strip() or len(texto) > MAX_TEXTO:
            raise ValueError(f"texto inválido en {f['id']}")
        nombre = str(f["id"])
        if not nombre.isalnum() or len(nombre) > 16:
            raise ValueError("id inválido")
        torch.manual_seed(int(f["semilla"]))
        np.random.seed(int(f["semilla"]) % (2 ** 32))
        t1 = time.time()
        wav = modelo.generate(texto, language_id=pedido.get("idioma", "es"),
                              exaggeration=float(pedido.get("exageracion", 0.5)),
                              cfg_weight=float(pedido.get("cfg", 0.5)),
                              temperature=float(pedido.get("temperatura", 0.8)))
        audio = wav.squeeze(0).numpy().astype(np.float32)
        sf.write(str(salida / f"{nombre}.wav"), audio, modelo.sr, subtype="FLOAT")
        marca = float(modelo.watermarker.get_watermark(audio, sample_rate=modelo.sr))   # verificación de la marca
        informe["frases"].append({"id": nombre, "duracion_s": round(len(audio) / modelo.sr, 3), "marca_agua": marca,
                                  "rms": round(float(np.sqrt(np.mean(audio ** 2))) if len(audio) else 0.0, 5),
                                  "pico": round(float(np.max(np.abs(audio))) if len(audio) else 0.0, 5),
                                  "segundos": round(time.time() - t1, 2)})
    (salida / "informe.json").write_text(json.dumps(informe, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({"ok": True, "frases": len(informe["frases"]), "carga_s": informe["carga_s"]}))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1]))
    except Exception as e:  # el host solo ve un JSON de error (sin rutas ni texto del cliente)
        print(json.dumps({"ok": False, "error": f"{type(e).__name__}: {str(e)[:300]}"}))
        sys.exit(1)

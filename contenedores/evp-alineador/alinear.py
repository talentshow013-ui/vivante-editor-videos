"""Alineación forzada CTC (wav2vec2 español) con Viterbi propio. Corre dentro de evp-alineador.

Entrada por stdin (JSON):
  {"audio": "/entrada/audio16k.wav", "modelo": "/modelos/wav2vec2-es",
   "segmentos": [{"inicio_s": 0.0, "fin_s": 4.2, "palabras": [{"id": "w000001", "texto": "hola"}]}]}
Salida por stdout (JSON): {"palabras": [{"id", "inicio_s", "fin_s", "confianza", "alineada"}], ...}

Modo auditoría: `alinear.py --verificar-equivalencia <pytorch_model.bin> <model.safetensors>`
carga el .bin con torch.load(weights_only=True) y compara todos los tensores.

Las funciones de alineación son numpy puro (se prueban en el host sin torch).
"""

from __future__ import annotations

import json
import sys
import unicodedata
import wave

import numpy as np

SEG_POR_CUADRO_W2V2 = 320 / 16000  # stride del extractor convolucional de wav2vec2
CONFIANZA_INTERPOLADA = 0.3
MAX_SEGMENTO_S = 30.0


def normalizar_para_vocab(texto: str, vocab: dict[str, int]) -> str:
    """Minúsculas NFC y solo caracteres del vocabulario (conserva á é í ó ú ñ ü)."""
    t = unicodedata.normalize("NFC", texto.lower())
    return "".join(ch for ch in t if ch in vocab and ch not in ("|", "<pad>"))


def _viterbi_ctc(lp: np.ndarray, objetivo: list[int], blanco: int) -> list[int] | None:
    """Devuelve, por cuadro, el índice del token objetivo (o -1 si es blanco). None si no cabe."""
    T = lp.shape[0]
    L = len(objetivo)
    if L == 0:
        return None
    ext = [blanco]
    for tok in objetivo:
        ext += [tok, blanco]
    S = len(ext)
    ext_a = np.array(ext)
    neg = -np.inf
    alfa = np.full((T, S), neg)
    atras = np.zeros((T, S), dtype=np.int8)
    alfa[0, 0] = lp[0, ext[0]]
    if S > 1:
        alfa[0, 1] = lp[0, ext[1]]
    salto2 = np.zeros(S, dtype=bool)
    for s in range(2, S):
        salto2[s] = ext[s] != blanco and ext[s] != ext[s - 2]
    for t in range(1, T):
        previo = alfa[t - 1]
        c0 = previo
        c1 = np.concatenate(([neg], previo[:-1]))
        c2 = np.concatenate(([neg, neg], previo[:-2]))
        c2 = np.where(salto2, c2, neg)
        cand = np.stack([c0, c1, c2])
        mejor = np.argmax(cand, axis=0)
        alfa[t] = cand[mejor, np.arange(S)] + lp[t, ext_a]
        atras[t] = mejor
    finales = [S - 1, S - 2] if S > 1 else [S - 1]
    s = max(finales, key=lambda i: alfa[T - 1, i])
    if not np.isfinite(alfa[T - 1, s]):
        return None
    estados = [0] * T
    for t in range(T - 1, -1, -1):
        estados[t] = s
        s -= int(atras[t, s])
    return [(e - 1) // 2 if e % 2 == 1 else -1 for e in estados]


def alinear_palabras(lp: np.ndarray, palabras: list[str], vocab: dict[str, int],
                     seg_por_cuadro: float = SEG_POR_CUADRO_W2V2, desplazamiento_s: float = 0.0,
                     blanco_simbolo: str = "<pad>", separador: str = "|") -> list[dict]:
    """Alinea `palabras` (ya normalizadas o no) sobre las log-probabilidades `lp` (T x C)."""
    blanco = vocab[blanco_simbolo]
    sep = vocab.get(separador)
    normalizadas = [normalizar_para_vocab(p, vocab) for p in palabras]
    objetivo: list[int] = []
    duenio: list[int] = []  # índice de palabra de cada token objetivo (-1 = separador)
    alineables = [i for i, n in enumerate(normalizadas) if n]
    for k, i in enumerate(alineables):
        if k > 0 and sep is not None:
            objetivo.append(sep)
            duenio.append(-1)
        for ch in normalizadas[i]:
            objetivo.append(vocab[ch])
            duenio.append(i)
    resultado = [{"indice": i, "alineada": False, "confianza": 0.0, "cuadro_inicio": None,
                  "cuadro_fin": None, "inicio_s": None, "fin_s": None} for i in range(len(palabras))]
    ruta = _viterbi_ctc(lp, objetivo, blanco) if objetivo else None
    if ruta is not None:
        cuadros: dict[int, list[int]] = {}
        for t, idx_tok in enumerate(ruta):
            if idx_tok >= 0 and duenio[idx_tok] >= 0:
                cuadros.setdefault(duenio[idx_tok], []).append(t)
        probs = np.exp(lp)
        for i, ts in cuadros.items():
            ini, fin = min(ts), max(ts) + 1
            toks = [objetivo[ruta[t]] for t in ts]
            conf = float(np.mean([probs[t, tok] for t, tok in zip(ts, toks, strict=True)]))
            resultado[i].update(alineada=True, confianza=round(conf, 4), cuadro_inicio=ini,
                                cuadro_fin=fin, inicio_s=desplazamiento_s + ini * seg_por_cuadro,
                                fin_s=desplazamiento_s + fin * seg_por_cuadro)
    _interpolar(resultado, lp.shape[0] * seg_por_cuadro, desplazamiento_s)
    return resultado


def _interpolar(res: list[dict], duracion_s: float, desplazamiento_s: float) -> None:
    """Las palabras no alineables reparten el hueco entre sus vecinas alineadas."""
    n = len(res)
    i = 0
    while i < n:
        if res[i]["alineada"]:
            i += 1
            continue
        j = i
        while j < n and not res[j]["alineada"]:
            j += 1
        izq = res[i - 1]["fin_s"] if i > 0 and res[i - 1]["alineada"] else desplazamiento_s
        der = res[j]["inicio_s"] if j < n and res[j]["alineada"] else desplazamiento_s + duracion_s
        der = max(der, izq)
        paso = (der - izq) / (j - i)
        for k in range(i, j):
            res[k].update(inicio_s=izq + (k - i) * paso, fin_s=izq + (k - i + 1) * paso,
                          confianza=CONFIANZA_INTERPOLADA)
        i = j


# --- Parte que requiere torch/transformers (solo dentro del contenedor) -------------------------
def _leer_wav_16k(ruta: str) -> np.ndarray:
    with wave.open(ruta, "rb") as w:
        if w.getframerate() != 16000 or w.getnchannels() != 1 or w.getsampwidth() != 2:
            raise ValueError("se espera WAV PCM s16 mono a 16 kHz")
        datos = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")
    return datos.astype(np.float32) / 32768.0


def _cargar_modelo(carpeta: str):
    import torch
    from transformers import Wav2Vec2ForCTC

    torch.set_num_threads(int(__import__("os").environ.get("OMP_NUM_THREADS", "8")))
    modelo = Wav2Vec2ForCTC.from_pretrained(carpeta, local_files_only=True, use_safetensors=True,
                                            trust_remote_code=False)
    modelo.eval()
    with open(f"{carpeta}/vocab.json", encoding="utf-8") as f:
        vocab = json.load(f)
    return modelo, vocab


def _emisiones(modelo, audio: np.ndarray) -> tuple[np.ndarray, float]:
    import torch

    x = (audio - audio.mean()) / np.sqrt(audio.var() + 1e-7)
    with torch.inference_mode():
        logits = modelo(torch.from_numpy(x[None, :].astype(np.float32))).logits[0]
        lp = torch.log_softmax(logits, dim=-1).double().numpy()
    return lp, (len(audio) / 16000) / lp.shape[0]


def alinear_desde_stdin() -> dict:
    pedido = json.load(sys.stdin)
    audio = _leer_wav_16k(pedido["audio"])
    modelo, vocab = _cargar_modelo(pedido["modelo"])
    salida = []
    for seg in pedido["segmentos"]:
        ini = max(0.0, float(seg["inicio_s"]))
        fin = min(len(audio) / 16000, float(seg["fin_s"]))
        palabras = seg["palabras"]
        if fin - ini > MAX_SEGMENTO_S or fin <= ini or not palabras:
            for p in palabras:
                salida.append({"id": p["id"], "alineada": False, "confianza": 0.0,
                               "inicio_s": None, "fin_s": None})
            continue
        trozo = audio[int(ini * 16000):int(fin * 16000)]
        lp, spc = _emisiones(modelo, trozo)
        res = alinear_palabras(lp, [p["texto"] for p in palabras], vocab, seg_por_cuadro=spc,
                               desplazamiento_s=ini)
        for p, r in zip(palabras, res, strict=True):
            salida.append({"id": p["id"], "alineada": r["alineada"], "confianza": r["confianza"],
                           "inicio_s": r["inicio_s"], "fin_s": r["fin_s"]})
    return {"palabras": salida}


def verificar_equivalencia(ruta_bin: str, ruta_st: str) -> dict:
    import torch
    from safetensors.torch import load_file

    st = load_file(ruta_st)
    ref = torch.load(ruta_bin, map_location="cpu", weights_only=True)
    solo_st = sorted(set(st) - set(ref))
    solo_bin = sorted(set(ref) - set(st))
    distintos = [k for k in sorted(set(st) & set(ref)) if not torch.equal(st[k], ref[k])]
    return {"tensores_safetensors": len(st), "tensores_bin": len(ref), "solo_en_safetensors": solo_st,
            "solo_en_bin": solo_bin, "distintos": distintos,
            "iguales": not distintos and not solo_st}


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--verificar-equivalencia":
        print(json.dumps(verificar_equivalencia(sys.argv[2], sys.argv[3]), ensure_ascii=False))
    else:
        print(json.dumps(alinear_desde_stdin(), ensure_ascii=False))

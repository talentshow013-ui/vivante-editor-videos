#!/usr/bin/env python3
"""Visión local de evp (dentro de evp-vision, sin red). Solo lee cuadros CRUDOS RGB24 producidos por nuestro FFmpeg.

Uso:
  vision.py caras   <cuadros.rgb> <ancho> <alto> <modelo.onnx> <salida.json>
  vision.py silueta <cuadros.rgb> <ancho> <alto> <modelo.onnx> <salida.gray>

- caras: YuNet (OpenCV FaceDetectorYN) → [{"n": cuadro, "caras": [[x, y, w, h, confianza], ...]}] en píxeles.
- silueta: MODNet (onnxruntime) → máscara 0–255 por cuadro, del mismo tamaño que la entrada (gris de 8 bits).
Nunca abre archivos de video ni imágenes del cliente: solo el volcado crudo de cuadros.
"""

from __future__ import annotations

import json
import sys

import numpy as np

UMBRAL_CARA = 0.6


def _cuadros(ruta: str, ancho: int, alto: int) -> np.ndarray:
    datos = np.memmap(ruta, dtype=np.uint8, mode="r")
    tam = ancho * alto * 3
    if len(datos) % tam:
        raise SystemExit("volcado de cuadros con tamaño inválido")
    return datos.reshape(-1, alto, ancho, 3)


def caras(ruta: str, ancho: int, alto: int, modelo: str, salida: str) -> None:
    import cv2

    detector = cv2.FaceDetectorYN.create(modelo, "", (ancho, alto), UMBRAL_CARA, 0.3, 5000)
    resultado = []
    for n, rgb in enumerate(_cuadros(ruta, ancho, alto)):
        bgr = np.ascontiguousarray(rgb[..., ::-1])
        _, encontradas = detector.detect(bgr)
        lista = [] if encontradas is None else [[round(float(f[0]), 1), round(float(f[1]), 1), round(float(f[2]), 1),
                                                  round(float(f[3]), 1), round(float(f[14]), 3)] for f in encontradas]
        resultado.append({"n": n, "caras": lista})
    with open(salida, "w", encoding="utf-8") as f:
        json.dump(resultado, f)


def silueta(ruta: str, ancho: int, alto: int, modelo: str, salida: str) -> None:
    import cv2
    import onnxruntime as ort

    ort.disable_telemetry_events()  # constitución II: cero telemetría por configuración (además, sin red)
    ort.set_default_logger_severity(3)
    opciones = ort.SessionOptions()
    opciones.intra_op_num_threads = 8
    sesion = ort.InferenceSession(modelo, sess_options=opciones, providers=["CPUExecutionProvider"])
    entrada = sesion.get_inputs()[0].name
    # MODNet: lado corto a 512 y múltiplos de 32; normalización (x − 0,5) / 0,5.
    escala = 512 / min(ancho, alto)
    w32, h32 = max(32, int(round(ancho * escala / 32)) * 32), max(32, int(round(alto * escala / 32)) * 32)
    with open(salida, "wb") as f:
        for rgb in _cuadros(ruta, ancho, alto):
            x = cv2.resize(np.asarray(rgb), (w32, h32), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
            x = ((x - 0.5) / 0.5).transpose(2, 0, 1)[None]
            mate = sesion.run(None, {entrada: x})[0][0, 0]
            mate = cv2.resize(mate, (ancho, alto), interpolation=cv2.INTER_LINEAR)
            f.write(np.clip(mate * 255 + 0.5, 0, 255).astype(np.uint8).tobytes())


def main() -> int:
    if len(sys.argv) != 7 or sys.argv[1] not in ("caras", "silueta"):
        print(__doc__, file=sys.stderr)
        return 2
    _, orden, ruta, ancho, alto, modelo, salida = sys.argv
    (caras if orden == "caras" else silueta)(ruta, int(ancho), int(alto), modelo, salida)
    return 0


if __name__ == "__main__":
    sys.exit(main())

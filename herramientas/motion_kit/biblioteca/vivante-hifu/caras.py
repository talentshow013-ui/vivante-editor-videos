"""Cara por cuadro (YuNet en evp-vision, sin red) → comp/caras.json [[cx, cy, alto], …] en px del cuadro vivo 1350x2400, suavizado."""
import json
from pathlib import Path
import numpy as np
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
c = por_defecto(); N = len(list((B / "comp/vivo").glob("*.jpg"))); W, H, PASO = 540, 960, 3
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-start_number", "0", "-framerate", "30", "-i", "/v/%06d.jpg", "-vf", f"select='not(mod(n\\,{PASO}))',scale={W}:{H}",
               "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "/salida/cuadros.rgb"], montajes=[Montaje(B / "comp/vivo", "/v")], salida_rw=B / "tmp", timeout_s=900)
assert r.codigo == 0, r.errores[-300:]
r = c.ejecutar(config.IMAGEN_VISION, ["caras", "/entrada/cuadros.rgb", str(W), str(H), "/modelos/yunet/face_detection_yunet_2023mar.onnx", "/salida/caras_raw.json"],
               montajes=[Montaje(B / "tmp", "/entrada"), Montaje(config.carpeta_modelos(), "/modelos")], salida_rw=B / "tmp", timeout_s=1800)
assert r.codigo == 0, r.errores[-300:]
(B / "tmp/cuadros.rgb").unlink()
d = json.loads((B / "tmp/caras_raw.json").read_text()); k = 1350 / W
cx, cy, ch = [], [], []
for x in d:
    cs = sorted(x["caras"], key=lambda q: -q[4])
    if cs and cs[0][4] > 0.6: a, b, w_, h_ = cs[0][:4]; cx.append((a + w_ / 2) * k); cy.append((b + h_ / 2) * k); ch.append(h_ * k)
    else: cx.append(np.nan); cy.append(np.nan); ch.append(np.nan)
cx, cy, ch = map(np.array, (cx, cy, ch)); idx = np.arange(len(cx))
print("muestras", len(cx), "con cara", int((~np.isnan(cx)).sum()), "· cy mediana", int(np.nanmedian(cy)), "· alto cara", int(np.nanmedian(ch)))
fill = lambda v: np.interp(idx, idx[~np.isnan(v)], v[~np.isnan(v)])
def suave(v, n=3): p = np.pad(v, n, mode="edge"); return np.convolve(p, np.ones(2 * n + 1) / (2 * n + 1), mode="same")[n:-n]
cx, cy, ch = (suave(fill(v)) for v in (cx, cy, ch)); t = np.arange(N) / PASO
(B / "comp/caras.json").write_text(json.dumps([[round(float(np.interp(q, idx, v)), 1) for v in (cx, cy, ch)] for q in t]))

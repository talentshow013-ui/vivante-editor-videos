"""Silueta MODNet (evp-vision, sin red) para los tramos de programa dados → comp/mate/NNNNNN.png (alfa). Uso: mates.py 0.0-3.6 20.0-22.0"""
import shutil
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
c = por_defecto(); (B / "comp/mate").mkdir(exist_ok=True); tmp = B / "tmp/m"; tmp.mkdir(parents=True, exist_ok=True)
for tr in sys.argv[1:]:
    a, b = (round(float(x) * 30) for x in tr.split("-")); k = b - a
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-start_number", str(a), "-i", "/v/%06d.jpg", "-frames:v", str(k), "-vf", "scale=640:1138,format=rgb24",
                   "-f", "rawvideo", "/salida/cuadros.rgb"], montajes=[Montaje(B / "comp/vivo", "/v")], salida_rw=tmp, timeout_s=900)
    assert r.codigo == 0, r.errores[-300:]
    r = c.ejecutar(config.IMAGEN_VISION, ["silueta", "/entrada/cuadros.rgb", "640", "1138", "/modelos/modnet/model.onnx", "/salida/mate.gray"],
                   montajes=[Montaje(tmp, "/entrada"), Montaje(config.carpeta_modelos(), "/modelos")], salida_rw=tmp, timeout_s=3600)
    assert r.codigo == 0, r.errores[-300:]
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "640x1138", "-i", "/m/mate.gray", "-filter_complex",
                   "[0:v]lut=y='clip((val-40)*1.4,0,255)'[k];color=black:s=640x1138,format=gray[n];[n][k]alphamerge,format=rgba", "-frames:v", str(k), "-start_number", str(a), "/salida/%06d.png"],
                   montajes=[Montaje(tmp, "/m")], salida_rw=B / "comp/mate", timeout_s=900)
    assert r.codigo == 0, r.errores[-300:]
    for f in tmp.glob("*"): f.unlink()
    print("tramo", tr, k, "siluetas")

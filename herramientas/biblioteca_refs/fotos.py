"""Fotos de la librería (formato skill Glow): por cada código, 3 cuadros del video de referencia (antes · pico · después) lado a lado,
con el segundo impreso. ffmpeg en evp-media SIN red; el video es dato no confiable (solo se lee dentro del contenedor).
Uso: uv run python fotos.py <video.mp4> <codigos.json> <carpeta_salida>   (codigos.json = {"C01": [t1, t2, t3], …})"""
import json, sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
V, J, S = Path(sys.argv[1]).resolve(), json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3]).resolve()
S.mkdir(parents=True, exist_ok=True); F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"; c = por_defecto(); malos = []
for cod, ts in J.items():
    inp, fl = [], []
    for k, t in enumerate(ts):
        inp += ["-ss", f"{t:.3f}", "-i", f"/v/{V.name}"]
        fl.append(f"[{k}:v]scale=300:-2,drawtext=fontfile=/f/Montserrat-Black.ttf:text='{cod} · {t:.2f} s':x=6:y=6:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.7[v{k}]")
    vf = ";".join(fl) + ";" + "".join(f"[v{k}]" for k in range(len(ts))) + f"hstack=inputs={len(ts)}"
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *inp, "-filter_complex", vf, "-frames:v", "1", f"/salida/{cod}.jpg"],
                   montajes=[Montaje(V.parent, "/v"), Montaje(F, "/f")], salida_rw=S, timeout_s=120)
    if r.codigo != 0: malos.append((cod, r.errores[-200:]))
print("fotos:", len(J) - len(malos), "/", len(J), "·", S, *(malos or []))

"""REF arriba vs NUESTRO abajo (3 cuadros cada uno), para validar que una pieza de la biblioteca quedó IGUAL a la referencia.
ffmpeg en evp-media sin red. Uso: uv run python comparar.py <video_ref.mp4> <t1,t2,t3> <carpeta_png> <p1.png,p2.png,p3.png> <salida.jpg> [titulo]"""
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
V = Path(sys.argv[1]).resolve(); ts = [float(x) for x in sys.argv[2].split(",")]; P = Path(sys.argv[3]).resolve(); ps = sys.argv[4].split(","); O = Path(sys.argv[5]).resolve()
tit = sys.argv[6] if len(sys.argv) > 6 else O.stem; F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"
inp, fl = [], []
for k, t in enumerate(ts): inp += ["-ss", f"{t:.3f}", "-i", f"/v/{V.name}"]
for p in ps: inp += ["-i", f"/p/{p}"]
lab = lambda txt: f"drawtext=fontfile=/f/Montserrat-Black.ttf:text='{txt}':x=6:y=6:fontsize=17:fontcolor=yellow:box=1:boxcolor=black@0.7"
for k, t in enumerate(ts): fl.append(f"[{k}:v]scale=300:534,setsar=1,{lab(f'REF {t:.2f} s')}[r{k}]")
for k, p in enumerate(ps): fl.append(f"[{k + len(ts)}:v]scale=300:534,setsar=1,{lab('NUESTRO')}[n{k}]")
vf = ";".join(fl) + ";" + "".join(f"[r{k}]" for k in range(len(ts))) + f"hstack=inputs={len(ts)}[R];" + "".join(f"[n{k}]" for k in range(len(ps))) + f"hstack=inputs={len(ps)}[N];[R][N]vstack=inputs=2"
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *inp, "-filter_complex", vf, "-frames:v", "1", f"/salida/{O.name}"],
                           montajes=[Montaje(V.parent, "/v"), Montaje(P, "/p"), Montaje(F, "/f")], salida_rw=O.parent, timeout_s=120)
print(O if r.codigo == 0 else r.errores[-300:])

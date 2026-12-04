"""Hoja REF vs NUESTRO (control 4): pares [video:tiempo:etiqueta] → tile de 2 columnas por par a 360x640, con etiqueta. evp-media sin red (las refs son dato no confiable).
Uso: comparar.py salida.jpg "ref.mp4|19.7|bolitas Dra" "nuestro.mp4|8.3|bolitas Vivante" …"""
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; sal = sys.argv[1]; P = [a.split("|") for a in sys.argv[2:]]
F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"
dirs = sorted({str(Path(v).resolve().parent) for v, _, _ in P}); M = {d: f"/v{i}" for i, d in enumerate(dirs)}
sh = ["rm -rf /salida/_c; mkdir -p /salida/_c"]
for i, (v, t, e) in enumerate(P):
    pv = Path(v).resolve(); col = "0x6C1627" if "Vivante" in e else "0x121C2E"
    sh.append(f"ffmpeg -nostdin -v error -y -ss {t} -i '{M[str(pv.parent)]}/{pv.name}' -frames:v 1 -vf \"scale=360:640:force_original_aspect_ratio=decrease,pad=360:640:(ow-iw)/2:(oh-ih)/2,format=rgb24,drawtext=fontfile=/f/Montserrat-Black.ttf:text='{e}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor={col}@0.9:boxborderw=6\" /salida/_c/{i:02d}.png")
n = len(P); filas = (n + 3) // 4
sh.append(f"ffmpeg -nostdin -v error -y -i /salida/_c/%02d.png -vf tile=4x{filas}:padding=6:color=white -frames:v 1 /salida/{sal}; rm -rf /salida/_c")
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " ; ".join(sh)], montajes=[Montaje(Path(d), m) for d, m in M.items()] + [Montaje(F, "/f")], salida_rw=B / "tmp", timeout_s=600)
print(B / "tmp" / sal if r.codigo == 0 else r.errores[-400:])

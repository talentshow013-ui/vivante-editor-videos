"""Hoja grande de los cuadros de prueba (salida_prueba/cuadros) con su tiempo: 6 columnas a 360x640. evp-media sin red. Uso: hoja_prueba.py t1,t2,… salida.jpg"""
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; TS = sys.argv[1].split(","); sal = sys.argv[2]
F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"; n = len(TS); filas = (n + 5) // 6
sh = ["rm -rf /salida/_h; mkdir -p /salida/_h"] + [f"ffmpeg -nostdin -v error -y -i /c/{i:06d}.png -vf \"scale=360:640,format=rgb24,drawtext=fontfile=/f/Montserrat-Black.ttf:text='{t} s':x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.7\" /salida/_h/{i:02d}.png" for i, t in enumerate(TS)]
sh.append(f"ffmpeg -nostdin -v error -y -i /salida/_h/%02d.png -vf tile=6x{filas}:padding=4:color=white -frames:v 1 /salida/{sal}; rm -rf /salida/_h")
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " ; ".join(sh)], montajes=[Montaje(B / "salida_prueba/cuadros", "/c"), Montaje(F, "/f")], salida_rw=B / "tmp", timeout_s=300)
print(B / "tmp" / sal if r.codigo == 0 else r.errores[-300:])

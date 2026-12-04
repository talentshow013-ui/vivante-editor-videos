"""Hoja con un cuadro del MP4 FINAL en cada tiempo dado, con su etiqueta. evp-media sin red.
Uso: uv run python cuadros_mp4.py <video.mp4> <salida.jpg> <columnas> 1.75:"dice año" 3.6:"dice gran proyecto" …
Para qué: (1) SINCRONÍA: un cuadro en el instante en que se DICE cada palabra clave → su texto ya debe estar en pantalla; (2) hoja para comparar con el video base aprobado."""
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
v = Path(sys.argv[1]).resolve(); sal = Path(sys.argv[2]).resolve(); cols = int(sys.argv[3]); P = [a.split(":", 1) for a in sys.argv[4:]]; filas = (len(P) + cols - 1) // cols
F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"; sal.parent.mkdir(parents=True, exist_ok=True)
cmd = ["rm -rf /salida/_cm; mkdir -p /salida/_cm"]
for i, (t, e) in enumerate(P):
    cmd.append(f"ffmpeg -nostdin -v error -y -ss {t} -i /v/{v.name} -frames:v 1 -vf \"scale=360:640,drawtext=fontfile=/f/Montserrat-Black.ttf:text='{t} s {e}':x=8:y=8:fontsize=20:fontcolor=white:box=1:boxcolor=0x121C2E@0.9:boxborderw=6\" /salida/_cm/{i:02d}.png")
cmd.append(f"ffmpeg -nostdin -v error -y -i /salida/_cm/%02d.png -vf tile={cols}x{filas}:padding=4:color=white -frames:v 1 /salida/{sal.name}; rm -rf /salida/_cm")
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " ; ".join(cmd)], montajes=[Montaje(v.parent, "/v"), Montaje(F, "/f")], salida_rw=sal.parent, timeout_s=900)
print(sal if r.codigo == 0 else r.errores[-300:])

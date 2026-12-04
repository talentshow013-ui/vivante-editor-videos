"""Tira cuadro a cuadro de un tramo de un video (una referencia o un entregado), con el tiempo escrito. evp-media sin red.
Uso: uv run python tira_ref.py <video.mp4> <a> <b> <cps> <salida.jpg> [columnas]
Para qué: MEDIR un efecto de una referencia (cómo llega, cuántos cuadros tarda, cómo se va) antes de construirlo, y revisar el nuestro igual."""
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
v = Path(sys.argv[1]).resolve(); a, b, cps = float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); sal = Path(sys.argv[5]).resolve(); cols = int(sys.argv[6]) if len(sys.argv) > 6 else 10
F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"; sal.parent.mkdir(parents=True, exist_ok=True)
n = int(round((b - a) * cps)); filas = (n + cols - 1) // cols
vf = f"fps={cps},scale=216:384:force_original_aspect_ratio=decrease,pad=216:384:(ow-iw)/2:(oh-ih)/2,drawtext=fontfile=/f/Montserrat-Black.ttf:text='%{{pts\\:hms}}':x=3:y=3:fontsize=15:fontcolor=yellow:box=1:boxcolor=black@0.7,tile={cols}x{filas}:padding=2"
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-copyts", "-i", f"/v/{v.name}", "-vf", vf, "-frames:v", "1", f"/salida/{sal.name}"],
                           montajes=[Montaje(v.parent, "/v"), Montaje(F, "/f")], salida_rw=sal.parent, timeout_s=300)
print(sal if r.codigo == 0 else r.errores[-400:])

"""Tira de los cuadros de prueba de un proyecto (<proyecto>/salida_prueba/cuadros, en el orden en que se pidieron a renderizar.py prueba), con una etiqueta por cuadro.
Uso: uv run python tira_prueba.py <carpeta_proyecto> <salida.jpg> <columnas> etiqueta1 etiqueta2 …
Para qué: ver una ENTRADA o una SALIDA cuadro a cuadro (pedir a renderizar.py 3–4 tiempos seguidos, cada 1/30 s o 2/30 s): el texto debe verse VIAJANDO."""
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(sys.argv[1]).expanduser().resolve(); sal = Path(sys.argv[2]).resolve(); cols = int(sys.argv[3]); ets = sys.argv[4:]; n = len(ets); filas = (n + cols - 1) // cols
F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"; sal.parent.mkdir(parents=True, exist_ok=True)
cmd = ["rm -rf /salida/_tp; mkdir -p /salida/_tp"]
for i, e in enumerate(ets):
    cmd.append(f"ffmpeg -nostdin -v error -y -i /c/{i:06d}.png -vf \"scale=324:576,drawtext=fontfile=/f/Montserrat-Black.ttf:text='{e}':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.7\" /salida/_tp/{i:02d}.png")
cmd.append(f"ffmpeg -nostdin -v error -y -i /salida/_tp/%02d.png -vf tile={cols}x{filas}:padding=3 -frames:v 1 /salida/{sal.name}; rm -rf /salida/_tp")
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " ; ".join(cmd)], montajes=[Montaje(B / "salida_prueba/cuadros", "/c"), Montaje(F, "/f")], salida_rw=sal.parent, timeout_s=600)
print(sal if r.codigo == 0 else r.errores[-300:])

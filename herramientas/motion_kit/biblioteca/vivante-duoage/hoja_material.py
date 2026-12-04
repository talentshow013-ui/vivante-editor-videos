"""Vivante · hoja de contacto del material (clips y fotos que bajaron con el video). evp-media sin red."""
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; M = B / "material"
sh = ["cd /m; i=0; for v in *.MOV *.mp4; do i=$((i+1)); echo \"== $v\"; ffprobe -v error -show_entries format=duration:stream=width,height,color_transfer -of compact \"$v\" | head -2; "
      "ffmpeg -nostdin -v error -y -i \"$v\" -vf \"fps=1/1.2,scale=200:-2,drawtext=fontfile=/f/Montserrat-Black.ttf:text='%{pts\\:hms}':x=3:y=3:fontsize=13:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=12x2:padding=2\" -frames:v 1 /salida/hm_$i.jpg; done",
      "for f in *.jpg *.png; do echo \"== $f\"; ffprobe -v error -show_entries stream=width,height -of csv=p=0 \"$f\"; done",
      "ffmpeg -nostdin -v error -y -i 'Copia de 7 (6).jpg' -i 'Copia de 14.jpg' -i 'Botón CTA premium de WhatsApp.png' -i 'Insignia dorada “30% Beneficio”.png' -filter_complex \"[0]scale=-2:500,format=rgb24[a];[1]scale=-2:500,format=rgb24[b];[2]scale=-2:500,format=rgb24[c];[3]scale=-2:500,format=rgb24[d];[a][b][c][d]hstack=4\" /salida/hm_fotos.jpg"]
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "; ".join(sh)], montajes=[Montaje(M, "/m"), Montaje(Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes", "/f")], salida_rw=B / "tmp", timeout_s=900)
print(r.texto[-1500:], r.errores[-500:])

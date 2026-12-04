"""Video 5: transcripción del micrófono (palabras y frases) + hoja de cuadros + datos técnicos."""
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
import json
D = next((Path.home() / "Library/CloudStorage").glob("GoogleDrive-*")) / "Mi unidad/EDITOR DE VIDEOS PRO" / json.loads((B / "proyecto.json").read_text())["video_drive"]
if (B / "fuente").is_dir(): D = B / "fuente"   # fuente_local (lección 23-nov: Drive en streaming da «Resource deadlock avoided» en el contenedor)
for p in (D.iterdir() if "CloudStorage" in str(D) else ()): p.read_bytes()[:1]   # forzar descarga de Drive (no con la copia local)
sh = r'''v=$(ls /d/*.MOV /d/*.mov /d/*.MP4 /d/*.mp4 2>/dev/null | head -1); a=$(ls /d/*.wav 2>/dev/null | head -1); [ -z "$a" ] && a="$v"   # sin micrófono (VIDEO 4): se usa el audio del propio video
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,color_transfer:stream_side_data=rotation -of compact "$v" | head -4
ffprobe -v error -show_entries format=duration:stream=sample_rate,channels -of compact "$a"
ffmpeg -nostdin -v error -y -i "$v" -vf "fps=1/4,scale=200:-2,drawtext=fontfile=/f/Montserrat-Black.ttf:text='%{pts\:hms}':x=3:y=3:fontsize=14:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=12x2:padding=2" -frames:v 1 /salida/hoja.png
ffmpeg -nostdin -v error -y -i "$a" -ac 1 -ar 16000 -c:a pcm_s16le /salida/m16.wav
whisper-cli -m /modelos/whisper-large-v3-turbo/ggml-large-v3-turbo.bin -l es -t 8 -np -ml 1 -sow /salida/m16.wav 2>/dev/null > /salida/palabras.txt
whisper-cli -m /modelos/whisper-large-v3-turbo/ggml-large-v3-turbo.bin -l es -t 8 -np /salida/m16.wav 2>/dev/null > /salida/frases.txt'''
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", sh], montajes=[Montaje(D, "/d"), Montaje(config.carpeta_modelos(), "/modelos"),
    Montaje(Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes", "/f")], salida_rw=B / "tmp", timeout_s=3600)
print(r.texto[-800:], r.errores[-300:])
print((B / "tmp/frases.txt").read_text())
# lista numerada de palabras para elegir INICIO y QUITAR (proyecto.json)
import re
ws = [m.group(5).strip() for l in (B / "tmp/palabras.txt").read_text().splitlines() if (m := re.match(r"\[00:(\d\d):([\d.]+) --> 00:(\d\d):([\d.]+)\]\s+(.+)", l)) and m.group(5).strip()]
print(len(ws), "palabras:", " ".join(f"{i}:{w}" for i, w in enumerate(ws)))

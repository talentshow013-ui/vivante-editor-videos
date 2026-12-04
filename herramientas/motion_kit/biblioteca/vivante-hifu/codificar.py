"""Codifica el MP4 con los cuadros que YA están en salida/cuadros, SIN volver a renderizar (lección 21-nov: «¿otra vez 27 min?»).
Para cuando el render terminó y el control falló por algo que no cambia la imagen (medición), o cuando solo cambió el audio (comp/mezcla.wav).
Mismo códec que renderizar.py: todo60 → tmix a 30 cps, crf 14, preset slower, AAC 320k. Uso: uv run python codificar.py"""
import json
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; comp, salida = B / "comp", B / "salida"
c = por_defecto(); MP4 = json.loads((B / "proyecto.json").read_text())["mp4"]
N = len(list((comp / "vivo").glob("*.jpg"))); DUR = N / 30 + 1.8; hechos = len(list((salida / "cuadros").glob("*.png")))
CPS = 60 if hechos >= int(round(DUR * 60)) - 2 else 30; assert hechos >= int(round(DUR * CPS)) - 2, f"faltan cuadros del render completo ({hechos})"
final = B / "final"; final.mkdir(exist_ok=True); au = "/comp/mezcla.wav" if (comp / "mezcla.wav").exists() else "/comp/voz.wav"
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-framerate", str(CPS), "-start_number", "1" if CPS == 60 else "0", "-i", "/in/cuadros/%06d.png", "-i", au, "-map", "0:v", "-map", "1:a",
    "-vf", ("tmix=frames=2:weights='1 1',fps=30," if CPS == 60 else "") + "format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv", "-c:v", "libx264", "-preset", "slower", "-crf", "14", "-profile:v", "high", "-level", "4.2",
    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-af", "apad", "-t", f"{DUR:.3f}", "-movflags", "+faststart", f"/salida/{MP4}"],
    montajes=[Montaje(salida, "/in"), Montaje(comp, "/comp")], salida_rw=final, timeout_s=3600)
assert r.codigo == 0, r.errores[-500:]; (salida / "FALLO_CONTROL.txt").unlink(missing_ok=True); print("listo:", final / MP4, f"({hechos} cuadros a {CPS} cps)")

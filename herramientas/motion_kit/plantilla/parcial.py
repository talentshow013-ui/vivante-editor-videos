"""Re-renderiza SOLO un tramo [a, b] s (tras corregir algo) sobre los cuadros ya hechos y vuelve a codificar el MP4
IGUAL que renderizar.py: si el render completo fue todo60, el tramo también va a 60 muestras/s + tmix (desenfoque de movimiento),
crf 14 · preset slower · AAC 320k, SIN grano (antes esta copia usaba 30 cps, grano y crf 17: lección 14-nov).
Uso: uv run python parcial.py 72.7 76.0 [más tramos: 80.1 81.0 …]"""
import json, shutil, sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; comp, salida, sp = B / "comp", B / "salida", B / "salida_p"
c = por_defecto(); nums = [float(x) for x in sys.argv[1:]]; tramos = list(zip(nums[::2], nums[1::2])); assert tramos, "uso: parcial.py a b [a b …]"
N = len(list((comp / "vivo").glob("*.jpg"))); DUR = N / 30 + 1.8; hechos = len(list((salida / "cuadros").glob("*.png")))
CPS = 60 if hechos >= int(round(DUR * 60)) - 2 else 30; assert hechos >= int(round(DUR * CPS)) - 2, "faltan cuadros del render completo"
(comp / "datos.js").write_text("window.D=" + json.dumps({"CARAS": json.loads((comp / "caras.json").read_text()), "PAL": json.loads((B / "palabras_prog.json").read_text()),
                               "EDL": json.loads((B / "edl.json").read_text()), "N": N, "LOGOS": {p.stem[5:]: p.name for p in (comp / "img").glob("logo_*.png")}}) + ";")
ks = sorted({k for a, b in tramos for k in range(int(a * CPS), min(int(round(DUR * CPS)) - 1, int(b * CPS)) + 1)})
shutil.rmtree(sp, ignore_errors=True)
(comp / "trabajo.json").write_text(json.dumps({"html": "/comp/motion.html#render", "ancho": 1080, "alto": 1920, "sandbox": c.sandbox_motion(),
    "capas": [{"nombre": "cuadros", "acciones": [["r", k / CPS] for k in ks]}], "auditar": [{"t": 22.0, "capa": "x"}]}))
r = c.ejecutar(config.IMAGEN_MOTION, ["/comp/trabajo.json"], montajes=[Montaje(comp, "/comp")], salida_rw=sp, timeout_s=3600)
lin = [x for x in r.texto.splitlines() if x.startswith("{")]; inf = json.loads(lin[-1]) if lin else {"ok": False}
assert r.codigo == 0 and inf.get("ok"), r.errores[-500:]
err = [f for f in inf.get("fuentes", []) if f["estado"] == "error"] + inf["auditoria"][0]["resultado"].get("errores", []); assert not err, err
for i, k in enumerate(ks): shutil.copy(sp / f"cuadros/{i:06d}.png", salida / f"cuadros/{k:06d}.png")
print("reemplazados", len(ks), "cuadros a", CPS, "cps")
final = B / "final"; final.mkdir(exist_ok=True); nombre = json.loads((B / "proyecto.json").read_text())["mp4"]
au = "/comp/mezcla.wav" if (comp / "mezcla.wav").exists() else "/comp/voz.wav"
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-framerate", str(CPS), "-start_number", "1" if CPS == 60 else "0", "-i", "/in/cuadros/%06d.png", "-i", au, "-map", "0:v", "-map", "1:a",
    "-vf", ("tmix=frames=2:weights='1 1',fps=30," if CPS == 60 else "") + "format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
    "-c:v", "libx264", "-preset", "slower", "-crf", "14", "-profile:v", "high", "-level", "4.2",
    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-af", "apad", "-t", f"{DUR:.3f}", "-movflags", "+faststart", f"/salida/{nombre}"],
    montajes=[Montaje(salida, "/in"), Montaje(comp, "/comp")], salida_rw=final, timeout_s=3600)
assert r.codigo == 0, r.errores[-500:]; print("listo:", final / nombre)

(salida / "FALLO_CONTROL.txt").unlink(missing_ok=True)   # el tramo corregido ya pasó: el render completo vuelve a estar sano

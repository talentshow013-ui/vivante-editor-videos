"""Mejora una voz grabada con el CELULAR (sin micrófono) para que se acerque a su micrófono bueno.
Cadena (en evp-media, sin red), DESPUÉS de DeepFilterNet:
  pasa-altos 80 Hz → «match EQ» contra su micrófono (igualar.py, ±6 dB; arriba de 2,5 kHz nunca se corta) →
  de-esser → compresión suave (el ruido ya no está, así que no lo sube: lección VIDEO 5) → techo −1,5 dB.
Uso (desde el repo): uv run python realzar.py entrada_dfn48k.wav salida.wav [--ref a.wav b.wav]
Sin --ref usa la voz limpia de los VIDEOS 3 y 5 (su micrófono)."""
import subprocess, sys, json, re
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
H = Path(__file__).resolve().parent
src, dst = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
refs = sys.argv[sys.argv.index("--ref") + 1:] if "--ref" in sys.argv else [str(Path.home() / "EditorVideosPro/cache/iteria-v11/comp/mic_dfn.wav"), str(Path.home() / "EditorVideosPro/cache/iteria-v09/comp/mic_dfn.wav")]
out = subprocess.run(["uv", "run", "python", str(H / "igualar.py"), str(src), *refs, "--max", "6"], capture_output=True, text=True, check=True).stdout
ent = [(float(a), float(b)) for a, b in re.findall(r"entry\(([\d.]+),(-?[\d.]+)\)", out.split("FIREQ=")[1])]
ent = [(fq, max(g, 0.0) if fq > 2500 else g) for fq, g in ent]          # nunca apagar la claridad del celular
fireq = "firequalizer=gain_entry='" + ";".join(f"entry({fq:.0f},{g:.2f})" for fq, g in ent) + "'"
cad = ",".join(["highpass=f=80:poles=2", fireq, "deesser=i=0.35:m=0.5:f=0.5",
                "acompressor=threshold=0.1:ratio=2.2:attack=8:release=140:knee=4:makeup=1", "alimiter=limit=0.84:attack=3:release=60:level=0"])
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"/e/{src.name}", "-af", cad, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", f"/salida/{dst.name}"],
                           montajes=[Montaje(src.parent, "/e")], salida_rw=dst.parent, timeout_s=600)
assert r.codigo == 0, r.errores[-400:]
print("curva:", " ".join(f"{fq:.0f}:{g:+.1f}" for fq, g in ent)); print("listo:", dst)

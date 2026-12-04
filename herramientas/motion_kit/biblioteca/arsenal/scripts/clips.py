"""Clips cortos (≈2,2 s, 360 px, con su sonido) de cada técnica del arsenal, sacados de la ref original en el contenedor sin red.
Uso: uv run --project <repo> python -I clips.py [arsenal.json]  → cache/arsenal/clips/<ID>_<k>.mp4"""
import json, sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
A = Path(__file__).resolve().parent.parent   # biblioteca/arsenal
R = Path(str(Path.home()) + "/EditorVideosPro/MATERIAL/6_REFERENCIAS")
S = A / "clips"; S.mkdir(exist_ok=True)
mapa = json.loads((A / "scripts/mapa_videos.json").read_text())
cat = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else Path(str(Path.home()) + "/EditorVideosPro/.claude/skills/arsenal/arsenal.json")).read_text())
def ruta(v):
    if not v: return None
    v = v.split("/")[-1]
    for k in (v, v.rsplit(".", 1)[0]):
        if k in mapa: return mapa[k]
    for k in mapa:                                  # id pelado dentro del nombre largo
        if "__" in k and k.endswith("__" + v): return mapa[k]
    return None
sh, hechos = [], 0
for e in cat:
    k = 0
    for r in e.get("refs", []):
        if k >= (2 if int(e.get("impacto") or 1) >= 3 else 1) or r.get("seg") is None: continue
        p = ruta(str(r.get("video", "")))
        if not p: continue
        k += 1; out = f"{e['id']}_{k}.mp4"
        if (S / out).exists(): hechos += 1; continue
        t0 = max(0.0, float(r["seg"]) - 0.4)
        sh.append(f'ffmpeg -nostdin -v error -y -ss {t0:.2f} -t 2.2 -i "/r/{p}" -vf "scale=360:-2,fps=30" -c:v libx264 -crf 27 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 64k -ac 1 -movflags +faststart "/salida/{out}" || echo FALLO {out}')
print(len(sh), "por hacer ·", hechos, "ya estaban", flush=True)
for i in range(0, len(sh), 40):
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " ; ".join(sh[i:i + 40])], montajes=[Montaje(R, "/r")], salida_rw=S, timeout_s=1800)
    print(f"lote {i // 40 + 1}: código {r.codigo}", r.texto[-300:] if hasattr(r, "texto") else "", (r.errores or "")[-300:], flush=True)
print("clips:", len(list(S.glob("*.mp4"))))

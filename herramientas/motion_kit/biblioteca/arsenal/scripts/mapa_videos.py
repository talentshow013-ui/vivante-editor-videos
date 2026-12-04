"""Mapa nombre-de-tira → ruta del video de referencia (misma regla que biblioteca/tiras_todas.py) + refs de Vivante."""
import json, re
from pathlib import Path
R = Path(str(Path.home()) + "/EditorVideosPro/MATERIAL/6_REFERENCIAS")
m, vistos = {}, set()
for p in sorted(list((R / "descargadas").rglob("*")) + list((R / "motion_3d_wpp").glob("*"))):
    if p.suffix.lower() not in (".mp4", ".mov") or "faudio" in p.name or "duplicados" in p.parts or p.is_symlink(): continue
    clave = re.sub(r"\.f\d+$", "", p.stem)
    if clave in vistos: continue
    vistos.add(clave)
    rel = p.relative_to(R)
    nom = (rel.parts[1] if rel.parts[0] == "descargadas" else rel.parts[0]) + "__" + re.sub(r"[^\w-]", "_", clave)[:60]
    m[nom] = rel.as_posix()
    m.setdefault(clave, rel.as_posix())          # también por id pelado (Vivante, 113, Glow)
for p in (R / "favoritas_para_nuestra_skill").rglob("*.mp4"):
    m.setdefault(p.stem, p.relative_to(R).as_posix())
Path(__file__).with_name("mapa_videos.json").write_text(json.dumps(m, indent=0, ensure_ascii=False))
T = Path.home() / "EditorVideosPro/cache/estudio_total/tiras"
faltan = [d.name for d in T.iterdir() if d.name not in m]
print(len(m), "nombres ·", len(list(T.iterdir())), "carpetas de tiras · sin video:", faltan[:10], len(faltan))

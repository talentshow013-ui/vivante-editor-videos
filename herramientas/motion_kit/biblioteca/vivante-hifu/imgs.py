"""Imágenes del video (MATERIAL/2_IMAGENES_IA/<proyecto.json: imagenes>) → comp/img en BLANCO Y NEGRO con contraste (regla del usuario)."""
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
import json
M = Path(str(Path.home()) + "/EditorVideosPro/MATERIAL/2_IMAGENES_IA") / json.loads((B / "proyecto.json").read_text())["imagenes"]
sh = [f'ffmpeg -nostdin -v error -y -i "/m/{p.name}" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,format=gray,eq=contrast=1.18:brightness=-0.03,format=rgb24" -q:v 2 "/salida/{p.stem}.jpg" < /dev/null' for p in sorted(M.glob("*.png"))]
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "\n".join(sh)], montajes=[Montaje(M, "/m")], salida_rw=B / "comp/img", timeout_s=600)
assert r.codigo == 0, r.errores[-300:]; print(sorted(p.name for p in (B / "comp/img").glob("*.jpg")))

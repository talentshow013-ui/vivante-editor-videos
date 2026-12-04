"""Hojas de cuadros de referencias bajadas de Pinterest (ffprobe/ffmpeg en evp-media, sin red, solo lectura).

    uv run python ~/EditorVideosPro/herramientas/pinterest/hojas.py <carpeta_videos> [--n 12] [--ancho 240]

Toma cada video (los .fNNN.mp4 o .mp4 sin «faudio»), saca N cuadros repartidos en toda su duración con la marca
de tiempo encima y los arma en una cuadrícula de 4 columnas. Deja <carpeta>/../hojas/<nombre>.jpg y duraciones.json.
La carpeta debe estar dentro de EVP_HOME (salida del contenedor).
"""
import argparse
import json
import re
import sys
from pathlib import Path

from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto


FUENTE = config.evp_home() / "herramientas/motion_kit/plantilla/comp/SFBold.otf"


def corto(nombre: str) -> str:
    m = re.match(r"pinterest_(\d+)", nombre)
    return m.group(1) if m else Path(nombre).stem


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta", type=Path)
    ap.add_argument("--n", type=int, default=12)
    ap.add_argument("--ancho", type=int, default=240)
    ap.add_argument("--cada", type=float, default=0, help="un cuadro cada S segundos (manda sobre --n)")
    ap.add_argument("--max", type=int, default=32)
    ap.add_argument("--solo", default="", help="id del pin: rehace solo ese y lo guarda como <id>_n<N>.jpg")
    a = ap.parse_args()
    src = a.carpeta.expanduser().resolve()
    sal = src.parent / f"hojas_{src.name}"
    sal.mkdir(parents=True, exist_ok=True)
    c = por_defecto()
    mont = [Montaje(src, "/refs"), Montaje(FUENTE.parent, "/fuentes")]
    durs = {}
    for v in sorted(src.glob("*.mp4")):
        if "faudio" in v.name or (a.solo and a.solo not in v.name):
            continue
        r = c.ejecutar(config.IMAGEN_MEDIA, ["-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate",
                                              "-of", "json", f"/refs/{v.name}"], montajes=mont, salida_rw=sal,
                       timeout_s=120, entrypoint="ffprobe")
        try:
            info = json.loads(r.texto)
            d = float(info["format"]["duration"])
            st = next(s for s in info["streams"] if "width" in s)
        except Exception:
            print("sin duración:", v.name, r.errores[-300:], file=sys.stderr)
            continue
        k = corto(v.name)
        durs[k] = {"archivo": v.name, "dur": round(d, 2), "w": st["width"], "h": st["height"], "fps": st.get("r_frame_rate")}
        n = max(12, min(a.max, round(d / a.cada))) if a.cada else a.n
        filas = -(-n // 4)
        vf = (f"fps={n / d:.5f},scale={a.ancho}:-2,"
              f"drawtext=fontfile=/fuentes/{FUENTE.name}:text='%{{pts\\:hms}}':x=6:y=6:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.6,"
              f"tile=4x{filas}:padding=3:color=black")
        r = c.ejecutar(config.IMAGEN_MEDIA, ["-y", "-v", "error", "-i", f"/refs/{v.name}", "-vf", vf, "-frames:v", "1",
                                             f"/salida/{k}_n{n}.jpg" if a.solo else f"/salida/{k}.jpg"], montajes=mont, salida_rw=sal, timeout_s=300,
                       entrypoint="ffmpeg")
        print(("OK " if r.codigo == 0 else "FALLÓ ") + f"{k}  {d:.1f}s  {st['width']}x{st['height']}", flush=True)
        if r.codigo:
            print(r.errores[-500:], file=sys.stderr)
    if not a.solo:
        (sal / "duraciones.json").write_text(json.dumps(durs, indent=1, ensure_ascii=False))
    print("hojas en", sal)  # noqa
    return 0


if __name__ == "__main__":
    sys.exit(main())

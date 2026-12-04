"""Renderiza el banco de pruebas de recetas (demo/recetas.html) en evp-motion SIN red y arma una hoja por receta.

    uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/probar.py [receta …] [--t 0.2,0.5,…]

Deja cache/demo_recetas/<receta>.png (cuadros en fila con su tiempo). Correr desde el repo del editor (para `evp`).
"""
import argparse
import json
import sys
from pathlib import Path

from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto

KIT = Path(__file__).resolve().parent.parent
SAL = config.evp_home() / "cache/demo_recetas"
TODAS = ["aurora", "fraseDosVoces", "rankingRevela", "penduloBarrido", "tecleoGrande", "marcoHUD", "listaVidrio3D"]
T_DEF = [0.15, 0.3, 0.5, 0.8, 1.1, 1.5, 2.0, 2.8, 3.6]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("recetas", nargs="*", default=TODAS)
    ap.add_argument("--t", default=",".join(map(str, T_DEF)))
    a = ap.parse_args()
    ts = [float(x) for x in a.t.split(",")]
    SAL.mkdir(parents=True, exist_ok=True)
    c = por_defecto()
    (SAL / "trabajo.json").write_text(json.dumps({"html": "/kit/demo/recetas.html#render", "ancho": 1080, "alto": 1920,
        "sandbox": c.sandbox_motion(), "capas": [{"nombre": n, "acciones": [["r", t] for t in ts]} for n in a.recetas],
        "auditar": [{"t": 1.0, "capa": a.recetas[0]}]}))
    r = c.ejecutar(config.IMAGEN_MOTION, ["/salida/trabajo.json"], montajes=[Montaje(KIT, "/kit")], salida_rw=SAL, timeout_s=1800)
    lin = [x for x in r.texto.splitlines() if x.startswith("{")]
    inf = json.loads(lin[-1]) if lin else {"ok": False, "error": r.errores[-1500:]}
    if not inf.get("ok"):
        print("FALLÓ:", inf); return 1
    err = inf["auditoria"][0]["resultado"].get("errores", []) + [f for f in inf.get("fuentes", []) if f["estado"] == "error"]
    print("errores JS:", err or "ninguno")
    fuente = Montaje(KIT / "plantilla/comp", "/fuentes")
    for n in a.recetas:
        k = len(ts); ins = sum([["-i", f"/salida/{n}/{i:06d}.png"] for i in range(k)], [])
        fc = "".join(f"[{i}:v]scale=270:480,drawtext=fontfile=/fuentes/SFBold.otf:text='{ts[i]:.2f}s':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6[s{i}];" for i in range(k))
        fc += "".join(f"[s{i}]" for i in range(k)) + f"hstack=inputs={k}"
        r = c.ejecutar(config.IMAGEN_MEDIA, ["-nostdin", "-v", "error", "-y", *ins, "-filter_complex", fc, "-frames:v", "1", f"/salida/{n}.png"],
                       montajes=[fuente], salida_rw=SAL, timeout_s=300, entrypoint="ffmpeg")
        print(("OK  " if r.codigo == 0 else "FALLÓ ") + str(SAL / f"{n}.png"), "" if r.codigo == 0 else r.errores[-400:])
    return 0 if not err else 1


if __name__ == "__main__":
    sys.exit(main())

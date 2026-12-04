"""Renderiza el banco de prueba de las recetas de las 113 referencias (demo/clip.html) en evp-motion SIN red.

    uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/clip.py hoja  [escena …]   → cache/demo_113/<escena>.png (6 cuadros en fila)
    uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/clip.py video [escena …]   → MATERIAL/5_RECURSOS/recetas_<BANCO>/demo_recetas_<BANCO>.mp4 (BANCO=113 por defecto; BANCO=140 = estudio total)

En «video» renderiza escena por escena a 30 cps, codifica cada tramo y BORRA sus PNG (el disco está justo). Correr desde el repo del editor.
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto

KIT = Path(__file__).resolve().parent.parent
BANCO = os.environ.get("BANCO", "113")   # 113 = recetas de las 113 refs · 140 = estudio total (recetas_140.js, escenas_140.js)
SAL = config.evp_home() / f"cache/demo_{BANCO}"
MAT = Path(f"{Path.home()}/EditorVideosPro/MATERIAL/5_RECURSOS/recetas_{BANCO}")
HTML = "clip.html" if BANCO == "113" else f"clip_{BANCO}.html"
CPS = 30
ESC = [(n, float(d)) for n, d in re.findall(r'\{nombre: "(\w+)",[^\n]*?dur: ([\d.]+)', (KIT / f"demo/escenas_{BANCO}.js").read_text())]


def render(c, nombre, tiempos):
    trab = SAL / "trabajo.json"
    trab.write_text(json.dumps({"html": f"/kit/demo/{HTML}#render", "ancho": 1080, "alto": 1920, "sandbox": c.sandbox_motion(),
                                "capas": [{"nombre": nombre, "acciones": [["r", t] for t in tiempos]}], "auditar": [{"t": tiempos[len(tiempos) // 2], "capa": nombre}]}))
    r = c.ejecutar(config.IMAGEN_MOTION, ["/salida/trabajo.json"], montajes=[Montaje(KIT, "/kit")], salida_rw=SAL, timeout_s=3600)
    lin = [x for x in r.texto.splitlines() if x.startswith("{")]
    inf = json.loads(lin[-1]) if lin else {"ok": False, "error": r.errores[-1500:]}
    if not inf.get("ok"):
        raise SystemExit(f"FALLÓ {nombre}: {inf}")
    err = inf["auditoria"][0]["resultado"].get("errores", []) + [f for f in inf.get("fuentes", []) if f["estado"] == "error"]
    if err:
        raise SystemExit(f"errores JS en {nombre}: {err}")


def main() -> int:
    modo, pedidas = sys.argv[1], sys.argv[2:]
    escenas = [e for e in ESC if not pedidas or e[0] in pedidas]
    SAL.mkdir(parents=True, exist_ok=True)
    c = por_defecto()
    fuente = Montaje(KIT / "plantilla/comp", "/fuentes")
    tramos = []
    for nombre, dur in escenas:
        if modo == "hoja":
            ts = [round(dur * k / 6 + 0.05, 2) for k in range(6)]
            render(c, nombre, ts)
            ins = sum([["-i", f"/salida/{nombre}/{i:06d}.png"] for i in range(6)], [])
            fc = "".join(f"[{i}:v]scale=360:640,drawtext=fontfile=/fuentes/SFBold.otf:text='{ts[i]:.2f}s':x=8:y=8:fontsize=24:fontcolor=yellow:box=1:boxcolor=black@0.6[s{i}];" for i in range(6))
            fc += "".join(f"[s{i}]" for i in range(6)) + "hstack=inputs=6"
            r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", fc, "-frames:v", "1", f"/salida/{nombre}.png"],
                           montajes=[fuente], salida_rw=SAL, timeout_s=300)
            print(("OK  " if r.codigo == 0 else "FALLÓ ") + str(SAL / f"{nombre}.png"), "" if r.codigo == 0 else r.errores[-300:], flush=True)
        else:
            n = round(dur * CPS)
            render(c, nombre, [i / CPS for i in range(n)])
            r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-framerate", str(CPS), "-start_number", "0", "-i", f"/salida/{nombre}/%06d.png",
                                                 "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", f"/salida/tramo_{nombre}.mp4"],
                           montajes=[], salida_rw=SAL, timeout_s=1800)
            if r.codigo:
                raise SystemExit(f"FALLÓ codificar {nombre}: {r.errores[-400:]}")
            tramos.append(f"tramo_{nombre}.mp4")
            print("OK", nombre, n, "cuadros", flush=True)
        shutil.rmtree(SAL / nombre, ignore_errors=True)
    if modo == "video" and tramos:
        # une en el orden del banco: lo recién renderizado + los tramos que ya existían (rehacer una escena no obliga a rehacer todo)
        tramos = [f"tramo_{n}.mp4" for n, _ in ESC if (SAL / f"tramo_{n}.mp4").exists()]
        (SAL / "lista.txt").write_text("".join(f"file '{t}'\n" for t in tramos))
        r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "/salida/lista.txt", "-c", "copy",
                                             "-movflags", "+faststart", f"/salida/demo_recetas_{BANCO}.mp4"], montajes=[], salida_rw=SAL, timeout_s=600)
        if r.codigo:
            raise SystemExit(f"FALLÓ unir: {r.errores[-400:]}")
        MAT.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SAL / f"demo_recetas_{BANCO}.mp4", MAT / f"demo_recetas_{BANCO}.mp4")
        print("video:", MAT / f"demo_recetas_{BANCO}.mp4")
    return 0


if __name__ == "__main__":
    sys.exit(main())

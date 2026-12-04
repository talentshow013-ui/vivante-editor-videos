"""PLANTILLA Iteria · render en Chromium aislado (evp-motion, sin red) a 30 cps → MP4 con voz del micrófono (+ efectos si existe comp/mezcla.wav).
Uso: uv run python renderizar.py prueba t1,t2,…   |   uv run python renderizar.py todo   |   … todo60 (desenfoque de movimiento real)"""
import json
import shutil
import sys
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
comp = B / "comp"
salida = B / ("salida_prueba" if sys.argv[1] == "prueba" else "salida")   # las pruebas NUNCA borran los cuadros del render final
c = por_defecto(); MP4 = json.loads((B / "proyecto.json").read_text())["mp4"]
N = len(list((comp / "vivo").glob("*.jpg")))
(comp / "datos.js").write_text("window.D=" + json.dumps({"CARAS": json.loads((comp / "caras.json").read_text()), "PAL": json.loads((B / "palabras_prog.json").read_text()),
                               "EDL": json.loads((B / "edl.json").read_text()), "N": N, "LOGOS": {p.stem[5:]: p.name for p in (comp / "img").glob("logo_*.png")}}) + ";")
DUR = N / 30 + 1.8
modo = sys.argv[1]
CPS = 60 if modo == "todo60" else 30   # todo60 = desenfoque de movimiento real: 60 muestras/s mezcladas de a 2 (receta 9 del catálogo)
tiempos = [float(x) for x in sys.argv[2].split(",")] if modo == "prueba" else [n / CPS for n in range(int(round(DUR * CPS)))]
if modo != "prueba" and (salida / "FALLO_CONTROL.txt").exists() and "--forzar" not in sys.argv:
    raise SystemExit("⛔ salida/ tiene un render completo cuyo control falló: NO lo borres. Corrige y usa parcial.py a b (minutos, no 27). Si de verdad cambió todo: añade --forzar")
_hechos = len(list((salida / "cuadros").glob("*.png"))) if (salida / "cuadros").exists() else 0   # 30-nov (Torre 3 V8, Juan: «¿por qué tanto tiempo si es algo breve?»)
if modo != "prueba" and _hechos >= int(round(DUR * CPS)) - 2 and not {"--de-nuevo", "--forzar"} & set(sys.argv):
    raise SystemExit("⛔ salida/ ya tiene un render COMPLETO (" + str(_hechos) + " cuadros). Para un cambio de pocos segundos usa parcial.py a b … (minutos, no 20). Para rehacer TODO añade --de-nuevo")
shutil.rmtree(salida, ignore_errors=True)
(comp / "trabajo.json").write_text(json.dumps({"html": "/comp/motion.html#render", "ancho": 1080, "alto": 1920, "sandbox": c.sandbox_motion(),
    "capas": [{"nombre": "cuadros", "acciones": [["r", t] for t in tiempos]}], "auditar": [{"t": 22.0, "capa": "x"}]}))
r = c.ejecutar(config.IMAGEN_MOTION, ["/comp/trabajo.json"], montajes=[Montaje(comp, "/comp")], salida_rw=salida, timeout_s=7200)
lin = [x for x in r.texto.splitlines() if x.startswith("{")]
inf = json.loads(lin[-1]) if lin else {"ok": False, "error": r.errores[-800:]}
assert r.codigo == 0 and inf.get("ok"), inf
err = [f for f in inf.get("fuentes", []) if f["estado"] == "error"] + inf["auditoria"][0]["resultado"].get("errores", [])
(B / "tmp/errores.json").write_text(json.dumps(err, ensure_ascii=False)); print("errores JS:", err or "ninguno", "· fuentes:", sorted({f["familia"] for f in inf.get("fuentes", [])}))
if err and modo != "prueba": (salida / "FALLO_CONTROL.txt").write_text(json.dumps(err, ensure_ascii=False))
if err and modo != "prueba":   # lección 21-nov (VIDEO 8 v3): NO relanzar el render completo (27 min): los cuadros quedan en salida/ → corregir y rehacer SOLO los tramos
    raise SystemExit(f"⛔ el control falló en {len(err)} puntos: {err[:4]}…\nLos cuadros del render quedaron en salida/cuadros. Corrige la causa y rehaz SOLO los tramos afectados:\n"
                     "  uv run python parcial.py a b [a b …]   (re-renderiza esos segundos y vuelve a codificar el MP4)")
assert not err
if modo == "prueba" and len(tiempos) > 40:
    print("barrido sin hoja (", len(tiempos), "cuadros revisados )")
elif modo == "prueba":
    k = len(tiempos); ins = sum([["-i", f"/in/cuadros/{i:06d}.png"] for i in range(k)], [])
    fc = "".join(f"[{i}:v]scale=270:480[s{i}];" for i in range(k)) + "".join(f"[s{i}]" for i in range(k)) + f"hstack=inputs={k}" if k > 1 else "[0:v]scale=270:480"
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", fc, "-frames:v", "1", "/salida/hoja.png"], montajes=[Montaje(salida, "/in")], salida_rw=B / "tmp", timeout_s=300)
    assert r.codigo == 0, r.errores[-400:]; print("hoja: tmp/hoja.png")
else:
    final = B / "final"; final.mkdir(exist_ok=True)
    au = "/comp/mezcla.wav" if (comp / "mezcla.wav").exists() else "/comp/voz.wav"
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-framerate", str(CPS), "-start_number", "1" if CPS == 60 else "0", "-i", "/in/cuadros/%06d.png", "-i", au, "-map", "0:v", "-map", "1:a",
        "-vf", ("tmix=frames=2:weights='1 1',fps=30," if CPS == 60 else "") + "format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv", "-c:v", "libx264", "-preset", "slower", "-crf", "14", "-profile:v", "high", "-level", "4.2",   # 30-nov: a 60 se arranca en la muestra 1 → tmix mezcla (n, n+½) y no (n−½, n): sin dobles exposiciones en cortes ni subtítulos · máxima calidad (antes crf 17 ≈ 13–15 Mbps)
       
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-af", "apad", "-t", f"{DUR:.3f}", "-movflags", "+faststart", f"/salida/{MP4}"],
        montajes=[Montaje(salida, "/in"), Montaje(comp, "/comp")], salida_rw=final, timeout_s=3600)
    assert r.codigo == 0, r.errores[-500:]; print("listo:", final / MP4)

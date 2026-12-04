"""VIVANTE · Ultrahifu (1-dic): master 1440x2560 a 30 cps = su toma + B-roll de Vivante en cortes secos (estilo Dra. Evelyn) → comp/vivo (1350x2400),
comp/voz.wav (DeepFilterNet suave), palabras_prog.json (whisper por palabra sobre SU audio; el video no se corta: habla seguido), edl.json, proyecto.json.
Todo en evp-media sin red. El material es de Vivante (Descargas de Juan, 1-dic)."""
import json, re, shutil, subprocess
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; C = B / "comp"; T = B / "tmp"; c = por_defecto(); FPS = 30
DUR = 26.285; COLA = 0.0   # sin cuadro congelado: el cierre de marca va en los 1,8 s del «fin» (fondo crema + su insignia + su botón)
# (inicio en el programa, fin, archivo en material/ o "ella", desde-en-el-clip)
INS = [(2.99, 4.70, "WhatsApp Video 2026-11-10 at 1.15.15 PM.mp4", 3.30),   # «lo que busca este tratamiento»: el aparato y las ondas DENTRO de la piel (3D)
       (9.32, 10.95, "IMG_7813 (2).MOV", 1.00),                              # «este es un tratamiento diseñado…»
       (10.95, 12.31, "IMG_7826.MOV", 0.30),                                 # «…para aquellas personas»
       (15.72, 17.23, "IMG_7822 (1).MOV", 0.40),                             # «y sobre todo que les gusten…»
       (17.23, 19.30, "IMG_7828.MOV", 0.60)]                                 # «…tratamientos que no son invasivos»
segs, t = [], 0.0
for a, b, f, d in INS:
    if a > t: segs.append(("ella", t, a, t))
    segs.append((f, a, b, d)); t = b
segs.append(("ella", t, DUR, t))
fil, ins, k = [], [], 0
for f, a, b, d in segs:
    n = round((b - a) * FPS); src = "/f/ultrahifu_crudo.mp4" if f == "ella" else f"/m/{f}"
    ins += ["-ss", f"{d:.3f}", "-t", f"{(b - a) + 0.5:.3f}", "-i", src]
    up = ",unsharp=5:5:0.6:5:5:0" if "WhatsApp" in f else ""
    base = f"[{k}:v]fps={FPS},scale=1440:2560:force_original_aspect_ratio=increase:flags=lanczos,crop=1440:2560{up},setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS"
    if f == "ella":   # su GUION impreso quedó en la mesa (abajo a la izquierda, cámara fija): se tapa clonando la mesa limpia de la derecha, con bordes suaves
        fil.append(f"{base},split[e{k}][c{k}];[c{k}]crop=470:680:970:1880,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*min(1,(470-X)/90)*min(1,Y/50)'[p{k}];[e{k}][p{k}]overlay=0:1880:format=auto,format=yuv420p[v{k}]")
    else: fil.append(f"{base}[v{k}]")
    k += 1
fil.append("".join(f"[v{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=0,tpad=stop_mode=clone:stop_duration={COLA},format=yuv420p[v]")
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fil), "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "/salida/master.mp4"],
               montajes=[Montaje(B / "fuente", "/f"), Montaje(B / "material", "/m")], salida_rw=T, timeout_s=3600); assert r.codigo == 0, r.errores[-600:]
viv = C / "vivo"; shutil.rmtree(viv, ignore_errors=True); viv.mkdir(parents=True)
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "ffmpeg -nostdin -v error -y -i /t/master.mp4 -vf fps=30,scale=1350:2400:flags=lanczos,format=yuvj420p -q:v 3 -start_number 0 /salida/%06d.jpg"],
               montajes=[Montaje(T, "/t")], salida_rw=viv, timeout_s=3600); assert r.codigo == 0, r.errores[-300:]
# --- voz: su audio (sin micrófono aparte) → 48 k mono → DeepFilterNet SUAVE (12 dB: no es la voz de Juan, sin realzar) → + 1 s de silencio al final
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "/f/ultrahifu_crudo.mp4", "-vn", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", "/salida/mic48.wav"],
               montajes=[Montaje(B / "fuente", "/f")], salida_rw=T, timeout_s=600); assert r.codigo == 0, r.errores[-300:]
if not (C / "mic_dfn.wav").exists():
    subprocess.run(["uv", "run", "--no-project", "--python", "3.11", "--with", "deepfilternet==0.5.6", "--with", "torch==2.2.2", "--with", "torchaudio==2.2.2", "--with", "numpy<2",
                    "python", "-I", str(Path.home() / "EditorVideosPro/herramientas/dfn/limpiar.py"), str(T / "mic48.wav"), str(C / "mic_dfn.wav"), "12"], check=True, capture_output=True)
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "/c/mic_dfn.wav", "-af", f"apad=pad_dur={COLA}", "-c:a", "pcm_s24le", "/salida/voz.wav"],
               montajes=[Montaje(C, "/c")], salida_rw=C, timeout_s=300); assert r.codigo == 0, r.errores[-300:]
# --- palabras (whisper -ml 1 -sow sobre SU audio, de estudio.py). «Ultra Hyphoon» = Ultrahifu (una palabra en pantalla)
W = [(float(m.group(2)) + 60 * int(m.group(1)), float(m.group(4)) + 60 * int(m.group(3)), m.group(5).strip()) for l in (T / "palabras.txt").read_text().splitlines()
     if (m := re.match(r"\[00:(\d\d):([\d.]+) --> 00:(\d\d):([\d.]+)\]\s+(.+)", l)) and m.group(5).strip()]
P = []
for a, b, tx in W:
    if tx.lower().startswith("hyph") and P and P[-1]["texto"] == "Ultra": P[-1].update(texto="Ultrahifu", fin_s=round(b, 3)); continue
    P.append({"texto": tx, "inicio_s": round(a, 3), "fin_s": round(b, 3)})
N = len(list(viv.glob("*.jpg")))
(B / "palabras_prog.json").write_text(json.dumps(P, ensure_ascii=False, indent=0)); (B / "edl.json").write_text(json.dumps([{"mic0": 0.0, "n": N, "prog0": 0.0}])); (B / "sincro.json").write_text(json.dumps({"des": 0}))
(B / "proyecto.json").write_text(json.dumps({"video_drive": "VIVANTE (local: fuente/)", "mp4": "VIVANTE_ultrahifu.mp4", "imagenes": "VIVANTE_ultrahifu", "inicio": 0, "quitar": [],
    "cierre": "Vivante Medicina Estética", "cliente": "Vivante Medicina Estética · Barranquilla · Ultrahifu", "realzar": False, "dfn_db": 12,
    "nota": "su toma (Ultrahifu crudo.mp4) + B-roll de Vivante (IMG_7813/7822/7826/7828 + video 3D del aparato) en master (prep_vivante.py)"}, ensure_ascii=False, indent=1))
print("cuadros:", N, "·", len(P), "palabras:", " ".join(f"{i}:{p['texto']}@{p['inicio_s']}" for i, p in enumerate(P)))

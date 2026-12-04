"""VIVANTE · DuoAge (4-dic): master 1440x2560 a 30 cps = SOLO lo que la doctora habla (Juan: «quita los espacios que no se habla»)
+ la toma de la paciente con melasma sacada del timeline y usada como B-roll encima de su voz («es lo que vamos a usar para mostrar»).
El crudo trae 5,8 s mudos (4,36–10,10: paciente + 1,4 s de ella moviendo la boca sin sonido) → fuera. Pausas de 0,35 s en 27,1 y 33,9 → fuera.
Salidas: comp/vivo (1350x2400), comp/voz.wav (DFN suave), palabras_prog.json (whisper por palabra sobre la voz YA cortada), edl.json,
material/paciente_frente.mp4 y paciente_mejilla.mp4 (para tarjetas). Todo en evp-media sin red."""
import json, re, shutil, subprocess
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; C = B / "comp"; T = B / "tmp"; M = B / "material"; c = por_defecto(); FPS = 30
# tramos de VOZ del crudo (inicio, fin): lo que queda en el programa, en orden
VOZ = [(0.00, 4.40), (10.08, 27.12), (27.34, 33.94), (34.17, 37.32)]
# B-roll de la paciente ENCIMA de su voz (inicio y fin en el PROGRAMA, desde-en-el-crudo): «es una mancha / muy profunda»
INS = [(2.62, 4.40, 4.70)]   # v3 (4-dic): la toma de FRENTE sigue los 1,78 s; la mejilla va DENTRO de la tarjeta de vidrio (arsenal UI-018). v1/v2: [(2.62, 3.46, 4.70), (3.46, 4.40, 6.75)] (cuadros 104–131 en tmp/vivo_v2_orig)
segs, p0 = [], 0.0   # (desde-en-crudo, prog_a, prog_b)
for a, b in VOZ:
    segs.append((a, p0, p0 + (b - a))); p0 += b - a
DUR = p0
vid, t = [], 0.0     # pedazos de video en orden: (desde-en-crudo, duración)
def crudo_de(pt):    # tiempo del programa → tiempo del crudo (tramos de voz)
    for a, pa, pb in segs:
        if pa - 1e-6 <= pt < pb - 1e-6: return a + (pt - pa)
    return segs[-1][0] + (pt - segs[-1][1])
NEGRA = (27.97, 32.70)   # en el crudo esta toma trae 262 px negros abajo (1440x2298 útiles): se recorta y se escala
cortes = sorted({0.0, DUR, *[s[1] for s in segs], *[x for i in INS for x in i[:2]], *[round(pa + NEGRA[k] - a, 3) for a, pa, pb in segs for k in (0, 1) if a < NEGRA[k] < a + (pb - pa)]})
for a, b in zip(cortes, cortes[1:]):
    ins = next((d + (a - ia) for ia, ib, d in INS if ia <= a < ib), None)
    vid.append((ins if ins is not None else crudo_de(a), b - a))
ins, fil = [], []
for k, (d, du) in enumerate(vid):
    n = round(du * FPS) if k < len(vid) - 1 else round(DUR * FPS) - sum(round(x[1] * FPS) for x in vid[:-1])
    ins += ["-ss", f"{d:.3f}", "-t", f"{du + 0.4:.3f}", "-i", "/f/duoage_crudo.mp4"]
    rec = "crop=1292:2298:74:0," if NEGRA[0] - 0.02 <= d < NEGRA[1] - 0.02 else ""
    fil.append(f"[{k}:v]fps={FPS},{rec}scale=1440:2560:flags=lanczos,setsar=1,trim=end_frame={n},setpts=PTS-STARTPTS[v{k}]")
fil.append("".join(f"[v{i}]" for i in range(len(vid))) + f"concat=n={len(vid)}:v=1:a=0,format=yuv420p[v]")
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fil), "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "fast", "/salida/master.mp4"],
               montajes=[Montaje(B / "fuente", "/f")], salida_rw=T, timeout_s=3600); assert r.codigo == 0, r.errores[-600:]
# --- audio: los tramos de voz pegados con micro-fundidos de 12 ms (sin clic)
af, ai = [], []
for k, (a, b) in enumerate(VOZ):
    ai += ["-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", "/f/duoage_crudo.mp4"]
    af.append(f"[{k}:a]aresample=48000,pan=mono|c0=0.5*c0+0.5*c1,afade=t=in:d=0.012,afade=t=out:st={b - a - 0.012:.3f}:d=0.012[a{k}]")
af.append("".join(f"[a{i}]" for i in range(len(VOZ))) + f"concat=n={len(VOZ)}:v=0:a=1[a]")
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", *ai, "-filter_complex", ";".join(af), "-map", "[a]", "-c:a", "pcm_s16le", "/salida/mic48.wav"],
               montajes=[Montaje(B / "fuente", "/f")], salida_rw=T, timeout_s=600); assert r.codigo == 0, r.errores[-600:]
# --- la paciente como material aparte (frente 4,43–6,57 · mejilla 6,57–8,43)
M.mkdir(exist_ok=True)
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "ffmpeg -nostdin -v error -y -ss 4.45 -t 2.08 -i /f/duoage_crudo.mp4 -an -c:v libx264 -crf 14 /salida/paciente_frente.mp4 && "
               "ffmpeg -nostdin -v error -y -ss 6.60 -t 1.80 -i /f/duoage_crudo.mp4 -an -c:v libx264 -crf 14 /salida/paciente_mejilla.mp4 && "
               "ffmpeg -nostdin -v error -y -ss 5.4 -i /f/duoage_crudo.mp4 -frames:v 1 -q:v 2 /salida/paciente_frente.jpg && ffmpeg -nostdin -v error -y -ss 7.4 -i /f/duoage_crudo.mp4 -frames:v 1 -q:v 2 /salida/paciente_mejilla.jpg"],
               montajes=[Montaje(B / "fuente", "/f")], salida_rw=M, timeout_s=600); assert r.codigo == 0, r.errores[-300:]
viv = C / "vivo"; shutil.rmtree(viv, ignore_errors=True); viv.mkdir(parents=True)
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "ffmpeg -nostdin -v error -y -i /t/master.mp4 -vf fps=30,scale=1350:2400:flags=lanczos,format=yuvj420p -q:v 3 -start_number 0 /salida/%06d.jpg"],
               montajes=[Montaje(T, "/t")], salida_rw=viv, timeout_s=3600); assert r.codigo == 0, r.errores[-300:]
# --- voz: DeepFilterNet SUAVE (12 dB, no es la voz de Juan)
(C / "mic_dfn.wav").unlink(missing_ok=True)
subprocess.run(["uv", "run", "--no-project", "--python", "3.11", "--with", "deepfilternet==0.5.6", "--with", "torch==2.2.2", "--with", "torchaudio==2.2.2", "--with", "numpy<2",
                "python", "-I", str(Path.home() / "EditorVideosPro/herramientas/dfn/limpiar.py"), str(T / "mic48.wav"), str(C / "mic_dfn.wav"), "12"], check=True, capture_output=True)
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "/c/mic_dfn.wav", "-c:a", "pcm_s24le", "/salida/voz.wav"],
               montajes=[Montaje(C, "/c")], salida_rw=C, timeout_s=300); assert r.codigo == 0, r.errores[-300:]
# --- palabras: whisper por palabra sobre la voz YA cortada (los tiempos del crudo tras el tramo mudo salían corridos)
sh = ("ffmpeg -nostdin -v error -y -i /t/mic48.wav -ac 1 -ar 16000 -c:a pcm_s16le /salida/m16p.wav && "
      "whisper-cli -m /modelos/whisper-large-v3-turbo/ggml-large-v3-turbo.bin -l es -t 8 -np -ml 1 -sow --prompt 'Hollywood Peel, PhotoAge, melasma, melanina, peeling, Vivante.' /salida/m16p.wav 2>/dev/null > /salida/palabras_p.txt")
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", sh], montajes=[Montaje(T, "/t"), Montaje(config.carpeta_modelos(), "/modelos")], salida_rw=T, timeout_s=1800); assert r.codigo == 0, r.errores[-300:]
W = [(float(m.group(2)) + 60 * int(m.group(1)), float(m.group(4)) + 60 * int(m.group(3)), m.group(5).strip()) for l in (T / "palabras_p.txt").read_text().splitlines()
     if (m := re.match(r"\[00:(\d\d):([\d.]+) --> 00:(\d\d):([\d.]+)\]\s+(.+)", l)) and m.group(5).strip()]
P = [{"texto": tx, "inicio_s": round(a, 3), "fin_s": round(b, 3)} for a, b, tx in W]
N = len(list(viv.glob("*.jpg")))
(B / "palabras_prog.json").write_text(json.dumps(P, ensure_ascii=False, indent=0)); (B / "edl.json").write_text(json.dumps([{"mic0": 0.0, "n": N, "prog0": 0.0}])); (B / "sincro.json").write_text(json.dumps({"des": 0}))
(B / "cortes.json").write_text(json.dumps({"voz": VOZ, "ins": INS, "cortes_prog": [round(s[1], 3) for s in segs[1:]], "dur": round(DUR, 3)}))
print("dur", round(DUR, 2), "· cuadros:", N, "·", len(P), "palabras:", " ".join(f"{i}:{p['texto']}@{p['inicio_s']}" for i, p in enumerate(P)))

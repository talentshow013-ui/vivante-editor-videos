"""PLANTILLA Iteria (kit): micrófono → mic.wav, sincronía verificada, alineación CTC, corte por energía, cuadros 1350x2400 y voz limpia (DeepFilterNet)."""
import json, re, shutil, subprocess
from pathlib import Path
import numpy as np
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.transcripcion import alineador
B = Path(__file__).resolve().parent; T = B / "tmp"; C = B / "comp"
CONF = json.loads((B / "proyecto.json").read_text())
D = next((Path.home() / "Library/CloudStorage").glob("GoogleDrive-*")) / "Mi unidad/EDITOR DE VIDEOS PRO" / CONF["video_drive"]
if (B / "fuente").is_dir(): D = B / "fuente"   # fuente_local (lección 23-nov: Drive en streaming da «Resource deadlock avoided» en el contenedor)
V = next(p.name for p in D.iterdir() if p.suffix.lower() in (".mov", ".mp4"))   # .MP4 de cámara (Sony) también
A = next((p.name for p in D.iterdir() if p.suffix.lower() == ".wav"), V)   # sin .wav de micrófono → audio del propio video (desfase 0)
SIN_MIC = A == V
if SIN_MIC: print("⚠️ sin micrófono: se usa el audio del celular (limpieza fuerte con DeepFilterNet)")
c = por_defecto(); FPS = 30
DECLIP = '-af "aformat=sample_fmts=fltp,adeclip,volume=-6dB" ' if CONF.get("declip") else ''   # voz saturada → se repara ANTES de DeepFilterNet. 27-nov (C1060): antes se guardaba en 16 bits SIN margen y los picos reconstruidos (+5 dB) se volvían a cortar (C1051: 443 → 442 muestras a tope = el declip no hacía nada). Ahora −6 dB después de repararlos.
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", f'ffmpeg -nostdin -v error -y -i "/d/{V}" -vn -ac 1 -ar 8000 -f f32le /salida/cam.f32; ffmpeg -nostdin -v error -y -i "/d/{A}" -ac 1 -ar 8000 -f f32le /salida/mic.f32; '
               f'ffmpeg -nostdin -v error -y -i "/d/{A}" {DECLIP}-ac 1 -ar 48000 -c:a pcm_s16le /salida/mic48.wav; ffprobe -v error -select_streams v:0 -show_entries stream=width -of csv=p=0 "/d/{V}" > /salida/ancho.txt'], montajes=[Montaje(D, "/d")], salida_rw=T, timeout_s=900)
assert r.codigo == 0, r.errores[-300:]
ANCHO = int(re.findall(r"\d+", (T / "ancho.txt").read_text())[0]); NITIDEZ = ",unsharp=5:5:0.55:5:5:0" if ANCHO < 1000 else ""
if NITIDEZ: print(f"⚠️ video de {ANCHO} px de ancho: se escala con nitidez (unsharp)")
cam = np.abs(np.fromfile(T / "cam.f32", dtype=np.float32)); mic = np.abs(np.fromfile(T / "mic.f32", dtype=np.float32))
sm = lambda x: np.convolve(x, np.ones(80) / 80, "same")[::10]; Ac, Mc = sm(cam), sm(mic); r8 = 800
n_ = 1 << int(np.ceil(np.log2(len(Ac) + len(Mc)))); cc_ = np.fft.irfft(np.fft.rfft(Ac - Ac.mean(), n_) * np.conj(np.fft.rfft(Mc - Mc.mean(), n_)), n_)
i_ = int(np.argmax(cc_)); D0 = (i_ - n_ if i_ > n_ // 2 else i_) / r8; print("desfase global", D0)
res = [(0.0, 1.0)] if SIN_MIC else []   # sin micrófono: el audio ES el del video → desfase 0
_dur = min(len(Ac), len(Mc)) / r8   # ventanas según la duración real (VIDEO 1 dura 58 s y la de 80 s no existía)
for t0 in (() if SIN_MIC else sorted({5, int(_dur * 0.45), max(5, int(_dur) - 12)})):
    m = Mc[t0 * r8:(t0 + 8) * r8]; best = max(((d, np.corrcoef(Ac[int((t0 + d) * r8): int((t0 + d) * r8) + len(m)], m)[0, 1]) for d in np.arange(D0 - 0.3, D0 + 0.3, 0.00125)
                                                if int((t0 + d) * r8) >= 0 and int((t0 + d) * r8) + len(m) <= len(Ac)), key=lambda q: q[1], default=None)
    if best: res.append(best)
res = res or [(D0, 0.0)]   # sin ventanas válidas: el desfase global
print("sincronía por ventana:", [(round(d, 4), round(r_, 3)) for d, r_ in res]); DES = float(np.median([d for d, _ in res]))
# --- limpieza con IA (DeepFilterNet, ADR-0011)
if not (C / "mic_dfn.wav").exists(): subprocess.run(["uv", "run", "--no-project", "--python", "3.11", "--with", "deepfilternet==0.5.6", "--with", "torch==2.2.2", "--with", "torchaudio==2.2.2", "--with", "numpy<2",
                "python", "-I", str(Path.home() / "EditorVideosPro/herramientas/dfn/limpiar.py"), str(T / "mic48.wav"), str(T / "dfn_crudo.wav" if SIN_MIC else C / "mic_dfn.wav"), str(CONF.get("dfn_db", 28))], check=True, capture_output=True)
if SIN_MIC and not CONF.get("realzar", True) and not (C / "mic_dfn.wav").exists(): shutil.copy(T / "dfn_crudo.wav", C / "mic_dfn.wav")   # otra persona (p. ej. el abogado): sin copiar la curva del micrófono de Juan
if SIN_MIC and CONF.get("realzar", True) and not (C / "mic_dfn.wav").exists():   # VIDEO 4: voz del celular → que suene como su micrófono
    subprocess.run(["uv", "run", "python", str(Path.home() / "EditorVideosPro/herramientas/dfn/realzar.py"), str(T / "dfn_crudo.wav"), str(C / "mic_dfn.wav")], check=True)
import wave
with wave.open(str(C / "mic_dfn.wav"), "rb") as wv: xc = np.frombuffer(wv.readframes(wv.getnframes()), dtype=np.int16).astype(np.float32) / 32768
dbc = 20 * np.log10(np.sqrt((xc[: len(xc) // 960 * 960].reshape(-1, 960) ** 2).mean(1)) + 1e-9); pc_, vc_ = np.percentile(dbc, 8), np.percentile(dbc, 85); silc = dbc < pc_ + 0.35 * (vc_ - pc_)
HABLA0 = next(i for i in range(len(silc)) if not silc[i] and not silc[min(i + 3, len(silc) - 1)]) * 0.02
HABLA0 = max(HABLA0, CONF.get("voz_desde", 0))   # saltar tomas falsas que whisper fusiona con la buena
print("la voz arranca en", HABLA0)
# --- palabras: whisper (ya hecho) + CTC sobre el micrófono
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "/t/mic48.wav", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", "/salida/a16k.wav"],
               montajes=[Montaje(T, "/t")], salida_rw=T / "al", timeout_s=300)
ws = []
for l in (T / "palabras.txt").read_text().splitlines():
    m = re.match(r"\[00:(\d\d):([\d.]+) --> 00:(\d\d):([\d.]+)\]\s+(.+)", l)
    if m and m.group(5).strip(): ws.append((int(m.group(1)) * 60 + float(m.group(2)), int(m.group(3)) * 60 + float(m.group(4)), m.group(5).strip()))
pal = [{"id": i, "texto": w, "confianza": .5, "inicio_s": None, "fin_s": None, "a": max(a, HABLA0 + 0.1 * i) if a < HABLA0 else a} for i, (a, b, w) in enumerate(ws)]
gr = [pal[k:k + 12] for k in range(0, len(pal), 12)]; seg = []
for i, g in enumerate(gr):
    ini = HABLA0 - 0.15 if i == 0 else (gr[i - 1][-1]["a"] + g[0]["a"]) / 2; fin = g[-1]["a"] + 1.5 if i == len(gr) - 1 else (g[-1]["a"] + gr[i + 1][0]["a"]) / 2
    seg.append({"inicio_s": ini + alineador.MARGEN_S, "fin_s": fin - alineador.MARGEN_S, "desde": g[0]["id"], "hasta": g[-1]["id"] + 1})
alineador.alinear(T / "al", pal, seg)
# guardia: whisper inventa «Gracias.» al final sobre silencio → se quita si la voz limpia no suena ahí
if ws and re.sub(r"[^a-záéíóú]", "", ws[-1][2].lower()).startswith("gracias"):
    i0g, i1g = int(ws[-1][0] / 0.02), max(int(ws[-1][0] / 0.02) + 1, int(ws[-1][1] / 0.02))
    if dbc[i0g:i1g].max() < -40: print("«Gracias» fantasma quitado (", round(float(dbc[i0g:i1g].max()), 1), "dB)"); ws.pop(); pal.pop()
W = []
for p, (a, b, _) in zip(pal, ws):
    s0, s1 = (p["inicio_s"], p["fin_s"]) if p.get("inicio_s") is not None and (abs(p["inicio_s"] - a) < 0.45 or a < HABLA0) else (a, b)
    W.append({"texto": p["texto"], "inicio_s": round(s0, 3), "fin_s": round(s1, 3)})
for a_, b_ in zip(W, W[1:]):
    if b_["inicio_s"] < a_["inicio_s"] + 0.05: b_["inicio_s"] = a_["inicio_s"] + 0.05
    a_["fin_s"] = max(a_["inicio_s"] + 0.05, min(a_["fin_s"], b_["inicio_s"]))
# --- corte por energía de la voz LIMPIA (lección VIDEO 3 v1: el umbral alto se comía finales de palabra)
#     → solo silencio PROFUNDO (15 % entre piso y voz), ≥ 0,40 s; deja 0,16 s de cola y 0,08 s antes de hablar; nunca dentro de una palabra
prof = dbc < pc_ + CONF.get("umbral_corte", 0.15) * (vc_ - pc_)
pausas, i = [], 0
while i < len(prof):
    if prof[i]:
        j = i
        while j < len(prof) and prof[j]: j += 1
        pausas.append((i * 0.02, j * 0.02, 0)); i = j
    else: i += 1
# --- muletillas al inicio de frase: se cortan en el mínimo de energía entre palabras (nunca a mitad de palabra)
INICIO = CONF.get("inicio", 0)   # palabra donde arranca el video (saltar tomas falsas). Elegir una que venga DESPUÉS de un silencio real.
QUITAR = CONF.get("quitar", [])   # muletillas / tomas repetidas a cortar (índices de palabra)
def minimo(t, r=0.06):
    i0, i1 = max(0, int((t - r) / 0.02)), min(len(dbc) - 1, int((t + r) / 0.02)); return (i0 + int(np.argmin(dbc[i0:i1 + 1]))) * 0.02
grupos = []; CORTE_FINAL = 1e9
for i in sorted(QUITAR):
    if grupos and grupos[-1][1] == i - 1: grupos[-1][1] = i
    else: grupos.append([i, i])
for i0, i1 in grupos:
    a_ = minimo(W[i0]["inicio_s"] - 0.02); b_ = minimo(W[i1 + 1]["inicio_s"] - 0.03) if i1 + 1 < len(W) else W[i1]["fin_s"] + 0.3
    if i1 + 1 >= len(W): CORTE_FINAL = a_   # quitar al final (VIDEO 2: otra toma tras el cierre) → el video termina antes de esa toma
    pausas.append((a_ - 0.05, b_ + 0.03, 1)); print("quito", " ".join(W[k]["texto"] for k in range(i0, i1 + 1)), round(a_, 2), "→", round(b_, 2))
for a_, b_ in CONF.get("cortes_mic", []): pausas.append((a_, b_, 1)); print("retoma cortada (verificada con whisper)", a_, "→", b_)   # tiempos del MIC, a oído/whisper
pausas = sorted(pausas)
# unir pausas que se solapan
pz = []
for a_, b_, q_ in pausas:
    if pz and a_ <= pz[-1][1]: pz[-1] = (pz[-1][0], max(pz[-1][1], b_), max(pz[-1][2], q_))
    else: pz.append((a_, b_, q_))
pausas = pz
# arranque LIMPIO: dentro del silencio que precede a la palabra de inicio (nunca a mitad de la toma anterior)
w0 = W[INICIO]["inicio_s"]; k0_ = max(0, int((w0 - 0.03) / 0.02))
if silc[k0_]:
    j_ = k0_
    while j_ > 0 and silc[j_ - 1]: j_ -= 1
    ini = max(j_ * 0.02, w0 - 0.22); print(f"arranque limpio en silencio: {ini:.2f} s (palabra en {w0:.2f})")
else:
    ini = minimo(w0 - 0.03) - 0.02; print(f"⚠️ ARRANQUE SIN SILENCIO antes de «{W[INICIO]['texto']}» ({w0:.2f} s): elegir otro INICIO o revisar a oído")
# guardia (lección VIDEO 3): nunca aire muerto al arranque → si la voz real suena > 0,3 s después, se adelanta el corte
k_ = int(ini / 0.02)
while k_ < len(silc) - 3 and (silc[k_] or silc[k_ + 2]): k_ += 1
if k_ * 0.02 - ini > 0.3: print(f"⚠️ arranque con {k_ * 0.02 - ini:.2f} s de aire → corto en {k_ * 0.02 - 0.12:.2f}"); ini = k_ * 0.02 - 0.12
ini = max(ini, -DES); ULT = max(k for k in range(len(W)) if k not in QUITAR); fin = min(W[ULT]["fin_s"] + 0.3, CORTE_FINAL - 0.02)   # la última palabra que SE QUEDA
seg = [[ini, None]]
COLA, ANTES, MINP = 0.16, 0.08, CONF.get("pausa_min", 0.40)
saltadas = 0
for a, b, q_ in pausas:
    if a <= ini + 0.05 or b >= fin: continue
    if q_: seg[-1][1] = a + 0.05; seg.append([b - 0.05, None]); continue
    if b - a < MINP: continue
    c0, c1 = a + COLA, b - ANTES
    # (los tiempos CTC/whisper tienen ±0,3 s: NO sirven de guardia; el silencio profundo ≥ 0,35 s sí es fiable — una oclusiva dura < 0,15 s)
    if c1 - c0 < 0.08: saltadas += 1; continue
    seg[-1][1] = c0; seg.append([c1, None])
print("pausas demasiado cortas tras dejar aire:", saltadas)
seg[-1][1] = fin
edl, t = [], 0.0
for a, b in seg:
    n = max(1, round((b - a) * FPS)); edl.append({"mic0": round(a, 4), "n": n, "prog0": round(t, 4)}); t += n / FPS
def prog(tm):
    for e in edl:
        if e["mic0"] - 1e-3 <= tm <= e["mic0"] + e["n"] / FPS + 1e-3: return e["prog0"] + tm - e["mic0"]
    for e in edl:
        if e["mic0"] > tm: return e["prog0"]
    return edl[-1]["prog0"] + edl[-1]["n"] / FPS
P = [{"texto": w["texto"], "inicio_s": round(prog(w["inicio_s"]), 3), "fin_s": round(prog(w["fin_s"]), 3)} for k, w in enumerate(W)]
for k in QUITAR + list(range(INICIO)): P[k]["q"] = 1   # muletilla cortada del audio: el subtítulo la oculta
for a_, b_ in zip(P, P[1:]):
    if b_["inicio_s"] < a_["inicio_s"] + 0.05: b_["inicio_s"] = round(a_["inicio_s"] + 0.05, 3)
(B / "edl.json").write_text(json.dumps(edl)); (B / "palabras_prog.json").write_text(json.dumps(P, ensure_ascii=False, indent=0)); (B / "sincro.json").write_text(json.dumps({"des": DES}))
print(len(edl), "tramos ·", round(t, 2), "s · desfase", round(DES, 4))
# --- cuadros y voz limpia por tramo
viv = C / "vivo"; shutil.rmtree(viv, ignore_errors=True); viv.mkdir(parents=True)
# lección 21-nov (abogado 0716: «¿por qué se ve amarillo?»): los iPhone graban en HDR (HLG / BT.2020). Sin convertir, el video sale amarillo y lavado.
# Se detecta la transferencia y se pasa a SDR BT.709 con la curva ajustada contra su captura del original. Si el video es SDR, no se toca.
r_ = c.ejecutar(config.IMAGEN_MEDIA, ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=color_transfer", "-of", "csv=p=0", f"/d/{V}"], montajes=[Montaje(D, "/d")], salida_rw=T, timeout_s=120)
HDR = any(k in r_.texto for k in ("arib-std-b67", "smpte2084"))
# curva MEDIDA (canal por canal) contra una captura de QuickTime del original del iPhone (abogado 0716, 21-nov). Si otra cámara se ve distinta:
# toma una captura del original en QuickTime y vuelve a medir (cache/abogado-0716: tmp/cmp → curvas.json)
COLOR = ",colorspace=all=bt709:iall=bt2020:fast=1,curves=r='0.0/0.0 0.051/0.0549 0.1529/0.1137 0.2118/0.1451 0.2471/0.1647 0.2824/0.1882 0.3451/0.2196 0.4118/0.251 0.4902/0.2902 0.5725/0.3333 0.6745/0.4353 0.7647/0.5216 0.8039/0.5804 0.8471/0.6431 0.8941/0.7098 0.9529/0.8 0.9686/0.8235 1.0/0.9059':g='0.0/0.0 0.051/0.0549 0.1451/0.1059 0.2118/0.1451 0.2392/0.1647 0.2706/0.1804 0.3294/0.2118 0.4/0.2431 0.4784/0.2824 0.5529/0.3176 0.6275/0.3725 0.7137/0.4431 0.7647/0.502 0.8118/0.5647 0.8588/0.6353 0.9529/0.7882 0.9686/0.8157 1.0/0.8627':b='0.0/0.0 0.0627/0.0549 0.1294/0.0941 0.2/0.1373 0.2314/0.1569 0.2706/0.1765 0.3137/0.1961 0.3686/0.2235 0.4314/0.2549 0.4902/0.2824 0.549/0.3098 0.5961/0.3451 0.6353/0.3765 0.7098/0.4392 0.8/0.5451 0.9137/0.7176 0.9608/0.8078 1.0/0.8784'" if HDR else ""
if HDR: print("⚠️ video HDR (HLG/PQ) → se convierte a SDR BT.709 (si no, se ve amarillo y lavado)")
lin, k0 = [], 0
for e in edl:
    lin.append(f'ffmpeg -nostdin -v error -y -ss {e["mic0"] + DES:.4f} -i "/d/{V}" -frames:v {e["n"]} -an -vf "fps=30{COLOR},scale=1350:2400:flags=lanczos{NITIDEZ},format=yuvj420p" -q:v 3 -start_number {k0} /salida/%06d.jpg < /dev/null'); k0 += e["n"]
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "\n".join(lin)], montajes=[Montaje(D, "/d")], salida_rw=viv, timeout_s=3600); assert r.codigo == 0, r.errores[-300:]
fc = [f"[0:a]atrim=start_sample={round(e['mic0'] * 48000)}:end_sample={round(e['mic0'] * 48000) + e['n'] * 1600},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={e['n'] / FPS - 0.015:.4f}:d=0.015[a{i}]" for i, e in enumerate(edl)]
fc.append("".join(f"[a{i}]" for i in range(len(edl))) + f"concat=n={len(edl)}:v=0:a=1[v]")
r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "/c/mic_dfn.wav", "-filter_complex", ";".join(fc), "-map", "[v]", "-c:a", "pcm_s24le", "/salida/voz.wav"],
               montajes=[Montaje(C, "/c")], salida_rw=C, timeout_s=900); assert r.codigo == 0, r.errores[-300:]
print("cuadros:", len(list(viv.glob("*.jpg"))), "esperados", k0)
# subtítulos re-sincronizados con la voz FINAL (corrige errores de CTC en tomas repetidas)
subprocess.run(["uv", "run", "python", str(B / "retiempo.py")], check=True, cwd=str(Path.home() / "EditorVideosPro"))

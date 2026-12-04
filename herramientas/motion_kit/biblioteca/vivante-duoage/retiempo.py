"""Re-sincroniza los subtítulos con la voz YA CORTADA: whisper por palabra sobre comp/voz.wav y empareja con palabras_prog.json.
Corrige donde CTC se equivocó (> 0,2 s). Las palabras quitadas (q) no cuentan."""
import difflib, json, re, unicodedata
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", "ffmpeg -nostdin -v error -y -i /c/voz.wav -ac 1 -ar 16000 -c:a pcm_s16le /salida/voz16.wav && whisper-cli -m /modelos/whisper-large-v3-turbo/ggml-large-v3-turbo.bin -l es -t 8 -np -ml 1 -sow /salida/voz16.wav 2>/dev/null > /salida/prog_palabras.txt"],
                           montajes=[Montaje(B / "comp", "/c"), Montaje(config.carpeta_modelos(), "/modelos")], salida_rw=B / "tmp", timeout_s=900)
assert r.codigo == 0, r.errores[-300:]
norm = lambda s: re.sub(r"[^a-z0-9ñ]", "", unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode())
ws = []
for l in (B / "tmp/prog_palabras.txt").read_text().splitlines():
    m = re.match(r"\[00:(\d\d):([\d.]+) --> 00:(\d\d):([\d.]+)\]\s+(.+)", l)
    if m and norm(m.group(5)): ws.append((int(m.group(1)) * 60 + float(m.group(2)), norm(m.group(5))))
P = json.loads((B / "palabras_prog.json").read_text()); idx = [i for i, p in enumerate(P) if not p.get("q")]
sm = difflib.SequenceMatcher(None, [norm(P[i]["texto"]) for i in idx], [w for _, w in ws], autojunk=False)
cambios = 0
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        i = idx[a + k]; t = ws[b + k][0]
        if abs(P[i]["inicio_s"] - t) > 0.2: P[i]["inicio_s"] = round(t, 3); cambios += 1
V = [P[i] for i in idx]   # orden creciente solo entre las palabras que suenan
for x, y in zip(V, V[1:]):
    if y["inicio_s"] < x["inicio_s"] + 0.03: y["inicio_s"] = round(x["inicio_s"] + 0.03, 3)
for i, p_ in enumerate(P):   # las quitadas toman el tiempo de la siguiente que suena (van ocultas)
    if p_.get("q"): p_["inicio_s"] = next((P[j]["inicio_s"] for j in range(i + 1, len(P)) if not P[j].get("q")), p_["inicio_s"])
(B / "palabras_prog.json").write_text(json.dumps(P, ensure_ascii=False))
print("emparejadas", sum(n for *_, n in sm.get_matching_blocks()), "de", len(idx), "· corregidas", cambios)

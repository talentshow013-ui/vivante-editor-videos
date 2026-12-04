"""«Match EQ»: curva para que una voz (p. ej. del celular) suene como la de referencia (su micrófono bueno).
Compara el espectro PROMEDIO de la voz (solo cuadros con voz) en bandas de 1/3 de octava, normaliza el nivel,
suaviza y limita a ±MAX dB. Imprime la cadena `firequalizer` lista para ffmpeg.
Uso: uv run python igualar.py fuente_48k.wav ref1_48k.wav [ref2 …] [--max 7]"""
import sys, wave, json
import numpy as np
args = [a for a in sys.argv[1:] if not a.startswith("--")]; MAX = float(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 7.0
args = [a for a in args if a != str(MAX) and a != sys.argv[sys.argv.index("--max") + 1]] if "--max" in sys.argv else args
def leer(r):
    w = wave.open(r); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    if w.getnchannels() > 1: x = x.reshape(-1, w.getnchannels()).mean(1)
    assert w.getframerate() == 48000; return x
def espectro(x, N=4096):
    fr = x[: len(x) // N * N].reshape(-1, N); db = 10 * np.log10((fr ** 2).mean(1) + 1e-12)
    voz = fr[db > np.percentile(db, 55)]
    S = (np.abs(np.fft.rfft(voz * np.hanning(N), axis=1)) ** 2).mean(0); return S
f = np.fft.rfftfreq(4096, 1 / 48000)
cent = 1000 * 2 ** (np.arange(-13, 12) / 3)          # 1/3 de octava de ~50 Hz a ~14 kHz
cent = cent[(cent >= 70) & (cent <= 13000)]
def bandas(S): return np.array([10 * np.log10(S[(f >= c / 2 ** (1 / 6)) & (f < c * 2 ** (1 / 6))].mean() + 1e-12) for c in cent])
src = bandas(espectro(leer(args[0]))); ref = np.mean([bandas(espectro(leer(r))) for r in args[1:]], axis=0)
d = ref - src; peso = (cent > 150) & (cent < 5000); d -= np.average(d[peso])     # mismo nivel en la zona de la voz
d = np.convolve(np.pad(d, 1, mode="edge"), [0.25, 0.5, 0.25], "valid")           # suavizar
d = np.clip(d, -MAX, MAX); d[cent < 90] = np.minimum(d[cent < 90], 0)               # nunca subir graves profundos
for c, g in zip(cent, d): print(f"  {c:7.0f} Hz  {g:+5.1f} dB")
ent = ";".join(f"entry({c:.0f},{g:.2f})" for c, g in zip(cent, d))
print("\nFIREQ=" + json.dumps(f"firequalizer=gain_entry='entry(20,{d[0]:.2f});{ent};entry(24000,{d[-1]:.2f})'"))

"""Mide una voz: nivel, piso de ruido, brecha voz-ruido y espectro por bandas (voz contra ruido).
Uso: uv run python medir_voz.py archivo_48k.wav [otro.wav …]"""
import sys, wave
import numpy as np
for ruta in sys.argv[1:]:
    w = wave.open(ruta); sw = w.getsampwidth(); n = w.getnframes(); ch = w.getnchannels()
    raw = w.readframes(n)
    x = (np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768) if sw == 2 else (np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3) @ np.array([1, 256, 65536])).astype(np.int32)
    if sw == 3: x = np.where(x >= 1 << 23, x - (1 << 24), x).astype(np.float32) / (1 << 23)
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    sr = w.getframerate(); hop = sr // 50
    fr = x[: len(x) // hop * hop].reshape(-1, hop); db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    p = lambda q: round(float(np.percentile(db, q)), 1)
    print(f"\n== {ruta}\n dur {len(x)/sr:.1f}s · pico {20*np.log10(abs(x).max()+1e-9):.1f} dB · p8 {p(8)} · p50 {p(50)} · p85 {p(85)} · brecha voz-ruido {p(85)-p(8):.1f} dB")
    voz = fr[db > np.percentile(db, 70)]; ru = fr[db < np.percentile(db, 10)]
    def esp(F): return 10 * np.log10((np.abs(np.fft.rfft(F * np.hanning(hop), axis=1)) ** 2).mean(0) + 1e-12)
    f = np.fft.rfftfreq(hop, 1 / sr); ev, er = esp(voz), esp(ru)
    print("  banda Hz      voz   ruido")
    for a, b in [(40, 100), (100, 200), (200, 400), (400, 800), (800, 1600), (1600, 3200), (3200, 6400), (6400, 10000), (10000, 16000), (16000, 22000)]:
        m = (f >= a) & (f < b)
        if m.any(): print(f"  {a:>5}-{b:<5} {ev[m].mean():6.1f} {er[m].mean():6.1f}")

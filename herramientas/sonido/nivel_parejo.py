"""¿El audio «baja y sube»? Chequeo OBLIGATORIO antes de entregar (lección C1058 v3, 13-nov-2026).

    cd "<repo EVP>" && uv run python ~/EditorVideosPro/herramientas/sonido/nivel_parejo.py <video.mp4|audio.wav> [--max-rango 4.5] [--max-salto 4]

Earshot `critique` NO lo detecta (su LRA mide películas con música). Aquí se mide el volumen a corto plazo (3 s)
solo donde hay sonido activo, y falla (código 1) si:
  - el rango p5–p95 del corto plazo pasa de --max-rango dB (la voz se va apagando o creciendo), o
  - dos ventanas seguidas de 3 s difieren más de --max-salto dB (p. ej. un cierre pegado sin igualar).
La extracción va en el contenedor sin red (evp-media); el cálculo es numpy sobre floats.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto

SR = 16000


def curva(ruta: Path):
    tmp = config.evp_home() / "cache/sonido/nivel_parejo"; tmp.mkdir(parents=True, exist_ok=True)
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"/in/{ruta.name}",
                               "-ac", "1", "-ar", str(SR), "-f", "f32le", "/salida/x.f32"],
                               montajes=[Montaje(ruta.parent, "/in")], salida_rw=tmp, timeout_s=600)
    if r.codigo != 0:
        raise SystemExit(f"no pude leer el audio: {r.errores[-300:]}")
    x = np.fromfile(tmp / "x.f32", dtype=np.float32); (tmp / "x.f32").unlink()
    h = SR // 10; n = len(x) // h
    e = (x[:n * h].reshape(n, h) ** 2).mean(1)
    m = 10 * np.log10(np.convolve(e, np.ones(4) / 4, "same") + 1e-12)               # momentánea 400 ms, cada 100 ms
    act = m > max(np.percentile(m, 95) - 18, -45)
    tiempos, st = [], []
    for i0 in range(0, n - 30 + 1, 5):                                                # ventanas de 3 s cada 0,5 s
        a = act[i0:i0 + 30]
        if a.mean() >= 0.5:
            tiempos.append(i0 / 10); st.append(10 * np.log10(e[i0:i0 + 30][a].mean() + 1e-12))
    return np.array(tiempos), np.array(st), len(x) / SR


def main():
    ap = argparse.ArgumentParser(description="¿El audio baja y sube? (rango y saltos de volumen a corto plazo)")
    ap.add_argument("ruta"); ap.add_argument("--max-rango", type=float, default=4.5); ap.add_argument("--max-salto", type=float, default=4.0)
    x = ap.parse_args()
    ruta = Path(x.ruta).expanduser().resolve()
    t, s, dur = curva(ruta)
    if len(s) < 2:
        raise SystemExit("muy poco audio activo para medir")
    rango = np.percentile(s, 95) - np.percentile(s, 5)
    saltos = [(t[i], t[j], s[j] - s[i]) for i in range(len(t)) for j in [np.searchsorted(t, t[i] + 3.0)] if j < len(t) and abs(t[j] - t[i] - 3.0) < 0.01]
    peor = max(saltos, key=lambda z: abs(z[2])) if saltos else (0, 0, 0.0)
    med = np.median(s)
    print(f"{ruta.name} · {dur:.1f} s · corto plazo (3 s) relativo a la mediana, cada 1 s:")
    print("  " + " ".join(f"{t_:.0f}s:{v - med:+.0f}" for t_, v in zip(t[::2], s[::2])))
    print(f"  rango p5–p95: {rango:.1f} dB (máx {x.max_rango}) · peor salto: {peor[2]:+.1f} dB entre {peor[0]:.1f} s y {peor[1]:.1f} s (máx {x.max_salto})")
    fallas = []
    if rango > x.max_rango:
        bajo, alto = t[np.argmin(s)], t[np.argmax(s)]
        fallas.append(f"el volumen se va {'apagando' if bajo > alto else 'subiendo'}: {rango:.1f} dB de diferencia (lo más bajo hacia {bajo:.0f} s, lo más alto hacia {alto:.0f} s) → nivelar la voz (herramientas/dfn/nivelar.py)")
    if abs(peor[2]) > x.max_salto:
        fallas.append(f"salto de {peor[2]:+.1f} dB entre {peor[0]:.1f} s y {peor[1]:.1f} s → igualar ese tramo (¿cierre o música pegada sin ajustar?)")
    if fallas:
        print("✗ EL AUDIO BAJA Y SUBE:\n  - " + "\n  - ".join(fallas)); sys.exit(1)
    print("✓ nivel parejo")


if __name__ == "__main__":
    main()

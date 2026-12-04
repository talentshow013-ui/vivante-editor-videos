"""Genera material de prueba 100 % sintético y local (sin datos de clientes ni descargas).

Video: se genera con lavfi DENTRO de evp-media (sin red). Voz: `say` de macOS (voces locales en
español) + conversión en evp-media. Salida: tests/fixtures/salida/ y tests/fixtures/ffprobe/.

Uso:  uv run python tests/fixtures/generar.py [--solo video|voz|fase2|fase4|fase5|fase6]
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

from evp import config
from evp.seguridad.contenedor import Contenedor, Montaje

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI / "salida"
FFPROBE = AQUI / "ffprobe"

# Para el material VFR: fotograma blanco + pitido de 1 kHz cada 60 s (marcas de sincronía).
VIDEO = {
    "cfr_1080p30.mp4": [
        "-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30:duration=12",
        "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=12",
        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-shortest",
    ],
    "vfr_10min.mp4": [
        "-f", "lavfi", "-i",
        "testsrc2=size=640x360:rate=2943/100:duration=600,"
        "drawbox=enable='lt(mod(t\\,60)\\,0.1)':x=0:y=0:w=iw:h=ih:color=white:t=fill,"
        "setpts='(N+0.3*sin(N*0.7))/(29.43*TB)'",
        "-f", "lavfi", "-i",
        "aevalsrc='if(lt(mod(t\\,60)\\,0.1)\\,0.8*sin(2*PI*1000*t)\\,0.01*sin(2*PI*220*t))'"
        ":s=48000:d=600",
        "-map", "0:v", "-map", "1:a", "-fps_mode", "passthrough", "-c:v", "libx264",
        "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
    ],
    "hdr_hlg.mov": [
        "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30:duration=5",
        "-f", "lavfi", "-i", "sine=frequency=330:sample_rate=48000:duration=5",
        "-map", "0:v", "-map", "1:a",
        "-vf", "zscale=pin=bt709:tin=bt709:min=bt709:rin=tv:p=bt2020:t=arib-std-b67:m=bt2020nc:r=tv,format=yuv420p10le",
        "-c:v", "libx264", "-preset", "ultrafast", "-color_primaries", "bt2020",
        "-color_trc", "arib-std-b67", "-colorspace", "bt2020nc", "-color_range", "tv",
        "-c:a", "pcm_s16le",
    ],
    "hdr_pq.mov": [
        "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30:duration=5",
        "-f", "lavfi", "-i", "sine=frequency=330:sample_rate=48000:duration=5",
        "-map", "0:v", "-map", "1:a",
        "-vf", "zscale=pin=bt709:tin=bt709:min=bt709:rin=tv:p=bt2020:t=smpte2084:m=bt2020nc:r=tv:npl=203,format=yuv420p10le",
        "-c:v", "libx264", "-preset", "ultrafast", "-color_primaries", "bt2020",
        "-color_trc", "smpte2084", "-colorspace", "bt2020nc", "-color_range", "tv",
        "-c:a", "pcm_s16le",
    ],
    "log_desconocido.mp4": [
        "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=24:duration=4",
        "-vf", "setparams=color_primaries=bt709:color_trc=log316:colorspace=bt709:range=tv",
        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "log316", "-colorspace", "bt709",
        "-color_range", "tv", "-an",
    ],
    "sin_audio.mp4": [
        "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=25:duration=4",
        "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-an",
    ],
    "mudo.mp4": [
        "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30:duration=4",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo:d=4",
        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
    ],
    "solo_musica.wav": [
        "-f", "lavfi", "-i",
        "aevalsrc='0.2*sin(2*PI*261.6*t)+0.2*sin(2*PI*329.6*t)+0.2*sin(2*PI*392*t)':s=48000:d=8",
        "-c:a", "pcm_s16le",
    ],
}
PROBE = ["cfr_1080p30.mp4", "vfr_10min.mp4", "hdr_hlg.mov", "hdr_pq.mov", "log_desconocido.mp4",
         "sin_audio.mp4", "rotado_90.mp4"]


def _tmp() -> Path:
    d = config.evp_home() / "tmp" / "fixtures"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _ffmpeg(c: Contenedor, args: list[str], entrada: Path | None = None) -> None:
    montajes = [Montaje(entrada, "/entrada")] if entrada else []
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-hide_banner", "-y", *args],
                   montajes=montajes, salida_rw=_tmp(), timeout_s=1800)
    if r.codigo != 0:
        raise SystemExit(f"ffmpeg falló: {r.errores[-1500:]}")


def generar_video(c: Contenedor) -> None:
    for nombre, args in VIDEO.items():
        print(f"· {nombre}")
        _ffmpeg(c, [*args, f"/salida/{nombre}"])
    print("· rotado_90.mp4")
    _ffmpeg(c, ["-display_rotation:v:0", "90", "-i", "/salida/cfr_1080p30.mp4", "-c", "copy",
                "/salida/rotado_90.mp4"])
    t = _tmp()
    for nombre in [*VIDEO, "rotado_90.mp4"]:
        shutil.copy2(t / nombre, SALIDA / nombre)
    datos = (SALIDA / "cfr_1080p30.mp4").read_bytes()
    (SALIDA / "corrupto.mp4").write_bytes(datos[: len(datos) // 40])
    shutil.copy2(SALIDA / "cfr_1080p30.mp4", SALIDA / "nombre con tildes y ñ ✨.mp4")
    FFPROBE.mkdir(exist_ok=True)
    for nombre in PROBE:
        r = c.ejecutar(config.IMAGEN_MEDIA, [
            "ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams",
            f"/entrada/{nombre}"], montajes=[Montaje(SALIDA, "/entrada")], timeout_s=300)
        (FFPROBE / f"{nombre}.json").write_text(r.texto, encoding="utf-8")
        r = c.ejecutar(config.IMAGEN_MEDIA, [
            "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
            "packet=pts_time,duration_time", "-of", "json", f"/entrada/{nombre}"],
            montajes=[Montaje(SALIDA, "/entrada")], timeout_s=300)
        (FFPROBE / f"{nombre}.paquetes.json").write_text(r.texto, encoding="utf-8")


# --- Voz en español -----------------------------------------------------------------------------
FRASES = [
    ("este producto es el mejor para tu piel", 0.8),
    ("este… eh… lo que quiero decir es que funciona", 0.8),
    ("la consulta dura treinta minutos", 1.5),
    ("la consulta dura treinta minutos", 0.8),   # retoma: la segunda toma es la buena
    ("hoy vamos", 0.3),                            # falso arranque
    ("hoy vamos a hablar del tratamiento", 0.8),
    ("o sea, pues, es muy sencillo, ¿sí?", 0.8),
    ("bueno, empecemos con la evaluación", 1.5),
]


def _voz_es() -> str:
    r = subprocess.run(["say", "-v", "?"], capture_output=True, text=True, check=True)
    for preferida in ("Paulina", "Mónica"):
        if any(linea.startswith(preferida) for linea in r.stdout.splitlines()):
            return preferida
    for linea in r.stdout.splitlines():
        if " es_" in linea:
            return linea.split("  ")[0].strip()
    raise SystemExit("No hay voces en español instaladas en macOS.")


def generar_voz(c: Contenedor) -> None:
    voz = _voz_es()
    t = _tmp() / "voz"
    if t.exists():
        shutil.rmtree(t)
    t.mkdir(parents=True)
    for i, (frase, _) in enumerate(FRASES):
        subprocess.run(["say", "-v", voz, "-o", str(t / f"f{i:02d}.aiff"), frase], check=True)
    # Cada frase: recortar silencio de bordes, a 48 kHz mono; medir su duración exacta.
    for i in range(len(FRASES)):
        _ffmpeg(c, ["-i", f"/entrada/f{i:02d}.aiff", "-af",
                    "silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-50dB,areverse,aresample=48000",
                    "-ac", "1", "-c:a", "pcm_s16le", f"/salida/voz/f{i:02d}.wav"], entrada=t)
    referencia, lista, cursor = [], [], 0.5
    lista.append("file 'silencio_0.50.wav'")
    silencios = {0.5, *(s for _, s in FRASES)}
    for s in silencios:
        _ffmpeg(c, ["-f", "lavfi", "-i", f"anullsrc=r=48000:cl=mono:d={s}", "-c:a", "pcm_s16le",
                    f"/salida/voz/silencio_{s:.2f}.wav"])
    for i, (frase, silencio) in enumerate(FRASES):
        r = c.ejecutar(config.IMAGEN_MEDIA, ["ffprobe", "-v", "error", "-show_entries",
                       "format=duration", "-of", "csv=p=0", f"/entrada/voz/f{i:02d}.wav"],
                       montajes=[Montaje(_tmp(), "/entrada")], timeout_s=60)
        dur = float(r.texto.strip())
        referencia.append({"texto": frase, "inicio_s": round(cursor, 4), "fin_s": round(cursor + dur, 4)})
        cursor += dur + silencio
        lista += [f"file 'f{i:02d}.wav'", f"file 'silencio_{silencio:.2f}.wav'"]
    (_tmp() / "voz" / "lista.txt").write_text("\n".join(lista) + "\n", encoding="utf-8")
    _ffmpeg(c, ["-f", "concat", "-safe", "0", "-i", "/salida/voz/lista.txt", "-c:a", "pcm_s16le",
                "/salida/voz_es.wav"])
    _ffmpeg(c, ["-f", "lavfi", "-i", f"color=c=0x303030:s=1280x720:r=30:d={cursor:.3f}",
                "-i", "/salida/voz_es.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264",
                "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                "/salida/voz_es.mp4"])
    shutil.copy2(_tmp() / "voz_es.wav", SALIDA / "voz_es.wav")
    shutil.copy2(_tmp() / "voz_es.mp4", SALIDA / "voz_es.mp4")
    meta = {"voz": voz, "frases": referencia,
            "muletillas_esperadas": ["este", "eh", "o sea", "pues", "¿sí?", "bueno"],
            "este_demostrativo": "este producto",
            "retoma": {"descartable": 2, "conserva": 3}, "falso_arranque": {"descartable": 4, "conserva": 5}}
    (SALIDA / "voz_es.referencia.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1),
                                                   encoding="utf-8")


# --- Fase 2: sala, música y B-roll -------------------------------------------------------------
def _bateria(bpm: float, compases: int, cola_s: float, semilla: int = 7):
    """Batería sintética 4/4 (bombo en el 1, hi-hat en cada tiempo), golpe final y cola. Devuelve (x, meta)."""
    import numpy as np

    sr, beat = 48000, 60 / bpm
    rnd = np.random.default_rng(semilla)
    inicio = 0.25
    n_beats = compases * 4
    golpe = inicio + n_beats * beat
    x = np.zeros(int((golpe + cola_s + 1.0) * sr))
    for i in range(n_beats):
        a = int((inicio + i * beat) * sr)
        n = int(0.03 * sr)
        x[a:a + n] += rnd.standard_normal(n) * np.exp(-np.arange(n) / (0.004 * sr)) * 0.25
        if i % 4 == 0:
            m = int(0.12 * sr)
            k = np.arange(m) / sr
            x[a:a + m] += 0.7 * np.sin(2 * np.pi * 55 * k) * np.exp(-k / 0.05)
        acorde = (110, 138.6, 164.8) if (i // 8) % 2 == 0 else (98, 123.5, 146.8)
        k = np.arange(int(beat * sr)) / sr
        x[a:a + len(k)] += 0.06 * sum(np.sin(2 * np.pi * f * k) for f in acorde)
    m = int(cola_s * sr)
    k = np.arange(m) / sr
    a = int(golpe * sr)
    x[a:a + m] += 0.6 * sum(np.sin(2 * np.pi * f * k) for f in (55, 110, 138.6, 164.8)) / 4 * np.exp(-k / (cola_s / 7))
    x[a:a + int(0.02 * sr)] += rnd.standard_normal(int(0.02 * sr)) * 0.4
    meta = {"bpm": bpm, "inicio_s": inicio, "golpe_final_s": round(golpe, 4), "compases": compases}
    return np.stack([x, x * 0.97], axis=1), meta


def generar_fase2(c: Contenedor) -> None:
    import numpy as np

    from evp.audio import wav

    if not (SALIDA / "voz_es.wav").exists():
        raise SystemExit("Primero genera la voz: uv run python tests/fixtures/generar.py --solo voz")
    t = _tmp()
    shutil.copy2(SALIDA / "voz_es.wav", t / "voz_es.wav")
    print("· voz_sala.mp4 (voz + ruido de sala rosa)")
    _ffmpeg(c, ["-i", "/salida/voz_es.wav", "-f", "lavfi", "-i",
                "anoisesrc=color=pink:amplitude=0.006:seed=42:sample_rate=48000",
                "-filter_complex", "[0:a]aresample=48000[v];[v][1:a]amix=inputs=2:normalize=0:duration=first[a]",
                "-map", "[a]", "-c:a", "pcm_s16le", "/salida/voz_sala.wav"])
    r = c.ejecutar(config.IMAGEN_MEDIA, ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", "/entrada/voz_sala.wav"], montajes=[Montaje(t, "/entrada")])
    dur = float(r.texto.strip())
    _ffmpeg(c, ["-f", "lavfi", "-i", f"testsrc2=size=1280x720:rate=30000/1001:duration={dur:.3f}",
                "-i", "/salida/voz_sala.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset",
                "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "/salida/voz_sala.mp4"])
    print("· broll_1080p.mp4 (1920x1080, 12 s, con ambiente)")
    _ffmpeg(c, ["-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30:duration=12",
                "-f", "lavfi", "-i", "anoisesrc=color=brown:amplitude=0.02:seed=7:sample_rate=48000:duration=12",
                "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-shortest", "/salida/broll_1080p.mp4"])
    for nombre in ("voz_sala.mp4", "broll_1080p.mp4"):
        shutil.copy2(t / nombre, SALIDA / nombre)
    print("· musica_120.wav (32 compases a 120 BPM + golpe final y cola de 3 s)")
    x, meta = _bateria(120.0, 32, 3.0)
    wav.escribir(SALIDA / "musica_120.wav", x, 48000, "s16")
    print("· musica_ambiental.wav (sin pulso)")
    tt = np.arange(48000 * 30) / 48000
    pad = 0.15 * (np.sin(2 * np.pi * 220 * tt) + np.sin(2 * np.pi * 277.2 * tt) + np.sin(2 * np.pi * 329.6 * tt))
    pad *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * tt)
    wav.escribir(SALIDA / "musica_ambiental.wav", np.stack([pad, pad], axis=1), 48000, "s16")
    (SALIDA / "musica_120.referencia.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")


# --- Fase 4: caras dibujadas (ninguna persona real) -------------------------------------------
def cara_dibujada(img, cx: float, cy: float, r: float) -> None:
    """Cara sintética (piel, pelo, ojos, cejas, nariz y boca) que YuNet y MODNet reconocen. No es nadie real."""
    import numpy as np

    alto, ancho = img.shape[:2]
    yy, xx = np.mgrid[0:alto, 0:ancho]

    def elipse(ex, ey, rx, ry):
        return ((xx - ex) / rx) ** 2 + ((yy - ey) / ry) ** 2 <= 1

    img[elipse(cx, cy + 2.2 * r, 2.2 * r, 0.9 * r)] = [60, 60, 70]
    img[(abs(xx - cx) < 0.35 * r) & (yy > cy) & (yy < cy + 1.5 * r)] = [205, 160, 135]
    img[elipse(cx, cy - 0.25 * r, 1.08 * r, 1.25 * r)] = [45, 32, 25]
    m = elipse(cx, cy + 0.1 * r, 0.82 * r, 1.08 * r)
    sombra = np.clip(1.0 - 0.25 * ((xx - cx) / r) ** 2, 0.7, 1)[..., None]
    img[m] = (np.array([215, 170, 145], np.float32) * sombra)[m]
    for sx in (-1, 1):
        ex, ey = cx + sx * 0.33 * r, cy - 0.05 * r
        img[elipse(ex, ey - 0.22 * r, 0.22 * r, 0.05 * r)] = [60, 40, 30]
        img[elipse(ex, ey, 0.17 * r, 0.08 * r)] = [245, 245, 245]
        img[elipse(ex, ey, 0.07 * r, 0.07 * r)] = [50, 35, 25]
    img[elipse(cx, cy + 0.3 * r, 0.09 * r, 0.18 * r)] = [185, 135, 115]
    img[elipse(cx, cy + 0.62 * r, 0.28 * r, 0.07 * r)] = [160, 70, 70]


def generar_fase4(c: Contenedor) -> None:
    import numpy as np

    ancho, alto, fps, segundos = 640, 360, 25, 6
    t = _tmp()
    print("· caras_sinteticas.mp4 (titular grande a la izquierda + tercero pequeño que se mueve)")
    rnd = np.random.default_rng(4)
    textura = (rnd.standard_normal((alto, ancho, 1)) * 6).astype(np.float32)
    with (t / "caras.rgb").open("wb") as f:
        for n in range(fps * segundos):
            img = np.zeros((alto, ancho, 3), np.float32) + np.array([70, 80, 95], np.float32) + textura
            cara_dibujada(img, 200, 160, 70)                      # titular
            cara_dibujada(img, 470 + 30 * np.sin(n / 20), 150, 42)  # tercero
            f.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    _ffmpeg(c, ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ancho}x{alto}", "-framerate", str(fps),
                "-i", "/salida/caras.rgb", "-f", "lavfi", "-i",
                f"anoisesrc=color=pink:amplitude=0.01:seed=3:sample_rate=48000:duration={segundos}",
                "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "/salida/caras_sinteticas.mp4"])
    shutil.copy2(t / "caras_sinteticas.mp4", SALIDA / "caras_sinteticas.mp4")
    (t / "caras.rgb").unlink(missing_ok=True)


PLANOS_REFERENCIA = [1.4, 2.1, 0.9, 1.8, 1.2, 2.6, 1.5, 1.1, 1.9, 1.3, 2.2, 1.6]   # s → ASL 1,63 s (estilo redes)


def generar_fase5(c: Contenedor) -> None:
    """Referencia vertical 9:16 con 12 planos de duración conocida (texturas suaves con paneo lento; dos planos
    seguidos con la misma paleta, como dos ángulos del mismo lugar)."""
    import json

    import numpy as np

    ancho, alto, fps = 540, 960, 30
    t = _tmp()
    print("· referencia_cortes.mp4 (12 planos conocidos, 9:16)")
    rnd = np.random.default_rng(5)
    paletas = [rnd.uniform(40, 200, 3) for _ in PLANOS_REFERENCIA]
    paletas[4] = paletas[3] + 12   # mismo «lugar», otro ángulo: el histograma casi no cambia
    cortes, n_total = [], 0
    with (t / "ref.rgb").open("wb") as f:
        for k, (dur, color) in enumerate(zip(PLANOS_REFERENCIA, paletas, strict=True)):
            n = round(dur * fps)
            gruesa = rnd.standard_normal((alto // 60 + 2, ancho // 60 + 4, 3)) * 35
            campo = np.kron(gruesa, np.ones((60, 60, 1)))[: alto + 120, : ancho + 240]
            for _ in range(2):  # suavizado barato (como el metraje real reducido)
                campo = (campo + np.roll(campo, 7, 0) + np.roll(campo, 7, 1) + np.roll(campo, -7, 0)
                         + np.roll(campo, -7, 1)) / 5
            for i in range(n):
                x = int(i * 1.5)   # paneo de 1,5 px por cuadro
                f.write(np.clip(campo[:alto, x:x + ancho] + color, 0, 255).astype(np.uint8).tobytes())
            n_total += n
            if k < len(PLANOS_REFERENCIA) - 1:
                cortes.append(round(n_total / fps, 4))
    segundos = n_total / fps
    _ffmpeg(c, ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ancho}x{alto}", "-framerate", str(fps),
                "-i", "/salida/ref.rgb", "-f", "lavfi", "-i",
                f"anoisesrc=color=pink:amplitude=0.05:seed=5:sample_rate=48000:duration={segundos:.3f}",
                "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "/salida/referencia_cortes.mp4"])
    shutil.copy2(t / "referencia_cortes.mp4", SALIDA / "referencia_cortes.mp4")
    (t / "ref.rgb").unlink(missing_ok=True)
    (SALIDA / "referencia_cortes.json").write_text(json.dumps({"cortes_s": cortes, "fps": fps,
                                                               "planos_s": PLANOS_REFERENCIA}), encoding="utf-8")


def centro_caminante(t: float) -> float:
    """Centro x (px de 640) de la cara que camina: quieta 2 s, camina 4 s de 150 a 490, quieta 3 s."""
    return 150.0 if t < 2 else (150 + 340 * (t - 2) / 4 if t < 6 else 490.0)


def generar_fase6(c: Contenedor) -> None:
    import numpy as np

    ancho, alto, fps, segundos = 640, 360, 25, 9
    t = _tmp()
    print("· cara_camina.mp4 (una cara dibujada que camina de izquierda a derecha)")
    rnd = np.random.default_rng(6)
    textura = (rnd.standard_normal((alto, ancho, 1)) * 6).astype(np.float32)
    gradiente = np.linspace(60, 110, ancho, dtype=np.float32)[None, :, None]   # fondo con información horizontal
    with (t / "camina.rgb").open("wb") as f:
        for n in range(fps * segundos):
            img = np.zeros((alto, ancho, 3), np.float32) + gradiente + textura
            cara_dibujada(img, centro_caminante(n / fps), 170, 62)
            f.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
    _ffmpeg(c, ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ancho}x{alto}", "-framerate", str(fps),
                "-i", "/salida/camina.rgb", "-f", "lavfi", "-i",
                f"anoisesrc=color=pink:amplitude=0.01:seed=6:sample_rate=48000:duration={segundos}",
                "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "/salida/cara_camina.mp4"])
    shutil.copy2(t / "cara_camina.mp4", SALIDA / "cara_camina.mp4")
    (t / "camina.rgb").unlink(missing_ok=True)


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--solo", choices=["video", "voz", "fase2", "fase4", "fase5", "fase6"])
    args = a.parse_args()
    SALIDA.mkdir(exist_ok=True)
    c = Contenedor()
    if args.solo in (None, "video"):
        generar_video(c)
    if args.solo in (None, "voz"):
        generar_voz(c)
    if args.solo in (None, "fase2"):
        generar_fase2(c)
    if args.solo in (None, "fase4"):
        generar_fase4(c)
    if args.solo in (None, "fase5"):
        generar_fase5(c)
    if args.solo in (None, "fase6"):
        generar_fase6(c)
    print(f"✅ Fixtures en {SALIDA}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

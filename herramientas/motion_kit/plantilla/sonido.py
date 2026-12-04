"""PLANTILLA Iteria · EJEMPLO DEL VIDEO 5 (reescribir EV con los momentos de cada video) · voz limpia (DeepFilterNet) NIVELADA (herramientas/dfn/nivelar.py) a ~−13 LUFS (su micrófono crudo está a −12,7: NUNCA bajarle la voz; antes −16 se la bajaba 3,5 dB) + efectos de sus favoritos de CapCut (ADR-0009) en los momentos del motion."""
import json
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0, str(Path.home() / "EditorVideosPro/herramientas/dfn"))
from nivelar import limitar, nivelar   # noqa: E402  (lección C1058 v3: «el audio baja y sube»)
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent; SFX = config.evp_home() / "clientes/iteria/marca/sfx"
P = json.loads((B / "palabras_prog.json").read_text()); N = len(list((B / "comp/vivo").glob("*.jpg"))); FIN = N / 30; DUR = FIN + 1.8; SR = 48000
T = lambda i: P[i]["inicio_s"]
ESC = [T(i) - .1 for i in (55, 78, 97, 112, 139, 145, 161, 180, 196, 213, 232)]
SW, POP, CAN, TAP, PP, POPI, IMP, GRA, BRI, PEN, ZW, PW, KEY = ("108_Title_Swoosh.mp3", "148_Pon_Pop_UI_sound_1091634.mp3", "159_Cursor_decision_cancellation_sound_Powy.mp3",
    "161_Pop_up_tap_decision_sound_09_806023.mp3", "157_Pop_Pon_Pitch_height_1394624.mp3", "156_Popi_Pop_UI_sound_1069103.mp3", "019_Sundon_Impact_sound.mp3", "059_toque_grave.mp3",
    "025_brillo_campana.mp3", "104_Click_ballpoint_pen_sound_1490813.mp3", "130_Zoom_Whoosh_Sound_1_1697772.mp3", "075_Pop_Whoosh.mp3", "137_Enter_key_click_keyboard_decision_114648.mp3")
EV = [(0.0, "113_Woosh_Motion.mp3", -17)] + [(t, SW, -15) for t in ESC] + [(t + 0.05, "123_Pac_low_telop_sound_etc.mp3", -17) for t in ESC[1:]]
S5 = "sfx50/SFX50+/"; P2 = "paquete2/"
EV += [(T(41) - 0.06, S5 + "02_Short_Laser_Pulse.wav", -12), (T(41) + 0.08, P2 + "Cinematic Sub Drop - 02.wav", -13), (T(41) + 0.12, S5 + "04_Tiny_Glitch_Tick.wav", -16), (T(41) + 0.32, S5 + "04_Tiny_Glitch_Tick.wav", -17),
       (T(41) + 0.45, P2 + "Scan, Flicker, Text (9).wav", -17), (T(41) + 0.5, P2 + "Shimmer, Sparkle, Glimmer (2).wav", -19), (T(48) + 0.05, S5 + "02_Sharp_Digital_Hit.wav", -14), (T(48) + 0.1, S5 + "04_Tiny_Glitch_Tick.wav", -16),
       (T(54) + 0.05, P2 + "Impact, Wobbler, Sub, Drop.wav", -14), (T(54) + 0.1, P2 + "Shimmer, Sparkle, Glimmer (2).wav", -16)]
# teclado: un clic por letra en cada mensaje que se escribe (mismos tiempos que la composición)
TEC = [(T(55) + 0.4, T(59) + 0.25, 47), (ESC[3] + 0.15, T(115), 38), (T(119), T(121) + 0.1, 18), (T(126) + 0.05, T(130), 34), (ESC[8] + 0.15, T(202), 23), (T(204), T(206) + 0.2, 17),
       (ESC[9] + 0.1, T(219), 35), (T(224) + 0.05, T(225) + 0.2, 11), (ESC[10] + 0.05, T(234) - 0.1, 31)]
for a, b, n in TEC:
    EV += [(a + (k + 1) / n * (b - a) - 0.01, KEY, -23 - (k % 3)) for k in range(n)] + [(b, POPI, -14)]
EV += [(T(61) + 0.1, POP, -16), (T(63) + 0.1, GRA, -11), (T(73) - 0.1, POP, -15)]
EV += [(T(i) - 0.1, POPI, -14) for i in (82, 86, 89, 93)] + [(T(104) + 0.1, POP, -15), (T(107), POP, -15), (T(110), POP, -15), (ESC[2] + 0.05, "064_subida_riser.mp3", -22)]
EV += [(T(118), POP, -15), (T(124), POP, -15), (T(130) + 0.3, IMP, -11), (T(130) + 0.32, GRA, -13)]
EV += [(ESC[4] + 0.05, PW, -15), (T(139) + 0.1, PP, -16), (T(139) + 0.3, PP, -16), (T(147) - 0.08, SW, -14), (T(156) - 0.1, POPI, -14), (T(158) - 0.1, POPI, -14)]
EV += [(ESC[6] + 0.05 + k * 0.07, TAP, -18) for k in range(5)] + [(ESC[6] + 0.4, "011_whoosh_barrido.mp3", -17), (T(179) + 0.05, IMP, -12), (T(179) + 0.35, PEN, -12)]
EV += [(T(182) - 0.1, PW, -14)] + [(T(i), PP, -16) for i in (186, 188, 191, 193)]
EV += [(T(202) + 0.15, CAN, -14), (T(207), CAN, -13), (T(207) + 0.25, GRA, -12)]
EV += [(T(221), POP, -15), (T(228) + 0.2, POP, -15), (T(224) - 0.1, POPI, -14), (T(228) - 0.1, POPI, -14)]
EV += [(T(234) + 0.45, POP, -14), (T(234) + 0.55, IMP, -12), (T(234) + 0.6, "118_Glocken_01_1_single_note_865276.mp3", -12), (T(234) + 0.7, POPI, -14)]
EV += [(FIN - 0.1, ZW, -13), (FIN + 0.4, BRI, -12)]
c = por_defecto(); tmp = B / "tmp/snd"; tmp.mkdir(parents=True, exist_ok=True)
usados = sorted({e[1] for e in EV})
sh = "\n".join(f'ffmpeg -nostdin -v error -y -i "/s/{f if "/" in f else "capcut_favoritos/" + f}" -ac 2 -ar {SR} -f f32le "/salida/{i}.f32"' for i, f in enumerate(usados))
sh += f'\nffmpeg -nostdin -v error -y -i /c/voz.wav -af "highpass=f=70,agate=threshold=0.012:ratio=2:range=0.4:attack=4:release=200" -ac 2 -ar {SR} -f f32le /salida/voz.f32'
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", sh], montajes=[Montaje(SFX, "/s"), Montaje(B / "comp", "/c")], salida_rw=tmp, timeout_s=900); assert r.codigo == 0, r.errores[-400:]
L = int(DUR * SR); mix = np.zeros((L, 2), np.float32)
voz = np.fromfile(tmp / "voz.f32", dtype=np.float32).reshape(-1, 2)[:L]; vz = np.zeros((L, 2), np.float32); vz[:len(voz)] = voz
vz = nivelar(vz, SR, info=True)   # voz pareja: rider por frase + compresor suave (NUNCA solo normalizar en bloque)
fr = vz[:, 0][: L // 4800 * 4800].reshape(-1, 4800); rms = np.sqrt((fr ** 2).mean(1)); act = rms[rms > np.percentile(rms, 60)]
vz *= 10 ** ((-12.5 - 20 * np.log10(np.sqrt((act ** 2).mean()) + 1e-9)) / 20)
env = np.convolve(np.abs(vz[:, 0]), np.ones(2400) / 2400, mode="same"); duck = 1 - 0.35 * np.clip(env / (env.max() * 0.25 + 1e-9), 0, 1)
for t, f, g in EV:
    x = np.fromfile(tmp / f"{usados.index(f)}.f32", dtype=np.float32).reshape(-1, 2)[: int(2.5 * SR)]
    a = np.abs(x).max(1); x = x[int(np.argmax(a > a.max() * 0.03)):]; i0 = max(0, int(t * SR)); n = min(len(x), L - i0)
    if n > 0: mix[i0:i0 + n] += x[:n] * (10 ** (g / 20)) * duck[i0:i0 + n, None]
out = limitar(vz + mix, SR)   # limitador: un BOOM ya no baja toda la mezcla
(tmp / "mezcla.f32").write_bytes(out.astype(np.float32).tobytes())
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", f"ffmpeg -nostdin -v error -y -f f32le -ar {SR} -ac 2 -i /t/mezcla.f32 -c:a pcm_s24le /salida/mezcla.wav && ffmpeg -nostdin -hide_banner -i /salida/mezcla.wav -af ebur128 -f null - 2>&1 | grep ' I:' | tail -1"],
               montajes=[Montaje(tmp, "/t")], salida_rw=B / "comp", timeout_s=300)
print(len(EV), "efectos ·", r.texto.strip())
for f in tmp.glob("*.f32"): f.unlink()

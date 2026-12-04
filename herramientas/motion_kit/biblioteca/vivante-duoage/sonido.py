"""VIVANTE · «DuoAge / melasma» (4-dic) = sonido de la v4 «Ultrahifu» (1-dic) · base: sonido.py del segundo video SL (mezcla launch-grade, voz −12,5, ducking).
- Sonidos de TEXTO elegidos por Juan (1-dic, prueba_sonidos_texto.mp4): #1 = UN toque de teclado de iPhone (typing_phone.wav del paquete Glow) por palabra que impresiona;
  #2 = el TECLEO seguido mientras un texto sale letra por letra. click_01 / tap_01 / tap_02 «muy poquito».
- Resto: roles del paquete Glow (roles/CREDITOS.md): widget = click_tone · bolita/clic = click_double · objeto de lado = swoosh_02 · escena = whoosh · check = chime · notificación = button_tech."""
import json
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path.home() / "EditorVideosPro/herramientas/dfn"))
from nivelar import limitar, nivelar   # noqa: E402
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent
P = json.loads((B / "palabras_prog.json").read_text()); N = len(list((B / "comp/vivo").glob("*.jpg"))); FIN = N / 30; DUR = FIN + 1.8; SR = 48000
T = lambda i: P[i]["inicio_s"]
GL = Path.home() / "EditorVideosPro/MATERIAL/5_RECURSOS/efectos_sonido/roles"   # sonidos CC0 por PAPEL (mismos nombres de archivo que usaba Glow; ver roles/CREDITOS.md)
OVD = Path(str(Path.home()) + "/EditorVideosPro/MATERIAL/5_RECURSOS/efectos_sonido/openverse")
SHIM, GLIT, TWK, JOYA, SHM2 = "shimmery_wav-eb7572f4.mp3", "glittery_glissando_wav-f3041bd6.mp3", "crystal_twinkle-957f2cc6.mp3", "jewel_glitter_wav-545a7fa2.mp3", "shimmer-ea94e88f.mp3"
WHO, SWIPE, BOOM, THUD, RISER, CHIME = "deep_whoosh_1-eab8a6e2.mp3", "swipe_whoosh-b7ae7822.mp3", "bright_cinematic_boom_fast_reverb-5f3939f0.mp3", "dullthud_wav-8ca01a13.mp3", "riser_hit_sfx_044_wav-221b9b39.mp3", "chime_notification-adb6e260.mp3"
CLOTH, STAR1, STAR4, DING, TOAST = "foley_whoosh_clothes_wav-17f53144.mp3", "sparkling_star_01_wav-e464d107.mp3", "sparkling_star_04_wav-a5669426.mp3", "glass_ding_mp3-286c4065.mp3", "glass_ding_toast_with_champagne_glasses-2c15f826.mp3"
GLIM, GLEAM, SWOSH = "glimmer_wav-bdb80941.mp3", "gleam_glow_sfx_chime_wav-04542d8c.mp3", "swosh_swoosh_whoosh_air_sound_free_high_-f1dc6045.mp3"
G = lambda f: "g/" + f   # sonidos del paquete comprado (ADR-0014)
CB, C1s, SW, WD, WS, SH, CH1, CHF, BT22, BTEC, TAP, TAP2, SHN, SHN5, CHIME, CONF, CSOFT, CTONE, CDBL, SEL = (G("click_big.wav"), G("click_01.wav"), G("swoosh_02.wav"), G("whoosh_deep.wav"), G("whoosh_smooth.wav"),
    G("camera_shutter_03.wav"), G("charge_01.wav"), G("charge_w_flicker_01.wav"), G("button_22.wav"), G("button_tech.wav"), G("tap_01.wav"), G("tap_02.wav"), G("shine_1.wav"), G("shine_5.wav"), G("chime.wav"),
    G("confirm.wav"), G("click_soft.wav"), G("click_tone.wav"), G("click_double.wav"), G("select_modern.wav"))
CRISP = G("click_crispy.wav")   # v3: la burbuja de vidrio revienta
TY = G("typing_phone.wav")   # «tap» = un toque suelto de este archivo (Juan #1) · «teclado» = tecleo seguido (Juan #2)
K = [0]
def tap(t, g=-17): K[0] += 1; return (t, "tap", g - (4 if g < -15 else 0), {"k": K[0]})   # Earshot v1: 2,32 golpes/s (refs ≤ 1,86) → los toques que no son clave van 4 dB más suaves
def tecleo(t, dur, g=-15): return (t, "teclado", g, {"dur": dur})
# ===== v3 (1-dic noche): mismos roles que la v2 sobre las entradas nuevas · base chica = toque suave · estela = swoosh · palabra gigante que aterriza = click_big · UN destello (12,31) = carga
# ===== DuoAge (4-dic): los MISMOS roles de la v4 aprobada sobre sus palabras nuevas
EV = [(0.0, CHF, -11), (0.0, WD, -14), tecleo(T(1) - 0.03, 0.32, -13)]                                                     # alejamiento · «melasma» se escribe (#2)
EV += [(T(2) - 0.1, SW, -16), tap(T(5), -15), tap(T(6), -13), (T(6) + 0.02, CB, -11), (T(6) + 0.38, SW, -19, {"dur": 0.35})]   # «no es una» → · «mancha» · «superficial» · la raya
EV += [(2.62, WD, -13), (2.58, SW, -18), (T(10) - 0.08, SW, -16), (T(11) + 0.05, SW, -21, {"dur": 0.3}), (T(11) + 0.05 + 8 / 30, CSOFT, -16), tap(T(10), -15), (T(11) - 0.02, CB, -11), (T(11) + 0.2, SHN, -17, {"dur": 0.6})]   # la paciente · «es una mancha» cae · «muy profunda» en ola
EV += [(4.40 - 0.12, WS, -11), (4.42, CH1, -17), (T(12) - 0.12, SW, -14), (T(16), CB, -11), (T(16) + 0.1, SHN, -16, {"dur": 0.6}), (5.39, WS, -18)]   # vuelve a ella · par «láser»
EV += [(T(17) - 0.1, SW, -17), (T(20) - 0.32 + 5 / 30, BTEC, -13), tecleo(T(21) - 0.06, 0.6, -16), (T(23) - 0.1, SW, -16), (T(23) + 0.1, CSOFT, -14), (8.22, SW, -19, {"dur": 0.35})]   # ISLA «Hollywood Peel»
EV += [(T(25) - 0.1, SW, -16), tap(T(26), -13), (T(26), CB, -11), (T(26) + 0.12, SHN, -16, {"dur": 0.7}), tap(T(27), -18), tap(T(30), -14), (T(30) + 0.32, SW, -18, {"dur": 0.35})]   # columna «espectacular» · «melanina» tachada
EV += [(T(31) - 0.15, CTONE, -15), (T(31) - 0.12, SW, -14), (T(34), CB, -11), (T(35) - 0.12, SW, -15), (T(38), CB, -11), (T(38) + 0.05, SW, -14), (T(38) + 0.23, SH, -12), (12.62, SW, -18, {"dur": 0.4})]   # tarjeta GRANDE que gira
EV += [(12.75 - 0.12, WS, -11), (12.77, CH1, -17), tap(T(41), -13), (T(41), CB, -10), (T(41) + 0.18, SHN5, -16, {"dur": 0.8}), (T(42) - 0.08, SW, -18)]   # «PhotoAge» detrás de su cabeza
EV += [(T(44) - 0.1, SW, -16), (T(47) - 0.1, SW, -15), (T(47) + 0.05, CB, -12), tap(T(48), -19), tap(T(53), -13), (T(53) + 0.25, SHN5, -16, {"dur": 0.8}), (T(54) - 0.1, SW, -16), tap(T(56), -18)]   # columna luz · diodo · luminosidad
EV += [(17.92, WS, -15), (T(59) - 0.12, SW, -14), (T(63), CB, -11), (T(61) - 0.45, CTONE, -15)] + [(T(i) + 0.1, CDBL, -12) for i in (61, 62, 68)] + [tap(T(i) + 0.12, -16) for i in (61, 62, 68)]   # barra de vidrio · bolitas
EV += [(T(64) - 0.1, SW, -17), (21.44, WS, -19), (T(69) - 0.12, SW, -15), (T(73), CB, -11)]                                 # «tenemos un sistema de» · «ayudar»
EV += [(22.07 - 0.12, WS, -11), (22.09, CH1, -17), tap(T(76), -13), (T(76), CB, -10), (T(76) + 0.15, SHN, -16, {"dur": 0.7}), tap(T(77), -18), tap(T(78), -14)]   # «definitivamente» · «ese melasma»
EV += [(T(79) - 0.1, SW, -16), (T(79) + 0.30, SW, -18, {"dur": 0.35}), (T(83) - 0.05, CB, -11), (T(84) - 0.08, SW, -18), tap(T(86), -13), (T(86) + 0.2, SHN, -16, {"dur": 0.7})]   # «ya no se vea» · raya · «más» · «rostro»
EV += [(26.80 - 0.12, WS, -11), (26.82, CH1, -17), (T(87) - 0.08, CH1, -15), tecleo(T(87) + 0.12, 0.24, -16), (T(88) + 0.15, CRISP, -11), (T(88) + 0.17, SHN5, -15, {"dur": 0.6}), (T(87) - 0.25 + 5 / 30, BTEC, -13), tecleo(T(88) - 0.04, 0.45, -15), (T(88) + 0.55, CSOFT, -14), (28.04, WS, -19)]   # «comenta» · ISLA: se teclea «melasma» y se envía
EV += [tap(T(89), -15), tap(T(90), -18), tap(T(91), -18), tap(T(92), -16), (T(93), CB, -12), tap(T(94), -18),   # v2: «para saber si este» palabra a palabra (toque #1) + «tratamiento» cae (clic)
        (T(96) - 0.1, SW, -15), (T(96) + 0.05, CB, -11), tap(T(97), -13), (T(97) + 0.2, SHN, -16, {"dur": 0.7})]   # columna «indicado» · «para ti»
EV += [(FIN + 0.05, WS, -12), (FIN + 0.07, CH1, -15), (FIN + 0.45, CB, -11), (FIN + 0.25, SW, -15), (FIN + 1.0, CDBL, -10), (FIN + 1.02, CONF, -12)]   # FIN: SU logo · botón · clic
EV += [(T(16) - 0.07, WD, -15), (T(16) + 0.1, SHN, -16, {"dur": 0.5}), (T(28) + 0.03, SW, -17, {"dur": 0.3}), (T(30) + 0.14, SHN, -15, {"dur": 0.7}), (T(30) + 0.16, CSOFT, -16)]   # v2: rayo láser · la melanina se rompe
EV += [(T(44) - 0.16, WD, -13), (T(44) + 0.25, CTONE, -17), (T(52) - 0.05, SHN5, -14, {"dur": 1.0}), (17.86, SW, -17, {"dur": 0.35})]   # v2: fondo beige + piel · los diodos se encienden · la luz barre
SUBD = "bass_drop-af807b88.mp3"   # un sub (CC0) bajo las 3 revelaciones grandes
EV += [(0.02, SUBD, -15, {"pico": True}), (2.62, SUBD, -17, {"pico": True}), (FIN + 0.40, SUBD, -16, {"pico": True})]
HUECOS = [(T(41) - 0.44, T(41) - 0.04), (T(76) - 0.44, T(76) - 0.04), (T(87) - 0.44, T(87) - 0.04)]   # v3 · ARSENAL SON-007 (Juan): la música se calla 0,4 s antes de «PhotoAge», «definitivamente» y «comenta» y vuelve con el golpe
MUS = sys.argv[1]   # ruta dentro de cache/ (la elige Earshot; ver CREDITOS)   # v2: la música la elige Juan entre 3 opciones (la de la v1 se rechazó)
c = por_defecto(); tmp = B / "tmp/snd"; tmp.mkdir(parents=True, exist_ok=True)
usados = sorted({e[1] for e in EV if e[1] not in ("tap", "teclado")} | {TY})
# 1) música a 8 kHz para elegir el arranque: el bombo más fuerte (energía grave) entre 4 y 70 s cae en el cuadro 0
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", f'ffmpeg -nostdin -v error -y -i "/m/{MUS}" -af "lowpass=f=140" -ac 1 -ar 8000 -f f32le /salida/mus8.f32'],
               montajes=[Montaje(config.evp_home() / "cache", "/m")], salida_rw=tmp, timeout_s=300); assert r.codigo == 0, r.errores[-300:]
m8 = np.abs(np.fromfile(tmp / "mus8.f32", dtype=np.float32)); env = np.convolve(m8, np.ones(160) / 160, mode="same")
lo, hi = int(4 * 8000), int(min(70, len(env) / 8000 - DUR - 1) * 8000); i_k = lo + int(np.argmax(env[lo:hi])); MUS_OFF = max(0.0, i_k / 8000 - 0.012)
if len(sys.argv) > 2: MUS_OFF = float(sys.argv[2])   # v2: arranque elegido por la búsqueda de música (el mejor tramo según Earshot)
print(f"arranque de la música: {MUS_OFF:.3f} s")
# v2: la mezcla se calibró con una pista a −8,5 LUFS → se mide la nueva en su tramo y se lleva a −8,5 (así el ducking launch-grade sigue valiendo)
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", f'ffmpeg -nostdin -hide_banner -ss {MUS_OFF:.3f} -t {DUR + 0.5:.2f} -i "/m/{MUS}" -af ebur128 -f null - 2>&1 | grep " I:" | tail -1'],
               montajes=[Montaje(config.evp_home() / "cache", "/m")], salida_rw=tmp, timeout_s=300)
import re as _re
MUS_LUFS = float(_re.findall(r"I:\s*(-?[\d.]+)", r.texto)[-1]); MUS_GAN = -8.5 - MUS_LUFS
print(f"música medida {MUS_LUFS:.1f} LUFS → {MUS_GAN:+.1f} dB para llevarla a −8,5")
# 2) decodificar efectos, música y voz
sh = "\n".join(f'ffmpeg -nostdin -v error -y -i "{("/g/" + f[2:]) if f.startswith("g/") else ("/o/" + f)}" -ac 2 -ar {SR} -f f32le "/salida/{i}.f32"' for i, f in enumerate(usados))
sh += f'\nffmpeg -nostdin -v error -y -ss {MUS_OFF:.3f} -t {DUR + 0.5:.2f} -i "/m/{MUS}" -af "volume={MUS_GAN:.2f}dB,highpass=f=32,equalizer=f=2400:t=q:w=1.1:g=-3.5,equalizer=f=380:t=q:w=1:g=-1.5" -ac 2 -ar {SR} -f f32le /salida/musica.f32'
sh += f'\nffmpeg -nostdin -v error -y -i /c/voz.wav -af "highpass=f=70,agate=threshold=0.012:ratio=2:range=0.4:attack=4:release=200" -ac 2 -ar {SR} -f f32le /salida/voz.f32'
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", sh], montajes=[Montaje(OVD, "/o"), Montaje(GL, "/g"), Montaje(B / "comp", "/c"), Montaje(config.evp_home() / "cache", "/m")], salida_rw=tmp, timeout_s=900)
assert r.codigo == 0, r.errores[-400:]
L = int(DUR * SR); mix = np.zeros((L, 2), np.float32)
voz = np.fromfile(tmp / "voz.f32", dtype=np.float32).reshape(-1, 2)[:L]; vz = np.zeros((L, 2), np.float32); vz[:len(voz)] = voz
vz = nivelar(vz, SR, info=True)   # voz pareja: rider por frase + compresor suave
fr = vz[:, 0][: L // 4800 * 4800].reshape(-1, 4800); rms = np.sqrt((fr ** 2).mean(1)); act = rms[rms > np.percentile(rms, 60)]
vz *= 10 ** ((-12.5 - 20 * np.log10(np.sqrt((act ** 2).mean()) + 1e-9)) / 20)   # estándar
envv = np.convolve(np.abs(vz[:, 0]), np.ones(2400) / 2400, mode="same"); duck = 1 - 0.18 * np.clip(envv / (envv.max() * 0.25 + 1e-9), 0, 1)
GRANDES = set()
_ty = np.fromfile(tmp / f"{usados.index(TY)}.f32", dtype=np.float32).reshape(-1, 2); _am = np.convolve(np.abs(_ty).max(1), np.ones(48) / 48, mode="same"); _th = _am.max() * 0.08
ON = [i for i in range(int(0.02 * SR), len(_am)) if _am[i] > _th and _am[i - int(0.02 * SR):i].max() <= _th]   # ataque de cada toque
print("toques de teclado:", len(ON))
for ev in EV:
    t, f, g = ev[:3]; o = ev[3] if len(ev) > 3 else {}
    if f not in GRANDES and not o.get("pico"): g -= 0   # como la V8 aprobada (Juan en Torre 3: «¿dónde están los efectos de sonido?»). El −4 dB del 30-nov no bajó la marca de Earshot (la cuenta la voz) y se quitó.
    if f == "tap": s0 = ON[(7 * o["k"]) % len(ON)] - int(0.004 * SR); x = _ty[s0:s0 + int(0.09 * SR)].copy(); a = np.abs(x).max(1); i0 = int(t * SR)
    elif f == "teclado": s0 = ON[3] - int(0.004 * SR); x = _ty[s0:s0 + int(o["dur"] * SR)].copy(); a = np.abs(x).max(1); i0 = int(t * SR)
    else: x = np.fromfile(tmp / f"{usados.index(f)}.f32", dtype=np.float32).reshape(-1, 2)[: int(o.get("dur", 2.5) * SR)].copy(); a = np.abs(x).max(1)
    if f in ("tap", "teclado"): pass
    elif o.get("pico"): i0 = int(t * SR) - int(np.argmax(a))
    else: x = x[int(np.argmax(a > a.max() * 0.03)):]; i0 = int(t * SR)
    if i0 < 0: x = x[-i0:]; i0 = 0
    nf = min(len(x), int(0.03 * SR)); x[len(x) - nf:] *= np.linspace(1, 0, nf)[:, None]
    if "barrido" in o:
        p = np.linspace(*o["barrido"], len(x)); th = (p + 1) * np.pi / 4; m = x.mean(1); x = np.stack([m * np.cos(th), m * np.sin(th)], 1).astype(np.float32) * np.sqrt(2)
    n = min(len(x), L - i0)
    if n > 0: mix[i0:i0 + n] += x[:n] * (10 ** (g / 20)) * duck[i0:i0 + n, None]
mu = np.fromfile(tmp / "musica.f32", dtype=np.float32).reshape(-1, 2)[:L]; MU = np.zeros((L, 2), np.float32); MU[:len(mu)] = mu
va = np.convolve(np.abs(vz[:, 0]), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same"); va = np.clip(va / (np.percentile(va[va > 1e-4], 75) * 0.6 + 1e-9), 0, 1)
gm = np.zeros(L, np.float32); a_, r_ = 1 - np.exp(-1 / (0.05 * SR)), 1 - np.exp(-1 / (0.35 * SR)); acc = 0.0
for i0 in range(0, L, 480):
    tgt = float(va[i0:i0 + 480].mean()); k = a_ if tgt > acc else r_; acc += (tgt - acc) * (1 - (1 - k) ** 480); gm[i0:i0 + 480] = acc
gdb = -17.5 + 8.5 * (1 - gm)   # launch-grade (bajarla −1,5 dB no cambió los golpes y quitó aire)   # launch-grade (VIDEO 12 v3): −17,5 bajo la voz / −11,5 en los huecos; esta pista está a −8,5 LUFS, igual que aquella
tt_ = np.arange(L) / SR; ent = np.clip(tt_ / 0.05, 0, 1); fin = np.clip((tt_ - (FIN + 0.9)) / 0.9, 0, 1)   # sale con el logo, al final
hm = np.ones(L, np.float32)
for a_h, b_h in HUECOS: hm[int(a_h * SR):int(b_h * SR)] = 0.0
hm = np.convolve(hm, np.ones(int(0.03 * SR)) / int(0.03 * SR), mode="same")   # 30 ms de fundido en los bordes del hueco
SOLO = np.zeros(L, np.float32)   # Vivante: el FIN (1,8 s sin voz) es música sola: los tramos SIN voz (sesión real estate y cierre) son de música sola → la música sube +5,5 dB (nivel parejo: antes quedaban 5,7 dB abajo)
for a_s, b_s in [(FIN + 0.05, FIN + 1.8)]: SOLO[int(a_s * SR):int(b_s * SR)] = 1.0
SOLO = np.convolve(SOLO, np.ones(int(0.25 * SR)) / int(0.25 * SR), mode="same"); gdb = gdb + 5.5 * SOLO
MU *= (10 ** (gdb / 20) * ent * (1 - fin ** 1.5) * hm)[:, None]
m_, s_ = (mix[:, 0] + mix[:, 1]) / 2, (mix[:, 0] - mix[:, 1]) / 2; mix = np.stack([m_ + 2.4 * s_, m_ - 2.4 * s_], 1).astype(np.float32)
mu_m, mu_s = (MU[:, 0] + MU[:, 1]) / 2, (MU[:, 0] - MU[:, 1]) / 2; MU = np.stack([mu_m + 2.2 * mu_s, mu_m - 2.2 * mu_s], 1).astype(np.float32)
mix += MU
out = limitar(vz + mix, SR)
(tmp / "mezcla.f32").write_bytes(out.astype(np.float32).tobytes())
r = c.ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", f"ffmpeg -nostdin -v error -y -f f32le -ar {SR} -ac 2 -i /t/mezcla.f32 -c:a pcm_s24le /salida/mezcla.wav && ffmpeg -nostdin -hide_banner -i /salida/mezcla.wav -af ebur128 -f null - 2>&1 | grep ' I:' | tail -1"],
               montajes=[Montaje(tmp, "/t")], salida_rw=B / "comp", timeout_s=300)
print(len(EV), "efectos ·", r.texto.strip())
for f in tmp.glob("*.f32"): f.unlink()

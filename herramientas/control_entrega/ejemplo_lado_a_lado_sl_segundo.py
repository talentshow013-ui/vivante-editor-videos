"""Prueba del lote 2: cada efecto que marcó Juan, la REFERENCIA a la izquierda y el NUESTRO a la derecha (evp-media sin red). Uso: lado_a_lado.py"""
from pathlib import Path
from evp import config
from evp.seguridad.contenedor import Montaje, por_defecto
B = Path(__file__).resolve().parent.parent; F = Path.home() / "EditorVideosPro/herramientas/motion_kit/biblioteca/fuentes"
L = Path(str(Path.home()) + "/EditorVideosPro/MATERIAL/6_REFERENCIAS/favoritas_para_nuestra_skill/lote_02_constructora")
PARES = [("iconos en orbita", "DeSBBMIuNv5.mp4", 26.35, "", 23.55, 1.3), ("tarjeta que da la vuelta", "DewTzCzxR9q.mp4", 0.0, "", 24.75, 1.9),
         ("zoom que traga + letras en el piso", "DfIP1uKu9xO.mp4", 18.55, "crop=iw*0.275:ih*0.555:iw*0.368:ih*0.255,", 19.95, 1.75), ("llamada de vidrio", "Ddkl1qDIlCH.mp4", 18.3, "", 35.6, 1.7)]
dt = lambda txt, col: f"drawtext=fontfile=/f/Montserrat-Black.ttf:text='{txt}':x=14:y=14:fontsize=26:fontcolor=white:box=1:boxcolor={col}@0.9:boxborderw=8"
cmd = ["rm -rf /salida/ll; mkdir -p /salida/ll"]
for i, (nom, ref, a, rec, b, d) in enumerate(PARES):
    for rep, vel in ((0, 1.0), (1, 0.4)):   # una pasada normal y otra al 40 % para ver el movimiento
        pts = f"setpts=PTS/{vel},"
        cmd.append(f'ffmpeg -nostdin -v error -y -ss {a} -t {d} -i "/r/{ref}" -ss {b} -t {d} -i /v/SL_segundo_video_comercializando.mp4 -filter_complex '
                   f'"[0:v]{rec}fps=30,{pts}scale=540:960:force_original_aspect_ratio=decrease,pad=540:960:(ow-iw)/2:(oh-ih)/2,{dt("REFERENCIA", "0x121C2E")}[a];'
                   f'[1:v]fps=30,{pts}scale=540:960,{dt("NUESTRO" + ("  (lento)" if rep else ""), "0xF70C43")}[b];[a][b]hstack=inputs=2,drawtext=fontfile=/f/Montserrat-Black.ttf:text=\'{nom}\':x=(w-text_w)/2:y=h-58:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.75:boxborderw=10" '
                   f'-an -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p /salida/ll/{i}{rep}.mp4')
cmd.append("for f in /salida/ll/*.mp4; do echo \"file '$f'\"; done | sort > /salida/ll/lista.txt && ffmpeg -nostdin -v error -y -f concat -safe 0 -i /salida/ll/lista.txt -c copy /salida/lote2_ref_vs_nuestro.mp4")
r = por_defecto().ejecutar(config.IMAGEN_MEDIA, ["sh", "-c", " && ".join(cmd)], montajes=[Montaje(L, "/r"), Montaje(B / "final", "/v"), Montaje(F, "/f")], salida_rw=B / "tmp", timeout_s=1200)
print(B / "tmp/lote2_ref_vs_nuestro.mp4" if r.codigo == 0 else r.errores[-500:])

"""Montaje → grafo de filtros de ffmpeg (research R12, R14 de la fase 1; R207 y R210 de la fase 2).

- Video: cada pieza sale con EXACTAMENTE N cuadros (trim por pts con medio cuadro de margen → escala o
  recorte → fps → tpad de seguridad → trim=end_frame). El B-roll llena el cuadro (sin letterbox).
- Audio: `aresample=48000` antes de dividir y `atrim` por muestras; micro-fundidos qsin (potencia constante
  con el room tone) en los bordes audibles; el tramo δ fuera de lo audible queda en silencio.
- Mezcla: diálogo + room tone → cadena de voz → + camas (música y ambiente) con `amix normalize=0` →
  limitador sin nivelación (latency=1) → loudnorm en dos pasadas. Salida siempre bt709 (lección R10).
"""

from __future__ import annotations

from collections import OrderedDict
from dataclasses import dataclass

from evp.graficos import tokens as tk
from evp.ingesta.normalizar import ETIQUETAS_709, SETPARAMS_709
from evp.render.montaje import Montaje

MARCA_LOUDNORM = "{LOUDNORM}"
CADENAS_VOZ = {
    "ninguna": "anull",
    "natural": ("highpass=f=80:poles=2,acompressor=threshold=0.1:ratio=2.5:attack=10:release=120:makeup=1,"
                "equalizer=f=3500:t=q:w=1.2:g=2"),
    "limpieza": ("afftdn=nr=8:nf=-45,highpass=f=80:poles=2,"
                 "acompressor=threshold=0.1:ratio=2.5:attack=10:release=120:makeup=1,"
                 "equalizer=f=3500:t=q:w=1.2:g=2"),
}
LIMITADOR = "alimiter=limit=0.794:attack=5:release=50:level=disabled:latency=1"


@dataclass
class PlanRender:
    grafo: str
    grafo_audio: str
    entradas: list  # ruta (se antepone -i) o lista de argumentos de entrada ya completa
    argumentos_salida: list[str]
    duracion_s: float
    segmentos: int


BUSQUEDA_MARGEN_S = 1.0   # se busca 1 s antes de la pieza: `trim` corta exacto en el cuadro


def _t(x: float) -> str:
    return f"{x:.6f}"


def _cadena_video(p, fps: str, ancho: int, alto: int, medio_fps: float) -> str:
    media = 0.5 / medio_fps
    ini, fin = max(0.0, p.desde_s - media), p.desde_s + p.cuadros / medio_fps - media
    if p.tipo != "broll" and p.encuadre is not None:
        # Reencuadre (fase 6): la ventana del formato de salida sigue a la persona. El crop va ANTES del setpts: su
        # `t` es el tiempo de ORIGEN, así el mismo recorrido vale para cualquier pieza o subpieza del medio.
        e = p.encuadre
        asp, esc = e["asp"], max(1.0, e["escala"])
        recorte = (f"crop=w='2*trunc(ih*{asp:.6f}/{esc:.4f}/2)':h='2*trunc(ih/{esc:.4f}/2)':"
                   f"x='iw*({e['x']})+(ih*{asp:.6f}-ow)/2':y='{'(ih-oh)*0.45' if esc > 1.0 else '0'}':exact=1")
        return (f"trim=start={_t(ini)}:end={_t(fin)},{recorte},setpts=PTS-STARTPTS,scale={ancho}:{alto},setsar=1,"
                f"fps={fps},tpad=stop_mode=clone:stop=2,trim=end_frame={p.cuadros},setpts=PTS-STARTPTS")
    if p.tipo == "broll":
        escala = (f"scale={ancho}:{alto}:force_original_aspect_ratio=increase,"
                  f"crop={ancho}:{alto}:(iw-ow)/2:(ih-oh)/2")
    elif p.escala > 1.0:
        w, h = 2 * round(ancho * p.escala / 2), 2 * round(alto * p.escala / 2)
        escala = (f"scale={w}:{h}:force_original_aspect_ratio=increase,"
                  f"crop={ancho}:{alto}:(iw-ow)/2:(ih-oh)*0.45")
    else:
        escala = f"scale={ancho}:{alto}:force_original_aspect_ratio=decrease,pad={ancho}:{alto}:(ow-iw)/2:(oh-ih)/2"
    return (f"trim=start={_t(ini)}:end={_t(fin)},setpts=PTS-STARTPTS,{escala},setsar=1,fps={fps},"
            f"tpad=stop_mode=clone:stop=2,trim=end_frame={p.cuadros},setpts=PTS-STARTPTS")


def _cadena_audio(p) -> str:
    f = max(1, p.fundido)
    salida = max(p.audible_desde, p.audible_hasta - f)
    return (f"atrim=start_sample={p.desde_muestra}:end_sample={p.hasta_muestra},asetpts=PTS-STARTPTS,"
            f"aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
            f"afade=t=in:ss={p.audible_desde}:ns={f}:curve=qsin,afade=t=out:ss={salida}:ns={f}:curve=qsin")


def _cadena_capa(n: int, k: int, capa: dict, fps: str, ancho: int, alto: int) -> str:
    """Capa de gráficos (PNG sRGB con alfa) → yuva444p Rec.709 rango tv. Con motion blur: 12 subcuadros por cuadro,
    promedio de 7 sobre alfa premultiplicado (obturador de 180°) y 1 de cada 12 (research R303/R304)."""
    pre = f"[{n}:v:0]"
    if capa.get("blur"):
        pesos = " ".join(["1"] * tk.MUESTRAS_OBTURADOR)
        pre += (f"format=gbrap,premultiply=inplace=1,tmix=frames={tk.MUESTRAS_OBTURADOR}:weights='{pesos}',"
                f"unpremultiply=inplace=1,select='not(mod(n,{tk.SUBCUADROS_BLUR}))',setpts=N/({fps})/TB,")
    return (f"{pre}format=rgba,scale={ancho}:{alto}:flags=lanczos:out_color_matrix=bt709:out_range=tv,"
            f"format=yuva444p[g{k}]")


def planificar(m: Montaje, entradas: dict[str, str], resolucion: tuple[int, int], modo: str,
               cadena_voz: str = "natural", room: str | None = None, camas: str | None = None,
               capas: list[dict] | None = None, grano: float = 0.0, privacidad: list[dict] | None = None,
               detras: list[dict] | None = None) -> PlanRender:
    ancho, alto = resolucion
    fps = f"{m.fps.numerator}/{m.fps.denominator}"
    fps_f = float(m.fps)
    indice: OrderedDict[str, int] = OrderedDict()
    for p in [*m.video, *m.audio]:
        indice.setdefault(p.medio_id, len(indice))
    extra = len(indice)
    i_room = extra if room else None
    i_camas = (extra + (1 if room else 0)) if camas else None

    def divisiones(piezas, prefijo: str, flujo: str, previo: str) -> tuple[list[str], list[str]]:
        por_entrada: dict[int, list[int]] = {}
        for k, p in enumerate(piezas):
            por_entrada.setdefault(indice[p.medio_id], []).append(k)
        cabeza, etiquetas = [], [""] * len(piezas)
        for n, ks in por_entrada.items():
            nombre = "split" if flujo == "v" else "asplit"
            salidas = "".join(f"[{prefijo}{n}_{j}]" for j in range(len(ks)))
            cabeza.append(f"[{n}:{flujo}:0]{previo}{nombre}={len(ks)}{salidas}")
            for j, k in enumerate(ks):
                etiquetas[k] = f"{prefijo}{n}_{j}"
        return cabeza, etiquetas

    # VIDEO: una entrada por pieza con búsqueda exacta (-ss) en vez de `split` de una sola entrada. Con `split`, las
    # ramas de las piezas siguientes guardan en memoria todos sus cuadros hasta que el concat las pide: un video de
    # 1:27 en 1080p con 14 cortes llegaba a ~15 GB y la mini VM (8 GB) moría en el segundo 51 (Iteria video 01).
    # `setpts=PTS+ss/TB` devuelve el tiempo de ORIGEN, así `trim` y el `crop` del reencuadre no cambian.
    cabeza_v: list[str] = []
    cabeza_a, etq_a = divisiones(m.audio, "ea", "a", "aresample=48000,")
    i_v0 = extra + (1 if room else 0) + (1 if camas else 0) + len(capas or []) + len(detras or [])
    busquedas = [max(0.0, p.desde_s - BUSQUEDA_MARGEN_S) for p in m.video]
    cadenas_v = [f"[{i_v0 + k}:v:0]setpts=PTS+{_t(busquedas[k])}/TB,{_cadena_video(p, fps, ancho, alto, fps_f)}[v{k}]"
                 for k, p in enumerate(m.video)]
    cadenas_a = [f"[{etq_a[k]}]{_cadena_audio(p)}[a{k}]" for k, p in enumerate(m.audio)]
    # Cada pieza sale con su número EXACTO de cuadros (trim=end_frame): se retemporiza en secuencia tras el concat.
    # Sin esto, una pieza de 1 cuadro queda con duración 0 y la salida CFR descarta cuadros (desfase A/V).
    concat_v = ("".join(f"[v{k}]" for k in range(len(m.video))) + f"concat=n={len(m.video)}:v=1:a=0,"
                f"setpts=N/({fps})/TB[vc]")
    concat_a = "".join(f"[a{k}]" for k in range(len(m.audio))) + f"concat=n={len(m.audio)}:v=0:a=1[dia0]"
    formato = "aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo"
    mezcla = [concat_a]
    if room:
        mezcla += [f"[{i_room}:a:0]{formato}[room]", "[dia0][room]amix=inputs=2:normalize=0:duration=first[dia1]"]
    else:
        mezcla.append("[dia0]anull[dia1]")
    mezcla.append(f"[dia1]{CADENAS_VOZ[cadena_voz]}[dia]")
    if camas:
        mezcla += [f"[{i_camas}:a:0]{formato}[camas]", "[dia][camas]amix=inputs=2:normalize=0:duration=first[mix]"]
    else:
        mezcla.append("[dia]anull[mix]")
    final_a = f"[mix]{LIMITADOR},{MARCA_LOUDNORM},aresample=48000[aout]"
    i_capa0 = extra + (1 if room else 0) + (1 if camas else 0)
    composicion, video = [], "[vc]"
    if privacidad:  # caras de terceros: se difuminan ANTES de los gráficos (que nunca se difuminan)
        k = len(privacidad)
        composicion.append("[vc]split=" + str(k + 1) + "[vq0]" + "".join(f"[vr{i}]" for i in range(1, k + 1)))
        for i, pz in enumerate(privacidad, 1):
            x0, y0 = pz["posiciones"][0][1], pz["posiciones"][0][2]
            r = max(2, min(pz["w"], pz["h"]) // 6)
            enable = "+".join(f"between(t,{a:.4f},{b:.4f})" for a, b in pz["intervalos"])
            w2, h2 = pz["w"] / 2, pz["h"] / 2
            # Óvalo con borde suave (un rectángulo duro delata el parche).
            composicion.append(f"color=c=black:s={pz['w']}x{pz['h']}:r={fps}:d={m.duracion_s + 1:.3f},format=gray,"
                               f"geq=lum='255*clip(3*(1-pow((X-{w2})/{w2},2)-pow((Y-{h2})/{h2},2)),0,1)'[mk{i}]")
            composicion.append(f"[vr{i}]sendcmd=f={pz['comandos']},crop@pc{i}=w={pz['w']}:h={pz['h']}:x={x0}:y={y0}"
                               f":exact=1,boxblur=luma_radius={r}:luma_power=3:chroma_radius={max(1, r // 2)}"
                               f":chroma_power=3,format=yuva420p[vbc{i}]")
            composicion.append(f"[vbc{i}][mk{i}]alphamerge[vb{i}]")
            composicion.append(f"[vq{i - 1}][vb{i}]overlay@po{i}=x={x0}:y={y0}:enable='{enable}'[vq{i}]")
        composicion.append(f"[vq{k}]null[vpriv]")
        video = "[vpriv]"
    if capas:
        orden = {"graficos": 0, "detras": 1, "subtitulos": 2}  # los subtítulos nunca quedan detrás de nadie
        capas_ord = sorted(enumerate(capas), key=lambda kc: orden.get(kc[1].get("nombre"), 0))
        personas = detras or []
        if personas:
            composicion.append(f"{video}split={1 + len(personas)}[bbase]" +
                               "".join(f"[pbase{i}]" for i in range(1, len(personas) + 1)))
            composicion.append("[bbase]format=yuv444p[b0]")
        else:
            composicion.append(f"{video}format=yuv444p[b0]")
        i_mate0 = i_capa0 + len(capas)
        paso = 0
        for k, capa in capas_ord:
            composicion.append(_cadena_capa(i_capa0 + k, k, capa, fps, ancho, alto))
            composicion.append(f"[b{paso}][g{k}]overlay=0:0:format=yuv444:alpha=straight:eof_action=pass[b{paso + 1}]")
            paso += 1
            if capa.get("nombre") == "detras":
                for i, pz in enumerate(personas, 1):
                    a, b = pz["cuadro_ini"], pz["cuadro_fin"]
                    inicio = a / fps_f
                    composicion.append(f"[pbase{i}]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS,"
                                       f"format=yuv444p[pf{i}]")
                    composicion.append(f"[{i_mate0 + i - 1}:v:0]scale={ancho}:{alto}:flags=bicubic,format=gray,"
                                       f"setpts=PTS-STARTPTS[pm{i}]")
                    composicion.append(f"[pf{i}][pm{i}]alphamerge,setpts=PTS+{inicio:.6f}/TB[pp{i}]")
                    composicion.append(f"[b{paso}][pp{i}]overlay=0:0:format=yuv444:eof_action=pass[b{paso + 1}]")
                    paso += 1
        video = f"[b{paso}]"
        if grano > 0:  # grano UNA vez sobre el compuesto final (gráficos y metraje comparten grano)
            composicion.append(f"{video}noise=alls={grano:g}:allf=t:all_seed=1337[bgrano]")
            video = "[bgrano]"
    grafo = ";".join([*cabeza_v, *cabeza_a, *cadenas_v, *cadenas_a, concat_v, *composicion, *mezcla, final_a,
                      f"{video}format=yuv420p,{SETPARAMS_709}[vout]"])
    grafo_audio = ";".join([*cabeza_a, *cadenas_a, *mezcla, f"[mix]{LIMITADOR},{MARCA_LOUDNORM}[aout]"])

    maestro = modo == "master"
    gop = 2 * max(1, round(fps_f))
    args = ["-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-profile:v", "high",
            "-preset", "medium" if maestro else "veryfast", "-crf", "18" if maestro else "26",
            "-pix_fmt", "yuv420p", "-g", str(gop), "-threads", "8", *ETIQUETAS_709,
            "-c:a", "aac", "-b:a", "256k" if maestro else "128k", "-ar", "48000", "-ac", "2",
            "-fflags", "+bitexact", "-flags:v", "+bitexact", "-flags:a", "+bitexact",
            "-map_metadata", "-1", "-movflags", "+faststart"]
    rutas: list = [entradas[mid] for mid in indice]
    rutas += [x for x in (room, camas) if x]
    for capa in capas or []:
        num = m.fps.numerator * (tk.SUBCUADROS_BLUR if capa.get("blur") else 1)
        rutas.append(["-framerate", f"{num}/{m.fps.denominator}", "-start_number", "0", "-i", capa["ruta"]])
    for pz in detras or []:
        rutas.append(["-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{pz['ancho']}x{pz['alto']}",
                      "-framerate", f"{m.fps.numerator}/{m.fps.denominator}", "-i", pz["ruta"]])
    for k, p in enumerate(m.video):   # una entrada por pieza de video (ver arriba): decodifica solo su tramo
        rutas.append(["-threads", "2", "-ss", _t(busquedas[k]), "-i", entradas[p.medio_id]])
    return PlanRender(grafo=grafo, grafo_audio=grafo_audio, entradas=rutas, argumentos_salida=args,
                      duracion_s=m.duracion_s, segmentos=len(m.video))

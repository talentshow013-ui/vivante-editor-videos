import re

import pytest

from evp.linea_tiempo import recalculo
from evp.linea_tiempo.modelo import Ajuste, Clip, Corte, Insercion, LineaTiempo, Pista
from evp.render import montaje, plan_render

SHA, BROLL = "f" * 64, "e" * 64


def rejilla(t):
    return round(t * 30000 / 1001) * 1001 / 30000


def corte(i, a, b, a_audio=None, b_audio=None):
    a, b = rejilla(a), rejilla(b)
    return Corte(id=f"c{i:04d}", clip_id="k0001", inicio_s=a, fin_s=b, inicio_ajustado_s=a, fin_ajustado_s=b,
                 inicio_audio_s=a if a_audio is None else a_audio, fin_audio_s=b if b_audio is None else b_audio,
                 ajuste=Ajuste(motivo="sin_ajuste", delta_inicio_s=0, delta_fin_s=0),
                 motivo={"categoria": "silencio", "texto": "prueba"}, confianza=1, origen="agente",
                 estado="aprobado", candidato_id=None, bloqueado=False)


def construir(cortes, fundido_ms=10, inserciones=(), palabras=()):
    lt = LineaTiempo(esquema_version="1.1.0", proyecto_id="cli/pro", version=1, fps={"num": 30000, "den": 1001},
                     resolucion={"ancho": 1920, "alto": 1080}, frecuencia_audio_hz=48000,
                     pistas=[Pista(id="p001", tipo="video", clips=[
                         Clip(id="k0001", medio_id=SHA, entrada_s=0, salida_s=60, orden=0, origen="agente",
                              bloqueado=False)])],
                     cortes=list(cortes), anclas=[], inserciones=list(inserciones),
                     audio={"fundido_ms": min(30, max(5, fundido_ms))})
    pal = {SHA: list(palabras)}
    r = recalculo.resolver(lt, pal)
    medios = {SHA: montaje.MedioInfo(60.0, 1920, 1080), BROLL: montaje.MedioInfo(20.0, 3840, 2160)}
    m = montaje.construir(lt, r["segmentos"], list(cortes), pal, medios, (1920, 1080), fundido_ms=fundido_ms)
    return m


def plan(m, **kw):
    return plan_render.planificar(m, {SHA: "/in0/toma.mov", BROLL: "/in1/broll.mov"}, (1920, 1080), "master", **kw)


def test_cinco_cortes_seis_piezas_con_fundidos_y_cuadros_exactos():
    m = construir([corte(i + 1, i * 10 + 8, i * 10 + 10) for i in range(5)])
    g = plan(m).grafo
    assert "concat=n=6:v=1:a=0" in g and "concat=n=6:v=0:a=1" in g
    assert g.count("tpad=stop_mode=clone:stop=2,trim=end_frame=") == 6
    assert g.count("atrim=start_sample=") == 6
    assert g.count("afade=t=in") == 6 and g.count("afade=t=out") == 6 and "curve=qsin" in g
    assert "split=6" in g and "aresample=48000,asplit=6" in g
    assert "setparams=color_primaries=bt709" in g
    cuadros = [int(x) for x in re.findall(r"trim=end_frame=(\d+)", g)]
    assert sum(cuadros) == m.cuadros_totales


def test_fundido_limitado_entre_5_y_30_ms():
    assert "ns=1440" in plan(construir([], fundido_ms=90)).grafo
    assert "ns=240" in plan(construir([], fundido_ms=1)).grafo


def test_borde_de_audio_exacto_silencia_el_tramo_de_la_palabra_quitada():
    # El video corta en la rejilla pero el audio de lo quitado empieza 11 ms antes: el fundido de salida
    # termina 11 ms antes del final de la pieza.
    c = corte(1, 1.0, 3.0, a_audio=rejilla(1.0) - 0.011)
    m = construir([c])
    pieza = m.audio[0]
    esperado = pieza.muestras - round(0.011 * 48000) - pieza.fundido
    assert f"afade=t=out:ss={esperado}:ns={pieza.fundido}" in plan(m).grafo


def test_mezcla_con_room_tone_camas_voz_y_limitador():
    g = plan(construir([corte(1, 5, 7)]), cadena_voz="natural", room="/salida/room.wav",
             camas="/salida/camas.wav")
    assert "[dia0][room]amix=inputs=2:normalize=0:duration=first[dia1]" in g.grafo
    assert "[dia][camas]amix=inputs=2:normalize=0:duration=first[mix]" in g.grafo
    assert "highpass=f=80" in g.grafo and "level=disabled:latency=1" in g.grafo
    assert g.entradas[1:3] == ["/salida/room.wav", "/salida/camas.wav"]       # después de los medios, antes del video
    assert "amix" in g.grafo_audio and "vout" not in g.grafo_audio


def test_sin_cadena_de_voz_ni_camas():
    g = plan(construir([]), cadena_voz="ninguna").grafo
    assert "[dia1]anull[dia]" in g and "[dia]anull[mix]" in g and "amix" not in g


def test_broll_llena_el_cuadro_sin_letterbox():
    b = Insercion(id="b0001", medio_id=BROLL, ancla={"medio_id": SHA, "tiempo_origen_s": 10.0}, duracion_s=3.0,
                  origen="agente", bloqueado=False, ajustar_a_tiempo=False)
    m = construir([], inserciones=[b])
    g = plan(m).grafo
    assert "force_original_aspect_ratio=increase,crop=1920:1080" in g
    assert "concat=n=3:v=1:a=0" in g
    entradas = [e for e in plan(m).entradas if isinstance(e, list) and "-ss" in e]
    assert [e[-1] for e in entradas].count("/in1/broll.mov") == 1                  # el B-roll entra por su cuenta


def test_argumentos_deterministas():
    a = plan(construir([])).argumentos_salida
    for x in ["-threads", "8", "-fflags", "+bitexact", "-flags:v", "-flags:a", "-map_metadata", "-1"]:
        assert x in a
    assert a[a.index("-color_primaries") + 1] == "bt709"
    assert a[a.index("-ar") + 1] == "48000"


def test_capas_de_graficos_en_444_con_matriz_709_blur_y_grano():
    m = construir([])
    capas = [{"nombre": "subtitulos", "ruta": "/salida/graficos/subtitulos/%06d.png", "blur": False},
             {"nombre": "graficos", "ruta": "/salida/graficos/graficos/%06d.png", "blur": True}]
    p = plan(m, capas=capas, grano=5)
    g = p.grafo
    assert "[vc]format=yuv444p[b0]" in g
    assert g.count("out_color_matrix=bt709:out_range=tv,format=yuva444p") == 2
    # obturador de 180° con 7 muestras de 12 subcuadros (con 3 muestras la entrada se veía desdoblada, r0001)
    assert "premultiply=inplace=1,tmix=frames=7:weights='1 1 1 1 1 1 1'" in g and "select='not(mod(n,12))'" in g
    assert "overlay=0:0:format=yuv444:alpha=straight" in g
    assert "noise=alls=5:allf=t:all_seed=1337" in g and "[bgrano]format=yuv420p,setparams" in g
    entradas = [e for e in p.entradas if isinstance(e, list)]
    assert entradas[0][:2] == ["-framerate", "30000/1001"] and entradas[1][:2] == ["-framerate", "360000/1001"]


def test_sin_capas_el_video_no_cambia():
    g = plan(construir([])).grafo
    assert "overlay" not in g and "[vc]format=yuv420p,setparams" in g


def test_cada_pieza_de_video_tiene_su_entrada_sin_split():
    """Iteria video 01: con `split`, las piezas futuras guardaban sus cuadros en memoria (~15 GB a 1080p) y la mini VM
    moría. Ahora cada pieza busca su tramo (-ss 1 s antes) y `setpts` devuelve el tiempo de origen."""
    m = construir([corte(i + 1, i * 10 + 8, i * 10 + 10) for i in range(5)])
    p = plan(m)
    assert not re.search(r"\[\d+:v:0\]split=", p.grafo)                          # control: ningún split de video
    piezas = [e for e in p.entradas if isinstance(e, list) and "-ss" in e]
    assert len(piezas) == len(m.video) == 6
    for e, pz in zip(piezas, m.video, strict=True):
        ss = float(e[e.index("-ss") + 1])
        assert ss == pytest.approx(max(0.0, pz.desde_s - 1.0)) and e[:2] == ["-threads", "2"]
        assert f"setpts=PTS+{ss:.6f}/TB,trim=start=" in p.grafo
    cuadros = [int(x) for x in re.findall(r"trim=end_frame=(\d+)", p.grafo)]
    assert sum(cuadros) == m.cuadros_totales

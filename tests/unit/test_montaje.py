from fractions import Fraction

import pytest

from evp.errores import ErrorValidacion
from evp.linea_tiempo import recalculo
from evp.linea_tiempo.modelo import Ajuste, Clip, Corte, Insercion, LineaTiempo, Motivo, Pista
from evp.render import montaje

A, B = "a" * 64, "b" * 64
FPS = Fraction(30000, 1001)


def lt(clips, cortes=(), inserciones=(), fps=(30000, 1001), punch=None, res=(1280, 720)):
    d = dict(esquema_version="1.1.0", proyecto_id="cli/pro", version=1, fps={"num": fps[0], "den": fps[1]},
             resolucion={"ancho": res[0], "alto": res[1]}, frecuencia_audio_hz=48000,
             pistas=[Pista(id="p001", tipo="video", clips=list(clips))], cortes=list(cortes), anclas=[],
             inserciones=list(inserciones))
    if punch:
        d["punch_in"] = punch
    return LineaTiempo(**d)


def clip(i, medio, a, b, orden=0, split=0.0):
    return Clip(id=f"k{i:04d}", medio_id=medio, entrada_s=a, salida_s=b, orden=orden, origen="agente",
                bloqueado=False, split_s=split)


def rejilla(t, fps=FPS):
    return round(t * float(fps)) / float(fps)


def corte(i, a, b, a_audio=None, b_audio=None, split=0.0, clip_id="k0001"):
    a, b = rejilla(a), rejilla(b)
    return Corte(id=f"c{i:04d}", clip_id=clip_id, inicio_s=a, fin_s=b, inicio_ajustado_s=a, fin_ajustado_s=b,
                 inicio_audio_s=a if a_audio is None else a_audio, fin_audio_s=b if b_audio is None else b_audio,
                 ajuste=Ajuste(motivo="sin_ajuste", delta_inicio_s=0, delta_fin_s=0),
                 motivo=Motivo(categoria="silencio", texto="prueba"), confianza=1, origen="agente",
                 estado="aprobado", candidato_id=None, bloqueado=False, split_s=split)


def palabra(i, a, b, texto="hola"):
    return {"id": f"w{i:06d}", "texto": texto, "inicio_s": a, "fin_s": b}


def construir(linea, palabras, medios=None, salida=(1280, 720), beats=None):
    medios = medios or {A: montaje.MedioInfo(600.0, 1280, 720), B: montaje.MedioInfo(600.0, 1920, 1080)}
    r = recalculo.resolver(linea, palabras)
    return montaje.construir(linea, r["segmentos"], [c for c in linea.cortes if c.estado == "aprobado"],
                             palabras, medios, salida, beats)


def test_sin_deriva_con_300_cortes_a_29_97():
    cortes = [corte(i + 1, 1.0 + i * 1.7, 1.0 + i * 1.7 + 0.61) for i in range(300)]
    m = construir(lt([clip(1, A, 0, 600)], cortes), {A: []})
    assert sum(p.cuadros for p in m.video) == m.cuadros_totales
    assert m.audio[0].programa_muestra == 0
    for x, y in zip(m.audio, m.audio[1:], strict=False):
        assert x.programa_muestra + x.muestras == y.programa_muestra
    ultimo = m.audio[-1]
    assert ultimo.programa_muestra + ultimo.muestras == m.muestras_totales
    for tr, au in zip(m.tramos, m.audio, strict=True):  # sincronía exacta por segmento
        assert (au.programa_muestra - au.desde_muestra ==
                montaje.muestra_de_cuadro(tr.cuadro_programa, FPS) - montaje.muestra_de_cuadro(tr.cuadro_origen, FPS))


def test_silenciado_delta_de_la_fase_1():
    # El video corta en la rejilla (2.002) pero el audio de lo quitado empieza en 1.990: la pieza anterior
    # deja de sonar 12 ms antes de su final.
    c = corte(1, 2.0, 3.0, a_audio=1.990)
    m = construir(lt([clip(1, A, 0, 10)], [c]), {A: []})
    pieza = m.audio[0]
    assert pieza.muestras - pieza.audible_hasta == round((c.inicio_ajustado_s - 1.990) * 48000)
    assert m.transiciones[0]["split_s"] == 0.0


def test_j_y_l_desplazan_solo_la_transicion_y_mantienen_sincronia():
    pal = {A: [palabra(1, 0.5, 1.5), palabra(2, 4.5, 5.0)]}
    cortes = [corte(1, 2.0, 4.0, split=-0.1)]
    m = construir(lt([clip(1, A, 0, 10)], cortes), pal)
    t = m.transiciones[0]
    assert t["split_s"] == pytest.approx(-0.1) and not t["split_recortado"]
    assert t["muestra_audio"] == t["muestra_video"] - 4800
    for tr, au in zip(m.tramos, m.audio, strict=True):
        assert (au.programa_muestra - au.desde_muestra ==
                montaje.muestra_de_cuadro(tr.cuadro_programa, FPS) - montaje.muestra_de_cuadro(tr.cuadro_origen, FPS))
    m2 = construir(lt([clip(1, A, 0, 10)], [corte(1, 2.0, 4.0, split=0.1)]), pal)
    assert m2.transiciones[0]["muestra_audio"] == m2.transiciones[0]["muestra_video"] + 4800


def test_control_negativo_l_nunca_hace_sonar_una_palabra_quitada():
    # Justo después del borde hay una muletilla quitada («eh» en 2.05): el L se recorta antes de su zona de voz.
    pal = {A: [palabra(1, 0.5, 1.9), palabra(2, 2.05, 2.3, "eh"), palabra(3, 4.2, 5.0)]}
    m = construir(lt([clip(1, A, 0, 10)], [corte(1, 2.0, 4.0, split=0.2)]), pal)
    t = m.transiciones[0]
    assert t["split_recortado"] and rejilla(2.0) + t["split_s"] <= 2.05 - 0.02 + 1e-9


def test_control_negativo_j_nunca_silencia_una_palabra_conservada():
    pal = {A: [palabra(1, 0.5, 1.98), palabra(2, 4.1, 5.0)]}
    m = construir(lt([clip(1, A, 0, 10)], [corte(1, 2.0, 4.0, split=-0.3)]), pal)
    t = m.transiciones[0]
    assert t["split_s"] > -0.03  # la palabra termina en 1.98 + zona de 40 ms


def test_split_no_se_aplica_con_borde_delta():
    pal = {A: [palabra(1, 0.5, 1.5), palabra(2, 4.5, 5.0)]}
    m = construir(lt([clip(1, A, 0, 10)], [corte(1, 2.0, 4.0, a_audio=1.99, split=-0.1)]), pal)
    assert m.transiciones[0]["split_s"] == 0.0


def test_valles_en_cada_transicion():
    m = construir(lt([clip(1, A, 0, 10)], [corte(1, 2.0, 3.0), corte(2, 5.0, 6.0)]), {A: []})
    assert len(m.valles) == 2
    for (a, b), t in zip(m.valles, m.transiciones, strict=True):
        assert a < t["muestra_audio"] < b and b - a == 2 * 480


def test_cambio_de_clip_usa_el_split_del_clip_entrante():
    pal = {A: [palabra(1, 0.5, 1.0)], B: [palabra(2, 2.0, 3.0)]}
    m = construir(lt([clip(1, A, 0, 5, 0), clip(2, B, 1.0, 6, 1, split=-0.2)]), pal)
    t = m.transiciones[0]
    assert not t["mismo_plano"] and t["split_s"] == pytest.approx(-0.2)


def test_broll_reemplaza_la_imagen_y_sigue_a_su_palabra():
    pal = {A: [palabra(1, 10.0, 10.4, "tratamiento")]}
    b = Insercion(id="b0001", medio_id=B, ancla={"palabra_id": "w000001"}, duracion_s=2.0, origen="agente",
                  bloqueado=False, ajustar_a_tiempo=False)
    m = construir(lt([clip(1, A, 0, 30)], [corte(1, 2.0, 4.0)], [b]), pal)
    r = m.inserciones[0]
    assert r["estado"] == "vigente"
    assert r["cuadro_ini"] == round((10.0 - (rejilla(4.0) - rejilla(2.0))) * float(FPS))
    tipos = [(p.tipo, p.cuadros) for p in m.video]
    assert ("broll", r["cuadro_fin"] - r["cuadro_ini"]) in tipos
    assert sum(p.cuadros for p in m.video) == m.cuadros_totales


def test_broll_con_ancla_cortada_y_solapes():
    pal = {A: [palabra(1, 2.5, 2.9), palabra(2, 10.0, 10.4), palabra(3, 11.0, 11.4)]}
    ins = [Insercion(id="b0001", medio_id=B, ancla={"palabra_id": "w000001"}, duracion_s=2.0, origen="agente",
                     bloqueado=False),
           Insercion(id="b0002", medio_id=B, ancla={"palabra_id": "w000002"}, duracion_s=3.0, origen="agente",
                     bloqueado=False),
           Insercion(id="b0003", medio_id=B, ancla={"palabra_id": "w000003"}, duracion_s=2.0, origen="agente",
                     bloqueado=False)]
    m = construir(lt([clip(1, A, 0, 30)], [corte(1, 2.0, 4.0)], ins), pal)
    estados = {r["id"]: r["estado"] for r in m.inserciones}
    assert estados == {"b0001": "ancla_eliminada", "b0002": "vigente", "b0003": "solapada"}


def test_broll_se_ajusta_al_tiempo_musical():
    pal = {A: [palabra(1, 10.0, 10.4)]}
    b = Insercion(id="b0001", medio_id=B, ancla={"palabra_id": "w000001"}, duracion_s=2.0, origen="agente",
                  bloqueado=False)
    m = construir(lt([clip(1, A, 0, 30)], inserciones=[b]), pal, beats=[9.8, 10.3, 11.9, 12.4])
    r = m.inserciones[0]
    assert r["cuadro_ini"] == round(9.8 * float(FPS)) and r["cuadro_fin"] == round(11.9 * float(FPS))


def test_salto_cubierto_por_broll():
    pal = {A: [palabra(1, 1.0, 1.5), palabra(2, 5.0, 5.4)]}
    b = Insercion(id="b0001", medio_id=B, ancla={"medio_id": A, "tiempo_origen_s": 1.2}, duracion_s=2.5,
                  origen="agente", bloqueado=False, ajustar_a_tiempo=False)
    m = construir(lt([clip(1, A, 0, 10)], [corte(1, 2.0, 4.0)], [b]), pal)
    assert m.transiciones[0]["cobertura"] == "broll"


def test_punch_in_alterna_solo_con_resolucion_de_sobra():
    cortes = [corte(1, 2.0, 3.0), corte(2, 5.0, 6.0), corte(3, 8.0, 9.0)]
    grande = lt([clip(1, B, 0, 12)], cortes, punch={"activo": True, "escala": 1.12})
    m = construir(grande, {B: []})
    assert [p.escala for p in m.video] == [1.0, 1.12, 1.0, 1.12]
    assert all(t["cobertura"] == "punch_in" for t in m.transiciones)
    chico = lt([clip(1, A, 0, 12)], cortes, punch={"activo": True, "escala": 1.12})
    m2 = construir(chico, {A: []})
    assert {p.escala for p in m2.video} == {1.0}
    assert all(t["cobertura"] == "sin_cubrir" for t in m2.transiciones)
    assert any(a["codigo"] == "PUNCH_IN_SIN_RESOLUCION" for a in m2.advertencias)


def test_control_negativo_borde_dentro_de_palabra():
    linea = lt([clip(1, A, 0, 10)])
    with pytest.raises(ErrorValidacion) as e:
        montaje.construir(linea, [{"clip_id": "k0001", "medio_id": A, "desde_origen_s": 0.0, "hasta_origen_s": 5.0,
                                   "inicio_edit_s": 0.0}], [], {A: [palabra(1, 4.0, 6.0)]},
                          {A: montaje.MedioInfo(10.0, 1280, 720)}, (1280, 720))
    assert e.value.codigo == "CORTE_DENTRO_DE_PALABRA"


def test_control_negativo_sin_segmentos():
    with pytest.raises(ErrorValidacion):
        montaje.construir(lt([clip(1, A, 0, 10)]), [], [], {}, {}, (1280, 720))

import random

import pytest

from evp.linea_tiempo import recalculo
from evp.linea_tiempo.modelo import Ajuste, Ancla, Clip, Corte, LineaTiempo, Motivo, Pista

SHA_A, SHA_B = "a" * 64, "b" * 64


def lt(clips, cortes=(), anclas=()):
    return LineaTiempo(esquema_version="1.0.0", proyecto_id="cli/pro", version=1,
                       fps={"num": 1000, "den": 1}, resolucion={"ancho": 1920, "alto": 1080},
                       frecuencia_audio_hz=48000, pistas=[Pista(id="p001", tipo="video", clips=list(clips))],
                       cortes=list(cortes), anclas=list(anclas))


def clip(i, medio, a, b, orden):
    return Clip(id=f"k{i:04d}", medio_id=medio, entrada_s=a, salida_s=b, orden=orden, origen="agente",
                bloqueado=False)


def corte(i, clip_id, a, b, estado="aprobado"):
    return Corte(id=f"c{i:04d}", clip_id=clip_id, inicio_s=a, fin_s=b, inicio_ajustado_s=a, fin_ajustado_s=b, inicio_audio_s=a, fin_audio_s=b,
                 ajuste=Ajuste(motivo="sin_ajuste", delta_inicio_s=0, delta_fin_s=0),
                 motivo=Motivo(categoria="silencio", texto="prueba"), confianza=1, origen="agente",
                 estado=estado, candidato_id=None, bloqueado=False)


def palabra(i, a, b):
    return {"id": f"w{i:06d}", "texto": "x", "inicio_s": a, "fin_s": b}


def test_corte_de_2_4_segundos():
    pal = {SHA_A: [palabra(1, 180.0, 180.4)]}
    r = recalculo.resolver(lt([clip(1, SHA_A, 0, 300, 0)], [corte(1, "k0001", 60.0, 62.4)]), pal)
    w = r["palabras"][0]
    assert w["inicio_edit_s"] == pytest.approx(180.0 - 2.4)
    assert r["duracion_total_s"] == pytest.approx(300 - 2.4)


def test_varios_clips_encadenados_por_orden():
    pal = {SHA_A: [palabra(1, 5.0, 5.5)], SHA_B: [palabra(2, 1.0, 1.5)]}
    r = recalculo.resolver(lt([clip(2, SHA_B, 0, 10, 1), clip(1, SHA_A, 0, 20, 0)]), pal)
    por_id = {w["id"]: w for w in r["palabras"]}
    assert por_id["w000001"]["inicio_edit_s"] == pytest.approx(5.0)
    assert por_id["w000002"]["inicio_edit_s"] == pytest.approx(21.0)


def test_ancla_dentro_de_corte_queda_eliminada_y_palabra_tambien():
    pal = {SHA_A: [palabra(1, 10.0, 10.5), palabra(2, 20.0, 20.5)]}
    anclas = [Ancla(id="a0001", tipo_elemento="grafico", elemento_ref="g1", objetivo={"palabra_id": "w000001"},
                    desplazamiento_s=0),
              Ancla(id="a0002", tipo_elemento="subtitulo", elemento_ref="s1",
                    objetivo={"medio_id": SHA_A, "tiempo_origen_s": 20.0}, desplazamiento_s=0.1)]
    r = recalculo.resolver(lt([clip(1, SHA_A, 0, 30, 0)], [corte(1, "k0001", 9.0, 11.0)], anclas), pal)
    w = {x["id"]: x for x in r["palabras"]}
    assert w["w000001"]["eliminada"] is True and w["w000001"]["inicio_edit_s"] is None
    a = {x["id"]: x for x in r["anclas"]}
    assert a["a0001"]["estado"] == "eliminada"
    assert a["a0002"]["estado"] == "vigente" and a["a0002"]["inicio_edit_s"] == pytest.approx(18.1)


def test_cortes_candidatos_y_rechazados_no_afectan():
    pal = {SHA_A: [palabra(1, 50.0, 50.5)]}
    r = recalculo.resolver(lt([clip(1, SHA_A, 0, 100, 0)],
                              [corte(1, "k0001", 10, 20, "candidato"), corte(2, "k0001", 30, 40, "rechazado")]),
                           pal)
    assert r["palabras"][0]["inicio_edit_s"] == pytest.approx(50.0)


def _referencia(t, cortes, entrada=0.0):
    """Implementación de control deliberadamente simple (cuadrática)."""
    if any(a <= t < b for a, b in cortes):
        return None
    return t - entrada - sum(b - a for a, b in cortes if b <= t)


def test_1000_casos_aleatorios_contra_referencia():
    rnd = random.Random(20260927)
    for _ in range(1000):
        cortes, t = [], 0.0
        for i in range(rnd.randint(0, 6)):
            t += rnd.uniform(0.5, 5)
            d = rnd.uniform(0.1, 2)
            cortes.append((round(t, 3), round(t + d, 3)))
            t += d
        dur = t + 10
        pal = [palabra(j, round(x, 3), round(x + 0.05, 3)) for j, x in
               enumerate(sorted(rnd.uniform(0, dur - 0.1) for _ in range(8)))]
        r = recalculo.resolver(lt([clip(1, SHA_A, 0, dur, 0)],
                                  [corte(i, "k0001", a, b) for i, (a, b) in enumerate(cortes, 1)]),
                               {SHA_A: pal})
        for w in r["palabras"]:
            esperado = _referencia(w["inicio_origen_s"], cortes)
            if esperado is None:
                assert w["eliminada"]
            else:
                assert w["inicio_edit_s"] == pytest.approx(esperado, abs=1e-6)

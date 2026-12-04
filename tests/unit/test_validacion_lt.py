"""Reglas de validación de la línea de tiempo (data-model.md §Reglas de validación), con controles negativos."""

import pytest

from evp.linea_tiempo import validacion
from evp.linea_tiempo.modelo import Ajuste, Clip, Corte, LineaTiempo, Motivo, Pista

SHA = "d" * 64
DURACIONES = {SHA: 100.0}


def lt(clips=None, cortes=()):
    clips = clips if clips is not None else [Clip(id="k0001", medio_id=SHA, entrada_s=0, salida_s=100, orden=0,
                                                  origen="agente", bloqueado=False)]
    return LineaTiempo(esquema_version="1.0.0", proyecto_id="cli/pro", version=1, fps={"num": 30, "den": 1},
                       resolucion={"ancho": 1920, "alto": 1080}, frecuencia_audio_hz=48000,
                       pistas=[Pista(id="p001", tipo="video", clips=clips)], cortes=list(cortes), anclas=[])


def corte(i, a, b, estado="aprobado", clip="k0001"):
    return Corte(id=f"c{i:04d}", clip_id=clip, inicio_s=a, fin_s=b, inicio_ajustado_s=a, fin_ajustado_s=b, inicio_audio_s=a, fin_audio_s=b,
                 ajuste=Ajuste(motivo="sin_ajuste", delta_inicio_s=0, delta_fin_s=0),
                 motivo=Motivo(categoria="otro", texto="x"), confianza=1, origen="agente", estado=estado,
                 candidato_id=None, bloqueado=False)


def codigos(errores):
    return {e.codigo for e in errores}


def test_valida():
    assert validacion.validar(lt(), DURACIONES, {}) == []


def test_control_negativo_medio_inexistente():
    assert "MEDIO_NO_EXISTE" in codigos(validacion.validar(lt(), {}, {}))


def test_control_negativo_entrada_mayor_o_igual_que_salida():
    c = Clip(id="k0001", medio_id=SHA, entrada_s=50, salida_s=50, orden=0, origen="agente", bloqueado=False)
    assert "CLIP_INVALIDO" in codigos(validacion.validar(lt([c]), DURACIONES, {}))


def test_control_negativo_clip_mas_largo_que_el_medio():
    c = Clip(id="k0001", medio_id=SHA, entrada_s=0, salida_s=150, orden=0, origen="agente", bloqueado=False)
    assert "CLIP_INVALIDO" in codigos(validacion.validar(lt([c]), DURACIONES, {}))


def test_control_negativo_corte_fuera_del_clip():
    assert "CORTE_FUERA_DE_RANGO" in codigos(validacion.validar(lt(cortes=[corte(1, 90, 120)]), DURACIONES, {}))


def test_control_negativo_cortes_aprobados_solapados():
    e = validacion.validar(lt(cortes=[corte(1, 10, 20), corte(2, 15, 25)]), DURACIONES, {})
    assert "CORTES_SOLAPADOS" in codigos(e)


def test_candidatos_solapados_si_se_permiten():
    e = validacion.validar(lt(cortes=[corte(1, 10, 20, "candidato"), corte(2, 15, 25, "candidato")]),
                           DURACIONES, {})
    assert e == []


def test_control_negativo_duracion_total_cero():
    assert "SIN_CONTENIDO" in codigos(validacion.validar(lt(cortes=[corte(1, 0, 100)]), DURACIONES, {}))


def test_control_negativo_borde_dentro_de_palabra():
    palabras = {SHA: [{"id": "w000001", "texto": "consulta", "inicio_s": 9.0, "fin_s": 11.0}]}
    e = validacion.validar(lt(cortes=[corte(1, 10.0, 20.0)]), DURACIONES, palabras)
    assert "CORTE_DENTRO_DE_PALABRA" in codigos(e)


def test_control_negativo_corte_referencia_clip_inexistente():
    e = validacion.validar(lt(cortes=[corte(1, 10, 20, clip="k0099")]), DURACIONES, {})
    assert "CORTE_SIN_CLIP" in codigos(e)


@pytest.mark.parametrize("n", [1, 3])
def test_mensajes_en_espanol(n):
    e = validacion.validar(lt(cortes=[corte(i, 10 * i, 10 * i + 20) for i in range(1, n + 2)]), DURACIONES, {})
    assert e and all(x.mensaje_es and " " in x.mensaje_es for x in e)

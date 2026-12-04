"""Orquestación de la propuesta (US1) sobre un proyecto transcrito sintético."""

import pytest

from evp import edicion
from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.linea_tiempo import validacion, versiones
from evp.transcripcion import cargar


def textos_quitados(ref, lt):
    _, palabras = lt_ops._contexto(ref)
    ws = next(iter(palabras.values()))
    salida = []
    for c in lt.cortes:
        salida += [w["texto"] for w in ws if c.inicio_audio_s - 1e-6 <= w["inicio_s"] and w["fin_s"] <= c.fin_audio_s + 1e-6]
    return salida


def test_propuesta_completa_sin_aprobar_nada(proyecto_transcrito):
    ref = proyecto_transcrito
    r = edicion.proponer(ref, "redes")
    lt = versiones.actual(ref)
    assert lt.cortes and all(c.estado == "candidato" and c.origen == "agente" for c in lt.cortes)
    assert all(c.propuesta_id == r["propuesta"]["id"] for c in lt.cortes)
    duraciones, palabras = lt_ops._contexto(ref)
    assert validacion.validar(lt, duraciones, palabras) == []
    quitadas = textos_quitados(ref, lt)
    assert "eh," in quitadas and "producto" not in quitadas
    assert quitadas.count("consulta") == 1  # retoma: se quita una toma y queda la otra
    assert "sencillo," not in quitadas
    prop = edicion.cargar_propuesta(ref)
    assert prop["huella"] == edicion.huella_propuesta(prop)
    assert prop["resumen"]["duracion_despues_s"] < prop["resumen"]["duracion_antes_s"]
    assert "Lo que decidí yo" in r["resumen_es"] and "ninguno aplicado" in r["resumen_es"]
    tr = cargar(ref, lt.pista_video().clips[0].medio_id)
    assert any(c.estado == "convertido_en_corte" for c in tr.candidatos)


def test_estilos_dejan_respiraciones_distintas(proyecto_transcrito):
    ref = proyecto_transcrito
    redes = edicion.proponer(ref, "redes")["propuesta"]["resumen"]["duracion_despues_s"]
    premium = edicion.proponer(ref, "premium")["propuesta"]["resumen"]["duracion_despues_s"]
    assert premium > redes


def test_regenerar_respeta_decisiones_del_usuario(proyecto_transcrito):
    ref = proyecto_transcrito
    r1 = edicion.proponer(ref, "redes")
    ids = r1["propuesta"]["cortes"]
    edicion.aplicar_decisiones(ref, r1["propuesta"]["id"], {ids[0]: "aprobado", ids[1]: "rechazado"})
    antes = {c.id: c for c in versiones.actual(ref).cortes}
    edicion.proponer(ref, "premium")
    lt = versiones.actual(ref)
    ahora = {c.id: c for c in lt.cortes}
    assert ahora[ids[0]].estado == "aprobado" and ahora[ids[1]].estado == "rechazado"
    assert ahora[ids[0]].bloqueado and ahora[ids[1]].bloqueado
    rechazado = antes[ids[1]]
    for c in lt.cortes:
        if c.estado == "candidato":  # nada nuevo se solapa con lo rechazado o aprobado
            for k in (antes[ids[0]], rechazado):
                assert not (c.inicio_ajustado_s < k.fin_ajustado_s and k.inicio_ajustado_s < c.fin_ajustado_s)
    assert not any(c.id in ahora for c in antes.values() if c.estado == "candidato" and c.id not in ids[:2])


def test_aprobar_en_bloque_con_excepciones(proyecto_transcrito):
    ref = proyecto_transcrito
    r = edicion.proponer(ref, "youtube")
    pid, ids = r["propuesta"]["id"], r["propuesta"]["cortes"]
    res = edicion.aprobar_propuesta(ref, pid, [ids[-1]], rechazar_excepto=True)
    assert set(res["aprobados"]) == set(ids[:-1]) and res["rechazados"] == [ids[-1]]
    lt = versiones.actual(ref)
    assert all(c.bloqueado for c in lt.cortes if c.id in ids)
    assert versiones.listar(ref)[-1]["autor"] == "usuario"


def test_control_negativo_aprobar_cortes_de_otra_propuesta(proyecto_transcrito):
    ref = proyecto_transcrito
    r = edicion.proponer(ref, "redes")
    with pytest.raises(ErrorValidacion) as e:
        edicion.aprobar_propuesta(ref, r["propuesta"]["id"], ["c9999"])
    assert e.value.codigo == "CORTE_AJENO"


def test_premium_propone_cortes_j_l_con_margen(proyecto_transcrito):
    ref = proyecto_transcrito
    r = edicion.proponer(ref, "premium")
    lt = versiones.actual(ref)
    con_split = [c for c in lt.cortes if c.split_s != 0]
    s = r["propuesta"]["resumen"]["split"]
    assert con_split and s["j"] + s["l"] == len(con_split)
    if s["factibles"] >= 3:
        assert 0.30 <= len(con_split) / len(lt.cortes) <= 0.60 or len(con_split) == s["factibles"]


def test_estilo_invalido(proyecto_transcrito):
    with pytest.raises(ErrorValidacion):
        edicion.proponer(proyecto_transcrito, "tiktok")


def test_corte_del_usuario_antes_de_proponer_no_deja_islas_de_imagen(proyecto_transcrito):
    """Regresión (flujo seguro): el usuario quita una muletilla a mano y después pide la propuesta. Antes quedaban
    islas de 3–7 cuadros de silencio entre su corte y los del agente (flashes de imagen)."""
    from evp.transcripcion import listar_candidatos

    ref = proyecto_transcrito
    cand = listar_candidatos(ref, "muletilla")[0]
    suyo = lt_ops.proponer_corte(ref, None, None, None, None, None, desde_candidato=cand["id"], origen="usuario")
    lt_ops.aprobar(ref, suyo.id, "usuario")
    r = edicion.proponer(ref, "youtube")
    edicion.aprobar_propuesta(ref, r["propuesta"]["id"])
    lt = versiones.actual(ref)
    duraciones, palabras = lt_ops._contexto(ref)
    assert validacion.validar(lt, duraciones, palabras) == []      # sin solapes ni cortes dentro de palabras
    ws = next(iter(palabras.values()))
    fps = lt.fps.num / lt.fps.den
    cortes = sorted((c for c in lt.cortes if c.estado == "aprobado"), key=lambda c: c.inicio_ajustado_s)
    for a, b in zip(cortes, cortes[1:], strict=False):
        isla = b.inicio_ajustado_s - a.fin_ajustado_s
        con_palabras = any(a.fin_audio_s <= w["inicio_s"] and w["fin_s"] <= b.inicio_audio_s for w in ws)
        assert isla < 1e-6 or isla >= 4 / fps - 1e-6 or con_palabras, (a.id, b.id, isla)
    pegados = [c for c in cortes if "Pegado a tu corte" in c.motivo.texto]
    assert pegados and all(suyo.id in c.motivo.texto for c in pegados)
    assert lt.corte(suyo.id).inicio_audio_s == suyo.inicio_audio_s   # el corte del usuario no se tocó


def test_sin_estilo_ni_referencias_usa_youtube_y_lo_dice(proyecto_transcrito):
    r = edicion.proponer(proyecto_transcrito, None)
    assert r["propuesta"]["estilo"] == "youtube"
    assert any("no hay referencias" in d for d in r["propuesta"]["decisiones_implicitas"])
    assert r["propuesta"]["lo_que_pediste"] == "Primer corte"


def test_corregir_palabra_cambia_el_texto_y_no_los_tiempos(proyecto_transcrito):
    from evp.transcripcion import corregir_palabra

    ref = proyecto_transcrito
    _, palabras = lt_ops._contexto(ref)
    w = next(iter(palabras.values()))[1]
    r = corregir_palabra(ref, w["id"], "PRODUCTO", "agente")
    tr = cargar(ref, r["medio"])
    x = next(p for p in tr.palabras if p.id == w["id"])
    assert x.texto == "PRODUCTO" and (x.inicio_s, x.fin_s) == (w["inicio_s"], w["fin_s"])
    assert x.corregida["antes"] == w["texto"] and x.corregida["por"] == "agente"
    assert any("PRODUCTO" in f.texto for f in tr.frases)                      # la frase se actualiza
    corregir_palabra(ref, w["id"], "producto")
    assert next(p for p in cargar(ref, r["medio"]).palabras if p.id == w["id"]).corregida["antes"] == w["texto"]


@pytest.mark.parametrize("texto,codigo", [("dos palabras", "PALABRA_INVALIDA"), ("", "PALABRA_INVALIDA"),
                                          ("x" * 41, "PALABRA_INVALIDA")])
def test_control_negativo_corregir_palabra(proyecto_transcrito, texto, codigo):
    from evp.transcripcion import corregir_palabra

    _, palabras = lt_ops._contexto(proyecto_transcrito)
    w = next(iter(palabras.values()))[0]
    with pytest.raises(ErrorValidacion) as e:
        corregir_palabra(proyecto_transcrito, w["id"], texto)
    assert e.value.codigo == codigo
    with pytest.raises(ErrorValidacion) as e:
        corregir_palabra(proyecto_transcrito, "w999999", "hola")
    assert e.value.codigo == "PALABRA_NO_EXISTE"
    with pytest.raises(ErrorValidacion):
        corregir_palabra(proyecto_transcrito, w["id"], "ho‮la")               # control bidi: se rechaza

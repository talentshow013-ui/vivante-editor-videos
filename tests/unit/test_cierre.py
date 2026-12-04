"""Placa de cierre y gancho compuesto de punta a punta: CLI de edición → línea de tiempo 1.6.0 → especificación."""

import pytest

from evp import linea_tiempo as lt_ops
from evp.edicion import graficos as g
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones


def _palabras(ref):
    _, palabras = lt_ops._contexto(ref)
    return next(iter(palabras.values()))


def test_cierre_hasta_el_final_y_gancho_formado_en_su_primer_cuadro(proyecto_transcrito):
    ref = proyecto_transcrito
    ws = _palabras(ref)
    with pytest.raises(ErrorValidacion) as e:
        g.agregar(ref, "cierre", ["Agenda tu cita"], palabra=ws[-8]["id"], motivo="Cierre con la acción")
    assert e.value.codigo == "CIERRE_SIN_MARCA"
    g.agregar(ref, "titulo", ["¿Te cuesta", "dormir?"], palabra=ws[0]["id"], motivo="Gancho", entrada="compuesta")
    g.agregar(ref, "cierre", ["Agenda tu cita", "Clínica Sintética", "@clinica"], palabra=ws[-8]["id"],
              motivo="Cierre con la acción")
    lt = versiones.actual(ref)
    from evp.linea_tiempo.modelo import ESQUEMA_VIGENTE
    assert lt.esquema_version == ESQUEMA_VIGENTE and [x.entrada for x in lt.graficos] == ["compuesta", "animada"]
    e, avisos, _, _ = g._especificacion(ref)
    gancho, cierre = [x for x in e.elementos if x.capa == "graficos"]
    assert gancho.hold[0] == gancho.inicio_s and not [t for t in e.tweens if t.elemento == gancho.id
                                                     and t.tipo != "salida"]
    assert cierre.fin_s == pytest.approx(e.duracion_s, abs=1 / e.fps)
    assert not any(a["codigo"] == "GRAFICO_CORTADO" for a in avisos)
    assert g.revisar(ref)["fallos"] == []


def test_titulo_con_una_linea_que_no_cabe_se_parte_y_se_avisa(proyecto_transcrito):
    ref = proyecto_transcrito
    largo = "Agenda hoy tu valoración médica completa con nuestro equipo de especialistas"
    g.agregar(ref, "titulo", [largo], palabra=_palabras(ref)[3]["id"], motivo="prueba")
    e, avisos, _, _ = g._especificacion(ref)
    titulo = next(x for x in e.elementos if x.tipo == "titulo")
    assert len(titulo.datos["lineas"]) > 1 and " ".join(titulo.datos["lineas"]) == largo
    assert any(a["codigo"] == "TITULO_PARTIDO" for a in avisos)

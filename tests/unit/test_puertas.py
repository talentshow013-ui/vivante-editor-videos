"""Las cuatro puertas en cadena (US3): SC-501 (qué falta) y SC-503 (un cambio invalida la aprobación)."""

import re

import pytest
from test_brief import c, datos

from evp.direccion import brief, puertas, storyboard
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy


def _brief_confirmado(ref):
    brief.guardar(ref, datos())
    brief.confirmar(ref, ["nicho", "cta"])


def _storyboard(ref):
    sb = storyboard.esqueleto(ref)["storyboard"]
    sb["bloques"][0]["grafico"] = {"tipo": "titulo", "texto": "Tu piel, en manos expertas", "motivo": "Gancho"}
    return storyboard.guardar(ref, sb)


def _render(ref, rid, modo="master", sha="a" * 64, veredicto="entregable"):
    lt = versiones.actual(ref)
    carpeta = proy.carpeta(ref) / "renders" / rid
    carpeta.mkdir(parents=True, exist_ok=True)
    for nombre, datos_json in (("render.json", {"id": rid, "estado": "completo", "modo": modo,
                                                "version_linea_tiempo": lt.version, "destino": "redes"}),
                               ("verificacion.json", {"veredicto": veredicto, "archivo": {"sha256": sha}})):
        with almacen.bloqueo(carpeta / nombre):
            almacen.escribir_json_atomico(carpeta / nombre, datos_json)


def test_sin_nada_todas_pendientes_y_dice_cual_falta(proyecto_transcrito):
    f = puertas.faltantes(proyecto_transcrito, "r0001")
    assert len(f) == 4 and f[0].startswith("brief (puerta 1): pendiente")


def test_control_negativo_brief_con_inferidos_no_se_aprueba(proyecto_transcrito):
    brief.guardar(proyecto_transcrito, datos())
    with pytest.raises(ErrorValidacion) as e:
        puertas.aprobar(proyecto_transcrito, "brief", "sí, dale")
    assert e.value.codigo == "BRIEF_CON_INFERIDOS" and "llamada a la acción" in e.value.mensaje_es


def test_control_negativo_aprobar_sin_nota(proyecto_transcrito):
    _brief_confirmado(proyecto_transcrito)
    with pytest.raises(ErrorValidacion) as e:
        puertas.aprobar(proyecto_transcrito, "brief", "  ")
    assert e.value.codigo == "FALTA_NOTA"


def test_control_negativo_storyboard_sin_brief_aprobado(proyecto_transcrito):
    _brief_confirmado(proyecto_transcrito)
    with pytest.raises(ErrorValidacion) as e:
        storyboard.esqueleto(proyecto_transcrito)
    assert e.value.codigo == "PUERTA_ANTERIOR_NO_VIGENTE"


def test_cadena_completa_y_cada_cambio_invalida_lo_de_encima(proyecto_transcrito):
    ref = proyecto_transcrito
    _brief_confirmado(ref)
    d = puertas.aprobar(ref, "brief", "Sí, el brief está bien")
    assert d["por"] == "usuario" and d["resumen"]["decidi_yo"]
    _storyboard(ref)
    puertas.aprobar(ref, "storyboard", "Aprobado el storyboard")
    _render(ref, "r0001", modo="previsualizacion")
    puertas.aprobar(ref, "primer_corte", "Me gusta el corte", "r0001")
    with pytest.raises(ErrorValidacion) as e:
        puertas.aprobar(ref, "master", "listo", "r0001")
    assert e.value.codigo == "RENDER_NO_ES_MASTER"
    _render(ref, "r0002")
    puertas.aprobar(ref, "master", "Aprobado el máster", "r0002")
    assert puertas.faltantes(ref, "r0002") == []
    assert puertas.faltantes(ref, "r0001") != []       # el máster aprobado es otro render
    # SC-503: el archivo del máster cambia → caduca
    _render(ref, "r0002", sha="b" * 64)
    assert puertas.estado(ref, "r0002")["master"]["estado"] == "caducada"
    _render(ref, "r0002")
    assert puertas.faltantes(ref, "r0002") == []
    # SC-503: el brief cambia → caducan TODAS (la cadena)
    brief.guardar(ref, datos(duracion_s=c(31)))
    e = puertas.estado(ref, "r0002")
    assert all(e[p]["estado"] == "caducada" for p in puertas.PUERTAS)
    assert "cambió" in e["brief"]["motivo"] and "anterior" in e["master"]["motivo"]


def test_cambiar_el_corte_invalida_el_primer_corte(proyecto_transcrito):
    from evp import edicion

    ref = proyecto_transcrito
    _brief_confirmado(ref)
    puertas.aprobar(ref, "brief", "ok brief")
    _storyboard(ref)
    puertas.aprobar(ref, "storyboard", "ok storyboard")
    _render(ref, "r0001", modo="previsualizacion")
    puertas.aprobar(ref, "primer_corte", "ok corte", "r0001")
    assert puertas.estado(ref)["primer_corte"]["estado"] == "vigente"
    r = edicion.proponer(ref, "redes")
    edicion.aprobar_propuesta(ref, r["propuesta"]["id"])
    assert puertas.estado(ref)["primer_corte"]["estado"] == "caducada"
    # y un render viejo no sirve para aprobar el corte nuevo
    with pytest.raises(ErrorValidacion) as e:
        puertas.aprobar(ref, "primer_corte", "ok, dale", "r0001")
    assert e.value.codigo == "RENDER_DE_OTRO_CORTE"


def test_la_nota_se_guarda_y_nada_sale_del_proyecto(proyecto_transcrito):
    ref = proyecto_transcrito
    _brief_confirmado(ref)
    puertas.aprobar(ref, "brief", "Juan dijo: sí, así está bien")
    texto = (proy.carpeta(ref) / "direccion" / "puertas.json").read_text(encoding="utf-8")
    assert "así está bien" in texto
    logs = "\n".join(p.read_text(encoding="utf-8") for p in proy.carpeta(ref).rglob("logs/*.jsonl"))
    assert "así está bien" not in logs and re.search(r'"evento": "puerta_aprobada"', logs)

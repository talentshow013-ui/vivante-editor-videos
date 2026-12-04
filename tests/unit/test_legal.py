"""Checklist legal (US1 fase 4): cada regla falla en su control negativo; la pieza correcta pasa tras confirmar."""

import pytest

from evp import linea_tiempo as lt_ops
from evp.edicion import graficos as g
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.qa import legal


def item(r, id_):
    return next(i for i in r["items"] if i["id"] == id_)


def palabra(ref, i=0):
    _, palabras = lt_ops._contexto(ref)
    return next(iter(palabras.values()))[i]["id"]


def pieza_correcta(ref):
    g.agregar(ref, "rotulo", ["Dra. Laura Gómez", "Dermatóloga · Universidad Nacional · RM 12345"],
              palabra=palabra(ref, 0), motivo="Credencial médica visible")
    g.agregar(ref, "legal", ["Resultados individuales. Pueden variar.", "Aplican condiciones. Válido hasta el 31/12/2026."],
              palabra=palabra(ref, 30), motivo="Texto legal obligatorio")
    return ref


def test_pieza_correcta_pasa_tras_las_confirmaciones_del_usuario(proyecto_transcrito):
    ref = pieza_correcta(proyecto_transcrito)
    r = legal.para_proyecto(ref)
    assert item(r, "credencial_ley23_art56")["resultado"] == "pasa"
    assert item(r, "riesgos_y_resultados_varian")["resultado"] == "pasa"
    assert item(r, "palabras_vetadas")["resultado"] == "pasa"
    assert item(r, "superlativos")["resultado"] == "pendiente"  # «el mejor para tu piel» en la voz
    assert r["estado"] == "pendiente"
    lt = versiones.actual(ref)
    for h in ("sin_pantallas_ni_documentos", "mayores_de_18", "antes_despues_protocolo", "testimonio_pagado_declarado"):
        legal.confirmar(ref, h, None, False, lt)
    legal.confirmar(ref, "superlativos", "La clínica tiene el estudio que lo respalda", True, lt)
    r = legal.para_proyecto(ref)
    assert r["estado"] == "pasa" and r["pendiente_revision_legal"] is True


def test_control_negativo_palabras_vetadas_en_graficos(proyecto_transcrito):
    ref = pieza_correcta(proyecto_transcrito)
    g.agregar(ref, "titulo", ["Sin dolor,", "resultados garantizados"], palabra=palabra(ref, 10), motivo="prueba")
    r = legal.para_proyecto(ref)
    assert item(r, "palabras_vetadas")["resultado"] == "falla" and r["estado"] == "falla"
    assert item(r, "palabras_vetadas")["hallazgos"][0]["origen"].startswith("gráfico")


def test_control_negativo_credencial_incompleta(proyecto_transcrito):
    ref = proyecto_transcrito
    g.agregar(ref, "rotulo", ["Dra. Laura Gómez", "Dermatóloga"], palabra=palabra(ref), motivo="prueba")
    i = item(legal.para_proyecto(ref), "credencial_ley23_art56")
    assert i["resultado"] == "falla" and set(i["hallazgos"][0]["faltan"]) == {"universidad", "registro"}


def test_control_negativo_cifra_sin_fuente_y_sin_condiciones(proyecto_transcrito):
    ref = proyecto_transcrito
    g.agregar(ref, "cifra", ["1850000", "Valoración"], palabra=palabra(ref, 20), motivo="precio")
    r = legal.para_proyecto(ref)
    assert item(r, "datos_con_fuente")["resultado"] == "falla"
    assert item(r, "promo_terms_ley1480_art33")["resultado"] == "falla"


def test_control_negativo_marca_de_medicamento(proyecto_transcrito):
    ref = proyecto_transcrito
    g.agregar(ref, "titulo", ["Botox en 15 minutos"], palabra=palabra(ref, 5), motivo="prueba")
    assert item(legal.para_proyecto(ref), "sin_marca_medicamento_formula")["resultado"] == "falla"


def test_control_negativo_estetica_sin_leyenda_resultados_varian(proyecto_transcrito):
    assert item(legal.para_proyecto(proyecto_transcrito), "riesgos_y_resultados_varian")["resultado"] == "falla"


def test_confirmacion_caduca_si_cambia_el_contenido(proyecto_transcrito):
    ref = pieza_correcta(proyecto_transcrito)
    legal.confirmar(ref, "mayores_de_18", "Todas mayores", False, versiones.actual(ref))
    assert item(legal.para_proyecto(ref), "mayores_de_18")["resultado"] == "pasa"
    g.agregar(ref, "titulo", ["Nueva escena"], palabra=palabra(ref, 12), motivo="prueba")
    assert item(legal.para_proyecto(ref), "mayores_de_18")["resultado"] == "pendiente"


def test_control_negativo_confirmaciones_mal_hechas(proyecto_transcrito):
    lt = versiones.actual(proyecto_transcrito)
    with pytest.raises(ErrorValidacion) as e:
        legal.confirmar(proyecto_transcrito, "palabras_vetadas", None, False, lt)
    assert e.value.codigo == "ITEM_NO_CONFIRMABLE"
    with pytest.raises(ErrorValidacion) as e:
        legal.confirmar(proyecto_transcrito, "palabras_vetadas", "  ", True, lt)
    assert e.value.codigo == "FALTA_NOTA"


def test_inmobiliario_preventa_exige_area_precio_y_ubicacion(evp_home_temporal, carpeta_drive_falsa):
    import conftest  # noqa: F401  (fixture de fábrica del proyecto sintético)
    from evp.proyecto import almacen, clientes, proyecto
    from evp.proyecto.medios import DatosTecnicos, DatosVideo, MedioOriginal
    from evp.transcripcion import guardar

    c = clientes.crear_cliente("Casas Preventa", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Torre")
    sha = "e" * 64
    with almacen.bloqueo(proyecto.carpeta(p.ref) / "proyecto.json"):
        pp = proyecto.cargar(p.ref)
        tr, dur = conftest.transcripcion_sintetica(sha, pp.contadores)
        proyecto.guardar(pp)
    proyecto.registrar_medio(p.ref, MedioOriginal(id=sha, ruta_origen="/x/a.mov", nombre_original="a.mov", tamano_bytes=1,
                                                  mtime=0, tipo="video", estado="listo", datos_tecnicos=DatosTecnicos(
                                                      duracion_s=dur, video=DatosVideo(ancho=1920, alto=1080,
                                                                                       fps_destino="30/1"))))
    guardar(p.ref, tr)
    lt_ops.crear(p.ref, [sha])
    w = palabra(p.ref, 3)
    g.agregar(p.ref, "titulo", ["Preventa Torre Norte"], palabra=w, motivo="lanzamiento")
    i = item(legal.para_proyecto(p.ref), "preventa_area_privada_precio_COP_ubicacion")
    assert i["resultado"] == "falla"
    g.agregar(p.ref, "cifra", ["385000000", "Precio de referencia"], palabra=palabra(p.ref, 20), motivo="precio",
              fuente="Lista de precios del 2026-09-01")
    g.agregar(p.ref, "legal", ["Área privada 72 m². Ubicación: Calle 100 # 15-20, Bogotá."], palabra=palabra(p.ref, 30),
              motivo="datos de ley")
    assert item(legal.para_proyecto(p.ref), "preventa_area_privada_precio_COP_ubicacion")["resultado"] == "pasa"

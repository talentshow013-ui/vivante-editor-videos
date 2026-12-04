import gzip
import json

import pytest

from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, proyecto
from evp.proyecto.medios import DatosTecnicos, DatosVideo, MedioOriginal

SHA = "c" * 64


@pytest.fixture
def ref(evp_home_temporal, carpeta_drive_falsa):
    c = clientes.crear_cliente("Casas del Sol", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Tour")
    dt = DatosTecnicos(duracion_s=120.0, video=DatosVideo(ancho=1920, alto=1080, fps_destino="30/1"))
    proyecto.registrar_medio(p.ref, MedioOriginal(id=SHA, ruta_origen="/x/toma.mov", nombre_original="toma.mov",
                                                  tamano_bytes=1, mtime=0, tipo="video", estado="listo",
                                                  datos_tecnicos=dt))
    lt_ops.crear(p.ref, [SHA])
    return p.ref


def proponer(ref, a, b, origen="agente"):
    return lt_ops.proponer_corte(ref, "k0001", a, b, "silencio", "silencio de prueba", 0.9, origen)


def test_cada_operacion_crea_version_con_indice(ref):
    c = proponer(ref, 10, 11)
    lt_ops.aprobar(ref, c.id, "agente")
    indice = versiones.listar(ref)
    assert [v["numero"] for v in indice] == [1, 2, 3]
    assert {"numero", "autor", "fecha", "descripcion", "sha256"} <= set(indice[-1])
    snap = proyecto.carpeta(ref) / "versiones" / "0003.json.gz"
    assert json.loads(gzip.decompress(snap.read_bytes()))["version"] == 3


def test_volver_crea_version_nueva_y_conserva_las_posteriores(ref):
    c = proponer(ref, 10, 11)
    lt_ops.aprobar(ref, c.id, "agente")
    lt_ops.volver(ref, 1, "usuario")
    indice = versiones.listar(ref)
    assert [v["numero"] for v in indice] == [1, 2, 3, 4]
    actual = versiones.actual(ref)
    assert actual.version == 4 and actual.cortes == []


def test_edicion_manual_se_registra_como_version_del_usuario(ref):
    c = proponer(ref, 10, 11)
    ruta = proyecto.carpeta(ref) / "linea-de-tiempo.json"
    d = json.loads(ruta.read_text(encoding="utf-8"))
    d["cortes"][0]["fin_ajustado_s"] = 12.0
    d["cortes"][0]["fin_audio_s"] = 12.0
    d["cortes"][0]["fin_s"] = 12.0
    ruta.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
    lt_ops.aprobar(ref, c.id, "usuario")
    indice = versiones.listar(ref)
    assert indice[-2]["autor"] == "usuario" and "manual" in indice[-2]["descripcion"]
    assert versiones.actual(ref).cortes[0].bloqueado is True


def test_control_negativo_agente_no_toca_lo_del_usuario(ref):
    c = proponer(ref, 10, 11, origen="usuario")
    with pytest.raises(ErrorValidacion) as e:
        lt_ops.rechazar(ref, c.id, "agente")
    assert e.value.codigo == "ELEMENTO_DEL_USUARIO"
    c2 = proponer(ref, 20, 21)
    lt_ops.editar_usuario(ref, c2.id, 20.0, 22.0)
    with pytest.raises(ErrorValidacion):
        lt_ops.aprobar(ref, c2.id, "agente")

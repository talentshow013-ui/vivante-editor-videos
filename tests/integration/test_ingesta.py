"""US2 con contenedores reales (quickstart #3–#6)."""

import hashlib
import json

import pytest

from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.proyecto import clientes, proyecto

pytestmark = pytest.mark.contenedor


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


@pytest.fixture
def ref(evp_home_temporal, carpeta_drive_falsa):
    c = clientes.crear_cliente("Casas del Sol", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Tour Poblado")
    return p.ref


def test_vfr_se_normaliza_y_original_intacto(ref, copiar_fixture):
    f = copiar_fixture("vfr_10min.mp4")
    antes = sha(f)
    r = importar(ref, [f])
    assert sha(f) == antes
    m = r["medios"][0]
    assert m["estado"] == "listo" and m["datos_tecnicos"]["video"]["vfr"] is True
    inf = json.loads((proyecto.carpeta(ref) / "ingesta" / m["id"] / "informe.json").read_text())
    conv = [c["tipo"] for c in inf["conversiones"]]
    assert "vfr_a_cfr" in conv
    assert inf["verificaciones"]["original_intacto"] is True
    assert inf["verificaciones"]["desfase_av_final_s"] <= inf["verificaciones"]["limite_desfase_s"]
    assert {"copia_trabajo", "proxy", "audio_trabajo"} <= set(m["derivados"])


@pytest.mark.parametrize("nombre", ["hdr_hlg.mov", "hdr_pq.mov"])
def test_hdr_a_sdr_etiquetado(ref, copiar_fixture, nombre):
    m = importar(ref, [copiar_fixture(nombre)])["medios"][0]
    assert m["estado"] == "listo"
    inf = json.loads((proyecto.carpeta(ref) / "ingesta" / m["id"] / "informe.json").read_text())
    assert any(c["tipo"] == "hdr_a_sdr" for c in inf["conversiones"])
    assert inf["verificaciones"]["copia_color"] == "bt709/bt709/bt709/tv"
    assert len(inf["muestras"]) == 3


def test_log_desconocido_queda_en_revision(ref, copiar_fixture):
    r = importar(ref, [copiar_fixture("log_desconocido.mp4")])
    assert r["medios"][0]["estado"] == "revision"
    assert any(a["codigo"] == "LOG_NO_RECONOCIDO" for a in r["_advertencias"])


def test_cfr_no_crea_copia_de_trabajo(ref, copiar_fixture):
    m = importar(ref, [copiar_fixture("cfr_1080p30.mp4")])["medios"][0]
    assert "copia_trabajo" not in m["derivados"] and "proxy" in m["derivados"]


def test_duplicado_y_nombre_unicode(ref, copiar_fixture):
    f = copiar_fixture("nombre con tildes y ñ ✨.mp4")
    importar(ref, [f])
    r = importar(ref, [f])
    assert any(a["codigo"] == "MEDIO_DUPLICADO" for a in r["_advertencias"])
    assert proyecto.cargar(ref).medios[0].nombre_original == "nombre con tildes y ñ ✨.mp4"


def test_control_negativo_corrupto_rechazado_sin_derivados(ref, copiar_fixture):
    f = copiar_fixture("corrupto.mp4")
    with pytest.raises(ErrorValidacion) as e:
        importar(ref, [f])
    assert e.value.codigo == "MEDIO_CORRUPTO"
    assert proyecto.cargar(ref).medios == []
    assert not any((proyecto.carpeta(ref) / "ingesta").iterdir())


def test_control_negativo_ruta_fuera_de_la_carpeta_del_cliente(ref, tmp_path):
    ajeno = tmp_path / "otro.mp4"
    ajeno.write_bytes(b"x")
    with pytest.raises(ErrorValidacion) as e:
        importar(ref, [ajeno])
    assert e.value.codigo == "RUTA_FUERA_DEL_CLIENTE"

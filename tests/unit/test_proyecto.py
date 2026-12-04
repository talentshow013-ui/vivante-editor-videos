import hashlib
from datetime import date, timedelta

import pytest

from evp.errores import ErrorValidacion
from evp.proyecto import clientes, proyecto
from evp.proyecto.medios import MedioOriginal


@pytest.fixture
def clinica(evp_home_temporal, carpeta_drive_falsa):
    return clientes.crear_cliente("Clínica Aurora", "clinica_estetica", carpeta_drive_falsa)


@pytest.fixture
def inmobiliaria(evp_home_temporal, tmp_path):
    d = tmp_path / "Drive" / "Casas del Sol"
    d.mkdir(parents=True)
    return clientes.crear_cliente("Casas del Sol", "inmobiliario", d)


def consentimiento(dias=30):
    return {"id": "CONS-2026-001", "titular": "PAC-017", "alcance": "video de testimonio para redes",
            "vence": (date.today() + timedelta(days=dias)).isoformat()}


def test_control_negativo_clinica_sin_consentimiento(clinica):
    with pytest.raises(ErrorValidacion) as e:
        proyecto.crear_proyecto(clinica.id, "Lanzamiento Botox")
    assert e.value.codigo == "CONSENTIMIENTO_REQUERIDO"


def test_clinica_con_consentimiento_datos_salud_por_defecto(clinica):
    p = proyecto.crear_proyecto(clinica.id, "Lanzamiento Botox", consentimiento=consentimiento())
    assert p.contiene_datos_salud is True
    assert p.consentimiento.permite_nube is False
    assert proyecto.consentimiento_vigente(p) is True


def test_inmobiliaria_sin_datos_salud_por_defecto(inmobiliaria):
    p = proyecto.crear_proyecto(inmobiliaria.id, "Casa El Poblado")
    assert p.contiene_datos_salud is False and p.consentimiento is None


def test_consentimiento_vencido_bloquea(clinica):
    p = proyecto.crear_proyecto(clinica.id, "Testimonio", consentimiento=consentimiento(dias=-1))
    assert proyecto.consentimiento_vigente(p) is False


def test_ciclo_activo_cerrado_activo(inmobiliaria):
    p = proyecto.crear_proyecto(inmobiliaria.id, "Casa El Poblado")
    ref = f"{inmobiliaria.id}/{p.id}"
    proyecto.cerrar(ref)
    assert proyecto.cargar(ref).estado == "cerrado"
    proyecto.reabrir(ref)
    assert proyecto.cargar(ref).estado == "activo"


def test_cerrar_borrando_derivados_conserva_entregas(inmobiliaria):
    p = proyecto.crear_proyecto(inmobiliaria.id, "Casa El Poblado")
    ref = f"{inmobiliaria.id}/{p.id}"
    carpeta = proyecto.carpeta(ref)
    (carpeta / "ingesta" / "abc").mkdir(parents=True)
    (carpeta / "ingesta" / "abc" / "proxy.mp4").write_bytes(b"x")
    (carpeta / "transcripciones").mkdir(exist_ok=True)
    (carpeta / "transcripciones" / "abc.json").write_text("{}")
    (carpeta / "renders" / "r0001").mkdir(parents=True)
    (carpeta / "renders" / "r0001" / "r0001.mp4").write_bytes(b"x")
    (carpeta / "renders" / "r0001" / "entregado.json").write_text("{}")
    (carpeta / "renders" / "r0002").mkdir(parents=True)
    (carpeta / "renders" / "r0002" / "r0002.mp4").write_bytes(b"x")
    proyecto.cerrar(ref, borrar_derivados=True, conservar_entregas=True)
    assert not (carpeta / "ingesta" / "abc").exists()
    assert not (carpeta / "transcripciones" / "abc.json").exists()
    assert (carpeta / "renders" / "r0001" / "r0001.mp4").exists()
    assert not (carpeta / "renders" / "r0002").exists()


def test_reabrir_detecta_medio_con_huella_cambiada(inmobiliaria, tmp_path):
    p = proyecto.crear_proyecto(inmobiliaria.id, "Casa El Poblado")
    ref = f"{inmobiliaria.id}/{p.id}"
    archivo = inmobiliaria.carpeta_medios / "01-brutos" / "toma.mov"
    archivo.write_bytes(b"original")
    st = archivo.stat()
    proyecto.registrar_medio(ref, MedioOriginal(
        id=hashlib.sha256(b"original").hexdigest(), ruta_origen=str(archivo),
        nombre_original=archivo.name, tamano_bytes=st.st_size, mtime=st.st_mtime,
        tipo="video", estado="listo"))
    archivo.write_bytes(b"alterado por alguien en Drive")
    estado = proyecto.reabrir(ref)
    assert estado["medios_con_huella_cambiada"] == [archivo.name]


def test_control_negativo_proyecto_inexistente(evp_home_temporal):
    with pytest.raises(ErrorValidacion) as e:
        proyecto.cargar("no-existe/tampoco")
    assert e.value.codigo == "PROYECTO_NO_EXISTE"

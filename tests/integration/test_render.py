"""US5 con contenedores reales (quickstart #11–#13)."""

import json
import signal
import subprocess
import sys
import time
from datetime import date, timedelta
from pathlib import Path

import pytest

from evp import linea_tiempo as lt_ops
from evp.errores import ErrorSeguridad
from evp.ingesta import importar
from evp.proyecto import clientes, proyecto
from evp.render import ejecutar
from evp.seguridad import contenedor as mod_contenedor
from evp.verificacion import huellas

pytestmark = pytest.mark.contenedor
RAIZ = Path(__file__).resolve().parents[2]
# Silencios conocidos del fixture voz_es (tests/fixtures/salida/voz_es.referencia.json).
SILENCIOS = [(2.95, 3.70), (9.74, 11.19), (14.85, 15.10), (17.11, 17.86)]


def _proyecto(nicho, carpeta, copiar, nombre="Render", consentimiento=None):
    c = clientes.crear_cliente(f"Cliente {nombre}", nicho, carpeta)
    p = proyecto.crear_proyecto(c.id, nombre, consentimiento=consentimiento)
    m = importar(p.ref, [copiar("voz_es.mp4")], espera_drive_s=0)["medios"][0]
    lt_ops.crear(p.ref, [m["id"]])
    for a, b in SILENCIOS:
        k = lt_ops.proponer_corte(p.ref, "k0001", a, b, "silencio", "silencio de prueba", 0.9, "agente")
        lt_ops.aprobar(p.ref, k.id, "agente")
    return p.ref


@pytest.fixture
def ref(evp_home_temporal, carpeta_drive_falsa, copiar_fixture):
    return _proyecto("inmobiliario", carpeta_drive_falsa, copiar_fixture)


def test_dos_renders_misma_version_mismas_huellas(ref):
    r1 = ejecutar.render(ref, "master")
    r2 = ejecutar.render(ref, "master")
    h1 = huellas.huellas_decodificadas(Path(r1["ruta"]))
    h2 = huellas.huellas_decodificadas(Path(r2["ruta"]))
    assert h1 == h2 and h1["video_sha256"] and h1["audio_sha256"]
    assert r1["estado"] == "completo"


def test_previsualizacion_desde_proxy(ref):
    r = ejecutar.render(ref, "previsualizacion")
    assert r["estado"] == "completo" and Path(r["ruta"]).exists()


def test_control_negativo_sin_aislamiento_no_renderiza(ref, monkeypatch):
    monkeypatch.setattr(type(mod_contenedor.por_defecto()), "servicio_activo", lambda self: False)
    with pytest.raises(ErrorSeguridad) as e:
        ejecutar.render(ref, "master")
    assert e.value.codigo == "SIN_AISLAMIENTO"
    assert not list((proyecto.carpeta(ref) / "renders").glob("r*/*.mp4"))


def test_control_negativo_consentimiento_vencido(evp_home_temporal, carpeta_drive_falsa, copiar_fixture):
    vencido = {"id": "C-1", "titular": "PAC-9", "alcance": "redes",
               "vence": (date.today() - timedelta(days=1)).isoformat()}
    r = _proyecto("clinica_estetica", carpeta_drive_falsa, copiar_fixture, "Clinica", vencido)
    with pytest.raises(ErrorSeguridad) as e:
        ejecutar.render(r, "master")
    assert e.value.codigo == "CONSENTIMIENTO_VENCIDO"


def test_interrupcion_y_relanzamiento(evp_home_temporal, carpeta_drive_falsa, copiar_fixture):
    c = clientes.crear_cliente("Cliente Largo", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Largo")
    m = importar(p.ref, [copiar_fixture("vfr_10min.mp4")], espera_drive_s=0)["medios"][0]
    lt_ops.crear(p.ref, [m["id"]])
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(Path.home()), "EVP_HOME": str(evp_home_temporal)}
    proc = subprocess.Popen([sys.executable, "-m", "evp", "--json", "render", "-p", p.ref, "--modo", "master"],
                            cwd=RAIZ, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    time.sleep(4)
    assert proc.poll() is None, "el render terminó antes de poder interrumpirlo"
    proc.send_signal(signal.SIGINT)
    proc.wait(timeout=120)
    renders = proyecto.carpeta(p.ref) / "renders"
    assert not list(renders.glob(".tmp-*")), "no deben quedar temporales"
    assert not list(renders.glob("r*/*.mp4")), "un render interrumpido no deja archivo final"
    estado = json.loads((renders / "r0001" / "render.json").read_text())["estado"]
    assert estado == "interrumpido"
    listado = subprocess.run(["/usr/local/bin/container", "list", "--quiet"], capture_output=True, text=True)
    assert "evp-" not in listado.stdout, "no debe quedar ninguna mini VM corriendo"
    r = ejecutar.render(p.ref, "master")
    assert r["estado"] == "completo"

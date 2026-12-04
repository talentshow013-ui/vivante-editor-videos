import json
import subprocess

import pytest

from evp.errores import ErrorSeguridad
from evp.seguridad import contenedor as mod
from evp.seguridad.contenedor import Contenedor, Montaje

DIGEST = "sha256:" + "ab" * 32


@pytest.fixture
def lock(tmp_path):
    ruta = tmp_path / "IMAGENES.lock"
    ruta.write_text(json.dumps({"bases": [], "construidas": [
        {"nombre": "evp-media", "referencia": "evp.invalid/evp-media:0.1.0", "digest": DIGEST},
        {"nombre": "insegura", "referencia": "evp-media:0.1.0", "digest": DIGEST}]}))
    return ruta


@pytest.fixture
def c(lock, evp_home_temporal, monkeypatch):
    k = Contenedor(lock=lock)
    monkeypatch.setattr(k, "servicio_activo", lambda: True)
    return k


def test_flags_endurecidos_siempre_presentes(c, evp_home_temporal, tmp_path):
    originales = tmp_path / "drive"
    originales.mkdir()
    salida = evp_home_temporal / "clientes" / "x" / "salida"
    cmd = c.construir_comando("evp-media", ["ffprobe", "-version"],
                              montajes=[Montaje(originales, "/entrada")], salida_rw=salida)
    for flag in ["--rm", "--no-dns", "--read-only"]:
        assert flag in cmd
    assert cmd[cmd.index("--network") + 1] == "none"
    assert cmd[cmd.index("--user") + 1] == "1000:1000"
    assert "--cpus" in cmd and "--memory" in cmd
    assert cmd[cmd.index("--tmpfs") + 1] == "/tmp"
    assert "evp.invalid/evp-media:0.1.0" in cmd
    assert not any("@sha256" in x for x in cmd)
    montajes = [cmd[i + 1] for i, x in enumerate(cmd) if x == "--mount"]
    assert any(m.endswith(",readonly") and "target=/entrada" in m for m in montajes)
    assert any("target=/salida" in m and not m.endswith(",readonly") for m in montajes)
    assert all(isinstance(x, str) for x in cmd)


def test_variables_de_entorno_endurecidas(c):
    cmd = c.construir_comando("evp-media", ["true"], montajes=[])
    envs = [cmd[i + 1] for i, x in enumerate(cmd) if x == "--env"]
    for var in ["HF_HUB_OFFLINE=1", "DO_NOT_TRACK=1", "TORCH_FORCE_WEIGHTS_ONLY_LOAD=1"]:
        assert var in envs


def test_control_negativo_montaje_escritura_de_originales(c, tmp_path):
    with pytest.raises(ErrorSeguridad):
        c.construir_comando("evp-media", ["true"],
                            montajes=[Montaje(tmp_path, "/entrada", solo_lectura=False)])


def test_control_negativo_salida_fuera_del_espacio_de_trabajo(c, tmp_path):
    with pytest.raises(ErrorSeguridad):
        c.construir_comando("evp-media", ["true"], montajes=[], salida_rw=tmp_path / "otro")


def test_control_negativo_red_distinta_de_none(c):
    with pytest.raises(ErrorSeguridad):
        c.construir_comando("evp-media", ["true"], montajes=[], red="default")


def test_control_negativo_imagen_sin_digest(c):
    with pytest.raises(ErrorSeguridad):
        c.construir_comando("imagen-desconocida", ["true"], montajes=[])


def test_control_negativo_servicio_inactivo(lock, evp_home_temporal, monkeypatch):
    k = Contenedor(lock=lock)
    monkeypatch.setattr(k, "servicio_activo", lambda: False)
    with pytest.raises(ErrorSeguridad) as e:
        k.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "SIN_AISLAMIENTO"


def test_control_negativo_nombre_resoluble_en_registro_publico(c):
    with pytest.raises(ErrorSeguridad) as e:
        c.construir_comando("insegura", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_NOMBRE_INSEGURO"


def test_control_negativo_imagen_alterada(c, monkeypatch):
    monkeypatch.setattr(c, "digest_local", lambda ref: "sha256:" + "cd" * 32)
    with pytest.raises(ErrorSeguridad) as e:
        c.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_ALTERADA"


def test_control_negativo_imagen_no_local_no_descarga(c, monkeypatch):
    monkeypatch.setattr(c, "digest_local", lambda ref: None)
    llamadas = []
    monkeypatch.setattr(mod.subprocess, "run", lambda *a, **k: llamadas.append(a))
    with pytest.raises(ErrorSeguridad) as e:
        c.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_NO_LOCAL"
    assert llamadas == []


def test_ejecuta_sin_shell_y_con_nombre_unico(c, monkeypatch):
    monkeypatch.setattr(c, "digest_local", lambda ref: DIGEST)
    vistos = {}

    class FalsoPopen:
        def __init__(self, cmd, **kw):
            vistos["cmd"], vistos["kw"] = cmd, kw
            self.returncode = 0

        def communicate(self, input=None, timeout=None):
            return b"ok", b""

    monkeypatch.setattr(mod.subprocess, "Popen", FalsoPopen)
    r = c.ejecutar("evp-media", ["ffprobe", "-version"], montajes=[])
    assert r.codigo == 0
    assert isinstance(vistos["cmd"], list)
    assert vistos["kw"].get("shell", False) is False
    assert vistos["cmd"][vistos["cmd"].index("--name") + 1].startswith("evp-")


def test_interrupcion_detiene_la_vm(c, monkeypatch):
    monkeypatch.setattr(c, "digest_local", lambda ref: DIGEST)
    detenidos = []

    class FalsoPopen:
        def __init__(self, cmd, **kw):
            self.returncode = None

        def communicate(self, input=None, timeout=None):
            raise KeyboardInterrupt

        def kill(self):
            pass

        def wait(self, timeout=None):
            return 0

    monkeypatch.setattr(mod.subprocess, "Popen", FalsoPopen)
    monkeypatch.setattr(mod.subprocess, "run", lambda cmd, **kw: detenidos.append(cmd[1:]) or
                        subprocess.CompletedProcess(cmd, 0, b"", b""))
    with pytest.raises(KeyboardInterrupt):
        c.ejecutar("evp-media", ["sleep", "100"], montajes=[])
    assert any(d[0] == "kill" for d in detenidos)

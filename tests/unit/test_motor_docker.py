"""Motor Docker (ADR-0015): mismas garantías que apple/container, verificadas sin Docker instalado (subprocess falso)."""

import csv
import json
import subprocess
from pathlib import Path

import pytest

from evp import config, entorno
from evp.errores import ErrorInterno, ErrorSeguridad, ErrorValidacion
from evp.seguridad import contenedor as mod
from evp.seguridad import motor_docker as mod_docker
from evp.seguridad.contenedor import Contenedor, Montaje, crear_contenedor
from evp.seguridad.motor_docker import ContenedorDocker

DIGEST_APPLE = "sha256:" + "ab" * 32
DIGEST_DOCKER = "sha256:" + "dd" * 32
INFO = {"OSType": "linux", "Architecture": "x86_64", "NCPU": 4, "ServerVersion": "29.0.1",
        "SecurityOptions": ["name=seccomp,profile=builtin", "name=cgroupns"]}


def _completado(cmd, codigo=0, stdout=b"", stderr=b""):
    return subprocess.CompletedProcess(cmd, codigo, stdout, stderr)


@pytest.fixture(autouse=True)
def motor_local(monkeypatch):
    """Por defecto, el cliente habla con un socket local (como Docker Desktop con WSL o en Mac)."""
    monkeypatch.setenv("DOCKER_HOST", "unix:///var/run/docker.sock")


@pytest.fixture
def lock(tmp_path):
    ruta = tmp_path / "IMAGENES.lock"
    ruta.write_text(json.dumps({"bases": [], "construidas": [
        {"nombre": "evp-media", "referencia": "evp.invalid/evp-media:0.1.0", "digest": DIGEST_APPLE},
        {"nombre": "evp-media", "referencia": "evp.invalid/evp-media:0.1.0", "digest": DIGEST_DOCKER,
         "motor": "docker", "plataforma": "linux/amd64"},
        {"nombre": "solo-apple", "referencia": "evp.invalid/solo-apple:0.1.0", "digest": DIGEST_APPLE},
        {"nombre": "insegura", "referencia": "evp-media:0.1.0", "digest": DIGEST_DOCKER, "motor": "docker"},
        {"nombre": "evp-motion", "referencia": "evp.invalid/evp-motion:0.1.0", "digest": DIGEST_DOCKER,
         "motor": "docker", "chromium_sandbox": False}]}))
    return ruta


@pytest.fixture
def d(lock, evp_home_temporal, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock)
    monkeypatch.setattr(k, "info", lambda refrescar=False: dict(INFO))
    return k


@pytest.fixture
def cmd_completo(d, evp_home_temporal, tmp_path):
    originales = tmp_path / "drive"
    originales.mkdir()
    salida = evp_home_temporal / "clientes" / "x" / "salida"
    return d.construir_comando("evp-media", ["ffprobe", "-version"], montajes=[Montaje(originales, "/entrada")],
                               salida_rw=salida, nombre="evp-abc")


def _valor(cmd, flag):
    return cmd[cmd.index(flag) + 1]


def _valores(cmd, flag):
    return [cmd[i + 1] for i, x in enumerate(cmd) if x == flag]


# --- argv de `docker run` ------------------------------------------------------------------------------------------
def test_docker_run_lleva_todas_las_garantias(cmd_completo):
    cmd = cmd_completo
    assert cmd[:2] == ["/usr/bin/docker", "run"]
    assert "--rm" in cmd and "--read-only" in cmd
    assert _valor(cmd, "--pull") == "never"
    assert _valor(cmd, "--network") == "none"
    assert _valor(cmd, "--user") == "1000:1000"
    assert _valor(cmd, "--cap-drop") == "ALL"
    assert _valor(cmd, "--security-opt") == "no-new-privileges"
    assert _valor(cmd, "--ipc") == "private"
    assert _valor(cmd, "--log-driver") == "none"
    assert int(_valor(cmd, "--pids-limit")) > 0
    assert _valor(cmd, "--memory") == _valor(cmd, "--memory-swap") == config.CONFIG.recursos.memoria
    tmpfs = _valor(cmd, "--tmpfs")
    assert tmpfs.startswith("/tmp:") and {"noexec", "nosuid", "nodev"} <= set(tmpfs.split(":")[1].split(","))
    assert _valor(cmd, "--name") == "evp-abc"
    assert all(isinstance(x, str) for x in cmd)


def test_docker_run_nunca_abre_privilegios_ni_red(cmd_completo):
    cmd = cmd_completo
    for flag in ["--privileged", "--cap-add", "--pid", "--userns", "--device", "-v", "--volume", "--net", "--dns",
                 "--add-host", "--publish", "-p", "--group-add", "--pull=always", "--pull=missing"]:
        assert flag not in cmd, flag
    assert not any(x.startswith(("--privileged", "--cap-add", "--network=", "--net=", "--volume", "--pull="))
                   for x in cmd)
    texto = " ".join(cmd)
    for prohibido in ["docker.sock", "unconfined", "@sha256", "SYS_ADMIN", "apparmor=", "label=disable"]:
        assert prohibido not in texto, prohibido
    assert _valores(cmd, "--network") == ["none"]
    assert _valores(cmd, "--pull") == ["never"]
    assert _valores(cmd, "--security-opt") == ["no-new-privileges"]


def test_montajes_entrada_solo_lectura_y_salida_unica(cmd_completo):
    montajes = _valores(cmd_completo, "--mount")
    entradas = [m for m in montajes if "target=/entrada" in m]
    salidas = [m for m in montajes if "target=/salida" in m]
    assert len(entradas) == 1 and entradas[0].startswith("type=bind,") and entradas[0].endswith(",readonly")
    assert len(salidas) == 1 and not salidas[0].endswith(",readonly")
    assert all(m.startswith("type=bind,") for m in montajes)


def test_imagen_local_evp_invalid_y_argumentos_al_final(cmd_completo):
    i = cmd_completo.index("evp.invalid/evp-media:0.1.0")
    assert cmd_completo[i + 1:] == ["ffprobe", "-version"]


def test_variables_de_entorno_endurecidas(d):
    envs = _valores(d.construir_comando("evp-media", ["true"], montajes=[]), "--env")
    for var in ["HF_HUB_OFFLINE=1", "DO_NOT_TRACK=1", "TORCH_FORCE_WEIGHTS_ONLY_LOAD=1"]:
        assert var in envs


def test_cpus_se_recortan_a_las_del_motor(d):
    assert _valor(d.construir_comando("evp-media", ["true"], montajes=[]), "--cpus") == "4"


def test_ruta_con_coma_va_citada_como_csv(d, tmp_path):
    rara = tmp_path / 'Clínica, "Aurora"'
    rara.mkdir()
    cmd = d.construir_comando("evp-media", ["true"], montajes=[Montaje(rara, "/entrada")])
    campos = next(csv.reader([_valores(cmd, "--mount")[0]]))
    assert campos[0] == "type=bind" and campos[-1] == "readonly"
    assert campos[1] == f"source={rara.resolve()}" and campos[2] == "target=/entrada"


# --- Controles negativos (los mismos que apple/container) ----------------------------------------------------------
def test_control_negativo_montaje_escritura_de_originales(d, tmp_path):
    with pytest.raises(ErrorSeguridad) as e:
        d.construir_comando("evp-media", ["true"], montajes=[Montaje(tmp_path, "/entrada", solo_lectura=False)])
    assert e.value.codigo == "MONTAJE_ESCRITURA"


def test_control_negativo_salida_fuera_del_espacio_de_trabajo(d, tmp_path):
    with pytest.raises(ErrorSeguridad) as e:
        d.construir_comando("evp-media", ["true"], montajes=[], salida_rw=tmp_path / "otro")
    assert e.value.codigo == "SALIDA_FUERA_DE_TRABAJO"


def test_control_negativo_red_distinta_de_none(d):
    with pytest.raises(ErrorSeguridad) as e:
        d.construir_comando("evp-media", ["true"], montajes=[], red="bridge")
    assert e.value.codigo == "INTENTO_DE_RED"


def test_control_negativo_imagen_registrada_solo_para_apple(d):
    with pytest.raises(ErrorSeguridad) as e:
        d.construir_comando("solo-apple", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_SIN_DIGEST" and "Docker" in e.value.mensaje_es


def test_control_negativo_nombre_resoluble_en_registro_publico(d):
    with pytest.raises(ErrorSeguridad) as e:
        d.construir_comando("insegura", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_NOMBRE_INSEGURO"


def test_cada_motor_lee_su_propio_digest(d, lock):
    assert d.digest_esperado("evp-media") == DIGEST_DOCKER
    assert Contenedor(lock=lock).digest_esperado("evp-media") == DIGEST_APPLE


def test_sandbox_motion_medido_para_docker(d):
    assert d.sandbox_motion() is False


# --- Imagen: digest local, nunca descarga ---------------------------------------------------------------------------
def test_digest_local_es_el_id_de_docker(d, monkeypatch):
    vistos = []

    def run(cmd, **kw):
        vistos.append(cmd)
        return _completado(cmd, stdout=json.dumps([{"Id": DIGEST_DOCKER, "RepoTags": [cmd[-1]]}]).encode())

    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    assert d.digest_local("evp.invalid/evp-media:0.1.0") == DIGEST_DOCKER
    assert vistos == [["/usr/bin/docker", "image", "inspect", "evp.invalid/evp-media:0.1.0"]]


def test_control_negativo_imagen_alterada(d, monkeypatch):
    monkeypatch.setattr(d, "servicio_activo", lambda: True)
    monkeypatch.setattr(d, "digest_local", lambda ref: "sha256:" + "cd" * 32)
    with pytest.raises(ErrorSeguridad) as e:
        d.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_ALTERADA"


def test_control_negativo_imagen_no_local_no_descarga(d, monkeypatch):
    monkeypatch.setattr(d, "servicio_activo", lambda: True)
    llamadas = []
    monkeypatch.setattr(mod_docker.subprocess, "run", lambda cmd, **kw: llamadas.append(cmd) or _completado(cmd, 1))
    monkeypatch.setattr(mod.subprocess, "Popen", lambda *a, **k: pytest.fail("no debe ejecutar nada"))
    with pytest.raises(ErrorSeguridad) as e:
        d.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "IMAGEN_NO_LOCAL"
    assert all("pull" not in c for c in llamadas)


def test_control_negativo_servicio_inactivo(lock, evp_home_temporal, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock)
    monkeypatch.setattr(k, "servicio_activo", lambda: False)
    with pytest.raises(ErrorSeguridad) as e:
        k.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "SIN_AISLAMIENTO" and "Docker" in e.value.mensaje_es


def test_ejecuta_sin_shell_con_nombre_unico_y_sin_descargar(d, monkeypatch):
    monkeypatch.setattr(d, "servicio_activo", lambda: True)
    monkeypatch.setattr(d, "digest_local", lambda ref: DIGEST_DOCKER)
    vistos = {}

    class FalsoPopen:
        def __init__(self, cmd, **kw):
            vistos["cmd"], vistos["kw"] = cmd, kw
            self.returncode = 0

        def communicate(self, input=None, timeout=None):
            return b"ok", b""

    monkeypatch.setattr(mod.subprocess, "Popen", FalsoPopen)
    r = d.ejecutar("evp-media", ["ffprobe", "-version"], montajes=[])
    assert r.codigo == 0 and r.texto == "ok"
    assert isinstance(vistos["cmd"], list) and vistos["kw"].get("shell", False) is False
    assert vistos["cmd"][:2] == ["/usr/bin/docker", "run"]
    assert _valor(vistos["cmd"], "--name").startswith("evp-")
    assert _valor(vistos["cmd"], "--pull") == "never"


def test_interrupcion_mata_y_borra_el_contenedor(d, monkeypatch):
    monkeypatch.setattr(d, "servicio_activo", lambda: True)
    monkeypatch.setattr(d, "digest_local", lambda ref: DIGEST_DOCKER)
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
    monkeypatch.setattr(mod.subprocess, "run", lambda cmd, **kw: detenidos.append(cmd[1:]) or _completado(cmd))
    with pytest.raises(KeyboardInterrupt):
        d.ejecutar("evp-media", ["sleep", "100"], montajes=[])
    assert [x[0] for x in detenidos] == ["kill", "rm"] and detenidos[1][1] == "--force"


# --- ¿Responde el motor y sirve como aislamiento? ------------------------------------------------------------------
@pytest.mark.parametrize(("codigo", "info", "esperado"), [
    (0, INFO, True),
    (0, {**INFO, "OSType": "windows"}, False),                                   # Docker Desktop en modo Windows
    (0, {**INFO, "SecurityOptions": ["name=seccomp,profile=unconfined"]}, False),
    (0, {**INFO, "SecurityOptions": []}, False),
    (0, {**INFO, "ServerErrors": ["Cannot connect to the Docker daemon"]}, False),
    (1, {}, False),
])
def test_servicio_activo_exige_linux_y_seccomp(lock, monkeypatch, codigo, info, esperado):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock)
    vistos = []
    monkeypatch.setattr(mod_docker.subprocess, "run",
                        lambda cmd, **kw: vistos.append(cmd) or _completado(cmd, codigo, json.dumps(info).encode()))
    assert k.servicio_activo() is esperado
    assert vistos[0][:2] == ["/usr/bin/docker", "info"]


@pytest.mark.parametrize("remoto", ["tcp://192.168.1.50:2375", "ssh://juan@mi-vps", "tcp://localhost:2375"])
def test_control_negativo_motor_remoto_ni_se_le_habla(lock, monkeypatch, remoto):
    monkeypatch.setenv("DOCKER_HOST", remoto)
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock)
    monkeypatch.setattr(mod_docker.subprocess, "run", lambda *a, **kw: pytest.fail("no debe hablarle al motor"))
    assert k.servicio_activo() is False
    assert "no es local" in k.diagnostico(False)
    with pytest.raises(ErrorSeguridad) as e:
        k.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "SIN_AISLAMIENTO"


@pytest.mark.parametrize(("destino", "esperado"), [("unix:///Users/x/.colima/default/docker.sock", True),
                                                    ("ssh://juan@mi-vps", False)])
def test_endpoint_sale_del_contexto_actual(lock, monkeypatch, destino, esperado):
    monkeypatch.delenv("DOCKER_HOST")
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock)
    vistos = []

    def run(cmd, **kw):
        vistos.append(cmd[1])
        if cmd[1] == "context":
            return _completado(cmd, stdout=destino + "\n")
        return _completado(cmd, stdout=json.dumps(INFO).encode())

    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    assert k.servicio_activo() is esperado
    assert vistos == (["context", "info"] if esperado else ["context"])


def test_control_negativo_no_se_construye_en_motor_remoto(lock_de_trabajo, monkeypatch):
    monkeypatch.setenv("DOCKER_HOST", "ssh://juan@mi-vps")
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock_de_trabajo)
    monkeypatch.setattr(mod_docker.subprocess, "run", lambda *a, **kw: pytest.fail("no debe hablarle al motor"))
    with pytest.raises(ErrorSeguridad) as e:
        entorno.construir_imagenes(True, c=k, solo="evp-media")
    assert e.value.codigo == "SIN_AISLAMIENTO" and "no es local" in e.value.mensaje_es


def test_sin_programa_docker_no_hay_servicio(lock, monkeypatch):
    monkeypatch.setattr(mod_docker, "buscar_docker", lambda: None)
    k = ContenedorDocker(lock=lock)
    monkeypatch.setattr(mod_docker.subprocess, "run", lambda *a, **k: pytest.fail("no debe ejecutar nada"))
    assert k.bin == "" and k.servicio_activo() is False


def test_buscar_docker_respeta_la_variable_y_exige_ejecutable(tmp_path, monkeypatch):
    falso = tmp_path / "docker"
    falso.write_text("#!/bin/sh\n")
    monkeypatch.setenv("EVP_DOCKER_BIN", str(falso))
    assert mod_docker.buscar_docker() is None          # existe pero no es ejecutable
    falso.chmod(0o755)
    assert mod_docker.buscar_docker() == str(falso)
    monkeypatch.setenv("EVP_DOCKER_BIN", "docker")     # relativa: no se acepta
    assert mod_docker.buscar_docker() is None


# --- Elección automática del motor ---------------------------------------------------------------------------------
@pytest.fixture
def motores(tmp_path, monkeypatch):
    """Simula qué hay instalado y qué responde en el equipo."""
    estado = {"apple_instalado": True, "apple_activo": False, "docker_bin": "/usr/bin/docker", "docker_activo": False}
    apple_bin = tmp_path / "container"

    def aplicar():
        if estado["apple_instalado"]:
            apple_bin.write_text("")
        elif apple_bin.exists():
            apple_bin.unlink()

    monkeypatch.setattr(config, "CONTAINER_BIN", str(apple_bin))
    monkeypatch.setattr(mod_docker, "buscar_docker", lambda: estado["docker_bin"])
    monkeypatch.setattr(Contenedor, "servicio_activo",
                        lambda self: Path(self.bin).exists() and estado["apple_activo"])
    monkeypatch.setattr(ContenedorDocker, "servicio_activo",
                        lambda self: bool(self.bin) and estado["docker_activo"])
    monkeypatch.delenv("EVP_MOTOR", raising=False)
    monkeypatch.setattr(mod, "_POR_DEFECTO", None)
    estado["aplicar"] = aplicar
    return estado


def _motor(estado):
    estado["aplicar"]()
    return crear_contenedor()


def test_elige_apple_si_existe_y_responde_aunque_haya_docker(motores):
    motores.update(apple_activo=True, docker_activo=True)
    c = _motor(motores)
    assert type(c) is Contenedor and c.MOTOR == "container"


def test_elige_docker_si_apple_no_existe(motores):
    motores.update(apple_instalado=False, docker_activo=True)
    assert type(_motor(motores)) is ContenedorDocker


def test_elige_docker_si_apple_existe_pero_no_responde_y_docker_si(motores):
    motores.update(apple_activo=False, docker_activo=True)
    assert type(_motor(motores)) is ContenedorDocker


def test_si_nada_responde_queda_el_instalado_para_dar_la_ayuda_correcta(motores):
    motores.update(apple_instalado=False, docker_activo=False)
    c = _motor(motores)
    assert type(c) is ContenedorDocker
    with pytest.raises(ErrorSeguridad) as e:
        c.ejecutar("evp-media", ["true"], montajes=[])
    assert e.value.codigo == "SIN_AISLAMIENTO" and "Docker Desktop" in e.value.mensaje_es


def test_evp_motor_fuerza_el_motor(motores, monkeypatch):
    motores.update(apple_activo=True, docker_activo=True)
    monkeypatch.setenv("EVP_MOTOR", "docker")
    assert type(_motor(motores)) is ContenedorDocker
    monkeypatch.setenv("EVP_MOTOR", "Container")
    motores.update(apple_activo=False)
    assert type(_motor(motores)) is Contenedor


def test_evp_motor_desconocido_se_rechaza(motores, monkeypatch):
    monkeypatch.setenv("EVP_MOTOR", "podman")
    with pytest.raises(ErrorValidacion) as e:
        _motor(motores)
    assert e.value.codigo == "MOTOR_DESCONOCIDO"


def test_por_defecto_elige_una_vez_y_reutiliza(motores):
    motores.update(apple_instalado=False, docker_activo=True)
    motores["aplicar"]()
    primero = mod.por_defecto()
    assert type(primero) is ContenedorDocker and mod.por_defecto() is primero


# --- `evp entorno construir-imagenes` con Docker -------------------------------------------------------------------
@pytest.fixture
def lock_de_trabajo(tmp_path, monkeypatch):
    ruta = tmp_path / "IMAGENES.lock"
    ruta.write_text(json.dumps({"_formato": "x", "bases": [], "construidas": [
        {"nombre": "evp-media", "referencia": "evp.invalid/evp-media:0.1.0", "digest": DIGEST_APPLE,
         "fecha": "2026-09-27", "receta_sha256": "f" * 64}]}))
    monkeypatch.setattr(config, "IMAGENES_LOCK", ruta)
    return ruta


def _docker_falso(arquitectura_imagen="amd64"):
    ordenes = []

    def run(cmd, **kw):
        ordenes.append(cmd)
        if cmd[1:3] == ["image", "inspect"]:
            datos = [{"Id": DIGEST_DOCKER, "RepoTags": [cmd[3]], "Os": "linux", "Architecture": arquitectura_imagen}]
            return _completado(cmd, stdout=json.dumps(datos) if kw.get("text") else json.dumps(datos).encode())
        return _completado(cmd, stdout="" if kw.get("text") else b"")

    return ordenes, run


def test_construir_con_docker_registra_digest_y_motor(lock_de_trabajo, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock_de_trabajo)
    monkeypatch.setattr(k, "info", lambda refrescar=False: dict(INFO))
    ordenes, run = _docker_falso()
    monkeypatch.setattr(entorno.subprocess, "run", run)
    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    r = entorno.construir_imagenes(True, c=k, solo="evp-media")
    construir = next(o for o in ordenes if o[1] == "build")
    assert construir[:2] == ["/usr/bin/docker", "build"]
    assert _valor(construir, "--platform") == "linux/amd64" and "--load" in construir
    assert _valor(construir, "-t") == "evp.invalid/evp-media:0.1.0"
    assert _valor(construir, "-f").endswith("contenedores/evp-media/Containerfile")
    assert r["imagenes"] == [{"nombre": "evp-media", "referencia": "evp.invalid/evp-media:0.1.0"}]
    construidas = json.loads(lock_de_trabajo.read_text())["construidas"]
    docker = [x for x in construidas if x.get("motor") == "docker"]
    apple = [x for x in construidas if "motor" not in x]
    assert len(docker) == 1 and docker[0]["digest"] == DIGEST_DOCKER and docker[0]["plataforma"] == "linux/amd64"
    assert docker[0]["referencia"] == "evp.invalid/evp-media:0.1.0"
    assert len(apple) == 1 and apple[0]["digest"] == DIGEST_APPLE      # la de apple/container no se toca
    assert k.digest_esperado("evp-media") == DIGEST_DOCKER


def test_reconstruir_reemplaza_solo_la_entrada_del_mismo_motor(lock_de_trabajo, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock_de_trabajo)
    monkeypatch.setattr(k, "info", lambda refrescar=False: dict(INFO))
    _, run = _docker_falso()
    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    entorno.registrar_imagen("evp-media", "evp.invalid/evp-media:0.1.0", k)
    entorno.registrar_imagen("evp-media", "evp.invalid/evp-media:0.1.0", k)
    construidas = json.loads(lock_de_trabajo.read_text())["construidas"]
    assert sorted(x.get("motor", "container") for x in construidas) == ["container", "docker"]


def test_control_negativo_imagen_de_otra_arquitectura_no_se_registra(lock_de_trabajo, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock_de_trabajo)
    monkeypatch.setattr(k, "info", lambda refrescar=False: dict(INFO))
    _, run = _docker_falso(arquitectura_imagen="arm64")     # quedó emulada
    monkeypatch.setattr(entorno.subprocess, "run", run)
    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    antes = lock_de_trabajo.read_text()
    with pytest.raises(ErrorSeguridad) as e:
        entorno.construir_imagenes(True, c=k, solo="evp-media")
    assert e.value.codigo == "IMAGEN_OTRA_ARQUITECTURA"
    assert lock_de_trabajo.read_text() == antes


def test_recetas_fijadas_a_arm64_se_omiten_en_x86(lock_de_trabajo, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock_de_trabajo)
    monkeypatch.setattr(k, "info", lambda refrescar=False: dict(INFO))
    ordenes, run = _docker_falso()
    monkeypatch.setattr(entorno.subprocess, "run", run)
    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    monkeypatch.setattr(entorno, "probar_sandbox_chromium", lambda c: False)
    r = entorno.construir_imagenes(True, c=k)
    construidas = {o[_i(o, "-t") + 1].split("/")[1].split(":")[0] for o in ordenes if o[1] == "build"}
    omitidas = {o["nombre"] for o in r["omitidas"]}
    assert omitidas == {"evp-alineador", "evp-voz"}   # evp-vision ya trae hashes de x86_64 (paquete Vivante: caras y silueta)
    assert construidas == {"evp-media", "evp-motion", "evp-sonido", "evp-vision"}
    assert "re-fijar" in r["resumen_es"]
    motion = next(x for x in json.loads(lock_de_trabajo.read_text())["construidas"]
                  if x["nombre"] == "evp-motion" and x.get("motor") == "docker")
    assert motion["chromium_sandbox"] is False


def _i(lista, x):
    return lista.index(x)


def test_solo_una_receta_de_otra_arquitectura_se_niega_antes_de_construir(lock_de_trabajo, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock_de_trabajo)
    monkeypatch.setattr(k, "info", lambda refrescar=False: dict(INFO))
    monkeypatch.setattr(entorno.subprocess, "run", lambda *a, **kw: pytest.fail("no debe construir nada"))
    with pytest.raises(ErrorValidacion) as e:
        entorno.construir_imagenes(True, c=k, solo="evp-voz")
    assert e.value.codigo == "RECETA_OTRA_ARQUITECTURA"


def test_arquitecturas_fijadas_de_las_recetas_reales():
    assert entorno.arquitecturas_fijadas(entorno.RECETAS["evp-alineador"]) == {"aarch64"}
    assert entorno.arquitecturas_fijadas(entorno.RECETAS["evp-sonido"]) == set()   # universal
    assert entorno.arquitecturas_fijadas(entorno.RECETAS["evp-media"]) == set()    # sin requirements.txt
    for nombre in entorno.RECETAS:                                                  # apple/container: todo vale
        assert entorno.receta_incompatible(nombre, "aarch64") is None


def test_constructor_aparte_encendido_y_se_apaga(lock, monkeypatch):
    k = ContenedorDocker(docker_bin="/usr/bin/docker", lock=lock)
    ordenes = []

    def run(cmd, **kw):
        ordenes.append(cmd)
        return _completado(cmd, stdout="buildx_buildkit_evp0\n" if cmd[1] == "ps" else "")

    monkeypatch.setattr(mod_docker.subprocess, "run", run)
    assert k.constructor_encendido() is True
    k.detener_constructor()
    assert ["/usr/bin/docker", "stop", "buildx_buildkit_evp0"] in ordenes


# --- apple/container sigue idéntico --------------------------------------------------------------------------------
def test_apple_argv_identico_al_de_siempre(lock, evp_home_temporal, tmp_path):
    k = Contenedor(lock=lock)
    originales = tmp_path / "drive"
    originales.mkdir()
    salida = evp_home_temporal / "clientes" / "x" / "salida"
    cmd = k.construir_comando("evp-media", ["ffprobe", "-version"], montajes=[Montaje(originales, "/entrada")],
                              salida_rw=salida, entrypoint="ffprobe", interactivo=True, nombre="evp-abc")
    cfg = config.CONFIG.recursos
    esperado = [config.CONTAINER_BIN, "run", "--rm", "--network", "none", "--no-dns", "--read-only",
                "--user", "1000:1000", "--cpus", str(cfg.cpus), "--memory", cfg.memoria, "--tmpfs", "/tmp",
                "--name", "evp-abc",
                *[x for k_, v in sorted(config.ENTORNO_CONTENEDOR.items()) for x in ("--env", f"{k_}={v}")],
                "--mount", f"type=bind,source={originales.resolve()},target=/entrada,readonly",
                "--mount", f"type=bind,source={salida.resolve()},target=/salida",
                "--entrypoint", "ffprobe", "--interactive", "evp.invalid/evp-media:0.1.0", "ffprobe", "-version"]
    assert cmd == esperado


def test_apple_construccion_y_registro_identicos(lock, monkeypatch):
    k = Contenedor(lock=lock)
    carpeta = entorno.RECETAS["evp-media"]
    cfg = config.CONFIG.recursos
    assert k.comando_construir(carpeta, "evp.invalid/evp-media:0.1.0") == [
        config.CONTAINER_BIN, "build", "--progress", "plain", "-c", str(cfg.cpus), "-m", cfg.memoria,
        "-f", str(carpeta / "Containerfile"), "-t", "evp.invalid/evp-media:0.1.0", str(carpeta)]
    datos = [{"configuration": {"name": "evp.invalid/evp-media:0.1.0", "descriptor": {"digest": DIGEST_APPLE}}}]
    monkeypatch.setattr(mod.subprocess, "run", lambda cmd, **kw: _completado(cmd, stdout=json.dumps(datos)))
    assert k.inspeccionar_construida("evp.invalid/evp-media:0.1.0") == {
        "referencia": "evp.invalid/evp-media:0.1.0", "digest": DIGEST_APPLE}
    assert k.arquitectura() == "aarch64"


def test_apple_ignora_entradas_de_docker(tmp_path):
    ruta = tmp_path / "IMAGENES.lock"
    ruta.write_text(json.dumps({"construidas": [
        {"nombre": "evp-media", "referencia": "evp.invalid/evp-media:0.1.0", "digest": DIGEST_DOCKER,
         "motor": "docker"}]}))
    with pytest.raises(ErrorSeguridad) as e:
        Contenedor(lock=ruta).digest_esperado("evp-media")
    assert e.value.codigo == "IMAGEN_SIN_DIGEST"


def test_apple_inspeccion_fallida(lock, monkeypatch):
    monkeypatch.setattr(mod.subprocess, "run", lambda cmd, **kw: _completado(cmd, 1, "", "no existe"))
    with pytest.raises(ErrorInterno) as e:
        Contenedor(lock=lock).inspeccionar_construida("evp.invalid/x:0.1.0")
    assert e.value.codigo == "IMAGEN_NO_ENCONTRADA"


# --- Cifrado del disco en Windows (desde WSL) ----------------------------------------------------------------------
@pytest.mark.parametrize(("salida", "esperado"), [("1\r\n", True), ("2\r\n", False), ("", False)])
def test_bitlocker_desde_wsl(monkeypatch, salida, esperado):
    vistos = []
    monkeypatch.setattr(entorno.subprocess, "run",
                        lambda cmd, **kw: vistos.append(cmd) or subprocess.CompletedProcess(cmd, 0, salida, ""))
    ok, detalle = entorno._bitlocker_wsl()
    assert ok is esperado and "BitLocker" in detalle
    assert vistos[0][0] == entorno.POWERSHELL_WSL and isinstance(vistos[0], list)


def test_bitlocker_sin_interop_de_windows(monkeypatch):
    def run(cmd, **kw):
        raise FileNotFoundError(cmd[0])

    monkeypatch.setattr(entorno.subprocess, "run", run)
    ok, detalle = entorno._bitlocker_wsl()
    assert ok is False and "a mano" in detalle

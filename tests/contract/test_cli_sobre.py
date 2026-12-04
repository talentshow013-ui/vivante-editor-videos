"""Contrato del sobre JSON y de los códigos de salida de la CLI (contracts/cli.md)."""

import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def evp(*args, env_home=None):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(Path.home())}
    if env_home:
        env["EVP_HOME"] = str(env_home)
    return subprocess.run([sys.executable, "-m", "evp", *args], capture_output=True, text=True,
                          timeout=60, cwd=RAIZ, env=env, check=False)


def sobre(r):
    lineas = [x for x in r.stdout.splitlines() if x.strip()]
    assert len(lineas) == 1, f"se esperaba UN objeto JSON por stdout: {r.stdout!r} {r.stderr!r}"
    d = json.loads(lineas[0])
    assert set(d) == {"ok", "comando", "datos", "advertencias", "errores"}
    return d


def test_sobre_ok(tmp_path):
    r = evp("--json", "cliente", "listar", env_home=tmp_path)
    d = sobre(r)
    assert r.returncode == 0 and d["ok"] is True
    assert d["comando"] == "cliente listar"


def test_control_negativo_subcomando_inexistente(tmp_path):
    r = evp("--json", "no-existe", env_home=tmp_path)
    d = sobre(r)
    assert r.returncode == 1 and d["ok"] is False
    err = d["errores"][0]
    assert err["codigo"] and err["mensaje_es"]


def test_error_de_validacion_sale_con_1(tmp_path):
    r = evp("--json", "proyecto", "estado", "-p", "no-existe/tampoco", env_home=tmp_path)
    d = sobre(r)
    assert r.returncode == 1 and d["errores"][0]["codigo"] == "PROYECTO_NO_EXISTE"


def test_json_tambien_despues_del_subcomando(tmp_path):
    r = evp("cliente", "listar", "--json", env_home=tmp_path)
    assert sobre(r)["ok"] is True

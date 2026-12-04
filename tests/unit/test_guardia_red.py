import ast
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parents[2]
SRC = RAIZ / "src" / "evp"


def _correr(codigo: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-c", textwrap.dedent(codigo)], capture_output=True,
                          text=True, timeout=30, check=False, cwd=RAIZ)


def test_bloquea_conexion_ip_dns_y_urllib():
    r = _correr("""
        import socket, urllib.request
        from evp.seguridad import guardia_red
        guardia_red.activar()
        resultados = []
        for nombre, f in [
            ("connect", lambda: socket.create_connection(("1.1.1.1", 80), timeout=3)),
            ("dns", lambda: socket.getaddrinfo("example.com", 443)),
            ("urllib", lambda: urllib.request.urlopen("https://example.com", timeout=3)),
        ]:
            try:
                f(); resultados.append(nombre + ":PASO")
            except PermissionError:
                resultados.append(nombre + ":BLOQUEADO")
        print(",".join(resultados))
    """)
    assert r.stdout.strip() == "connect:BLOQUEADO,dns:BLOQUEADO,urllib:BLOQUEADO", r.stderr


def test_permite_socket_unix_local():
    r = _correr("""
        import socket
        from evp.seguridad import guardia_red
        guardia_red.activar()
        a, b = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
        a.sendall(b"hola"); assert b.recv(4) == b"hola"; print("unix-ok")
    """)
    assert "unix-ok" in r.stdout, r.stderr


def test_control_negativo_no_se_puede_desactivar():
    r = _correr("""
        import socket, sys
        from evp.seguridad import guardia_red
        guardia_red.activar()
        guardia_red._ACTIVA = False  # intento de desactivar a mano
        try:
            socket.getaddrinfo("example.com", 443); print("PASO")
        except PermissionError:
            print("SIGUE_BLOQUEADO")
    """)
    assert r.stdout.strip() == "SIGUE_BLOQUEADO", r.stderr


def test_control_negativo_sin_guardia_no_hay_bloqueo_por_permiso():
    r = _correr("""
        import socket
        try:
            socket.create_connection(("1.1.1.1", 80), timeout=3).close(); print("CONECTA")
        except PermissionError:
            print("PERMISO")
        except OSError:
            print("SIN_RED")
    """)
    if r.stdout.strip() == "SIN_RED":
        pytest.xfail("el equipo no tiene red: el control negativo no es concluyente")
    assert r.stdout.strip() == "CONECTA"


PROHIBIDOS = {"urllib", "http", "socket", "requests", "httpx", "ftplib", "smtplib", "aiohttp"}
EXCEPCIONES = {SRC / "seguridad" / "guardia_red.py"}


def test_estatico_ningun_modulo_importa_librerias_de_red():
    ofensores = []
    for py in SRC.rglob("*.py"):
        if py in EXCEPCIONES:
            continue
        arbol = ast.parse(py.read_text(encoding="utf-8"))
        for nodo in ast.walk(arbol):
            nombres = []
            if isinstance(nodo, ast.Import):
                nombres = [a.name for a in nodo.names]
            elif isinstance(nodo, ast.ImportFrom) and nodo.module:
                nombres = [nodo.module]
            for n in nombres:
                if n.split(".")[0] in PROHIBIDOS:
                    ofensores.append(f"{py.relative_to(RAIZ)}: {n}")
    assert not ofensores, ofensores

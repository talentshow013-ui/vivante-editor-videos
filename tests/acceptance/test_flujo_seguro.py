"""Aceptación transversal: 0 bytes de red (SC-009) y logs sin datos personales (FR-043, quickstart #15).

Ejecuta el flujo completo (ingesta → transcripción → línea de tiempo → propuesta de la fase 2 → página de
revisión → aprobación → render con room tone y J/L → verificación) en un subproceso y mide con `nettop` el tráfico de ese proceso, sus hijos y las mini VMs de apple/container.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

pytestmark = [pytest.mark.contenedor, pytest.mark.lento]
RAIZ = Path(__file__).resolve().parents[2]
REFERENCIA = RAIZ / "tests" / "fixtures" / "salida" / "voz_es.referencia.json"
PATRON_VIGILADO = re.compile(r"^(python3?[\d.]*|container[\w-]*|com\.apple\.Virtualization[\w.]*)\.(\d+),(\d+),(\d+),")


def _descendientes(raiz: int) -> set[int]:
    r = subprocess.run(["/bin/ps", "-axo", "pid=,ppid="], capture_output=True, text=True, check=False)
    hijos: dict[int, list[int]] = {}
    for linea in r.stdout.splitlines():
        pid, ppid = (int(x) for x in linea.split())
        hijos.setdefault(ppid, []).append(pid)
    salida, pendientes = set(), [raiz]
    while pendientes:
        x = pendientes.pop()
        salida.add(x)
        pendientes += hijos.get(x, [])
    return salida


def _muestras(detener: threading.Event, acumulado: dict) -> None:
    """Solo cuenta los procesos Python de ESTE flujo (descendientes del test) y las mini VMs. Otros programas
    del equipo (otras sesiones, servidores MCP, editores) no son parte de la medición."""
    nuestros: set[int] = set()
    while not detener.is_set():
        nuestros |= _descendientes(os.getpid())
        r = subprocess.run(["/usr/bin/nettop", "-P", "-L", "1", "-J", "bytes_in,bytes_out", "-x"],
                           capture_output=True, text=True, check=False)
        for linea in r.stdout.splitlines():
            m = PATRON_VIGILADO.match(linea)
            if m and m.group(1).startswith("python") and int(m.group(2)) not in nuestros:
                continue
            if m:
                clave = f"{m.group(1)}.{m.group(2)}"
                entrada, salida = int(m.group(3)), int(m.group(4))
                previo = acumulado.setdefault(clave, {"inicial": (entrada, salida), "ultimo": (entrada, salida)})
                previo["ultimo"] = (entrada, salida)
        time.sleep(0.5)


def _evp(home, *args):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(Path.home()), "EVP_HOME": str(home)}
    r = subprocess.run([sys.executable, "-m", "evp", "--json", *args], capture_output=True, text=True,
                       cwd=RAIZ, env=env, timeout=3600, check=False)
    sobre = json.loads(r.stdout.strip().splitlines()[-1])
    assert sobre["ok"], sobre["errores"]
    return sobre["datos"]


def test_flujo_completo_cero_red_y_logs_sin_datos_personales(tmp_path):
    if not Path("/usr/bin/nettop").exists():
        pytest.skip("nettop no disponible")
    home = tmp_path / "EditorVideosPro"
    home.mkdir()
    (home / "modelos").symlink_to(Path.home() / "EditorVideosPro" / "modelos", target_is_directory=True)
    drive = tmp_path / "Drive" / "Casas del Sol"
    (drive / "01-brutos").mkdir(parents=True)
    shutil.copy(RAIZ / "tests" / "fixtures" / "salida" / "voz_es.mp4", drive / "01-brutos" / "toma.mp4")
    _evp(home, "cliente", "crear", "--nombre", "Casas del Sol", "--nicho", "inmobiliario", "--carpeta", str(drive))
    _evp(home, "proyecto", "crear", "-c", "casas-del-sol", "--nombre", "Tour")
    ref = "casas-del-sol/tour"

    acumulado: dict = {}
    detener = threading.Event()
    hilo = threading.Thread(target=_muestras, args=(detener, acumulado), daemon=True)
    hilo.start()
    time.sleep(1.5)
    # Control positivo: un proceso auxiliar (sin guardia) abre una conexión real y la mantiene 3 s.
    auxiliar = subprocess.Popen([sys.executable, "-c", (
        "import socket, time\n"
        "try:\n"
        "    s = socket.create_connection(('example.com', 80), timeout=5)\n"
        "    s.sendall(b'GET / HTTP/1.0\\r\\nHost: example.com\\r\\n\\r\\n'); s.recv(2048); time.sleep(3)\n"
        "except OSError:\n"
        "    pass\n")])
    try:
        medio = _evp(home, "ingesta", "importar", "-p", ref, str(drive / "01-brutos" / "toma.mp4"))["medios"][0]
        _evp(home, "transcribir", "-p", ref, "--medio", medio["id"])
        _evp(home, "lt", "crear", "-p", ref, "--medios", medio["id"])
        cands = _evp(home, "candidatos", "listar", "-p", ref, "--tipo", "muletilla")["candidatos"]
        for c in cands[:1]:
            corte = _evp(home, "lt", "corte", "proponer", "-p", ref, "--desde-candidato", c["id"])["corte"]
            _evp(home, "lt", "corte", "aprobar", "-p", ref, "--corte", corte["id"])
        prop = _evp(home, "editar", "proponer", "-p", ref, "--estilo", "youtube")["propuesta"]
        _evp(home, "revision", "crear", "-p", ref)
        _evp(home, "editar", "aprobar", "-p", ref, "--propuesta", prop["id"], "--todos")
        render = _evp(home, "render", "-p", ref, "--modo", "master")
    finally:
        auxiliar.wait(timeout=30)
        time.sleep(1.5)
        detener.set()
        hilo.join(timeout=10)

    assert render["verificacion"] == "entregable", render["resumen_es"]
    control = next((v for k, v in acumulado.items() if k.endswith(f".{auxiliar.pid}")), None)
    if control is None:
        pytest.xfail("el control positivo no pudo conectarse (¿equipo sin internet?): medición no concluyente")
    assert control["ultimo"] != (0, 0), "el monitor no vio el tráfico del control positivo"
    acumulado = {k: v for k, v in acumulado.items() if not k.endswith(f".{auxiliar.pid}")}
    trafico = {k: (v["ultimo"][0] - v["inicial"][0], v["ultimo"][1] - v["inicial"][1]) for k, v in acumulado.items()}
    con_red = {k: v for k, v in trafico.items() if v != (0, 0)}
    assert not con_red, f"tráfico de red detectado durante el flujo: {con_red}"

    textos = json.loads(REFERENCIA.read_text(encoding="utf-8"))["frases"]
    palabras = {w.strip("¿?¡!.,…").lower() for f in textos for w in f["texto"].split()}
    palabras = {w for w in palabras if len(w) >= 5}
    logs = "\n".join(p.read_text(encoding="utf-8") for p in home.rglob("logs/*.jsonl")).lower()
    decisiones = list(home.rglob("decisiones-*.json"))  # la página no deja texto fuera de la carpeta del proyecto
    assert not decisiones
    assert logs, "debe haber logs técnicos"
    filtradas = sorted(w for w in palabras if w in logs)
    assert not filtradas, f"palabras de la transcripción en los logs: {filtradas}"

"""US1 / SC-001: el estado de un proyecto se recupera idéntico en un proceso nuevo."""

import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def evp(home, *args):
    env = {"PATH": "/usr/bin:/bin:/usr/local/bin", "HOME": str(Path.home()), "EVP_HOME": str(home)}
    r = subprocess.run([sys.executable, "-m", "evp", "--json", *args], capture_output=True, text=True,
                       timeout=60, cwd=RAIZ, env=env, check=False)
    d = json.loads(r.stdout.strip().splitlines()[-1])
    assert d["ok"], d["errores"]
    return d["datos"]


def test_reanudar_en_proceso_nuevo_y_aislamiento(tmp_path):
    home = tmp_path / "EditorVideosPro"
    drive_a = tmp_path / "Drive" / "Clínica Aurora"
    drive_b = tmp_path / "Drive" / "Casas del Sol"
    drive_a.mkdir(parents=True)
    drive_b.mkdir(parents=True)
    evp(home, "cliente", "crear", "--nombre", "Clínica Aurora", "--nicho", "clinica_estetica",
        "--carpeta", str(drive_a))
    evp(home, "cliente", "crear", "--nombre", "Casas del Sol", "--nicho", "inmobiliario",
        "--carpeta", str(drive_b))
    perfil = tmp_path / "perfil.json"
    perfil.write_text(json.dumps({
        "colores": [{"nombre": "Rosa", "hex": "#E8B4B8"}],
        "tipografias": [{"familia": "Inter", "rol": "texto", "licencia": "OFL"}],
        "personalidad_motion": "clinico_sereno", "formatos": ["9:16"]}), encoding="utf-8")
    evp(home, "perfil", "guardar", "-c", "clinica-aurora", "--archivo", str(perfil))
    vence = (date.today() + timedelta(days=90)).isoformat()
    evp(home, "proyecto", "crear", "-c", "clinica-aurora", "--nombre", "Lanzamiento Botox",
        "--consentimiento-id", "CONS-1", "--titular", "PAC-001", "--alcance", "redes", "--vence", vence)
    evp(home, "proyecto", "crear", "-c", "casas-del-sol", "--nombre", "Casa El Poblado")

    antes = evp(home, "proyecto", "estado", "-p", "clinica-aurora/lanzamiento-botox")
    despues = evp(home, "proyecto", "estado", "-p", "clinica-aurora/lanzamiento-botox")  # proceso nuevo
    assert antes == despues

    for sub in ["01-brutos", "02-referencias", "03-marca", "04-entregas"]:
        assert (drive_a / sub).is_dir()

    carpeta_a = home / "clientes" / "clinica-aurora"
    carpeta_b = home / "clientes" / "casas-del-sol"
    rutas_b = {p.resolve() for p in carpeta_b.rglob("*")}
    assert not any(str(p).startswith(str(carpeta_a.resolve())) for p in rutas_b)

import shutil
import stat
from pathlib import Path

import pytest

from evp import entorno

ESPERADOS = {"container_activo", "imagenes_digest", "contenedor_sin_red", "modelos_sha256",
             "modelos_solo_lectura", "filevault", "guardia_red", "constructor_apagado", "recursos_sha256"}


@pytest.mark.contenedor
def test_verificar_entorno_real():
    from evp.seguridad import guardia_red

    guardia_red.activar()
    r = entorno.verificar()
    ids = {c["id"] for c in r["chequeos"]}
    assert ids == ESPERADOS
    res = {c["id"]: c["resultado"] for c in r["chequeos"]}
    assert res["contenedor_sin_red"] == "pasa", r["chequeos"]
    assert r["listo"] is True, r["chequeos"]


def test_control_negativo_modelo_alterado(tmp_path, monkeypatch):
    real = Path.home() / "EditorVideosPro" / "modelos" / "silero-vad" / "ggml-silero-v5.1.2.bin"
    if not real.exists():
        pytest.skip("modelos no descargados")
    home = tmp_path / "EditorVideosPro"
    dst = home / "modelos" / "silero-vad"
    dst.mkdir(parents=True)
    copia = dst / real.name
    shutil.copyfile(real, copia)
    with copia.open("r+b") as f:
        f.seek(1000)
        b = f.read(1)
        f.seek(1000)
        f.write(bytes([b[0] ^ 0xFF]))
    copia.chmod(stat.S_IRUSR)
    monkeypatch.setenv("EVP_HOME", str(home))
    res = {(m["modelo"], m["archivo"]): m for m in entorno._descargar_mod().verificar_todo()}
    assert res[("silero-vad", real.name)]["ok"] is False

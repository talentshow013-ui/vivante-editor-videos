import os
import types

import pytest

from evp.ingesta import drive


def test_archivo_local_estable_disponible(tmp_path):
    f = tmp_path / "toma.mov"
    f.write_bytes(b"x" * 100)
    ok, msg = drive.disponible(f, espera_s=0.2)
    assert ok is True and msg == ""


def test_control_negativo_dataless_no_disponible(tmp_path, monkeypatch):
    f = tmp_path / "toma.mov"
    f.write_bytes(b"x")
    real = os.stat(f)

    def falso_stat(p, *a, **k):
        return types.SimpleNamespace(st_size=real.st_size, st_mtime=real.st_mtime,
                                     st_flags=drive.SF_DATALESS, st_mode=real.st_mode)

    monkeypatch.setattr(drive.os, "stat", falso_stat)
    ok, msg = drive.disponible(f, espera_s=0.1)
    assert ok is False
    assert "Disponible sin conexión" in msg


def test_control_negativo_archivo_cambiando(tmp_path, monkeypatch):
    f = tmp_path / "toma.mov"
    f.write_bytes(b"x")
    tamanos = iter([10, 20])
    real = os.stat(f)

    def falso_stat(p, *a, **k):
        return types.SimpleNamespace(st_size=next(tamanos), st_mtime=real.st_mtime, st_flags=0,
                                     st_mode=real.st_mode)

    monkeypatch.setattr(drive.os, "stat", falso_stat)
    ok, msg = drive.disponible(f, espera_s=0.05)
    assert ok is False and "sincroniz" in msg


@pytest.mark.parametrize("nombre", ["toma.mov.tmp", "~$toma.mov", ".toma.mov.icloud", "toma.mov.partial",
                                    ".DS_Store", "toma.mov.drivedownload"])
def test_nombres_temporales_se_ignoran(nombre):
    assert drive.es_temporal(nombre) is True


def test_control_negativo_nombre_normal_no_es_temporal():
    assert drive.es_temporal("Grabación consultorio 2.MOV") is False

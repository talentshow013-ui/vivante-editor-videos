import json
import multiprocessing as mp
import time

import pytest

from evp.proyecto import almacen


def test_escritura_atomica_y_lectura_utf8(tmp_path):
    ruta = tmp_path / "estado.json"
    datos = {"nombre": "Clínica Aurora", "ñ": "piña", "signos": "¿sí? ¡listo!"}
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, datos)
    assert almacen.leer_json(ruta) == datos
    assert "Clínica Aurora" in ruta.read_text(encoding="utf-8")


def test_fallo_a_mitad_deja_intacto_el_anterior(tmp_path, monkeypatch):
    ruta = tmp_path / "estado.json"
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, {"version": 1})

    def explota(*_a, **_k):
        raise OSError("disco lleno simulado")

    monkeypatch.setattr(almacen.os, "replace", explota)
    with almacen.bloqueo(ruta), pytest.raises(OSError):
        almacen.escribir_json_atomico(ruta, {"version": 2})
    assert json.loads(ruta.read_text(encoding="utf-8")) == {"version": 1}
    assert not list(tmp_path.glob(".estado.json.*.tmp"))


def test_control_negativo_escribir_sin_bloqueo_falla(tmp_path):
    with pytest.raises(RuntimeError):
        almacen.escribir_json_atomico(tmp_path / "x.json", {"a": 1})


def _mantener_bloqueo(ruta, segundos):
    with almacen.bloqueo(ruta):
        time.sleep(segundos)


def test_segundo_escritor_espera_y_expira(tmp_path):
    ruta = tmp_path / "estado.json"
    p = mp.get_context("spawn").Process(target=_mantener_bloqueo, args=(ruta, 2.0))
    p.start()
    time.sleep(0.8)
    try:
        with pytest.raises(TimeoutError), almacen.bloqueo(ruta, timeout_s=0.5):
            pass
    finally:
        p.join()


def test_sha256_canonico_estable():
    a = {"b": 1, "a": "ñ"}
    b = {"a": "ñ", "b": 1}
    assert almacen.sha256_de_json(a) == almacen.sha256_de_json(b)
    assert almacen.sha256_de_json(a) != almacen.sha256_de_json({"a": "n", "b": 1})

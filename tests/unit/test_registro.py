import json

import pytest

from evp.seguridad import registro


def test_registra_solo_claves_permitidas(tmp_path):
    log = registro.Registro(tmp_path / "logs" / "evp.jsonl")
    log.evento("ingesta_completa", medio_id="a" * 64, duracion_s=12.5, cantidad=3)
    linea = json.loads((tmp_path / "logs" / "evp.jsonl").read_text(encoding="utf-8").strip())
    assert linea["evento"] == "ingesta_completa"
    assert linea["cantidad"] == 3
    assert "fecha" in linea


@pytest.mark.parametrize("clave", ["texto", "transcripcion", "nombre_paciente", "ruta", "palabras"])
def test_control_negativo_rechaza_claves_fuera_de_lista(tmp_path, clave):
    log = registro.Registro(tmp_path / "evp.jsonl")
    with pytest.raises(ValueError):
        log.evento("x", **{clave: "este producto es el mejor"})


def test_control_negativo_rechaza_texto_largo(tmp_path):
    log = registro.Registro(tmp_path / "evp.jsonl")
    with pytest.raises(ValueError):
        log.evento("x", codigo="A" * 65)


def test_control_negativo_rechaza_evento_con_espacios(tmp_path):
    log = registro.Registro(tmp_path / "evp.jsonl")
    with pytest.raises(ValueError):
        log.evento("esto es una frase de transcripción")

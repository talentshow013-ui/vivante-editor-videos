"""US3 con contenedores reales sobre voz sintética en español (quickstart #7–#8)."""

import json
import unicodedata
from pathlib import Path

import pytest

from evp.ingesta import importar
from evp.proyecto import clientes, proyecto
from evp.seguridad import guardia_red
from evp.transcripcion import transcribir

pytestmark = pytest.mark.contenedor
RAIZ = Path(__file__).resolve().parents[2]


@pytest.fixture
def ref_voz(evp_home_temporal, carpeta_drive_falsa, copiar_fixture):
    c = clientes.crear_cliente("Casas del Sol", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Voz prueba")
    medio = importar(p.ref, [copiar_fixture("voz_es.mp4")], espera_drive_s=0)["medios"][0]
    return p.ref, medio["id"]


def test_transcripcion_completa(ref_voz):
    guardia_red.activar()
    ref, mid = ref_voz
    tr = transcribir(ref, mid)["transcripciones"][0]
    ps = tr["palabras"]
    assert len(ps) > 30
    for p in ps:
        assert p["inicio_s"] < p["fin_s"]
        assert unicodedata.normalize("NFC", p["texto"]) == p["texto"]
        assert 0 <= p["confianza"] <= 1
    ref_json = json.loads((RAIZ / "tests" / "fixtures" / "salida" / "voz_es.referencia.json")
                          .read_text(encoding="utf-8"))
    # Indicador SC-004: bordes de frase (inicio de su primera palabra y fin de la última) a < 100 ms.
    aciertos, total = 0, 0
    for f in ref_json["frases"]:
        dentro = [p for p in ps if p["inicio_s"] >= f["inicio_s"] - 0.3 and p["fin_s"] <= f["fin_s"] + 0.3]
        if not dentro:
            continue
        total += 2
        aciertos += abs(dentro[0]["inicio_s"] - f["inicio_s"]) < 0.1
        aciertos += abs(dentro[-1]["fin_s"] - f["fin_s"]) < 0.1
    assert total >= 12 and aciertos / total >= 0.9, (aciertos, total)
    cands = tr["candidatos"]
    tipos = {c["tipo"] for c in cands}
    assert "muletilla" in tipos and ("retoma" in tipos or "falso_arranque" in tipos)
    marcadas = {p["id"] for c in cands if c["tipo"] == "muletilla" for p in ps if p["id"] in c["palabras"]}
    primera = ps[0]
    assert primera["texto"].lower().startswith("este") and primera["id"] not in marcadas
    assert all(c["estado"] == "pendiente" for c in cands)
    assert not (proyecto.carpeta(ref) / "linea-de-tiempo.json").exists()

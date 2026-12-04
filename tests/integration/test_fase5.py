"""Fase 5 con contenedores reales: estilo aprendido de una referencia con cortes conocidos (SC-502) y página del
storyboard con miniaturas reales (sin red)."""

import json
import re
import shutil
from pathlib import Path

import numpy as np
import pytest

from evp import edicion
from evp import linea_tiempo as lt_ops
from evp.direccion import brief, puertas, referencias, storyboard
from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.proyecto import clientes, proyecto

pytestmark = pytest.mark.contenedor
SALIDA = Path(__file__).resolve().parents[1] / "fixtures" / "salida"


@pytest.fixture(scope="module")
def fase5(tmp_path_factory):
    if not (SALIDA / "referencia_cortes.mp4").exists():
        pytest.skip("falta el fixture: uv run python tests/fixtures/generar.py --solo fase5")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase5")
    home = base / "EditorVideosPro"
    home.mkdir()
    (home / "modelos").symlink_to(Path.home() / "EditorVideosPro" / "modelos", target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Clínica Referente"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Clínica Referente", "clinica_estetica", drive)
    shutil.copy2(SALIDA / "referencia_cortes.mp4", drive / "02-referencias" / "reel_de_la_marca.mp4")
    yield {"cliente": c.id, "drive": drive, "base": base}
    mp.undo()


def test_referencia_con_cortes_conocidos(fase5):
    verdad = json.loads((SALIDA / "referencia_cortes.json").read_text(encoding="utf-8"))
    original = fase5["drive"] / "02-referencias" / "reel_de_la_marca.mp4"
    antes = original.read_bytes()
    r = referencias.analizar(fase5["cliente"], espera_drive_s=0)
    assert original.read_bytes() == antes                                   # el original no se toca
    v = next(iter(referencias.cargar(fase5["cliente"])["videos"].values()))
    esperados, detectados = np.array(verdad["cortes_s"]), np.array(v["cortes_s"])
    assert abs(len(detectados) - len(esperados)) <= 1                       # SC-502: cortes ±1
    cerca = sum(1 for t in esperados if np.min(np.abs(detectados - t)) <= 1.5 / verdad["fps"])
    assert cerca >= len(esperados) - 1
    asl = sum(verdad["planos_s"]) / len(verdad["planos_s"])
    assert v["asl_s"] == pytest.approx(asl, rel=0.10)                        # SC-502: ASL ±10 %
    assert v["formato"] == "9:16" and v["estilo_sugerido"] == "redes" and v["loudness_lufs"] is not None
    assert r["resumen"]["estilo_sugerido"] == "redes"
    # caché por huella: la segunda vez no se vuelve a analizar
    assert referencias.analizar(fase5["cliente"], espera_drive_s=0)["analizados"][0]["asl_s"] == v["asl_s"]
    assert next(iter(referencias.cargar(fase5["cliente"])["videos"].values()))["analizado"] == v["analizado"]


def test_control_negativo_referencia_fuera_de_la_carpeta_del_cliente(fase5):
    afuera = fase5["base"] / "otra_carpeta" / "ref.mp4"
    afuera.parent.mkdir()
    shutil.copy2(SALIDA / "referencia_cortes.mp4", afuera)
    with pytest.raises(ErrorValidacion) as e:
        referencias.analizar(fase5["cliente"], [afuera], espera_drive_s=0)
    assert e.value.codigo == "REFERENCIA_FUERA_DE_LA_CARPETA"


def test_la_propuesta_usa_el_estilo_de_la_marca(fase5):
    p = proyecto.crear_proyecto(fase5["cliente"], "Estilo", consentimiento={"id": "C-5", "titular": "PAC-5",
                                                                           "alcance": "redes", "vence": "2099-01-01"})
    estilo, motivo = edicion._estilo_por_defecto(p.ref)
    assert estilo == "redes" and "referencia" in motivo


def test_pagina_del_storyboard_con_miniatura_real_y_sin_red(fase5):
    p = proyecto.crear_proyecto(fase5["cliente"], "Storyboard", consentimiento={
        "id": "C-6", "titular": "PAC-6", "alcance": "redes", "vence": "2099-01-01"})
    ruta = Path(shutil.copy2(SALIDA / "voz_es.mp4", fase5["drive"] / "01-brutos" / "toma.mp4"))
    medio = importar(p.ref, [ruta], espera_drive_s=0)["medios"][0]["id"]
    lt_ops.crear(p.ref, [medio])
    confirmado = lambda v: {"valor": v, "estado": "confirmado"}  # noqa: E731
    brief.guardar(p.ref, {"campos": {
        "objetivo": confirmado("Valoraciones del tratamiento facial"), "nicho": confirmado("clinica_estetica"),
        "plataformas": confirmado(["reels"]), "formatos": confirmado(["9:16"]), "duracion_s": confirmado(20),
        "publico": confirmado("Adultos"), "mensaje_clave": confirmado("Piel sana"), "cta": confirmado("Agenda"),
        "beats": confirmado([{"inicio_s": 0, "fin_s": 3, "nombre": "gancho"},
                             {"inicio_s": 3, "fin_s": 20, "nombre": "prueba"}])}})
    puertas.aprobar(p.ref, "brief", "sí, aprobado")
    sb = storyboard.esqueleto(p.ref)["storyboard"]
    sb["bloques"][0].update(imagen="Plano medio de la doctora", toma={"medio_id": medio, "tiempo_s": 1.0},
                            audio="Voz: «este producto…»")
    storyboard.guardar(p.ref, sb)
    html = Path(storyboard.pagina(p.ref)["pagina"]).read_text(encoding="utf-8")
    assert html.count("data:image/jpeg;base64,") == 1 and "<script" not in html
    assert not re.search(r"(src|href)\s*=\s*[\"']?(https?:|file:|/)", html)
    assert not (proyecto.carpeta(p.ref) / "direccion" / ".miniaturas").exists()   # no deja temporales

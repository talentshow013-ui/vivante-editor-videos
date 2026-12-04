"""Fase 8 con contenedores reales: versiones por plataforma desde el máster verificado (copia exacta, WhatsApp ≤ 16 MB,
formato equivocado), exportación a editores sobre un render real y entrega a Drive con las versiones."""

import json
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from evp import linea_tiempo as lt_ops
from evp.entrega import nle, plataformas
from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, proyecto
from evp.qa import legal, revisor
from evp.render import ejecutar
from evp.verificacion import informe

pytestmark = pytest.mark.contenedor
SALIDA = Path(__file__).resolve().parents[1] / "fixtures" / "salida"


@pytest.fixture(scope="module")
def fase8(tmp_path_factory):
    if not (SALIDA / "voz_es.mp4").exists():
        pytest.skip("falta voz_es.mp4: uv run python tests/fixtures/generar.py --solo voz")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase8")
    home = base / "EditorVideosPro"
    home.mkdir()
    (home / "modelos").symlink_to(Path.home() / "EditorVideosPro" / "modelos", target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Marca Entrega"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Marca Entrega", "cine_marca", drive)
    p = proyecto.crear_proyecto(c.id, "Lanzamiento")
    ruta = Path(shutil.copy2(SALIDA / "voz_es.mp4", drive / "01-brutos" / "toma.mp4"))
    medio = importar(p.ref, [ruta], espera_drive_s=0)["medios"][0]["id"]
    lt_ops.crear(p.ref, [medio])
    r = ejecutar.render(p.ref, "master")
    veredicto = base / "veredicto.json"
    veredicto.write_text(json.dumps({"tipo": "evp_veredicto_revisor", "render_id": r["id"], "veredicto": "aprobar",
                                     "modalidad": "hoja de contactos y tiras", "hallazgos": [],
                                     "resumen": "Sin problemas."}), encoding="utf-8")
    revisor.registrar(p.ref, r["id"], veredicto)
    informe.verificar(p.ref, r["id"])
    yield {"ref": p.ref, "render": r["id"], "drive": drive}
    mp.undo()


def test_sin_puertas_no_se_exporta(fase8):
    with pytest.raises(ErrorValidacion) as e:
        plataformas.exportar(fase8["ref"], fase8["render"], ["youtube"])
    assert e.value.codigo == "PUERTAS_PENDIENTES"


def test_versiones_por_plataforma(fase8, aprobar_puertas):
    ref, rid = fase8["ref"], fase8["render"]
    aprobar_puertas(ref, rid)
    r = plataformas.exportar(ref, rid, ["youtube", "whatsapp"])
    yt, wa = r["exportes"]["youtube"], r["exportes"]["whatsapp"]
    assert yt["metodo"] == "copia" and wa["metodo"] == "recodificado"
    assert wa["bytes"] <= 16 * 1024 * 1024                                            # SC-801
    carpeta = proyecto.carpeta(ref) / "renders" / rid
    assert (carpeta / yt["archivo"]).exists() and (carpeta / wa["archivo"]).exists()
    with pytest.raises(ErrorValidacion) as e:                                         # control negativo: 9:16
        plataformas.exportar(ref, rid, ["reels"])
    assert e.value.codigo == "RENDER_DE_OTRO_FORMATO"


def test_exportar_a_editores_sobre_el_render_real(fase8):
    r = nle.exportar(fase8["ref"], fase8["render"])
    archivos = {k: Path(v) for k, v in r["archivos"].items()}
    assert {"otio", "fcpxml", "edl"} <= set(archivos)
    otio = json.loads(archivos["otio"].read_text(encoding="utf-8"))
    assert otio["OTIO_SCHEMA"] == "Timeline.1"
    raiz = ET.fromstring(archivos["fcpxml"].read_bytes())
    ruta = Path(raiz.find(".//media-rep").get("src").removeprefix("file://"))
    assert ruta.name in ("toma.mp4", "copia_trabajo.mov")
    assert archivos["edl"].read_text(encoding="utf-8").count("  AX  ") >= 1


def test_entregar_con_versiones(fase8):
    ref, rid = fase8["ref"], fase8["render"]
    for item in ("sin_pantallas_ni_documentos",):
        legal.confirmar(ref, item, "revisado por el usuario", False, versiones.actual(ref))
    with pytest.raises(ErrorValidacion) as e:
        informe.entregar(ref, rid, confirmo=True, plataformas=["tiktok"])
    assert e.value.codigo == "EXPORTE_FALTANTE"
    d = informe.entregar(ref, rid, confirmo=True, plataformas=["youtube", "whatsapp"])
    assert Path(d["destino"]).exists()
    assert set(d["plataformas"]) == {"youtube", "whatsapp"}
    assert all(Path(x).exists() and "04-entregas" in x for x in d["plataformas"].values())

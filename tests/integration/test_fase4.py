"""Fase 4 con contenedores reales: privacidad (caras detectadas en evp-vision y difuminadas) y texto detrás de la
persona (silueta MODNet), medidos en píxeles del archivo final. Caras 100 % dibujadas (ninguna persona real)."""

import shutil
from pathlib import Path

import numpy as np
import pytest

from evp import config
from evp import linea_tiempo as lt_ops
from evp.edicion import graficos as graf_lt
from evp.ingesta import importar
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, proyecto
from evp.qa import privacidad
from evp.render import ejecutar
from evp.seguridad.contenedor import por_defecto
from evp.verificacion import informe

pytestmark = pytest.mark.contenedor
SALIDA = Path(__file__).resolve().parents[1] / "fixtures" / "salida"
TITULAR, TERCERO = (200, 160), (470, 150)   # centros en el cuadro de 640×360 del fixture


@pytest.fixture(scope="module")
def fase4(tmp_path_factory):
    if not (SALIDA / "caras_sinteticas.mp4").exists():
        pytest.skip("falta el fixture: uv run python tests/fixtures/generar.py --solo fase4")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase4")
    home = base / "EditorVideosPro"
    home.mkdir()
    for nombre in ("modelos", "recursos"):
        (home / nombre).symlink_to(Path.home() / "EditorVideosPro" / nombre, target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Clínica Privada"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Clínica Privada", "clinica_medica", drive)
    p = proyecto.crear_proyecto(c.id, "Consultorio", consentimiento={"id": "C-4", "titular": "PAC-4", "alcance": "redes",
                                                                    "vence": "2099-01-01"})
    ruta = Path(shutil.copy2(SALIDA / "caras_sinteticas.mp4", drive / "01-brutos" / "caras.mp4"))
    medio = importar(p.ref, [ruta], espera_drive_s=0)["medios"][0]["id"]
    lt_ops.crear(p.ref, [medio])
    yield {"ref": p.ref, "medio": medio}
    mp.undo()


def cuadro(ruta: Path, t: float, ancho=640, alto=360) -> np.ndarray:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f"/salida/{ruta.name}", "-frames:v", "1",
        "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-f", "rawvideo", "-pix_fmt", "rgb24", "/salida/c.rgb"],
        montajes=[], salida_rw=ruta.parent)
    assert r.codigo == 0
    x = np.frombuffer((ruta.parent / "c.rgb").read_bytes(), dtype=np.uint8).reshape(alto, ancho, 3).astype(np.float64)
    (ruta.parent / "c.rgb").unlink()
    return x


def detalle(x: np.ndarray, centro, r=30) -> float:
    cx, cy = centro
    zona = x[cy - r:cy + r, cx - r:cx + r].mean(axis=2)
    return float(np.abs(np.diff(zona, axis=0)).mean() + np.abs(np.diff(zona, axis=1)).mean())


def test_privacidad_detecta_propone_titular_y_exige_decidir(fase4):
    ref, medio = fase4["ref"], fase4["medio"]
    lt = versiones.actual(ref)
    assert privacidad.estado(ref, lt)["sin_detectar"]  # control negativo: sin detección, no pasa
    d = privacidad.detectar(ref, medio)
    assert len(d["pistas"]) == 2
    tit = next(p for p in d["pistas"] if p["id"] == d["principal"])
    ter = next(p for p in d["pistas"] if p["id"] != d["principal"])
    assert tit["area_media"] > ter["area_media"]
    assert len(tit["muestras"]) >= 0.95 * d["muestras"] and len(ter["muestras"]) >= 0.95 * d["muestras"]
    assert privacidad.estado(ref, versiones.actual(ref))["sin_decidir"] == [f"{medio[:12]}:{ter['id']}"]
    fase4["tercero"] = ter["id"]


def test_la_cara_del_tercero_queda_ilegible_y_la_del_titular_intacta(fase4):
    ref = fase4["ref"]
    antes = ejecutar.render(ref, "master")
    x_antes = cuadro(Path(antes["ruta"]), 3.0)
    privacidad.decidir(ref, [f"{fase4['medio'][:12]}:{fase4['tercero']}"], "difuminar")
    despues = ejecutar.render(ref, "master")
    x_despues = cuadro(Path(despues["ruta"]), 3.0)
    tercero = (TERCERO[0] + int(30 * np.sin(75 / 20)), TERCERO[1])
    assert detalle(x_despues, tercero) < 0.2 * detalle(x_antes, tercero)          # SC-403: −80 % de detalle
    assert abs(detalle(x_despues, TITULAR) - detalle(x_antes, TITULAR)) < 0.1 * detalle(x_antes, TITULAR)
    v = informe.verificar(ref, despues["id"])
    assert next(c for c in v["chequeos"] if c["id"] == "privacidad_caras")["resultado"] == "pasa"
    fase4["base"] = Path(despues["ruta"])


def test_texto_detras_de_la_persona(fase4):
    ref = fase4["ref"]
    graf_lt.agregar(ref, "titulo", ["Tu piel,", "en manos expertas"], tiempo_origen=0.5, motivo="Título de apertura",
                    detras_de_persona=True)
    r = ejecutar.render(ref, "master")
    assert r["detras_de_persona"] and r["graficos"]["capas"] == ["detras"]
    t = 3.0
    con = cuadro(Path(r["ruta"]), t)
    sin = cuadro(fase4["base"], t)
    cx, cy = TITULAR
    cara = np.abs(con - sin)[cy - 35:cy + 35, cx - 30:cx + 30].mean(axis=2)
    assert (cara > 25).mean() <= 0.02           # SC-404: el título no pasa por encima de la persona
    izquierda = np.abs(con - sin)[120:260, 34:110].mean(axis=2)
    assert (izquierda > 25).mean() > 0.02        # y sí se ve fuera de la silueta

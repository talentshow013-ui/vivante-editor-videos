"""Fase 7 con contenedores reales: explicativo desde cero con voz local en español latino (evp-voz, sin red), lienzo
de marca, transcripción, render verificado y lo sintético declarado. Lento: la voz corre en CPU."""

import hashlib
import json
from pathlib import Path

import pytest

from evp.audio import wav
from evp.edicion import graficos as graf_lt
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, perfil, proyecto
from evp.qa import legal
from evp.render import ejecutar
from evp.verificacion import informe
from evp.voz import explicativo, generar

pytestmark = [pytest.mark.contenedor, pytest.mark.lento]
GUION = "Tu piel merece un cuidado con criterio médico. La valoración completa cuesta $180.000."


@pytest.fixture(scope="module")
def fase7(tmp_path_factory):
    modelos = Path.home() / "EditorVideosPro" / "modelos"
    if not (modelos / "chatterbox-es-latam" / "t3_es_mx_latam.safetensors").exists():
        pytest.skip("faltan los modelos de voz: uv run evp modelos descargar --confirmo")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase7")
    home = base / "EditorVideosPro"
    home.mkdir()
    for nombre in ("modelos", "recursos"):
        (home / nombre).symlink_to(Path.home() / "EditorVideosPro" / nombre, target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Marca Narrada"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Marca Narrada", "cine_marca", drive)
    perfil.guardar_perfil(c.id, {"colores": [{"nombre": "Verde marca", "hex": "#2F7D5B"}],
                                 "tipografias": [{"familia": "Inter", "rol": "texto", "licencia": "OFL"}],
                                 "personalidad_motion": "social_premium", "formatos": ["16:9"]})
    p = proyecto.crear_proyecto(c.id, "Explicativo")
    yield {"ref": p.ref, "cliente": c.id}
    mp.undo()


def test_explicativo_desde_cero(fase7):
    ref = fase7["ref"]
    r = explicativo.explicativo(ref, GUION, estilo="natural", semilla=7)
    assert r["resolucion"] == "1920x1080" and r["frases"] == 2
    assert r["wer"] <= 0.15, r                                                         # SC-704: se entiende
    p = proyecto.cargar(ref)
    medio = next(m for m in p.medios if m.id == r["medio"])
    assert medio.sintetico["tipo"] == "voz+lienzo" and "Perth" in medio.sintetico["voz"]["marca_de_agua"]
    carpeta = next(Path(proyecto.carpeta(ref) / "generados").glob("voz-*"))
    datos = json.loads((carpeta / "voz.json").read_text(encoding="utf-8"))
    assert all(f["marca_agua"] >= generar.MARCA_MINIMA for f in datos["frases"])     # FR-702
    info = wav.leer_info(carpeta / "narracion.wav")
    assert info.frecuencia == 48000 and info.bits == 24
    assert "un millón" not in datos["frases"][1]["texto"] and "ciento ochenta mil pesos" in datos["frases"][1]["texto"]
    fase7["narracion"] = carpeta / "narracion.wav"


def test_misma_semilla_mismo_audio(fase7, tmp_path):
    """SC-702: se regenera en OTRA carpeta del mismo proyecto (sin caché) y el audio es idéntico."""
    ref = fase7["ref"]
    a = hashlib.sha256(fase7["narracion"].read_bytes()).hexdigest()
    shutil_carpeta = fase7["narracion"].parent
    respaldo = tmp_path / "respaldo"
    shutil_carpeta.rename(respaldo)                 # fuera de «generados»: obliga a generar de nuevo
    try:
        v = generar.generar(ref, GUION, estilo="natural", semilla=7)
        assert not v["reutilizada"]
        assert hashlib.sha256(Path(v["ruta"]).read_bytes()).hexdigest() == a
    finally:
        if not shutil_carpeta.exists():
            respaldo.rename(shutil_carpeta)


def test_render_verificado_y_sintetico_declarado(fase7):
    ref = fase7["ref"]
    graf_lt.subtitulos(ref, True)
    graf_lt.agregar(ref, "titulo", ["Tu piel,", "con criterio"], tiempo_origen=0.6, motivo="Título de apertura")
    r = ejecutar.render(ref, "master")
    v = informe.verificar(ref, r["id"])
    assert v["veredicto"] == "entregable", v["motivos"]                                # SC-703
    lg = legal.para_proyecto(ref, versiones.actual(ref).version)
    item = next(i for i in lg["items"] if i["id"] == "contenido_sintetico_declarado")
    assert item["resultado"] == "pendiente"                                            # FR-707

"""Fase 2 de punta a punta con contenedores reales: propuesta → revisión → aprobación del usuario → render con
room tone y J/L → música con licencia → B-roll. Material 100 % sintético (tests/fixtures/generar.py --solo fase2)."""

import json
import re
import shutil
from pathlib import Path

import numpy as np
import pytest

from evp import config, edicion
from evp import linea_tiempo as lt_ops
from evp.edicion import broll, revision
from evp.edicion import graficos as graf_lt
from evp.edicion import musica as musica_lt
from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, licencias, proyecto
from evp.qa import privacidad
from evp.render import ejecutar
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.transcripcion import transcribir
from evp.verificacion import informe

pytestmark = pytest.mark.contenedor
SALIDA = Path(__file__).resolve().parents[1] / "fixtures" / "salida"
NECESARIOS = ["voz_sala.mp4", "broll_1080p.mp4", "musica_120.wav", "musica_ambiental.wav"]


@pytest.fixture(scope="module")
def fase2(tmp_path_factory):
    faltan = [n for n in NECESARIOS if not (SALIDA / n).exists()]
    if faltan:
        pytest.skip(f"faltan fixtures {faltan}: uv run python tests/fixtures/generar.py --solo fase2")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase2")
    home = base / "EditorVideosPro"
    home.mkdir()
    for nombre in ("modelos", "recursos"):
        real = Path.home() / "EditorVideosPro" / nombre
        if real.exists():
            (home / nombre).symlink_to(real, target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Clínica Sala"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Clínica Sala", "clinica_estetica", drive)
    p = proyecto.crear_proyecto(c.id, "Testimonio", consentimiento={
        "id": "CONS-9", "titular": "PAC-009", "alcance": "redes", "vence": "2099-12-31"})
    rutas = [Path(shutil.copy2(SALIDA / n, drive / "01-brutos" / n)) for n in NECESARIOS]
    medios = {Path(m["ruta_origen"]).name: m["id"] for m in importar(p.ref, rutas, espera_drive_s=0)["medios"]}
    transcribir(p.ref, medios["voz_sala.mp4"])
    lt_ops.crear(p.ref, [medios["voz_sala.mp4"]])
    # Puertas de la fase 4 para una clínica estética: caras buscadas y leyenda de resultados (Ley 1480).
    privacidad.detectar(p.ref, medios["voz_sala.mp4"])
    graf_lt.agregar(p.ref, "legal", ["Resultados individuales. Pueden variar."], tiempo_origen=0.5,
                    motivo="Leyenda obligatoria en estética (conocimiento/04 §5)")
    yield {"ref": p.ref, "cliente": c.id, "medios": medios}
    mp.undo()


def test_propuesta_y_pagina_de_revision(fase2):
    ref = fase2["ref"]
    r = edicion.proponer(ref, "premium")
    lt = versiones.actual(ref)
    assert r["propuesta"]["cortes"] and all(c.estado == "candidato" for c in lt.cortes)
    pagina = revision.crear(ref)
    html = Path(pagina["pagina"]).read_text(encoding="utf-8")
    assert "http://" not in html and "https://" not in html
    datos = json.loads(re.search(r'<script id="datos" type="application/json">(.*?)</script>', html, re.S).group(1))
    carpeta = Path(pagina["pagina"]).parent
    assert (carpeta / datos["editado"]).resolve().exists()          # render de la propuesta, ruta relativa
    assert (carpeta / datos["clips"][0]["src"]).resolve().exists()  # proxy original
    render = json.loads((Path(pagina["pagina"]).parents[2] / "renders" / pagina["render_id"] / "render.json")
                        .read_text())
    assert render["estados_cortes"] == ["aprobado", "candidato"] and render["proposito"] == "revision"


def test_aprobar_y_render_sin_huecos_con_room_tone_y_j_l(fase2):
    ref = fase2["ref"]
    prop = edicion.cargar_propuesta(ref)
    edicion.aprobar_propuesta(ref, prop["id"])
    r = ejecutar.render(ref, "master")
    assert r["room_tone"]["parches"] >= len(prop["cortes"]) - 2
    v = informe.verificar(ref, r["id"])
    assert v["veredicto"] == "entregable", v["motivos"]
    assert v["huecos"]["aplica"] and v["huecos"]["fallidos"] == []
    assert v["clics"]["fallidos"] == [] and v["sincronia"]["desfase_s"] <= v["sincronia"]["limite_s"]
    s = r["montaje"]["split"]
    assert s["j"] + s["l"] >= 1  # premium deja margen para J/L


def test_control_negativo_musica_sin_licencia(fase2):
    with pytest.raises(ErrorValidacion) as e:
        musica_lt.poner(fase2["ref"], fase2["medios"]["musica_120.wav"])
    assert e.value.codigo == "MUSICA_SIN_LICENCIA"


def test_musica_editada_a_la_imagen(fase2):
    ref, medio = fase2["ref"], fase2["medios"]["musica_120.wav"]
    licencias.registrar(fase2["cliente"], medio, "Pista sintética 120", "musica", "Licencia de prueba (sintética)",
                        ["redes", "youtube"], "tests/fixtures/generar.py")
    musica_lt.poner(ref, medio)
    r = ejecutar.render(ref, "master")
    m = r["musica"]
    assert m["pulso_claro"] and abs(m["bpm"] - 120) < 1
    # O hay empalmes en compases, o (programa corto) la música entra a mitad de la pista para terminar con él.
    assert m["empalmes_programa_s"] or any(x["codigo"] == "MUSICA_ENTRA_A_MITAD" for x in m["avisos"])
    assert m["bombeos"] == [] and abs(m["final_desfase_s"]) < 1 / 30
    v = informe.verificar(ref, r["id"])
    estado = {c["id"]: c["resultado"] for c in v["chequeos"]}
    assert estado["licencia_musica"] == "pasa" and estado["sin_bombeo"] == "pasa" and estado["final_musica"] == "pasa"
    assert v["veredicto"] == "entregable", v["motivos"]
    assert abs(v["loudness"]["integrado_lufs"] + 14) <= 1 and v["loudness"]["true_peak_dbtp"] <= -1


def test_musica_ambiental_no_fuerza_la_rejilla(fase2):
    ref, medio = fase2["ref"], fase2["medios"]["musica_ambiental.wav"]
    licencias.registrar(fase2["cliente"], medio, "Colchón", "musica", "Licencia de prueba", ["redes"], "x.pdf")
    a = musica_lt.analizar(ref, medio)
    assert a["pulso_claro"] is False


def _cuadro_rgb(ruta: Path, t: float, ancho: int, alto: int) -> np.ndarray:
    tmp = ruta.parent
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f"/salida/{ruta.name}", "-frames:v", "1",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "/salida/cuadro.rgb"], montajes=[Montaje(tmp, "/entrada")],
        salida_rw=tmp)
    assert r.codigo == 0
    datos = np.frombuffer((tmp / "cuadro.rgb").read_bytes(), dtype=np.uint8)
    (tmp / "cuadro.rgb").unlink()
    return datos.reshape(alto, ancho, 3)


def test_broll_sigue_a_su_palabra_y_llena_el_cuadro(fase2):
    ref = fase2["ref"]
    _, palabras = lt_ops._contexto(ref)
    ws = palabras[fase2["medios"]["voz_sala.mp4"]]
    ancla = ws[len(ws) // 2]
    b = broll.agregar(ref, fase2["medios"]["broll_1080p.mp4"], palabra=ancla["id"], duracion_s=2.5,
                      ajustar_a_tiempo=False)
    inicio = broll.listar(ref)["inserciones"][0]["inicio_programa_s"]
    lt = versiones.actual(ref)
    antes = [c for c in lt.cortes if c.estado == "aprobado" and c.fin_ajustado_s <= ancla["inicio_s"]]
    lt_ops.rechazar(ref, antes[0].id, "usuario")  # el usuario devuelve un tramo anterior: el B-roll se corre
    despues = broll.listar(ref)["inserciones"][0]["inicio_programa_s"]
    assert despues == pytest.approx(inicio + (antes[0].fin_ajustado_s - antes[0].inicio_ajustado_s), abs=0.05)
    r = ejecutar.render(ref, "previsualizacion")
    assert any(x["id"] == b["insercion"]["id"] and x["estado"] == "vigente" for x in r["inserciones"])
    ancho, alto = 1280, 720
    cuadro = _cuadro_rgb(Path(r["ruta"]), despues + 1.0, ancho, alto)
    assert cuadro[:12].mean() > 8 and cuadro[-12:].mean() > 8  # sin barras negras arriba ni abajo

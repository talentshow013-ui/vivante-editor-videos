"""Fase 3 de punta a punta: subtítulos + rótulo + cifra sobre metraje sintético (fondo gris neutro), render máster
verificado, color de marca exacto en el archivo final y .srt entregado."""

import json
import shutil
from pathlib import Path

import numpy as np
import pytest

from evp import config, edicion
from evp import linea_tiempo as lt_ops
from evp.edicion import graficos as graf_lt
from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, perfil, proyecto
from evp.qa import privacidad
from evp.render import ejecutar
from evp.seguridad.contenedor import por_defecto
from evp.transcripcion import transcribir
from evp.verificacion import informe

pytestmark = pytest.mark.contenedor
SALIDA = Path(__file__).resolve().parents[1] / "fixtures" / "salida"
AZUL = (0x1F, 0x6F, 0xEB)


@pytest.fixture(scope="module")
def fase3(tmp_path_factory):
    if not (SALIDA / "voz_es.mp4").exists():
        pytest.skip("falta voz_es.mp4: uv run python tests/fixtures/generar.py --solo voz")
    recursos = Path.home() / "EditorVideosPro" / "recursos"
    if not recursos.exists():
        pytest.skip("faltan los recursos: uv run evp recursos descargar --confirmo")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase3")
    home = base / "EditorVideosPro"
    home.mkdir()
    (home / "modelos").symlink_to(Path.home() / "EditorVideosPro" / "modelos", target_is_directory=True)
    (home / "recursos").symlink_to(recursos, target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Clínica Azul"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Clínica Azul", "clinica_medica", drive)
    perfil.guardar_perfil(c.id, {"colores": [{"nombre": "Azul marca", "hex": "#1F6FEB"}],
                                 "tipografias": [{"familia": "Inter", "rol": "texto", "licencia": "OFL"}],
                                 "personalidad_motion": "clinico_sereno", "formatos": ["16:9"]})
    p = proyecto.crear_proyecto(c.id, "Doctora", consentimiento={"id": "C-1", "titular": "PAC-1", "alcance": "redes",
                                                                 "vence": "2099-01-01"})
    # Fondo gris neutro (0x303030): permite medir el color de marca sin que el fondo lo contamine.
    ruta = Path(shutil.copy2(SALIDA / "voz_es.mp4", drive / "01-brutos" / "voz_es.mp4"))
    medio = importar(p.ref, [ruta], espera_drive_s=0)["medios"][0]["id"]
    transcribir(p.ref, medio)
    lt_ops.crear(p.ref, [medio])
    privacidad.detectar(p.ref, medio)  # clínica: la puerta de privacidad exige haber buscado caras (fase 4)
    prop = edicion.proponer(p.ref, "youtube")["propuesta"]
    edicion.aprobar_propuesta(p.ref, prop["id"])
    yield {"ref": p.ref, "medio": medio}
    mp.undo()


def test_graficos_por_defecto_pasan_la_revision_anti_ia(fase3):
    ref = fase3["ref"]
    _, palabras = lt_ops._contexto(ref)
    ws = palabras[fase3["medio"]]
    graf_lt.subtitulos(ref, True)
    r = graf_lt.agregar(ref, "rotulo", ["Dra. Laura Gómez", "Dermatóloga · U. Nacional · RM 12345"],
                        palabra=ws[0]["id"], motivo="Credencial médica visible (Ley 23 de 1981)")
    assert r["anti_ia"] == []
    r = graf_lt.agregar(ref, "cifra", ["1850000", "Valoración completa"], palabra=ws[len(ws) // 2]["id"],
                        motivo="El precio exacto, sin letra pequeña", fuente="Tarifas 2026 de la clínica")
    r = graf_lt.agregar(ref, "legal", ["Aplican condiciones. Válido hasta el 31/12/2026."],
                        palabra=ws[len(ws) // 2 + 1]["id"], motivo="Condiciones de la promoción (Ley 1480 art. 33)")
    assert r["anti_ia"] == [] and graf_lt.revisar(ref)["fallos"] == []


def test_render_maestro_con_graficos_verificado(fase3):
    ref = fase3["ref"]
    r = ejecutar.render(ref, "master")
    g = r["graficos"]
    assert g["personalidad"] == "clinico_sereno" and g["fallos_auditoria"] == [] and g["subtitulos"] >= 3
    assert set(g["capas"]) == {"subtitulos", "graficos"}
    carpeta = Path(r["ruta"]).parent
    assert (carpeta / "subtitulos.srt").read_text(encoding="utf-8").startswith("1\n00:00:")
    assert not (carpeta / "graficos").exists()  # los PNG se borran; queda la composición
    v = informe.verificar(ref, r["id"])
    estado = {c["id"]: c["resultado"] for c in v["chequeos"]}
    assert estado["graficos_anti_ia"] == "pasa" and v["veredicto"] == "entregable", v["motivos"]
    fase3["render"] = r


def _cuadro_rgb(ruta: Path, t: float, ancho: int, alto: int, matriz: str) -> np.ndarray:
    tmp = ruta.parent
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f"/salida/{ruta.name}", "-frames:v", "1",
        "-vf", f"scale=in_color_matrix={matriz}:in_range=tv:flags=accurate_rnd+full_chroma_int", "-f", "rawvideo",
        "-pix_fmt", "rgb24", "/salida/cuadro.rgb"], montajes=[], salida_rw=tmp)
    assert r.codigo == 0
    datos = np.frombuffer((tmp / "cuadro.rgb").read_bytes(), dtype=np.uint8).reshape(alto, ancho, 3)
    (tmp / "cuadro.rgb").unlink()
    return datos


def test_color_de_marca_exacto_en_el_archivo_final(fase3):
    r = fase3["render"]
    lt = versiones.actual(fase3["ref"])
    ruta = Path(r["ruta"])
    # En el hold del rótulo la barra de acento (color de marca) está quieta y completa.
    from evp.edicion.graficos import _especificacion

    e, *_ = _especificacion(fase3["ref"])
    rot = next(x for x in e.elementos if x.tipo == "rotulo")
    t = (rot.hold[0] + rot.hold[1]) / 2
    cuadro = _cuadro_rgb(ruta, t, lt.resolucion.ancho, lt.resolucion.alto, "bt709").astype(int)
    cerca = np.all(np.abs(cuadro - np.array(AZUL)) <= 3, axis=2)
    assert cerca.sum() > 200, "la barra del color de marca debe verse con ±3 niveles"
    # Control negativo: leyendo con la matriz equivocada (BT.601) el mismo color ya no coincide.
    mal = _cuadro_rgb(ruta, t, lt.resolucion.ancho, lt.resolucion.alto, "bt601").astype(int)
    assert np.all(np.abs(mal - np.array(AZUL)) <= 3, axis=2).sum() < cerca.sum() * 0.2


def test_control_negativo_grafico_que_se_ve_ia_no_se_renderiza(fase3, monkeypatch):
    from evp.graficos import especificacion as es

    original = es.rotulo

    def rotulo_lineal(*a, **k):
        el, tw = original(*a, **k)
        for t in tw:
            t.curva = "linear"
        return el, tw
    monkeypatch.setitem(es.CONSTRUCTORES, "rotulo", rotulo_lineal)
    with pytest.raises(ErrorValidacion) as e:
        ejecutar.render(fase3["ref"], "previsualizacion")
    assert e.value.codigo == "GRAFICOS_SE_VEN_IA" and "Q4" in json.dumps(e.value.detalle)


def test_motion_blur_y_grano_en_el_compuesto_final(fase3):
    ref = fase3["ref"]
    graf_lt.motion(ref, personalidad="cine_epico")
    r = ejecutar.render(ref, "previsualizacion")
    g = r["graficos"]
    assert g["personalidad"] == "cine_epico" and g["grano"] > 0 and g["fallos_auditoria"] == []
    grafo = (Path(r["ruta"]).parent / "grafo.txt").read_text(encoding="utf-8")
    assert "tmix=frames=7" in grafo and "noise=alls=" in grafo      # obturador de 180°: 7 de 12 subcuadros
    v = informe.verificar(ref, r["id"])
    assert v["veredicto"] == "entregable", v["motivos"]
    graf_lt.motion(ref, personalidad="clinico_sereno")

"""Fase 8: plan por plataforma (puro) y exportación a editores (OTIO, FCPXML y EDL) exacta al cuadro."""

import json
import re
import xml.etree.ElementTree as ET
from fractions import Fraction

import pytest

from evp import edicion
from evp.entrega import nle, plataformas
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy

P = plataformas.PERFILES


def test_master_que_cumple_se_copia_sin_recomprimir():
    p = plataformas.plan(P["reels"], 1080, 1920, 29.97, 45.0, "h264")
    assert p["metodo"] == "copia" and (p["ancho"], p["alto"]) == (1080, 1920) and not p["avisos"]


def test_4k_para_reels_se_reduce_y_recodifica():
    p = plataformas.plan(P["reels"], 2160, 3840, 29.97, 45.0, "h264")
    assert p["metodo"] == "recodificado" and (p["ancho"], p["alto"]) == (1080, 1920)


def test_whatsapp_calcula_la_tasa_para_16_mb():
    p = plataformas.plan(P["whatsapp"], 1080, 1920, 29.97, 45.0, "h264")
    assert p["metodo"] == "recodificado" and (p["ancho"], p["alto"]) == (720, 1280)
    total_bits = (p["video_kbps"] + p["audio_kbps"]) * 1000 * 45.0
    assert total_bits / 8 <= 16 * 1024 * 1024 * plataformas.MARGEN_PESO           # SC-801 por construcción
    largo = plataformas.plan(P["whatsapp"], 1080, 1920, 29.97, 20 * 60.0, "h264")
    assert any(a["codigo"] == "NO_CABE_EN_PLATAFORMA" for a in largo["avisos"])


def test_control_negativo_formato_equivocado_y_duracion():
    with pytest.raises(ErrorValidacion) as e:
        plataformas.plan(P["youtube"], 1080, 1920, 29.97, 45.0, "h264")
    assert e.value.codigo == "RENDER_DE_OTRO_FORMATO"
    p = plataformas.plan(P["shorts"], 1080, 1920, 29.97, 240.0, "h264")
    assert any(a["codigo"] == "DURACION_PLATAFORMA" for a in p["avisos"])


@pytest.fixture
def con_render(proyecto_transcrito):
    """Proyecto con un corte premium (con J/L) aprobado y un registro de render completo (sin contenedores)."""
    ref = proyecto_transcrito
    r = edicion.proponer(ref, "premium")
    edicion.aprobar_propuesta(ref, r["propuesta"]["id"])
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        p.medios[0].ruta_origen = "/Users/editor/Google Drive/Clínica Sala/toma ñ 1.mov"
        proy.guardar(p)
    carpeta = proy.carpeta(ref) / "renders" / "r0001"
    carpeta.mkdir(parents=True)
    with almacen.bloqueo(carpeta / "render.json"):
        almacen.escribir_json_atomico(carpeta / "render.json", {
            "id": "r0001", "estado": "completo", "modo": "master", "estados_cortes": ["aprobado"],
            "version_linea_tiempo": versiones.actual(ref).version})
    return ref


def test_otio_valido_y_exacto(con_render):
    d = nle.linea(con_render, "r0001")
    otio = json.loads(json.dumps(nle.a_otio(d)))
    assert otio["OTIO_SCHEMA"] == "Timeline.1"
    pistas = {t["name"]: t for t in otio["tracks"]["children"]}

    def total(pista):
        return sum(x["source_range"]["duration"]["value"] for x in pista["children"])
    assert total(pistas["V1"]) == pytest.approx(d["cuadros"])                        # SC-802: al cuadro
    assert total(pistas["A1 (voz)"]) <= d["muestras"] + 1
    urls = [c["media_references"]["DEFAULT_MEDIA"]["target_url"] for c in pistas["V1"]["children"]
            if c["OTIO_SCHEMA"] == "Clip.2"]
    assert urls and all(u.startswith("file:///") and " " not in u and "%C3%AD" in u for u in urls)  # tildes codificadas


def test_j_l_viajan_al_sample(con_render):
    d = nle.linea(con_render, "r0001")
    bordes_video = {round(e["programa"] / float(d["fps"]) * 48000) for e in d["v1"]}
    bordes_audio = {e["programa"] for e in d["a1"]}
    assert bordes_audio - bordes_video                  # hay cortes de audio que no caen en el borde de video (J/L)


def _racional(t: str) -> Fraction:
    return Fraction(t[:-1]) if "/" in t else Fraction(int(t[:-1]))


def test_fcpxml_bien_formado_y_en_rejilla(con_render):
    d = nle.linea(con_render, "r0001")
    raiz = ET.fromstring(nle.a_fcpxml(d))
    assert raiz.tag == "fcpxml" and raiz.get("version") == "1.10"
    cuadro = _racional(raiz.find("resources/format").get("frameDuration"))
    assert cuadro == 1 / d["fps"]
    gap = raiz.find(".//spine/gap")
    dur = _racional(gap.get("duration"))
    assets = {a.get("id") for a in raiz.iter("asset")}
    for c in gap.iter("asset-clip"):
        assert c.get("ref") in assets
        ini, largo = _racional(c.get("offset")), _racional(c.get("duration"))
        assert ini + largo <= dur + Fraction(1, 48000)
        if c.get("srcEnable") == "video":
            assert (ini / cuadro).denominator == 1                                   # video en la rejilla de cuadros
    v1 = sum(_racional(c.get("duration")) for c in gap.iter("asset-clip") if c.get("lane") == "1")
    assert v1 == dur                                                                  # SC-802
    assert all(" " not in a.find("media-rep").get("src") for a in raiz.iter("asset"))


def test_edl_cmx3600_continua(con_render):
    d = nle.linea(con_render, "r0001")
    edl = nle.a_edl(d)
    assert edl.startswith("TITLE: ") and "FCM: NON-DROP FRAME" in edl
    eventos = re.findall(r"^(\d{3})  AX\s+(V|AA)\s+C\s+(\S+) (\S+) (\S+) (\S+)$", edl, re.M)
    video = [e for e in eventos if e[1] == "V"]
    assert video and all(re.fullmatch(r"\d\d:\d\d:\d\d:\d\d", x) for e in eventos for x in e[2:])
    for a, b in zip(video, video[1:], strict=False):
        assert a[5] == b[4]                                                          # grabación continua
    assert video[-1][5] == nle.tc(d["cuadros"], 30)
    assert "* FROM CLIP NAME: toma.mov" in edl and "* SOURCE FILE: /Users/editor/Google Drive/Clínica Sala" in edl


def test_timecode():
    assert nle.tc(0, 30) == "00:00:00:00" and nle.tc(30 * 3661 + 7, 30) == "01:01:01:07"


def test_control_negativo_render_inexistente_o_incompleto(proyecto_transcrito):
    with pytest.raises(ErrorValidacion) as e:
        nle.exportar(proyecto_transcrito, "r0009")
    assert e.value.codigo == "RENDER_NO_EXISTE"
    with pytest.raises(ErrorValidacion):
        nle.exportar(proyecto_transcrito, "r0009", ["mp4"])

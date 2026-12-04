import json
from pathlib import Path

import pytest

from evp.ingesta import sonda

FFPROBE = Path(__file__).resolve().parents[1] / "fixtures" / "ffprobe"


def cargar(nombre):
    base = FFPROBE / f"{nombre}.json"
    if not base.exists():
        pytest.skip("faltan fixtures: uv run python tests/fixtures/generar.py --solo video")
    streams = json.loads(base.read_text())
    paquetes = json.loads((FFPROBE / f"{nombre}.paquetes.json").read_text())
    return sonda.interpretar(streams, paquetes)


def test_cfr_limpio_no_es_vfr():
    d = cargar("cfr_1080p30.mp4")
    assert d.video.vfr is False
    assert d.video.ancho == 1920 and d.video.alto == 1080
    assert d.video.hdr == "ninguno" and d.video.log == "ninguno"
    assert d.audio[0].frecuencia_hz == 48000


def test_vfr_detectado_y_cadencia_destino():
    d = cargar("vfr_10min.mp4")
    assert d.video.vfr is True
    assert d.video.fps_destino == "30000/1001"
    assert d.duracion_s == pytest.approx(600, abs=2)


@pytest.mark.parametrize("nombre,esperado", [("hdr_hlg.mov", "hlg"), ("hdr_pq.mov", "pq")])
def test_hdr(nombre, esperado):
    d = cargar(nombre)
    assert d.video.hdr == esperado
    assert d.video.color.primarios == "bt2020"


def test_log_desconocido():
    assert cargar("log_desconocido.mp4").video.log == "desconocido"


def test_rotacion():
    assert cargar("rotado_90.mp4").video.rotacion_grados in (90, -90, 270)


def test_sin_audio():
    assert cargar("sin_audio.mp4").audio == []


def test_dolby_vision_por_side_data():
    streams = {"format": {"duration": "3.0", "format_name": "mov"}, "streams": [{
        "codec_type": "video", "codec_name": "hevc", "width": 1920, "height": 1080,
        "r_frame_rate": "30/1", "avg_frame_rate": "30/1", "color_transfer": "arib-std-b67",
        "color_primaries": "bt2020", "side_data_list": [{"side_data_type": "DOVI configuration record"}]}]}
    paquetes = {"packets": [{"pts_time": f"{i / 30:.6f}"} for i in range(90)]}
    assert sonda.interpretar(streams, paquetes).video.hdr == "dolby_vision"


def test_control_negativo_json_sin_streams():
    with pytest.raises(ValueError):
        sonda.interpretar({"format": {}, "streams": []}, {"packets": []})

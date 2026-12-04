import pytest

from evp.config import ObjetivoLoudness
from evp.errores import ErrorInterno
from evp.render import loudness

SALIDA_PRIMERA_PASADA = """
[Parsed_loudnorm_3 @ 0xffff]
{
	"input_i" : "-23.54",
	"input_tp" : "-7.12",
	"input_lra" : "5.30",
	"input_thresh" : "-33.87",
	"output_i" : "-14.02",
	"output_tp" : "-1.50",
	"output_lra" : "4.90",
	"output_thresh" : "-24.33",
	"normalization_type" : "dynamic",
	"target_offset" : "0.02"
}
"""


def test_parsea_la_medicion():
    m = loudness.parsear_medicion(SALIDA_PRIMERA_PASADA)
    assert m == {"input_i": -23.54, "input_tp": -7.12, "input_lra": 5.3, "input_thresh": -33.87,
                 "target_offset": 0.02}


def test_segunda_pasada_lineal_con_valores_medidos():
    f = loudness.filtro_segunda_pasada(loudness.parsear_medicion(SALIDA_PRIMERA_PASADA), ObjetivoLoudness())
    assert f.startswith("loudnorm=I=-14.0:TP=-1.5:LRA=11.0:")
    for x in ["measured_I=-23.54", "measured_TP=-7.12", "measured_LRA=5.3", "measured_thresh=-33.87",
              "offset=0.02", "linear=true"]:
        assert x in f


def test_control_negativo_medicion_incompleta():
    with pytest.raises(ErrorInterno):
        loudness.parsear_medicion('{ "input_i" : "-23.5" }')


def test_control_negativo_sin_json():
    with pytest.raises(ErrorInterno):
        loudness.parsear_medicion("error sin datos")

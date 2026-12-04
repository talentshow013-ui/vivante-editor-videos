"""El JSON Schema exportado desde pydantic cumple el contrato contracts/linea-de-tiempo.schema.json."""

import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from evp.linea_tiempo.modelo import LineaTiempo, exportar_esquema

CONTRATO = json.loads((Path(__file__).resolve().parents[2] / "specs" / "006-plantillas-nicho" / "contracts"
                       / "linea-de-tiempo.schema.json").read_text(encoding="utf-8"))
SHA = "a" * 64


def _props(esquema, nombre):
    if nombre == "LineaTiempo":
        return esquema
    return esquema["$defs"][nombre]


def _resolver(esquema, prop):
    if "$ref" in prop:
        return esquema["$defs"][prop["$ref"].split("/")[-1]]
    if "allOf" in prop and len(prop["allOf"]) == 1:
        return _resolver(esquema, prop["allOf"][0])
    return prop


def _consts(prop):
    if "const" in prop:
        return {prop["const"]}
    if "enum" in prop:
        return set(prop["enum"])
    return None


@pytest.mark.parametrize("nombre", ["LineaTiempo", "Pista", "Clip", "Corte", "Ancla"])
def test_estructura_equivalente(nombre):
    generado = exportar_esquema()
    c, g = _props(CONTRATO, nombre), _props(generado, nombre)
    assert set(c["required"]) <= set(g.get("required", [])), nombre
    assert g.get("additionalProperties") is False
    for campo, pc in c["properties"].items():
        pg = _resolver(generado, g["properties"][campo])
        pc = _resolver(CONTRATO, pc)
        if _consts(pc) is not None:
            assert _consts(pc) == _consts(pg), f"{nombre}.{campo}"
        if "pattern" in pc:
            patrones = {pg.get("pattern")} | {x.get("pattern") for x in pg.get("anyOf", [])}
            assert pc["pattern"] in patrones, f"{nombre}.{campo}"


def documento(**cambios):
    d = {"esquema_version": "1.0.0", "proyecto_id": "clinica-aurora/lanzamiento", "version": 1,
         "fps": {"num": 30000, "den": 1001}, "resolucion": {"ancho": 1080, "alto": 1920},
         "frecuencia_audio_hz": 48000,
         "pistas": [{"id": "p001", "tipo": "video", "clips": [
             {"id": "k0001", "medio_id": SHA, "entrada_s": 0, "salida_s": 60, "orden": 0,
              "origen": "agente", "bloqueado": False}]}],
         "cortes": [{"id": "c0001", "clip_id": "k0001", "inicio_s": 1.0, "fin_s": 2.0,
                     "inicio_ajustado_s": 1.0, "fin_ajustado_s": 2.0,
                     "inicio_audio_s": 1.0, "fin_audio_s": 2.0,
                     "ajuste": {"motivo": "sin_ajuste", "delta_inicio_s": 0, "delta_fin_s": 0},
                     "motivo": {"categoria": "muletilla", "texto": "«este» seguido de pausa"},
                     "confianza": 0.8, "origen": "agente", "estado": "candidato", "candidato_id": "cand0001",
                     "bloqueado": False}],
         "anclas": [{"id": "a0001", "tipo_elemento": "subtitulo", "elemento_ref": "s1",
                     "objetivo": {"palabra_id": "w000010"}, "desplazamiento_s": 0}]}
    d.update(cambios)
    return d


def test_documento_valido():
    assert LineaTiempo.model_validate(documento()).version == 1


def test_control_negativo_frecuencia_44100():
    with pytest.raises(ValidationError):
        LineaTiempo.model_validate(documento(frecuencia_audio_hz=44100))


def test_control_negativo_estado_invalido():
    d = documento()
    d["cortes"][0]["estado"] = "borrado"
    with pytest.raises(ValidationError):
        LineaTiempo.model_validate(d)


def test_control_negativo_confianza_fuera_de_rango():
    d = documento()
    d["cortes"][0]["confianza"] = 1.5
    with pytest.raises(ValidationError):
        LineaTiempo.model_validate(d)


def test_control_negativo_campo_extra():
    with pytest.raises(ValidationError):
        LineaTiempo.model_validate(documento(campo_inventado=True))


@pytest.mark.parametrize("nombre", ["Insercion", "Musica", "AjustesAudio", "PunchIn", "Grafico", "Subtitulos", "Motion", "Privacidad", "Reencuadre"])
def test_entidades_fase2_en_el_contrato(nombre):
    generado = exportar_esquema()
    assert nombre in CONTRATO["$defs"] and nombre in generado["$defs"]
    assert CONTRATO["$defs"][nombre]["properties"].keys() == generado["$defs"][nombre]["properties"].keys()


def test_documento_1_0_0_se_acepta_con_valores_por_defecto():
    lt = LineaTiempo.model_validate(documento())
    assert lt.esquema_version == "1.0.0"
    assert lt.audio.cadena_voz == "natural" and lt.audio.room_tone is True
    assert lt.musica is None and lt.inserciones == [] and lt.cortes[0].split_s == 0.0


def test_documento_1_1_0_con_musica_broll_y_split():
    d = documento(esquema_version="1.1.0")
    d["cortes"][0]["split_s"] = -0.066
    d["cortes"][0]["propuesta_id"] = "e0001"
    d["musica"] = {"medio_id": "b" * 64, "ducking_db": 15}
    d["inserciones"] = [{"id": "b0001", "medio_id": "c" * 64, "ancla": {"palabra_id": "w000010"},
                         "duracion_s": 2.5, "origen": "agente", "bloqueado": False}]
    lt = LineaTiempo.model_validate(d)
    assert lt.insercion("b0001").audio == "ambiente" and lt.musica.final == "natural"


@pytest.mark.parametrize("cambio", [
    lambda d: d["cortes"][0].update(split_s=0.9),
    lambda d: d.update(musica={"medio_id": "b" * 64, "ducking_db": 30}),
    lambda d: d.update(inserciones=[{"id": "b0001", "medio_id": "c" * 64, "ancla": {"palabra_id": "w000010"},
                                     "duracion_s": 0.5, "origen": "agente", "bloqueado": False}]),
    lambda d: d.update(punch_in={"activo": True, "escala": 1.5}),
    lambda d: d.update(esquema_version="2.0.0"),
])
def test_control_negativo_valores_fuera_de_oficio(cambio):
    d = documento()
    cambio(d)
    with pytest.raises(ValidationError):
        LineaTiempo.model_validate(d)


def test_documento_1_2_0_con_graficos_y_subtitulos():
    d = documento(esquema_version="1.2.0")
    d["subtitulos"] = {"activo": True, "estilo": "frase"}
    d["graficos"] = [{"id": "g0001", "tipo": "rotulo", "textos": ["Dra. Laura Gómez", "Dermatóloga · RM 12345"],
                      "ancla": {"palabra_id": "w000010"}, "motivo": "Identifica a la doctora", "origen": "agente",
                      "bloqueado": False}]
    d["motion"] = {"personalidad": "clinico_sereno"}
    lt = LineaTiempo.model_validate(d)
    assert lt.grafico("g0001").tipo == "rotulo" and lt.subtitulos.activo


@pytest.mark.parametrize("cambio", [
    lambda d: d.update(graficos=[{"id": "g0001", "tipo": "neon", "textos": ["x"], "ancla": {"palabra_id": "w000010"},
                                  "motivo": "motivo", "origen": "agente", "bloqueado": False}]),
    lambda d: d.update(graficos=[{"id": "g0001", "tipo": "titulo", "textos": ["x"], "ancla": {"palabra_id": "w000010"},
                                  "motivo": "", "origen": "agente", "bloqueado": False}]),
    lambda d: d.update(subtitulos={"activo": True, "max_caracteres_linea": 60}),
    lambda d: d.update(motion={"personalidad": "glitch"}),
])
def test_control_negativo_graficos_fuera_de_oficio(cambio):
    d = documento()
    cambio(d)
    with pytest.raises(ValidationError):
        LineaTiempo.model_validate(d)

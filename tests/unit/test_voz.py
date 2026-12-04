"""Voz local (fase 7): control de calidad, pausas, ensamblado, WER, reglas éticas y declaración de lo sintético."""

import json
from pathlib import Path

import numpy as np
import pytest
from test_brief import c

from evp.direccion import brief
from evp.errores import ErrorValidacion
from evp.ingesta import carpeta_generados, importar_generado
from evp.plantillas import aplicar
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.qa import legal
from evp.voz import generar, inteligibilidad

SR = 24000


def voz_sintetica(segundos: float, nivel: float = 0.2, silencio: float = 0.3) -> np.ndarray:
    """Tono con envolvente de sílabas entre silencios: pasa por «voz» para el control de calidad."""
    t = np.arange(int(segundos * SR)) / SR
    x = nivel * np.sin(2 * np.pi * 180 * t) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 3 * t)))
    pausa = np.zeros(int(silencio * SR))
    return np.concatenate([pausa, x, pausa]).astype(np.float32)


def test_calidad_acepta_una_frase_normal():
    texto = "La valoración completa dura treinta minutos."
    ok, motivo = generar.calidad(voz_sintetica(2.6), SR, texto)
    assert ok, motivo


@pytest.mark.parametrize("audio,motivo", [
    (np.zeros(SR * 2, np.float32), "sin voz"),
    (voz_sintetica(2.6, nivel=0.002), "voz demasiado baja"),
    (np.clip(voz_sintetica(2.6, nivel=3.0), -1, 1), "recorte digital"),
    (voz_sintetica(0.4), "demasiado corta"),
    (voz_sintetica(20.0), "demasiado larga"),
])
def test_control_negativo_frases_malas(audio, motivo):
    ok, m = generar.calidad(audio, SR, "La valoración completa dura treinta minutos.")
    assert not ok and m.startswith(motivo)


def test_bordes_recortan_el_silencio_con_colchon():
    x = voz_sintetica(1.0, silencio=0.5)
    a, b = generar.bordes_de_voz(x, SR)
    assert 0.5 * SR - 0.05 * SR <= a <= 0.5 * SR and 1.5 * SR <= b <= 1.5 * SR + 0.1 * SR


def test_pausas_deterministas_dentro_del_estilo():
    for estilo, ev in generar.ESTILOS.items():
        a, b = ev.pausa
        ps = [generar.pausa_s(estilo, i, 42, "frase") for i in range(30)]
        assert all(a <= p <= b for p in ps) and len(set(ps)) > 10          # varían como una persona
        assert ps == [generar.pausa_s(estilo, i, 42, "frase") for i in range(30)]   # y se repiten igual
        assert generar.pausa_s(estilo, 3, 42, "parrafo") == pytest.approx(ps[3] + generar.PAUSA_PARRAFO_EXTRA_S)


def test_ensamblado_sin_silencio_digital():
    tramos = [voz_sintetica(1.0, silencio=0.0), voz_sintetica(1.2, silencio=0.0)]
    y = generar.ensamblar(tramos, [0.5], SR, semilla=7)
    esperado = (generar.ENTRADA_S + 1.0 + 0.5 + 1.2 + generar.COLA_S) * SR
    assert abs(len(y) - esperado) <= 3
    hueco = y[int((generar.ENTRADA_S + 1.1) * SR):int((generar.ENTRADA_S + 1.4) * SR)]
    nivel = 20 * np.log10(np.sqrt((hueco ** 2).mean()))
    assert -76 < nivel < -68 and np.count_nonzero(hueco == 0) < 10         # piso de ruido, no ceros
    assert np.array_equal(y, generar.ensamblar(tramos, [0.5], SR, semilla=7))


def test_wer():
    assert inteligibilidad.wer("Hola, ¿cómo estás?", "hola como estas") == 0.0
    assert inteligibilidad.wer("uno dos tres cuatro cinco seis siete ocho nueve diez",
                               "uno dos tres cuatro cinco seis siete ocho nueve once") == 0.1
    assert inteligibilidad.wer("la cita dura media hora", "") == 1.0
    # Whisper escribe cifras con dígitos (y a veces coma de miles): cuenta como la misma palabra hablada
    assert inteligibilidad.wer("cuesta ciento ochenta mil pesos.", "Cuesta $180,000.") == 0.0


def test_control_negativo_voz_sintetica_en_un_testimonio(proyecto_transcrito):
    ref = proyecto_transcrito
    d = json.loads(Path(aplicar.aplicar(ref, "estetica.testimonio")["borrador"]).read_text(encoding="utf-8"))
    d["campos"].update(objetivo=c("Contar la experiencia de una paciente"), publico=c("Adultos"),
                       mensaje_clave=c("Recuperación honesta"))
    brief.guardar(ref, d)
    with pytest.raises(ErrorValidacion) as e:
        generar.generar(ref, "Hola, soy la paciente.")
    assert e.value.codigo == "VOZ_SINTETICA_NO_PERMITIDA"


def test_control_negativo_estilo_y_guion(proyecto_transcrito):
    with pytest.raises(ErrorValidacion) as e:
        generar.generar(proyecto_transcrito, "Hola.", estilo="robot")
    assert e.value.codigo == "ESTILO_DE_VOZ_INVALIDO"
    with pytest.raises(ErrorValidacion) as e:
        generar.generar(proyecto_transcrito, "  \n ")
    assert e.value.codigo == "GUION_VACIO"


def test_control_negativo_importar_generado_fuera_o_sin_declarar(proyecto_transcrito, tmp_path):
    ref = proyecto_transcrito
    afuera = tmp_path / "voz.wav"
    afuera.write_bytes(b"RIFF")
    with pytest.raises(ErrorValidacion) as e:
        importar_generado(ref, afuera, {"tipo": "voz"})
    assert e.value.codigo == "GENERADO_FUERA_DEL_PROYECTO"
    dentro = carpeta_generados(ref) / "x" / "voz.wav"
    dentro.parent.mkdir(parents=True)
    dentro.write_bytes(b"RIFF")
    with pytest.raises(ErrorValidacion) as e:
        importar_generado(ref, dentro, {})
    assert e.value.codigo == "SINTETICO_SIN_DECLARAR"


def test_lo_sintetico_pide_declararse_en_el_checklist_legal(proyecto_transcrito):
    ref = proyecto_transcrito
    items = {i["id"] for i in legal.para_proyecto(ref)["items"]}
    assert "contenido_sintetico_declarado" not in items                   # control negativo: nada sintético
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        p.medios[0].sintetico = {"tipo": "voz", "modelo": "prueba"}
        proy.guardar(p)
    r = legal.para_proyecto(ref)
    item = next(i for i in r["items"] if i["id"] == "contenido_sintetico_declarado")
    assert item["resultado"] == "pendiente" and r["estado"] in ("pendiente", "falla")


def test_alargar_con_piso_de_ruido(tmp_path):
    from evp.audio import wav

    x = voz_sintetica(1.0)
    ruta = tmp_path / "narracion.wav"
    wav.escribir(ruta, x[:, None], SR, "f32")
    destino = generar.alargar(ruta, 3.0, semilla=5)
    y, sr = wav.leer(destino)
    assert sr == SR and abs(len(y) - 3 * SR) <= 1
    cola = y[int(1.7 * SR):, 0]
    assert np.count_nonzero(cola == 0) < 10 and -80 < 20 * np.log10(np.sqrt((cola ** 2).mean())) < -65
    assert generar.alargar(ruta, 0.5, semilla=5) == ruta          # si ya alcanza, no se toca


def test_la_voz_debe_llenar_el_video():
    """Revisor r0001: 11,7 s de voz en 15 s dejaron 3,3 s de cola muerta."""
    from evp.voz.explicativo import avisos_duracion

    assert avisos_duracion(11.7, None) == []
    assert [a["codigo"] for a in avisos_duracion(16.0, 15.0)] == ["GUION_MAS_LARGO_QUE_EL_OBJETIVO"]
    assert [a["codigo"] for a in avisos_duracion(11.7, 15.0)] == ["GUION_CORTO_PARA_EL_OBJETIVO"]
    assert avisos_duracion(12.8, 15.0) == []


def test_lienzo_determinista_y_sin_banding():
    """Revisor r0001: franjas diagonales en el fondo. Y x1 = ancho (fuera del cuadro) hacía que ffmpeg eligiera un punto
    al azar: el degradado cambiaba de dirección en cada generación."""
    from evp.voz import lienzo

    f = lienzo.filtro_fondo(1080, 1920, 15.0, "#1FB58F")
    assert ":x1=1079:y1=1919:" in f and ":seed=1" in f
    c = lienzo.CADENA_SIN_BANDING
    assert c.index("gbrp16le") < c.index("gblur") < c.index("sws_dither=ed") < c.index("format=yuv420p") < c.index("noise")
    assert "all_seed=" in c and "out_color_matrix=bt709" in c

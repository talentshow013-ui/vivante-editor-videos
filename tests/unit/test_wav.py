import struct
import wave

import numpy as np
import pytest

from evp.audio import wav


def _senal(n=4800, canales=2):
    t = np.arange(n) / 48000
    x = np.stack([0.5 * np.sin(2 * np.pi * 440 * t * (c + 1)) for c in range(canales)], axis=1)
    return x.astype(np.float32)


@pytest.mark.parametrize("formato,tolerancia", [("f32", 1e-7), ("s16", 1 / 32767), ("s24", 1 / 8388607)])
def test_ida_y_vuelta(tmp_path, formato, tolerancia):
    x = _senal()
    ruta = tmp_path / f"a_{formato}.wav"
    wav.escribir(ruta, x, 48000, formato)
    y, sr = wav.leer(ruta)
    assert sr == 48000 and y.shape == x.shape
    assert np.max(np.abs(y - x)) <= tolerancia * 1.01


def test_compatible_con_modulo_wave(tmp_path):
    x = _senal(1000, 1)
    ruta = tmp_path / "s16.wav"
    wav.escribir(ruta, x, 16000, "s16")
    with wave.open(str(ruta), "rb") as w:
        assert w.getframerate() == 16000 and w.getnframes() == 1000 and w.getsampwidth() == 2


def test_lectura_por_bloques_igual_que_completa(tmp_path):
    x = _senal(10000)
    ruta = tmp_path / "b.wav"
    wav.escribir(ruta, x, 48000, "s24")
    with wav.LectorWav(ruta) as lector:
        partes = np.concatenate([lector.leer(i, i + 999) for i in range(0, 10000, 999)])
        completo = lector.leer()
    assert np.array_equal(partes, completo)


def test_escritor_por_bloques(tmp_path):
    x = _senal(9000)
    ruta = tmp_path / "c.wav"
    with wav.EscritorWav(ruta, 48000, 2, "f32") as w:
        for i in range(0, 9000, 1234):
            w.escribir(x[i:i + 1234])
    y, _ = wav.leer(ruta)
    assert np.array_equal(y, x)


def test_extensible_24_bits_como_ffmpeg(tmp_path):
    """FFmpeg escribe WAVE_FORMAT_EXTENSIBLE a 24 bits y añade un bloque LIST: se debe leer igual."""
    x = _senal(2000)
    v = np.round(x.astype(np.float64) * 8388607).astype(np.int32)
    datos = np.ascontiguousarray(v.astype("<i4").view(np.uint8).reshape(-1, 4)[:, :3]).tobytes()
    guid = struct.pack("<H", 1) + b"\x00\x00\x00\x00\x10\x00\x80\x00\x00\xaa\x00\x38\x9b\x71"
    fmt = struct.pack("<HHIIHHHHI", 0xFFFE, 2, 48000, 48000 * 6, 6, 24, 22, 24, 3) + guid
    lista = b"LIST" + struct.pack("<I", 10) + b"INFOabcdef"
    cuerpo = b"WAVE" + b"fmt " + struct.pack("<I", len(fmt)) + fmt + lista + b"data" + struct.pack("<I", len(datos)) + datos
    ruta = tmp_path / "ext.wav"
    ruta.write_bytes(b"RIFF" + struct.pack("<I", len(cuerpo)) + cuerpo)
    y, _ = wav.leer(ruta)
    assert np.max(np.abs(y - x)) < 2e-7


def test_tamano_de_datos_sin_corregir_se_toma_del_archivo(tmp_path):
    x = _senal(1000, 1)
    ruta = tmp_path / "d.wav"
    wav.escribir(ruta, x, 48000, "s16")
    crudo = bytearray(ruta.read_bytes())
    pos = crudo.index(b"data") + 4
    crudo[pos:pos + 4] = struct.pack("<I", 0xFFFFFFFF)
    ruta.write_bytes(bytes(crudo))
    assert wav.leer_info(ruta).muestras == 1000


def test_control_negativo_no_es_riff(tmp_path):
    ruta = tmp_path / "x.wav"
    ruta.write_bytes(b"ID3\x04" + b"\x00" * 100)
    with pytest.raises(wav.WavInvalido):
        wav.leer_info(ruta)


def test_control_negativo_formato_comprimido(tmp_path):
    fmt = struct.pack("<HHIIHH", 0x55, 2, 44100, 16000, 1, 0)  # MP3 dentro de WAV
    cuerpo = b"WAVE" + b"fmt " + struct.pack("<I", 16) + fmt + b"data" + struct.pack("<I", 4) + b"\x00" * 4
    ruta = tmp_path / "mp3.wav"
    ruta.write_bytes(b"RIFF" + struct.pack("<I", len(cuerpo)) + cuerpo)
    with pytest.raises(wav.WavInvalido):
        wav.leer_info(ruta)


def test_control_negativo_demasiados_canales(tmp_path):
    fmt = struct.pack("<HHIIHH", 1, 64, 48000, 48000 * 128, 128, 16)
    cuerpo = b"WAVE" + b"fmt " + struct.pack("<I", 16) + fmt + b"data" + struct.pack("<I", 128) + b"\x00" * 128
    ruta = tmp_path / "canales.wav"
    ruta.write_bytes(b"RIFF" + struct.pack("<I", len(cuerpo)) + cuerpo)
    with pytest.raises(wav.WavInvalido):
        wav.leer_info(ruta)


def test_control_negativo_sin_bloque_de_datos(tmp_path):
    fmt = struct.pack("<HHIIHH", 1, 1, 48000, 96000, 2, 16)
    cuerpo = b"WAVE" + b"fmt " + struct.pack("<I", 16) + fmt
    ruta = tmp_path / "vacio.wav"
    ruta.write_bytes(b"RIFF" + struct.pack("<I", len(cuerpo)) + cuerpo)
    with pytest.raises(wav.WavInvalido):
        wav.leer_info(ruta)

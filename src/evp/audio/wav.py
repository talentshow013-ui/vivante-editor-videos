"""WAV propios del sistema: lectura por bloques (memmap) y escritura por bloques (research R214).

Solo se aceptan RIFF/WAVE PCM de 16/24/32 bits o float de 32 bits (también en WAVE_FORMAT_EXTENSIBLE, que es
lo que escribe FFmpeg a 24 bits). En el host solo se leen WAV producidos por `evp-media` dentro del
aislamiento; los archivos del cliente nunca se parsean aquí.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from pathlib import Path

import numpy as np

MAX_CANALES = 8
MAX_FRECUENCIA = 192000
_PCM, _FLOAT, _EXTENSIBLE = 1, 3, 0xFFFE
_GUID_COLA = b"\x00\x00\x00\x00\x10\x00\x80\x00\x00\xaa\x00\x38\x9b\x71"


class WavInvalido(ValueError):
    """El archivo no es un WAV propio admitido."""


@dataclass(frozen=True)
class InfoWav:
    frecuencia: int
    canales: int
    bits: int
    flotante: bool
    muestras: int          # cuadros de audio (muestras por canal)
    inicio_datos: int      # desplazamiento en bytes del bloque de datos

    @property
    def bytes_por_cuadro(self) -> int:
        return self.canales * self.bits // 8

    @property
    def duracion_s(self) -> float:
        return self.muestras / self.frecuencia


def leer_info(ruta: Path) -> InfoWav:
    ruta = Path(ruta)
    tamano = ruta.stat().st_size
    with ruta.open("rb") as f:
        cabecera = f.read(12)
        if len(cabecera) < 12 or cabecera[:4] != b"RIFF" or cabecera[8:12] != b"WAVE":
            raise WavInvalido("no es un archivo RIFF/WAVE")
        formato: tuple[int, int, int, int] | None = None
        pos = 12
        while pos + 8 <= tamano:
            f.seek(pos)
            ident, largo = struct.unpack("<4sI", f.read(8))
            cuerpo = pos + 8
            if ident == b"fmt ":
                if largo < 16 or largo > 64:
                    raise WavInvalido("bloque fmt con tamaño inválido")
                datos = f.read(largo)
                etiqueta, canales, frecuencia, _, _, bits = struct.unpack("<HHIIHH", datos[:16])
                if etiqueta == _EXTENSIBLE:
                    if largo < 40 or datos[26:40] != _GUID_COLA:
                        raise WavInvalido("WAVE_FORMAT_EXTENSIBLE con subformato desconocido")
                    etiqueta = struct.unpack("<H", datos[24:26])[0]
                formato = (etiqueta, canales, frecuencia, bits)
            elif ident == b"data":
                if formato is None:
                    raise WavInvalido("bloque data antes de fmt")
                etiqueta, canales, frecuencia, bits = formato
                flotante = etiqueta == _FLOAT
                if etiqueta not in (_PCM, _FLOAT):
                    raise WavInvalido("solo se admite PCM o float (sin compresión)")
                if (flotante and bits != 32) or (not flotante and bits not in (16, 24, 32)):
                    raise WavInvalido(f"profundidad no admitida: {bits} bits")
                if not 1 <= canales <= MAX_CANALES or not 1 <= frecuencia <= MAX_FRECUENCIA:
                    raise WavInvalido("canales o frecuencia fuera de rango")
                disponible = tamano - cuerpo
                if largo in (0, 0xFFFFFFFF) or largo > disponible:
                    largo = disponible  # FFmpeg por tubería no corrige el tamaño; se usa lo que hay
                bpc = canales * bits // 8
                return InfoWav(frecuencia, canales, bits, flotante, largo // bpc, cuerpo)
            pos = cuerpo + largo + (largo & 1)
    raise WavInvalido("no hay bloque de datos")


class LectorWav:
    """Lee tramos [inicio, fin) en cuadros como float32 (n, canales) en [-1, 1], sin cargar todo el archivo."""

    def __init__(self, ruta: Path):
        self.ruta = Path(ruta)
        self.info = leer_info(self.ruta)
        i = self.info
        self._crudo = np.memmap(self.ruta, dtype=np.uint8, mode="r", offset=i.inicio_datos,
                                shape=(i.muestras * i.bytes_por_cuadro,)) if i.muestras else np.zeros(0, np.uint8)

    def leer(self, inicio: int = 0, fin: int | None = None) -> np.ndarray:
        i = self.info
        fin = i.muestras if fin is None else fin
        inicio, fin = max(0, int(inicio)), min(i.muestras, int(fin))
        if fin <= inicio:
            return np.zeros((0, i.canales), dtype=np.float32)
        b = np.asarray(self._crudo[inicio * i.bytes_por_cuadro:fin * i.bytes_por_cuadro])
        n = fin - inicio
        if i.flotante:
            x = b.view("<f4").astype(np.float32)
        elif i.bits == 16:
            x = b.view("<i2").astype(np.float32) / 32768.0
        elif i.bits == 32:
            x = (b.view("<i4").astype(np.float64) / 2147483648.0).astype(np.float32)
        else:
            t = b.reshape(-1, 3).astype(np.int32)
            v = t[:, 0] | (t[:, 1] << 8) | (t[:, 2] << 16)
            v = np.where(v & 0x800000, v - 0x1000000, v)
            x = (v.astype(np.float32) / 8388608.0)
        return x.reshape(n, i.canales)

    def cerrar(self) -> None:
        self._crudo = np.zeros(0, np.uint8)

    def __enter__(self) -> LectorWav:
        return self

    def __exit__(self, *_: object) -> None:
        self.cerrar()


def leer(ruta: Path) -> tuple[np.ndarray, int]:
    with LectorWav(ruta) as lector:
        return lector.leer(), lector.info.frecuencia


class EscritorWav:
    """Escribe por bloques. `formato`: 'f32' (float), 's16' o 's24'. Corrige los tamaños al cerrar."""

    def __init__(self, ruta: Path, frecuencia: int, canales: int, formato: str = "f32"):
        if formato not in ("f32", "s16", "s24"):
            raise ValueError("formato de escritura no admitido")
        if not 1 <= canales <= MAX_CANALES:
            raise ValueError("canales fuera de rango")
        self.ruta, self.frecuencia, self.canales, self.formato = Path(ruta), frecuencia, canales, formato
        self.bits = {"f32": 32, "s16": 16, "s24": 24}[formato]
        self.muestras = 0
        self._f = self.ruta.open("wb")
        self._f.write(self._cabecera(0))

    def _cabecera(self, bytes_datos: int) -> bytes:
        etiqueta = _FLOAT if self.formato == "f32" else _PCM
        bpc = self.canales * self.bits // 8
        fmt = struct.pack("<HHIIHH", etiqueta, self.canales, self.frecuencia, self.frecuencia * bpc, bpc, self.bits)
        return (b"RIFF" + struct.pack("<I", 4 + 8 + len(fmt) + 8 + bytes_datos) + b"WAVE"
                + b"fmt " + struct.pack("<I", len(fmt)) + fmt + b"data" + struct.pack("<I", bytes_datos))

    def escribir(self, x: np.ndarray) -> None:
        x = np.asarray(x, dtype=np.float32)
        if x.ndim == 1:
            x = x[:, None]
        if x.shape[1] != self.canales:
            raise ValueError("número de canales distinto al del archivo")
        if self.formato == "f32":
            datos = x.astype("<f4").tobytes()
        else:
            escala = 32767.0 if self.formato == "s16" else 8388607.0
            v = np.clip(np.round(x.astype(np.float64) * escala), -escala - 1, escala).astype(np.int32)
            if self.formato == "s16":
                datos = v.astype("<i2").tobytes()
            else:
                b = v.astype("<i4").view(np.uint8).reshape(-1, 4)[:, :3]
                datos = np.ascontiguousarray(b).tobytes()
        self._f.write(datos)
        self.muestras += x.shape[0]

    def cerrar(self) -> None:
        if self._f.closed:
            return
        bytes_datos = self.muestras * self.canales * self.bits // 8
        if bytes_datos & 1:
            self._f.write(b"\x00")
        self._f.seek(0)
        self._f.write(self._cabecera(bytes_datos))
        self._f.close()

    def __enter__(self) -> EscritorWav:
        return self

    def __exit__(self, *_: object) -> None:
        self.cerrar()


def escribir(ruta: Path, x: np.ndarray, frecuencia: int, formato: str = "f32") -> None:
    x = np.asarray(x)
    with EscritorWav(ruta, frecuencia, 1 if x.ndim == 1 else x.shape[1], formato) as w:
        w.escribir(x)

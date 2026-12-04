"""SC-006: una grabación de 10 min queda lista para editar (proxy, copia si hace falta, transcripción) en < 20 min."""

import shutil
import time
from pathlib import Path

import pytest

from evp import config
from evp.ingesta import importar
from evp.proyecto import clientes, proyecto
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.transcripcion import transcribir

RAIZ = Path(__file__).resolve().parents[2]
LIMITE_S = 20 * 60
CASOS = {
    "1080p": ["-f", "lavfi", "-i", "testsrc2=size=1920x1080:rate=30:duration=600"],
    "4k_hlg": ["-f", "lavfi", "-i", "testsrc2=size=3840x2160:rate=30:duration=600"],
}


def _generar(caso: str, destino: Path) -> Path:
    voz = RAIZ / "tests" / "fixtures" / "salida" / "voz_es.wav"
    if not voz.exists():
        pytest.skip("faltan fixtures de voz")
    tmp = config.evp_home() / "tmp" / f"sc006-{caso}"
    tmp.mkdir(parents=True, exist_ok=True)
    extra = (["-vf", "zscale=pin=bt709:tin=bt709:min=bt709:rin=tv:p=bt2020:t=arib-std-b67:m=bt2020nc:r=tv,"
                     "format=yuv420p10le", "-color_primaries", "bt2020", "-color_trc", "arib-std-b67",
              "-colorspace", "bt2020nc"] if caso == "4k_hlg" else ["-pix_fmt", "yuv420p"])
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-y", *CASOS[caso], "-stream_loop", "-1", "-i", "/entrada/voz_es.wav",
        "-map", "0:v", "-map", "1:a", "-t", "600", "-c:v", "libx264", "-preset", "ultrafast", *extra,
        "-c:a", "aac", "-b:a", "128k", f"/salida/grabacion_{caso}.mov"],
        montajes=[Montaje(voz.parent, "/entrada")], salida_rw=tmp, timeout_s=3600)
    assert r.codigo == 0, r.errores[-500:]
    destino.mkdir(parents=True, exist_ok=True)
    return Path(shutil.move(str(tmp / f"grabacion_{caso}.mov"), destino / f"grabacion_{caso}.mov"))


@pytest.mark.contenedor
@pytest.mark.lento
@pytest.mark.parametrize("caso", ["1080p", pytest.param("4k_hlg", marks=pytest.mark.muy_lento)])
def test_diez_minutos_listos_en_menos_de_20(caso, evp_home_temporal, carpeta_drive_falsa):
    archivo = _generar(caso, carpeta_drive_falsa / "01-brutos")
    c = clientes.crear_cliente("Casas del Sol", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, f"Rendimiento {caso}")
    t0 = time.perf_counter()
    medio = importar(p.ref, [archivo], espera_drive_s=0)["medios"][0]
    t_ingesta = time.perf_counter() - t0
    tr = transcribir(p.ref, medio["id"])["transcripciones"][0]
    total = time.perf_counter() - t0
    print(f"\nSC-006 [{caso}] ingesta {t_ingesta / 60:.1f} min · total {total / 60:.1f} min · "
          f"{len(tr['palabras'])} palabras")
    assert len(tr["palabras"]) > 500
    assert total < LIMITE_S, (f"[{caso}] {total / 60:.1f} min > 20 min: enmendar SC-006 con esta evidencia "
                              "o acelerar (research R11)")

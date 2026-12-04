"""SC-007: proyecto de 30 min (≈10.000 palabras, 200 cortes, 500 anclas): aprobar + recalcular < 2 s."""

import random
import time

import pytest

from evp import linea_tiempo as lt_ops
from evp.linea_tiempo import versiones
from evp.linea_tiempo.modelo import Ancla
from evp.proyecto import almacen, clientes, proyecto
from evp.proyecto.medios import DatosTecnicos, DatosVideo, MedioOriginal
from evp.transcripcion import Palabra, Transcripcion
from evp.transcripcion import guardar as guardar_tr

SHA = "e" * 64
DUR = 1800.0


@pytest.fixture
def ref(evp_home_temporal, carpeta_drive_falsa):
    c = clientes.crear_cliente("Clínica Aurora", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Largo")
    dt = DatosTecnicos(duracion_s=DUR, video=DatosVideo(ancho=1920, alto=1080, fps_destino="30000/1001"))
    proyecto.registrar_medio(p.ref, MedioOriginal(id=SHA, ruta_origen="/x/largo.mov", nombre_original="largo.mov",
                                                  tamano_bytes=1, mtime=0, tipo="video", estado="listo",
                                                  datos_tecnicos=dt, transcrito=True))
    rnd = random.Random(1)
    palabras, t, i = [], 0.2, 0
    while t < DUR - 1 and i < 10000:
        d = rnd.uniform(0.06, 0.2)
        palabras.append(Palabra(id=f"w{i:06d}", texto="palabra", inicio_s=round(t, 3), fin_s=round(t + d, 3),
                                confianza=0.9, alineada=True))
        t += d + rnd.uniform(0.02, 0.06)
        i += 1
    guardar_tr(p.ref, Transcripcion(medio_id=SHA, modelo={}, alineador=None, palabras=palabras, frases=[],
                                    regiones=[], candidatos=[], creado="2026-09-27T00:00:00+00:00"))
    lt_ops.crear(p.ref, [SHA])
    actual = versiones.actual(p.ref)
    actual.anclas = [Ancla(id=f"a{k:04d}", tipo_elemento="subtitulo", elemento_ref=f"s{k}",
                           objetivo={"palabra_id": palabras[k * 19].id}, desplazamiento_s=0) for k in range(500)]
    ruta = proyecto.carpeta(p.ref) / "linea-de-tiempo.json"
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, actual.model_dump(mode="json"))
    for k in range(200):
        a = palabras[k * 45 + 10]
        c = lt_ops.proponer_corte(p.ref, "k0001", a.inicio_s, a.fin_s, "muletilla", "prueba", 0.8, "agente")
        if k < 199:
            lt_ops.aprobar(p.ref, c.id, "agente")
    return p.ref, c.id


@pytest.mark.lento
def test_aprobar_y_recalcular_en_menos_de_2_segundos(ref):
    r, ultimo = ref
    t0 = time.perf_counter()
    lt_ops.aprobar(r, ultimo, "agente")
    dt = time.perf_counter() - t0
    resuelta = almacen.leer_json(proyecto.carpeta(r) / "linea-de-tiempo.resuelta.json")
    assert resuelta["version"] == versiones.actual(r).version
    assert len(resuelta["palabras"]) >= 5000 and len(resuelta["anclas"]) == 500
    assert sum(w["eliminada"] for w in resuelta["palabras"]) == 200
    assert dt < 2.0, f"recálculo tardó {dt:.2f} s"

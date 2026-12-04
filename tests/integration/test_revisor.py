"""Revisor independiente: paquete (hoja de contactos y tiras en cada corte), veredicto con evidencia y bloqueo de
la entrega del máster sin revisión."""

import json
from pathlib import Path

import pytest

from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.linea_tiempo import versiones
from evp.proyecto import clientes, proyecto
from evp.qa import legal, revisor
from evp.render import ejecutar
from evp.verificacion import informe

pytestmark = pytest.mark.contenedor


@pytest.fixture
def render_maestro(evp_home_temporal, carpeta_drive_falsa, copiar_fixture):
    c = clientes.crear_cliente("Marca Cine", "cine_marca", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Trailer")
    m = importar(p.ref, [copiar_fixture("voz_es.mp4")], espera_drive_s=0)["medios"][0]
    lt_ops.crear(p.ref, [m["id"]])
    for a, b in [(2.95, 3.70), (9.74, 11.19)]:
        k = lt_ops.proponer_corte(p.ref, "k0001", a, b, "silencio", "silencio", 0.9, "agente")
        lt_ops.aprobar(p.ref, k.id, "usuario")
    r = ejecutar.render(p.ref, "master")
    informe.verificar(p.ref, r["id"])
    legal.confirmar(p.ref, "sin_pantallas_ni_documentos", "revisado", False, versiones.actual(p.ref))
    return p.ref, r


def veredicto(tmp_path, rid, **cambios):
    d = {"tipo": "evp_veredicto_revisor", "render_id": rid, "veredicto": "aprobar",
         "modalidad": "hoja de contactos + tiras de corte, sin audio", "hallazgos": [], "resumen": "Sin problemas."}
    d.update(cambios)
    ruta = tmp_path / "v.json"
    ruta.write_text(json.dumps(d), encoding="utf-8")
    return ruta


def test_paquete_y_veredicto_con_evidencia(render_maestro, tmp_path, aprobar_puertas):
    ref, r = render_maestro
    pq = revisor.paquete(ref, r["id"])
    carpeta = Path(pq["carpeta"])
    assert (carpeta / "hoja_contactos.png").stat().st_size > 1000 and pq["tiras"] == 2
    indice = json.loads((carpeta / "indice.json").read_text(encoding="utf-8"))
    assert indice["tiras_de_corte"][0]["cuadros"][2] - indice["tiras_de_corte"][0]["cuadros"][0] == 2
    assert "INSTRUCCIONES" in (carpeta / "INSTRUCCIONES.md").read_text(encoding="utf-8").upper()
    with pytest.raises(ErrorValidacion) as e:  # sin revisión no se entrega un máster
        informe.entregar(ref, r["id"], confirmo=True)
    assert e.value.codigo == "FALTA_REVISION_INDEPENDIENTE"
    with pytest.raises(ErrorValidacion) as e:  # control negativo: corregir sin evidencia de cuadro
        revisor.registrar(ref, r["id"], veredicto(tmp_path, r["id"], veredicto="corregir"))
    assert e.value.codigo == "VEREDICTO_SIN_EVIDENCIA"
    with pytest.raises(ErrorValidacion):  # control negativo: cuadro inexistente
        revisor.registrar(ref, r["id"], veredicto(tmp_path, r["id"], hallazgos=[
            {"cuadro": 10 ** 7, "severidad": "baja", "regla": "Q1", "descripcion": "algo menor"}]))
    revisor.registrar(ref, r["id"], veredicto(tmp_path, r["id"], veredicto="corregir", hallazgos=[
        {"cuadro": 12, "severidad": "alta", "regla": "Q7", "descripcion": "Dos protagonistas a la vez"}]))
    v = informe.verificar(ref, r["id"])
    assert next(c for c in v["chequeos"] if c["id"] == "revision_independiente")["resultado"] == "falla"
    with pytest.raises(ErrorValidacion) as e:
        informe.entregar(ref, r["id"], confirmo=True)
    assert e.value.codigo in ("REVISION_CON_HALLAZGOS", "NO_ENTREGABLE")
    revisor.registrar(ref, r["id"], veredicto(tmp_path, r["id"]))
    informe.verificar(ref, r["id"])
    aprobar_puertas(ref, r["id"])
    d = informe.entregar(ref, r["id"], confirmo=True)
    assert Path(d["destino"]).exists()

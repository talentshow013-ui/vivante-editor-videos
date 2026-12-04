"""US6 con contenedores reales (quickstart #14)."""

import json
from pathlib import Path

import pytest

from evp import config
from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.ingesta import importar
from evp.proyecto import clientes, proyecto
from evp.render import ejecutar
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.verificacion import informe

pytestmark = pytest.mark.contenedor
SILENCIOS = [(2.95, 3.70), (9.74, 11.19)]


@pytest.fixture
def renderizado(evp_home_temporal, carpeta_drive_falsa, copiar_fixture):
    c = clientes.crear_cliente("Casas del Sol", "inmobiliario", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Verificar")
    m = importar(p.ref, [copiar_fixture("voz_es.mp4")], espera_drive_s=0)["medios"][0]
    lt_ops.crear(p.ref, [m["id"]])
    for a, b in SILENCIOS:
        k = lt_ops.proponer_corte(p.ref, "k0001", a, b, "silencio", "silencio", 0.9, "agente")
        lt_ops.aprobar(p.ref, k.id, "agente")
    r = ejecutar.render(p.ref, "master")
    return p.ref, r["id"], Path(r["ruta"])


def test_informe_completo_entregable(renderizado):
    ref, rid, ruta = renderizado
    v = informe.verificar(ref, rid)
    assert v["veredicto"] == "entregable", v["motivos"]
    assert abs(v["loudness"]["integrado_lufs"] + 14) <= 1
    assert v["loudness"]["true_peak_dbtp"] <= -1.0
    assert v["tecnico"]["color"] == {"primarios": "bt709", "transferencia": "bt709", "matriz": "bt709",
                                     "rango": "tv"}
    assert v["clics"]["revisados"] == len(SILENCIOS) and v["clics"]["fallidos"] == []
    assert v["huellas_decodificadas"]["video_sha256"]
    estado = {c["id"]: c["resultado"] for c in v["chequeos"]}
    assert estado["integridad_av"] == "pasa" and estado["voz_intacta"] == "pasa", v["voz"]
    assert v["integridad"]["cuadros"] == v["integridad"]["cuadros_esperados"]
    assert v["voz"]["ventanas"] >= 5 and abs(v["voz"]["desfase_max_s"]) <= 1 / 30
    carpeta = ruta.parent
    assert json.loads((carpeta / "verificacion.json").read_text())["render_id"] == rid
    md = (carpeta / "verificacion.md").read_text(encoding="utf-8")
    assert md.splitlines()[0].startswith("# ✅") and len(md.splitlines()) <= 40


def test_control_negativo_true_peak_provocado(renderizado):
    ref, rid, ruta = renderizado
    tmp = ruta.parent / "subido.mp4"
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-y", "-i", f"/entrada/{ruta.name}", "-c:v", "copy", "-af", "volume=6dB",
        "-c:a", "aac", "-ar", "48000", "/salida/subido.mp4"],
        montajes=[Montaje(ruta.parent, "/entrada")], salida_rw=ruta.parent)
    assert r.codigo == 0
    tmp.replace(ruta)
    v = informe.verificar(ref, rid)
    assert v["veredicto"] == "no_entregable" and "true_peak" in v["motivos"]
    with pytest.raises(ErrorValidacion) as e:
        informe.entregar(ref, rid, confirmo=True)
    assert e.value.codigo == "NO_ENTREGABLE"


def _reemplazar_audio(ruta: Path, filtro: str) -> None:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-y", "-i", f"/entrada/{ruta.name}", "-map", "0:v", "-map", "0:a", "-c:v", "copy",
        "-af", filtro, "-c:a", "aac", "-ar", "48000", "/salida/roto.mp4"],
        montajes=[Montaje(ruta.parent, "/entrada")], salida_rw=ruta.parent)
    assert r.codigo == 0, r.errores[-400:]
    (ruta.parent / "roto.mp4").replace(ruta)


def test_control_negativo_se_pierde_la_mitad_de_la_voz(renderizado):
    """La falla real de la demo (2026-09-30): el contenedor decía la duración completa y faltaban 6 s de voz."""
    ref, rid, ruta = renderizado
    _reemplazar_audio(ruta, "aselect='not(between(t,4,8))',asetpts=N/SR/TB")
    v = informe.verificar(ref, rid)
    assert v["veredicto"] == "no_entregable"
    assert "voz_intacta" in v["motivos"] and "integridad_av" in v["motivos"], v["motivos"]


def test_control_negativo_voz_corrida_5_cuadros(renderizado):
    ref, rid, ruta = renderizado
    _reemplazar_audio(ruta, "adelay=167:all=1,atrim=end_sample=" + str(round(ejecutar_duracion(ruta) * 48000)))
    v = informe.verificar(ref, rid)
    assert "voz_intacta" in v["motivos"], v["voz"]
    assert abs(v["voz"]["desfase_max_s"] - 0.167) < 0.01


def ejecutar_duracion(ruta: Path) -> float:
    from evp.ingesta import sonda
    return float(sonda.ffprobe_json(ruta, ["-show_format"])["format"]["duration"])


def test_entregar_requiere_confirmacion_y_copia_a_drive(renderizado, aprobar_puertas):
    from evp.linea_tiempo import versiones
    from evp.qa import legal, revisor

    ref, rid, _ = renderizado
    informe.verificar(ref, rid)
    with pytest.raises(ErrorValidacion) as e:
        informe.entregar(ref, rid, confirmo=False)
    assert e.value.codigo == "FALTA_CONFIRMACION"
    with pytest.raises(ErrorValidacion) as e:  # fase 4: el máster pasa antes por el revisor independiente
        informe.entregar(ref, rid, confirmo=True)
    assert e.value.codigo == "FALTA_REVISION_INDEPENDIENTE"
    veredicto = Path(informe.proy.carpeta(ref)) / "veredicto.json"
    veredicto.write_text(json.dumps({"tipo": "evp_veredicto_revisor", "render_id": rid, "veredicto": "aprobar",
                                     "modalidad": "hoja de contactos y tiras", "hallazgos": [],
                                     "resumen": "Sin problemas."}), encoding="utf-8")
    revisor.registrar(ref, rid, veredicto)
    with pytest.raises(ErrorValidacion) as e:  # y el checklist legal del nicho se confirma
        informe.entregar(ref, rid, confirmo=True)
    assert e.value.codigo == "CHECKLIST_LEGAL_PENDIENTE"
    for item in ("sin_pantallas_ni_documentos", "renders_rotulados", "dron_operador_certificado"):
        legal.confirmar(ref, item, "revisado por el usuario", False, versiones.actual(ref))
    with pytest.raises(ErrorValidacion) as e:  # fase 5 (SC-501): sin las cuatro puertas no se entrega y dice cuál
        informe.entregar(ref, rid, confirmo=True)
    assert e.value.codigo == "PUERTAS_PENDIENTES" and "brief (puerta 1): pendiente" in e.value.mensaje_es
    aprobar_puertas(ref, rid)
    d = informe.entregar(ref, rid, confirmo=True)
    assert set(d["puertas"]) == {"brief", "storyboard", "primer_corte", "master"}
    assert Path(d["destino"]).exists() and "04-entregas" in d["destino"]

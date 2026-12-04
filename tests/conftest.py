"""Fixtures compartidas. Ningún test toca la red ni el espacio de trabajo real del usuario."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
FIXTURES = RAIZ / "tests" / "fixtures"
SALIDA_FIXTURES = FIXTURES / "salida"
CONTAINER = "/usr/local/bin/container"


def _apple_activo() -> bool:
    if not Path(CONTAINER).exists():
        return False
    try:
        r = subprocess.run([CONTAINER, "system", "status"], capture_output=True, text=True,
                           timeout=20, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return r.returncode == 0 and "running" in r.stdout


def contenedor_activo() -> bool:
    """apple/container (Mac con chip Apple) o, si no, el motor Docker (Windows/WSL2 y Mac Intel, ADR-0015)."""
    if _apple_activo():
        return True
    from evp.seguridad.contenedor import crear_contenedor

    try:
        return crear_contenedor().servicio_activo()
    except Exception:  # noqa: BLE001 — p. ej. EVP_MOTOR inválido: sin motor, se saltan
        return False


def pytest_collection_modifyitems(config, items):
    if contenedor_activo():
        return
    saltar = pytest.mark.skip(reason="no hay motor aislado activo (apple/container o Docker)")
    for item in items:
        if "contenedor" in item.keywords:
            item.add_marker(saltar)


@pytest.fixture
def evp_home_temporal(tmp_path, monkeypatch):
    """EVP_HOME aislado por test; los modelos reales se enlazan en solo lectura si existen."""
    home = tmp_path / "EditorVideosPro"
    home.mkdir()
    real = Path.home() / "EditorVideosPro" / "modelos"
    if real.exists():
        (home / "modelos").symlink_to(real, target_is_directory=True)
    monkeypatch.setenv("EVP_HOME", str(home))
    return home


@pytest.fixture
def carpeta_drive_falsa(tmp_path):
    """Simula la carpeta de un cliente sincronizada con Google Drive."""
    d = tmp_path / "GoogleDrive" / "Mi unidad" / "EDITOR-VIDEOS" / "Clínica Aurora"
    d.mkdir(parents=True)
    return d


@pytest.fixture
def copiar_fixture(carpeta_drive_falsa):
    """Copia un medio sintético de tests/fixtures/salida a 01-brutos del cliente falso."""

    def _copiar(nombre: str) -> Path:
        origen = SALIDA_FIXTURES / nombre
        if not origen.exists():
            pytest.skip(f"falta el fixture {nombre}: ejecuta `uv run python tests/fixtures/generar.py`")
        destino = carpeta_drive_falsa / "01-brutos"
        destino.mkdir(parents=True, exist_ok=True)
        return Path(shutil.copy2(origen, destino / nombre))

    return _copiar


# --- Fase 2: proyecto transcrito sintético (sin contenedores) -----------------------------------
FRASES_SINTETICAS = [
    ("Este producto es el mejor para tu piel.", 0.8),
    ("Este, eh, lo que quiero decir es que funciona.", 0.8),
    ("La consulta dura treinta minutos.", 1.5),
    ("La consulta dura treinta minutos.", 0.8),
    ("Hoy vamos", 0.8),
    ("hoy vamos a hablar del tratamiento.", 0.8),
    ("O sea, pues, es muy sencillo, ¿sí?", 0.8),
    ("Bueno, empecemos con la evaluación.", 1.5),
]


def transcripcion_sintetica(medio_id: str, contadores, inicio: float = 0.5):
    """Palabras de 0,30 s con 0,06 s entre palabras y los silencios de FRASES_SINTETICAS; candidatos y regiones
    con los detectores reales de la fase 1."""
    from evp.transcripcion import Transcripcion, muletillas, retomas, silencios

    palabras, t = [], inicio
    for frase, pausa in FRASES_SINTETICAS:
        for texto in frase.split():
            palabras.append({"id": contadores.siguiente("palabra"), "texto": texto, "inicio_s": round(t, 3),
                             "fin_s": round(t + 0.30, 3), "confianza": 0.95, "alineada": True})
            t += 0.36
        t += pausa - 0.06
    regiones = []
    for a, b in zip(palabras, palabras[1:], strict=False):
        if b["inicio_s"] - a["fin_s"] >= 0.3:
            regiones.append({"tipo": "silencio", "inicio_s": a["fin_s"], "fin_s": b["inicio_s"], "energia_db": -62.0})
    crudos = muletillas.detectar(palabras) + retomas.detectar(palabras) + silencios.candidatos(regiones)
    for c in sorted(crudos, key=lambda c: c["rango"]["inicio_s"]):
        c["id"] = contadores.siguiente("candidato")
    fs = retomas.frases(palabras)
    return Transcripcion(medio_id=medio_id, modelo={"nombre": "sintetico"}, alineador=None, palabras=palabras,
                         frases=[{"desde_palabra": f[0]["id"], "hasta_palabra": f[-1]["id"], "inicio_s": f[0]["inicio_s"],
                                  "fin_s": f[-1]["fin_s"], "texto": " ".join(x["texto"] for x in f)} for f in fs],
                         regiones=regiones, candidatos=crudos, creado="2026-09-28T00:00:00+00:00"), t + 0.5


@pytest.fixture
def proyecto_transcrito(evp_home_temporal, carpeta_drive_falsa):
    """Proyecto con un medio de video falso, su transcripción sintética y la línea de tiempo creada."""
    from evp import linea_tiempo as lt_ops
    from evp.proyecto import almacen, clientes, proyecto
    from evp.proyecto.medios import DatosTecnicos, DatosVideo, MedioOriginal
    from evp.transcripcion import guardar

    sha = "d" * 64
    c = clientes.crear_cliente("Clínica Sintética", "clinica_estetica", carpeta_drive_falsa)
    p = proyecto.crear_proyecto(c.id, "Primer corte", consentimiento={
        "id": "CONS-1", "titular": "PAC-001", "alcance": "redes", "vence": "2099-01-01"})
    with almacen.bloqueo(proyecto.carpeta(p.ref) / "proyecto.json"):
        pp = proyecto.cargar(p.ref)
        tr, duracion = transcripcion_sintetica(sha, pp.contadores)
        proyecto.guardar(pp)
    dt = DatosTecnicos(duracion_s=round(duracion, 3), video=DatosVideo(ancho=1280, alto=720, fps_destino="30000/1001"))
    proyecto.registrar_medio(p.ref, MedioOriginal(id=sha, ruta_origen="/x/toma.mov", nombre_original="toma.mov",
                                                  tamano_bytes=1, mtime=0, tipo="video", estado="listo",
                                                  datos_tecnicos=dt, transcrito=True,
                                                  derivados={"proxy": "proxy.mp4"}))
    guardar(p.ref, tr)
    lt_ops.crear(p.ref, [sha])
    return p.ref


def _aprobar_puertas(ref: str, render_id: str) -> None:
    """Simula al USUARIO aprobando las cuatro puertas (brief → storyboard → primer corte → máster) de un render."""
    from evp.direccion import brief, puertas, storyboard
    from evp.proyecto import almacen
    from evp.proyecto import proyecto as proy
    from evp.proyecto.clientes import cargar_cliente

    registro = almacen.leer_json(proy.carpeta(ref) / "renders" / render_id / "render.json")
    dur = max(3.0, round(registro["montaje"]["duracion_s"], 3))
    nicho = cargar_cliente(proy.cargar(ref).cliente_id).nicho
    confirmado = lambda v: {"valor": v, "estado": "confirmado"}  # noqa: E731
    brief.guardar(ref, {"campos": {
        "objetivo": confirmado("Video de prueba para las puertas"), "nicho": confirmado(nicho),
        "plataformas": confirmado(["youtube"]), "formatos": confirmado(["16:9"]), "duracion_s": confirmado(dur),
        "publico": confirmado("Público de prueba"), "mensaje_clave": confirmado("Mensaje de prueba"),
        "cta": confirmado("Escríbenos"), "beats": confirmado([{"inicio_s": 0, "fin_s": dur, "nombre": "todo"}])}})
    puertas.aprobar(ref, "brief", "Aprobado por el usuario (prueba)")
    storyboard.guardar(ref, storyboard.esqueleto(ref)["storyboard"])
    puertas.aprobar(ref, "storyboard", "Aprobado por el usuario (prueba)")
    puertas.aprobar(ref, "primer_corte", "Aprobado por el usuario (prueba)", render_id)
    puertas.aprobar(ref, "master", "Aprobado por el usuario (prueba)", render_id)


@pytest.fixture
def aprobar_puertas():
    return _aprobar_puertas

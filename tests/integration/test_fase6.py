"""Fase 6 con contenedores reales: versión vertical de un plano 16:9 que sigue a una cara dibujada que camina
(SC-601), se queda quieta cuando la persona está quieta (SC-602) y nunca deja franjas negras (SC-603)."""

import shutil
from pathlib import Path

import numpy as np
import pytest

from evp import config
from evp import linea_tiempo as lt_ops
from evp.edicion import ajustes
from evp.ingesta import importar
from evp.proyecto import clientes, proyecto
from evp.render import ejecutar
from evp.seguridad.contenedor import por_defecto

pytestmark = pytest.mark.contenedor
SALIDA = Path(__file__).resolve().parents[1] / "fixtures" / "salida"
ANCHO, ALTO = 360, 640          # salida 9:16
RECORTE = 202                   # ancho del recorte en el origen de 640×360


def centro_caminante(t: float) -> float:   # igual que tests/fixtures/generar.py
    return 150.0 if t < 2 else (150 + 340 * (t - 2) / 4 if t < 6 else 490.0)


@pytest.fixture(scope="module")
def fase6(tmp_path_factory):
    if not (SALIDA / "cara_camina.mp4").exists():
        pytest.skip("falta el fixture: uv run python tests/fixtures/generar.py --solo fase6")
    mp = pytest.MonkeyPatch()
    base = tmp_path_factory.mktemp("fase6")
    home = base / "EditorVideosPro"
    home.mkdir()
    (home / "modelos").symlink_to(Path.home() / "EditorVideosPro" / "modelos", target_is_directory=True)
    mp.setenv("EVP_HOME", str(home))
    drive = base / "Drive" / "Marca Vertical"
    drive.mkdir(parents=True)
    c = clientes.crear_cliente("Marca Vertical", "cine_marca", drive)
    p = proyecto.crear_proyecto(c.id, "Caminata")
    ruta = Path(shutil.copy2(SALIDA / "cara_camina.mp4", drive / "01-brutos" / "camina.mp4"))
    medio = importar(p.ref, [ruta], espera_drive_s=0)["medios"][0]["id"]
    lt_ops.crear(p.ref, [medio])
    ajustes.ajustar(p.ref, resolucion=f"{ANCHO}x{ALTO}")
    yield {"ref": p.ref, "medio": medio}
    mp.undo()


def cuadros(ruta: Path, tiempos: list[float]) -> list[np.ndarray]:
    salida = []
    for t in tiempos:
        r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
            "ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", f"/salida/{ruta.name}",
            "-frames:v", "1", "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-f", "rawvideo", "-pix_fmt",
            "rgb24", "/salida/c.rgb"], montajes=[], salida_rw=ruta.parent)
        assert r.codigo == 0
        salida.append(np.frombuffer((ruta.parent / "c.rgb").read_bytes(), dtype=np.uint8)
                      .reshape(ALTO, ANCHO, 3).astype(np.float64))
        (ruta.parent / "c.rgb").unlink()
    return salida


def centro_de_la_cara(x: np.ndarray) -> float | None:
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    piel = (r > 140) & (g > 100) & (g < 200) & (b > 80) & (b < 175) & (r - b > 35)
    return float(np.nonzero(piel)[1].mean()) if piel.sum() > 200 else None


def franjas_negras(x: np.ndarray) -> bool:
    return bool(x[:, :4].mean() < 20 or x[:, -4:].mean() < 20)


def test_control_negativo_sin_reencuadre_quedan_franjas_y_avisa(fase6):
    r = ejecutar.render(fase6["ref"], "previsualizacion")
    assert any(a["codigo"] == "REENCUADRE_RECOMENDADO" for a in r["advertencias"])
    assert franjas_negras(cuadros(Path(r["ruta"]), [1.0])[0])


def test_la_ventana_vertical_sigue_a_la_persona(fase6):
    ref = fase6["ref"]
    ajustes.reencuadre(ref, activo=True)
    r = ejecutar.render(ref, "master")
    codigos = {a["codigo"] for a in r["advertencias"]}
    assert "CARAS_DETECTADAS_PARA_REENCUADRE" in codigos and "REENCUADRE_CON_POCA_RESOLUCION" in codigos
    assert "REENCUADRE_RECOMENDADO" not in codigos
    info = next(iter(r["reencuadre"]["medios"].values()))
    assert info["keyframes"] >= 3 and info["pista"]
    tiempos = [0.5, 1.0, 1.5, 3.0, 4.0, 5.0, 6.8, 7.5, 8.5]
    xs = cuadros(Path(r["ruta"]), tiempos)
    assert not any(franjas_negras(x) for x in xs)                                   # SC-603
    errores = []
    for t, x in zip(tiempos, xs, strict=True):
        c = centro_de_la_cara(x)
        assert c is not None, f"la cara no está en el cuadro en t={t}"
        errores.append(abs(c - ANCHO / 2) / ANCHO)                                 # fracción del ancho de salida
    assert float(np.mean(errores)) < 0.08, errores                                  # SC-601
    # SC-602: persona quieta → cámara quieta (el fondo con degradado no cambia entre 0,5 s y 1,5 s)
    assert np.abs(xs[0] - xs[2]).mean() < 3.0
    assert np.abs(xs[6] - xs[8]).mean() < 3.0
    assert np.abs(xs[3] - xs[5]).mean() > 3.0                                       # y sí se mueve al caminar


def _detalle(x: np.ndarray, cx: float, cy: float, r: int = 40) -> float:
    z = x[int(cy) - r:int(cy) + r, int(cx) - r:int(cx) + r].mean(axis=2)
    return float(np.abs(np.diff(z, axis=0)).mean() + np.abs(np.diff(z, axis=1)).mean())


def test_el_difuminado_cae_sobre_la_persona_reencuadrada(fase6):
    """FR-606: el mismo recorte para el render y para la privacidad (aquí se difumina a la titular a propósito)."""
    from evp.qa import privacidad

    ref, medio = fase6["ref"], fase6["medio"]
    pista = privacidad.cargar(ref, medio)["principal"]
    antes = cuadros(Path(ejecutar.render(ref, "master")["ruta"]), [4.0])[0]
    privacidad.decidir(ref, [f"{medio[:12]}:{pista}"], "difuminar")
    despues = cuadros(Path(ejecutar.render(ref, "master")["ruta"]), [4.0])[0]
    cx = centro_de_la_cara(antes)
    cy = ALTO * 170 / 360   # la cara está a 170 px de 360 en el origen (recorte a altura completa)
    assert _detalle(despues, cx, cy) < 0.3 * _detalle(antes, cx, cy)
    privacidad.decidir(ref, [f"{medio[:12]}:{pista}"], "consentir")

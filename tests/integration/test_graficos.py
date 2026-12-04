"""Render de gráficos en evp-motion (sin red): alfa, reutilización de cuadros, determinismo, auditoría y errores."""

import hashlib
from pathlib import Path

import numpy as np
import pytest

from evp import config
from evp.errores import ErrorInterno
from evp.graficos import composicion
from evp.graficos import especificacion as es
from evp.graficos import render as graf
from evp.graficos import tokens as tk
from evp.graficos.subtitulos import Bloque
from evp.seguridad.contenedor import Montaje, por_defecto

pytestmark = pytest.mark.contenedor
FPS = 30.0


@pytest.fixture
def tmp_trabajo(evp_home_temporal):
    real = Path.home() / "EditorVideosPro" / "recursos"
    if not real.exists():
        pytest.skip("faltan los recursos: uv run evp recursos descargar --confirmo")
    (evp_home_temporal / "recursos").symlink_to(real, target_is_directory=True)
    d = evp_home_temporal / "tmp" / "graficos"
    d.mkdir(parents=True)
    return d


def spec(ancho=1280, alto=720, duracion=6.0, personalidad="clinico_sereno"):
    p = tk.PERSONALIDADES[personalidad]
    e = es.Especificacion(ancho, alto, FPS, duracion, p.nombre)
    el, tw = es.rotulo("g0001", ["Dra. Laura Gómez", "Dermatóloga · RM 12345"], 0.5, p, FPS,
                       tk.factor_plataforma(ancho, alto), alto)
    e.elementos.append(el)
    e.tweens += tw
    el, tw = es.subtitulo("s0001", Bloque(["w000001"], ["¿Cómo está tu piel hoy?"], 1.0, 3.0), p, FPS)
    e.elementos.append(el)
    e.tweens += tw
    return e, p


def rgba(png: Path, ancho: int, alto: int) -> np.ndarray:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"/entrada/{png.name}", "-f", "rawvideo", "-pix_fmt", "rgba",
        "/salida/cuadro.rgba"], montajes=[Montaje(png.parent, "/entrada")], salida_rw=png.parent.parent / "crudo")
    assert r.codigo == 0
    crudo = png.parent.parent / "crudo" / "cuadro.rgba"
    x = np.frombuffer(crudo.read_bytes(), dtype=np.uint8).reshape(alto, ancho, 4)
    crudo.unlink()
    return x


def test_render_con_alfa_reutilizacion_y_auditoria(tmp_trabajo):
    e, p = spec()
    total = int(e.duracion_s * FPS)
    g = graf.renderizar(tmp_trabajo, e, graf.estilo_de(None, p.nombre), p, total, False, "prueba")
    assert g["fallos_auditoria"] == [], g["fallos_auditoria"]
    assert "154" in (g["navegador"] or "")
    for capa in ("subtitulos", "graficos"):
        cuadros = sorted((tmp_trabajo / "graficos" / capa).glob("*.png"))
        assert len(cuadros) == total
        assert g["renderizados"][capa]["renderizados"] < total / 2  # los cuadros quietos se reutilizan
    vacio = rgba(tmp_trabajo / "graficos" / "graficos" / "000000.png", 1280, 720)
    assert vacio[..., 3].max() == 0  # transparente de verdad
    hold = int((e.elementos[0].hold[0] + 0.5) * FPS)
    lleno = rgba(tmp_trabajo / "graficos" / "graficos" / f"{hold:06d}.png", 1280, 720)
    assert lleno[..., 3].max() == 255 and (lleno[..., 3] > 0).mean() < 0.3  # hay rótulo y el resto es transparente


def test_render_determinista(tmp_trabajo):
    e, p = spec(duracion=3.0)
    total = int(e.duracion_s * FPS)
    huellas = []
    for i in range(2):
        d = tmp_trabajo / f"r{i}"
        graf.renderizar(d, e, graf.estilo_de(None, p.nombre), p, total, False, "prueba")
        huellas.append([hashlib.sha256(x.read_bytes()).hexdigest()
                        for x in sorted((d / "graficos" / "graficos").glob("*.png"))])
    assert huellas[0] == huellas[1]


def test_motion_blur_renderiza_subcuadros(tmp_trabajo):
    e, p = spec(duracion=2.0, personalidad="cine_epico")
    total = int(e.duracion_s * FPS)
    g = graf.renderizar(tmp_trabajo, e, graf.estilo_de(None, p.nombre), p, total, True, "prueba")
    capa = next(c for c in g["capas"] if c["nombre"] == "graficos")
    assert capa["blur"] and len(list((tmp_trabajo / "graficos" / "graficos").glob("*.png"))) == tk.SUBCUADROS_BLUR * total


def test_control_negativo_excepcion_de_javascript_aborta(tmp_trabajo, monkeypatch):
    monkeypatch.setattr(composicion, "RUNTIME", composicion.RUNTIME + "\nthrow new Error('roto');\n")
    e, p = spec(duracion=1.0)
    with pytest.raises(ErrorInterno) as err:
        graf.renderizar(tmp_trabajo, e, graf.estilo_de(None, p.nombre), p, int(FPS), False, "prueba")
    assert err.value.codigo == "GRAFICOS_FALLIDOS"


def test_control_negativo_auditoria_detecta_texto_fuera_de_zona(tmp_trabajo, monkeypatch):
    e, p = spec()
    css_original = composicion._css

    def css_malo(esp, estilo):
        return css_original(esp, estilo) + ".rotulo{left:2px !important}"
    monkeypatch.setattr(composicion, "_css", css_malo)
    g = graf.renderizar(tmp_trabajo, e, graf.estilo_de(None, p.nombre), p, int(e.duracion_s * FPS), False, "prueba")
    assert any(f["regla"] == "ZONA" for f in g["fallos_auditoria"])

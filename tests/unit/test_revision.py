"""Página de revisión (US2): sin red, CSP correcta, datos escapados y decisiones todo o nada."""

import base64
import hashlib
import json
import re

import pytest

from evp import edicion
from evp.edicion import revision
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones


def datos_falsos(texto="hola"):
    return {"proyecto": "cli/pro", "propuesta_id": "e0001", "huella": "a" * 64, "estilo": "redes",
            "clips": [{"id": "k0001", "medio_id": "b" * 64, "src": "../../ingesta/x/proxy.mp4", "entrada": 0,
                       "salida": 10}],
            "editado": None,
            "cortes": [{"id": "c0001", "clip": "k0001", "ini": 1, "fin": 2, "estado": "candidato",
                        "categoria": "muletilla", "motivo": "«eh»", "confianza": 0.9, "antes": texto,
                        "dentro": "eh", "despues": "vamos", "split": 0, "edit_ini": 0.9}]}


def test_pagina_sin_red_y_con_csp_por_hash():
    html = revision.construir_pagina(datos_falsos())
    assert "http://" not in html and "https://" not in html
    csp = re.search(r'http-equiv="Content-Security-Policy" content="([^"]+)"', html).group(1)
    assert "default-src 'none'" in csp and "connect-src" not in csp and "form-action 'none'" in csp
    script = re.search(r"<script>(.*)</script>", html, re.S).group(1)
    hash_script = "'sha256-" + base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() + "'"
    assert f"script-src {hash_script}" in csp
    assert "innerHTML" not in revision.SCRIPT and "eval(" not in revision.SCRIPT


def test_control_negativo_texto_hostil_queda_escapado():
    hostil = '</script><script>alert(1)</script><img src=x onerror=alert(2)>'
    html = revision.construir_pagina(datos_falsos(hostil))
    assert "</script><script>alert(1)" not in html and "<img src=x" not in html
    bloque = re.search(r'<script id="datos" type="application/json">(.*?)</script>', html, re.S).group(1)
    assert json.loads(bloque)["cortes"][0]["antes"] == hostil


@pytest.fixture
def con_pagina(proyecto_transcrito):
    ref = proyecto_transcrito
    edicion.proponer(ref, "redes")
    r = revision.crear(ref, sin_render=True)
    return ref, r


def _decisiones(ref, prop, decisiones, **cambios):
    d = {"tipo": "evp_decisiones_revision", "version": 1, "proyecto": ref, "propuesta_id": prop["id"],
         "huella_propuesta": prop["huella"], "decisiones": decisiones}
    d.update(cambios)
    return d


def test_crear_pagina_del_proyecto(con_pagina):
    ref, r = con_pagina
    html = open(r["pagina"], encoding="utf-8").read()
    datos = json.loads(re.search(r'<script id="datos" type="application/json">(.*?)</script>', html, re.S).group(1))
    assert datos["propuesta_id"] == r["propuesta_id"] and len(datos["cortes"]) >= 5
    assert datos["clips"][0]["src"].endswith("proxy.mp4") and not datos["clips"][0]["src"].startswith("/")


def test_aplicar_decisiones_validas(con_pagina, tmp_path):
    ref, _ = con_pagina
    prop = edicion.cargar_propuesta(ref)
    ids = prop["cortes"]
    archivo = tmp_path / "decisiones.json"
    archivo.write_text(json.dumps(_decisiones(ref, prop, [{"corte": ids[0], "estado": "aprobado"},
                                                          {"corte": ids[1], "estado": "rechazado"}])))
    r = revision.aplicar(ref, archivo)
    assert r["aprobados"] == [ids[0]] and r["rechazados"] == [ids[1]]
    lt = versiones.actual(ref)
    assert lt.corte(ids[0]).estado == "aprobado" and lt.corte(ids[0]).bloqueado
    assert lt.corte(ids[2]).estado == "candidato"
    assert versiones.listar(ref)[-1]["autor"] == "usuario"


@pytest.mark.parametrize("alterar,codigo", [
    (lambda d, p: d.update(huella_propuesta="0" * 64), "HUELLA_NO_COINCIDE"),
    (lambda d, p: d.update(propuesta_id="e0999"), "PROPUESTA_NO_VIGENTE"),
    (lambda d, p: d.update(proyecto="otro/proyecto"), "DECISIONES_DE_OTRO_PROYECTO"),
    (lambda d, p: d["decisiones"].append({"corte": "c9999", "estado": "aprobado"}), "CORTE_AJENO"),
    (lambda d, p: d["decisiones"].append({"corte": p["cortes"][0], "estado": "aprobado"}), "DECISIONES_INVALIDAS"),
    (lambda d, p: d.update(extra="x"), "DECISIONES_INVALIDAS"),
    (lambda d, p: d["decisiones"][0].update(estado="borrado"), "DECISIONES_INVALIDAS"),
    (lambda d, p: d.update(decisiones=[]), "DECISIONES_VACIAS"),
])
def test_control_negativo_decisiones_alteradas_no_cambian_nada(con_pagina, tmp_path, alterar, codigo):
    ref, _ = con_pagina
    prop = edicion.cargar_propuesta(ref)
    d = _decisiones(ref, prop, [{"corte": prop["cortes"][0], "estado": "aprobado"}])
    alterar(d, prop)
    archivo = tmp_path / "d.json"
    archivo.write_text(json.dumps(d))
    antes = versiones.listar(ref)[-1]["numero"]
    with pytest.raises(ErrorValidacion) as e:
        revision.aplicar(ref, archivo)
    assert e.value.codigo == codigo
    assert versiones.listar(ref)[-1]["numero"] == antes
    assert all(c.estado == "candidato" for c in versiones.actual(ref).cortes)


def test_control_negativo_corte_ya_decidido_no_aplica_parcial(con_pagina, tmp_path):
    ref, _ = con_pagina
    prop = edicion.cargar_propuesta(ref)
    ids = prop["cortes"]
    edicion.aplicar_decisiones(ref, prop["id"], {ids[1]: "aprobado"})
    archivo = tmp_path / "d.json"
    archivo.write_text(json.dumps(_decisiones(ref, prop, [{"corte": ids[0], "estado": "aprobado"},
                                                          {"corte": ids[1], "estado": "rechazado"}])))
    with pytest.raises(ErrorValidacion) as e:
        revision.aplicar(ref, archivo)
    assert e.value.codigo == "CORTE_NO_PENDIENTE"
    assert versiones.actual(ref).corte(ids[0]).estado == "candidato"  # todo o nada


def test_control_negativo_archivo_gigante_o_enlace(con_pagina, tmp_path):
    ref, _ = con_pagina
    grande = tmp_path / "g.json"
    grande.write_bytes(b" " * (revision.MAX_BYTES + 1))
    with pytest.raises(ErrorValidacion):
        revision.aplicar(ref, grande)
    enlace = tmp_path / "enlace.json"
    enlace.symlink_to(grande)
    with pytest.raises(ErrorValidacion):
        revision.aplicar(ref, enlace)


def test_propuesta_regenerada_invalida_las_decisiones_viejas(con_pagina, tmp_path):
    ref, _ = con_pagina
    vieja = edicion.cargar_propuesta(ref)
    edicion.proponer(ref, "premium")
    archivo = tmp_path / "d.json"
    archivo.write_text(json.dumps(_decisiones(ref, vieja, [{"corte": vieja["cortes"][0], "estado": "aprobado"}])))
    with pytest.raises(ErrorValidacion) as e:
        revision.aplicar(ref, archivo)
    assert e.value.codigo == "PROPUESTA_NO_VIGENTE"

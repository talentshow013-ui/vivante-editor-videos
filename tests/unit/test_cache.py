import pytest

from evp.proyecto import cache, clientes, proyecto

SHA = "c" * 64


@pytest.fixture
def dos_proyectos(evp_home_temporal, carpeta_drive_falsa, tmp_path):
    a = clientes.crear_cliente("Cliente A", "inmobiliario", carpeta_drive_falsa)
    otra = tmp_path / "otra"
    otra.mkdir()
    b = clientes.crear_cliente("Cliente B", "inmobiliario", otra)
    return proyecto.crear_proyecto(a.id, "Uno").ref, proyecto.crear_proyecto(b.id, "Dos").ref


def test_obtener_calcula_una_sola_vez(dos_proyectos):
    ref, _ = dos_proyectos
    llamadas = []

    def calcular():
        llamadas.append(1)
        return {"tempo": 120.0}

    assert cache.obtener(ref, "ritmo", SHA, "v1", calcular) == {"tempo": 120.0}
    assert cache.obtener(ref, "ritmo", SHA, "v1", calcular) == {"tempo": 120.0}
    assert len(llamadas) == 1


def test_otra_version_o_parametros_es_otra_entrada(dos_proyectos):
    ref, _ = dos_proyectos
    cache.escribir(ref, "ritmo", SHA, "v1", {"x": 1})
    assert cache.leer(ref, "ritmo", SHA, "v2") is None
    assert cache.leer(ref, "ritmo", SHA, "v1", {"hop": 256}) is None
    assert cache.leer(ref, "ritmo", SHA, "v1") == {"x": 1}


def test_aislada_por_proyecto_y_cliente(dos_proyectos):
    a, b = dos_proyectos
    cache.escribir(a, "room_tone", SHA, "v1", {"nivel": -52})
    assert cache.leer(b, "room_tone", SHA, "v1") is None
    assert str(cache.carpeta(a)).startswith(str(proyecto.carpeta(a)))


def test_entrada_corrupta_se_descarta(dos_proyectos):
    ref, _ = dos_proyectos
    cache.escribir(ref, "ritmo", SHA, "v1", {"x": 1})
    ruta = next(cache.carpeta(ref).rglob("*.json"))
    ruta.write_text("{roto", encoding="utf-8")
    assert cache.leer(ref, "ritmo", SHA, "v1") is None
    assert not ruta.exists()


def test_control_negativo_clave_suplantada(dos_proyectos):
    """Un archivo con otra clave dentro (copiado o manipulado) no se acepta."""
    ref, _ = dos_proyectos
    cache.escribir(ref, "ritmo", SHA, "v1", {"x": 1})
    cache.escribir(ref, "ritmo", SHA, "v2", {"x": 2})
    r1 = cache.carpeta(ref) / "ritmo" / f"{cache.clave('ritmo', SHA, 'v1')}.json"
    r2 = cache.carpeta(ref) / "ritmo" / f"{cache.clave('ritmo', SHA, 'v2')}.json"
    r1.write_bytes(r2.read_bytes())
    assert cache.leer(ref, "ritmo", SHA, "v1") is None


def test_limpiar_y_cerrar_con_borrado(dos_proyectos):
    ref, _ = dos_proyectos
    cache.escribir(ref, "ritmo", SHA, "v1", {"x": 1})
    assert cache.limpiar(ref) == 1 and not cache.carpeta(ref).exists()
    cache.escribir(ref, "ritmo", SHA, "v1", {"x": 1})
    proyecto.cerrar(ref, borrar_derivados=True)
    assert not cache.carpeta(ref).exists()


def test_control_negativo_espacio_con_ruta(dos_proyectos):
    ref, _ = dos_proyectos
    with pytest.raises(ValueError):
        cache.escribir(ref, "../fuera", SHA, "v1", {})

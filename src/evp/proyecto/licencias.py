"""Registro de licencias de música, stock y efectos por cliente (constitución VI, FR-221).

Sin licencia registrada (texto, usos permitidos y prueba) no se usa el material. La prueba es una ruta local
o una URL que se ANOTA: el sistema nunca la descarga (guardia de red).
"""

from __future__ import annotations

from datetime import UTC, date, datetime
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError

from evp.errores import ErrorValidacion
from evp.modelo_base import Modelo, Sha256, TextoNFC
from evp.proyecto import almacen
from evp.proyecto.clientes import cargar_cliente, carpeta_cliente

Uso = Literal["redes", "publicidad", "youtube", "tv"]


class Licencia(Modelo):
    medio_id: Sha256
    titulo: TextoNFC = Field(min_length=1, max_length=200)
    tipo: Literal["musica", "stock_video", "efecto"]
    licencia: TextoNFC = Field(min_length=1, max_length=2000)
    usos: list[Uso] = Field(min_length=1)
    prueba: TextoNFC = Field(min_length=3, max_length=1000)
    vence: date | None = None
    registrado: str


def _ruta(cliente_id: str) -> Path:
    return carpeta_cliente(cliente_id) / "licencias.json"


def listar(cliente_id: str) -> list[Licencia]:
    ruta = _ruta(cliente_id)
    if not ruta.exists():
        return []
    return [Licencia.model_validate(x) for x in almacen.leer_json(ruta)]


def registrar(cliente_id: str, medio_id: str, titulo: str, tipo: str, licencia: str, usos: list[str],
              prueba: str, vence: str | None = None) -> Licencia:
    cargar_cliente(cliente_id)
    try:
        nueva = Licencia(medio_id=medio_id, titulo=titulo, tipo=tipo, licencia=licencia, usos=usos, prueba=prueba,
                         vence=vence, registrado=datetime.now(UTC).isoformat(timespec="seconds"))
    except ValidationError as e:
        detalles = "; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors())
        raise ErrorValidacion("LICENCIA_INVALIDA", f"Licencia incompleta o inválida: {detalles}") from e
    ruta = _ruta(cliente_id)
    with almacen.bloqueo(ruta):
        actuales = [x for x in listar(cliente_id) if x.medio_id != medio_id]
        almacen.escribir_json_atomico(ruta, [x.model_dump(mode="json") for x in [*actuales, nueva]])
    return nueva


def estado(cliente_id: str, medio_id: str, uso: str, hoy: date | None = None) -> str:
    """`vigente` | `sin_licencia` | `vencida` | `uso_no_permitido`."""
    lic = next((x for x in listar(cliente_id) if x.medio_id == medio_id), None)
    if lic is None:
        return "sin_licencia"
    if lic.vence is not None and lic.vence < (hoy or date.today()):
        return "vencida"
    if uso not in lic.usos:
        return "uso_no_permitido"
    return "vigente"


USO_DE_DESTINO = {"redes": "redes", "youtube": "youtube"}


# --- CLI ---------------------------------------------------------------------------------------
def cli_registrar(args) -> dict:
    usos = [u.strip() for u in args.usos.split(",") if u.strip()]
    lic = registrar(args.cliente, args.medio, args.titulo, args.tipo, args.licencia, usos, args.prueba, args.vence)
    return {"licencia": lic.model_dump(mode="json"),
            "resumen_es": f"✅ Licencia registrada: «{lic.titulo}» ({', '.join(lic.usos)})."}


def cli_listar(args) -> dict:
    lista = listar(args.cliente)
    lineas = [f" • {x.titulo} [{x.tipo}] usos: {', '.join(x.usos)}" + (f" · vence {x.vence}" if x.vence else "")
              for x in lista]
    return {"licencias": [x.model_dump(mode="json") for x in lista],
            "resumen_es": f"{len(lista)} licencia(s)." + ("\n" + "\n".join(lineas) if lineas else "")}

"""Brief del video (FR-501/502, research R501): lo que el usuario pidió y lo que el agente dedujo, a la vista.

Cada campo es `{valor, estado, origen}`:
- `estado`: `confirmado` o `inferido` (lo que el agente dedujo sin que se lo dijeran, «pendiente de confirmar»);
- `origen`: `usuario` o `agente`. Un campo inferido siempre es del agente; si después el usuario lo confirma sigue
  siendo «lo que decidí yo» en el resumen de la puerta.
La CLI valida y guarda; la entrevista la conduce el agente en la conversación. La huella solo mira los VALORES.
"""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Annotated, Any, Literal

from pydantic import Field, TypeAdapter, ValidationError

from evp.direccion import carpeta
from evp.errores import ErrorValidacion
from evp.modelo_base import Modelo, TextoNFC
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.proyecto.clientes import Nicho, cargar_cliente

Plataforma = Literal["reels", "tiktok", "shorts", "youtube", "whatsapp", "web", "tv"]
Formato = Literal["9:16", "16:9", "4:5", "1:1"]
Personalidad = Literal["clinico_sereno", "lujo_editorial", "arquitectonico", "cine_epico", "social_premium"]
VERTICALES = {"reels", "tiktok", "shorts", "whatsapp"}


class Beat(Modelo):
    inicio_s: float = Field(ge=0)
    fin_s: float = Field(gt=0)
    nombre: TextoNFC = Field(min_length=2, max_length=40)
    descripcion: TextoNFC = Field(default="", max_length=300)


def _texto(a: int, b: int):
    return TypeAdapter(Annotated[TextoNFC, Field(min_length=a, max_length=b)])


CAMPOS: dict[str, tuple[str, TypeAdapter, bool]] = {   # nombre en español, validador, obligatorio
    "objetivo": ("objetivo", _texto(5, 300), True),
    "nicho": ("nicho", TypeAdapter(Nicho), True),
    "plataformas": ("plataformas", TypeAdapter(Annotated[list[Plataforma], Field(min_length=1, max_length=7)]), True),
    "formatos": ("formatos", TypeAdapter(Annotated[list[Formato], Field(min_length=1, max_length=4)]), True),
    "duracion_s": ("duración objetivo", TypeAdapter(Annotated[float, Field(ge=3, le=3600)]), True),
    "publico": ("público", _texto(3, 300), True),
    "mensaje_clave": ("mensaje clave", _texto(3, 300), True),
    "cta": ("llamada a la acción (CTA)", _texto(2, 200), True),
    "beats": ("beats con tiempos", TypeAdapter(Annotated[list[Beat], Field(min_length=1, max_length=60)]), True),
    "personalidad": ("personalidad de motion", TypeAdapter(Personalidad), False),
    "material": ("material disponible", _texto(0, 1000), False),
    "restricciones": ("restricciones", TypeAdapter(Annotated[list[Annotated[TextoNFC, Field(min_length=2,
                                                                                               max_length=300)]],
                                                             Field(max_length=30)]), False),
    "moneda": ("moneda", TypeAdapter(Annotated[str, Field(pattern=r"^[A-Z]{3}$")]), False),
    "pais": ("país", TypeAdapter(Annotated[str, Field(pattern=r"^[A-Z]{2}$")]), False),
    "plantilla": ("plantilla", TypeAdapter(Annotated[str, Field(pattern=r"^[a-z]+\.[a-z_]+$")]), False),
}


class Campo(Modelo):
    valor: Any
    estado: Literal["confirmado", "inferido"]
    origen: Literal["usuario", "agente"] | None = None


def ruta(ref: str) -> Path:
    return carpeta(ref) / "brief.json"


def huella(brief: dict) -> str:
    return almacen.sha256_de_json({k: c["valor"] for k, c in sorted(brief["campos"].items())})


def pendientes(brief: dict) -> list[str]:
    return [k for k, c in brief["campos"].items() if c["estado"] == "inferido"]


def cargar(ref: str) -> dict | None:
    proy.cargar(ref)  # el proyecto debe existir
    r = ruta(ref)
    return almacen.leer_json(r) if r.exists() else None


def validar(datos: dict, previo: dict | None = None, nicho_cliente: str | None = None) -> tuple[dict, list[dict]]:
    """→ (campos normalizados, avisos). Errores con la lista de lo que falta, en español."""
    if not isinstance(datos, dict) or not isinstance(datos.get("campos"), dict):
        raise ErrorValidacion("BRIEF_INVALIDO", "El brief debe ser un JSON con «campos»: {campo: {valor, estado}}.")
    brutos = datos["campos"]
    extra = sorted(set(brutos) - set(CAMPOS))
    if extra:
        raise ErrorValidacion("BRIEF_INVALIDO", f"Campos desconocidos en el brief: {', '.join(extra)}.")
    faltan = [CAMPOS[k][0] for k, (_, _, oblig) in CAMPOS.items() if oblig and k not in brutos]
    if faltan:
        raise ErrorValidacion("BRIEF_INCOMPLETO", f"Al brief le falta: {', '.join(faltan)}.", {"faltan": faltan})
    anteriores = (previo or {}).get("campos", {})
    campos: dict[str, dict] = {}
    for k, bruto in brutos.items():
        nombre, validador, _ = CAMPOS[k]
        try:
            c = Campo.model_validate(bruto)
            valor = validador.dump_python(validador.validate_python(c.valor), mode="json")
        except (ValidationError, ValueError) as e:
            raise ErrorValidacion("BRIEF_INVALIDO", f"El campo «{nombre}» no es válido.", {"campo": k}) from e
        if c.estado == "inferido" and c.origen == "usuario":
            raise ErrorValidacion("BRIEF_INVALIDO", f"«{nombre}»: un campo inferido lo dedujo el agente, no el "
                                                    "usuario.")
        antes = anteriores.get(k)
        origen = c.origen or ("agente" if c.estado == "inferido" or (
            antes and antes.get("origen") == "agente" and antes.get("valor") == valor) else "usuario")
        campos[k] = {"valor": valor, "estado": c.estado, "origen": origen}
    _validar_beats(campos["beats"]["valor"], campos["duracion_s"]["valor"])
    if "plantilla" in campos:
        from evp.plantillas.catalogo import PLANTILLAS

        if campos["plantilla"]["valor"] not in PLANTILLAS:
            raise ErrorValidacion("BRIEF_INVALIDO", f"La plantilla «{campos['plantilla']['valor']}» no existe.")
    return campos, _avisos(campos, nicho_cliente)


def _validar_beats(beats: list[dict], duracion: float) -> None:
    previo_fin = 0.0
    for i, b in enumerate(beats, 1):
        if b["fin_s"] <= b["inicio_s"]:
            raise ErrorValidacion("BEATS_INVALIDOS", f"El beat {i} («{b['nombre']}») termina antes de empezar.")
        if b["inicio_s"] < previo_fin - 1e-6:
            raise ErrorValidacion("BEATS_INVALIDOS", f"El beat {i} («{b['nombre']}») se solapa con el anterior o "
                                                     "está fuera de orden.")
        if b["fin_s"] > duracion * 1.1 + 1e-6:
            raise ErrorValidacion("BEATS_INVALIDOS", f"El beat {i} («{b['nombre']}») termina después de la duración "
                                                     f"del video ({duracion:g} s).")
        previo_fin = b["fin_s"]


def _avisos(campos: dict, nicho_cliente: str | None) -> list[dict]:
    avisos = []
    moneda = campos.get("moneda", {}).get("valor", "COP")
    pais = campos.get("pais", {}).get("valor", "CO")
    if moneda != "COP" or pais != "CO":
        avisos.append({"codigo": "FUERA_DE_JURISDICCION",
                       "mensaje_es": f"Brief en {moneda}/{pais}: el checklist legal está hecho para Colombia; "
                                     "valida las reglas del país con un abogado."})
    plataformas, formatos = set(campos["plataformas"]["valor"]), set(campos["formatos"]["valor"])
    if plataformas & VERTICALES and "9:16" not in formatos:
        avisos.append({"codigo": "FORMATO_PLATAFORMA", "mensaje_es": "Reels, TikTok, Shorts y WhatsApp piden 9:16 y "
                                                                     "no está entre los formatos."})
    if "youtube" in plataformas and "16:9" not in formatos:
        avisos.append({"codigo": "FORMATO_PLATAFORMA", "mensaje_es": "YouTube pide 16:9 y no está entre los formatos."})
    if nicho_cliente and campos["nicho"]["valor"] != nicho_cliente:
        avisos.append({"codigo": "NICHO_DISTINTO", "mensaje_es": f"El brief dice «{campos['nicho']['valor']}» y el "
                                                                 f"cliente es «{nicho_cliente}»."})
    beats = campos["beats"]["valor"]
    if beats and beats[-1]["fin_s"] < 0.9 * campos["duracion_s"]["valor"]:
        avisos.append({"codigo": "BEATS_CORTOS", "mensaje_es": "Los beats no cubren el 90 % de la duración objetivo."})
    return avisos


def guardar(ref: str, datos: dict) -> dict:
    p = proy.cargar(ref)
    destino = ruta(ref)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with almacen.bloqueo(destino):
        campos, avisos = validar(datos, cargar(ref), cargar_cliente(p.cliente_id).nicho)
        brief = {"tipo": "evp_brief", "version": 1, "campos": campos,
                 "actualizado": datetime.now(UTC).isoformat(timespec="seconds")}
        brief["huella"] = huella(brief)
        almacen.escribir_json_atomico(destino, brief)
    return {"brief": brief, "pendientes": pendientes(brief), "avisos": avisos}


def confirmar(ref: str, nombres: list[str]) -> dict:
    """Solo por instrucción explícita del usuario: pasa campos inferidos a confirmados (el valor no cambia)."""
    destino = ruta(ref)
    with almacen.bloqueo(destino):
        brief = cargar(ref)
        if brief is None:
            raise ErrorValidacion("SIN_BRIEF", "Este proyecto aún no tiene brief (`evp brief guardar`).")
        desconocidos = [n for n in nombres if n not in brief["campos"]]
        if desconocidos:
            raise ErrorValidacion("CAMPO_NO_EXISTE", f"El brief no tiene: {', '.join(desconocidos)}.")
        for n in nombres:
            brief["campos"][n]["estado"] = "confirmado"
        brief["actualizado"] = datetime.now(UTC).isoformat(timespec="seconds")
        almacen.escribir_json_atomico(destino, brief)
    return {"brief": brief, "pendientes": pendientes(brief)}


def _corto(v: Any) -> str:
    if isinstance(v, list):
        if v and isinstance(v[0], dict) and "nombre" in v[0]:
            return " → ".join(f"{b['nombre']} ({b['inicio_s']:g}–{b['fin_s']:g} s)" for b in v)
        return ", ".join(map(str, v))
    return str(v)


def decisiones(brief: dict) -> dict:
    """«Lo que pediste / lo que decidí yo» del brief."""
    pediste, decidi = [], []
    for k, c in brief["campos"].items():
        linea = f"{CAMPOS[k][0]}: {_corto(c['valor'])}"
        (decidi if c["origen"] == "agente" else pediste).append(
            linea + (" (pendiente de confirmar)" if c["estado"] == "inferido" else ""))
    return {"pediste": pediste, "decidi_yo": decidi}


# --- CLI ---------------------------------------------------------------------------------------
def _leer_archivo(archivo: str) -> dict:
    a = Path(archivo).expanduser()
    if not a.is_file() or a.is_symlink() or a.stat().st_size > 200_000:
        raise ErrorValidacion("BRIEF_INVALIDO", "No encuentro el archivo del brief (o es un enlace o es muy grande).")
    try:
        return json.loads(a.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        raise ErrorValidacion("BRIEF_INVALIDO", "El archivo del brief no es JSON válido.") from e


def _resumen(brief: dict, avisos: list[dict] | None = None, titulo: str = "📝 Brief guardado.") -> str:
    d = decisiones(brief)
    faltan = pendientes(brief)
    partes = [titulo, "**Lo que pediste:**", *(f"• {x}" for x in d["pediste"])]
    if d["decidi_yo"]:
        partes += ["**Lo que decidí yo:**", *(f"• {x}" for x in d["decidi_yo"])]
    partes.append(f"⏳ Pendiente de confirmar: {', '.join(CAMPOS[k][0] for k in faltan)}." if faltan
                  else "✅ Nada pendiente: el brief puede pasar a la puerta 1 cuando lo apruebes.")
    partes += [f"⚠️ {a['mensaje_es']}" for a in avisos or []]
    return "\n".join(partes)


def cli_guardar(args) -> dict:
    r = guardar(args.proyecto, _leer_archivo(args.archivo))
    return {**r, "resumen_es": _resumen(r["brief"], r["avisos"])}


def cli_mostrar(args) -> dict:
    b = cargar(args.proyecto)
    if b is None:
        raise ErrorValidacion("SIN_BRIEF", "Este proyecto aún no tiene brief (`evp brief guardar`).")
    return {"brief": b, "pendientes": pendientes(b), "decisiones": decisiones(b),
            "resumen_es": _resumen(b, titulo="📝 Brief del proyecto.")}


def cli_confirmar(args) -> dict:
    r = confirmar(args.proyecto, args.campo)
    return {**r, "resumen_es": _resumen(r["brief"], titulo="✅ Campos confirmados por el usuario.")}

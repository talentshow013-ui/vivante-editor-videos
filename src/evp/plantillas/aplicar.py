"""Aplicar una plantilla (FR-602/603): borrador de brief con TODO inferido y la lista de lo que falta preguntar.

No pisa lo que el usuario ya confirmó (salvo `--reemplazar`). La plantilla no sabe el objetivo, el público ni el
mensaje: el agente los pregunta en la entrevista y guarda el brief con `evp brief guardar --archivo <borrador>`.
"""

from __future__ import annotations

from evp.direccion import brief as mod_brief
from evp.direccion import carpeta
from evp.errores import ErrorValidacion
from evp.plantillas.catalogo import PLANTILLAS, Plantilla, listar
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.proyecto.clientes import cargar_cliente


def plantilla(pid: str) -> Plantilla:
    p = PLANTILLAS.get(pid)
    if p is None:
        raise ErrorValidacion("PLANTILLA_NO_EXISTE", f"No existe la plantilla «{pid}». Opciones: "
                                                     f"{', '.join(sorted(PLANTILLAS))}.")
    return p


def _corto(texto: str, n: int = 300) -> str:
    return texto if len(texto) <= n else texto[: n - 1].rstrip() + "…"


def campos_de(pl: Plantilla) -> dict:
    return {"plantilla": pl.id, "nicho": pl.nicho, "plataformas": list(pl.plataformas), "formatos": [pl.formato],
            "duracion_s": pl.duracion_s, "personalidad": pl.personalidad, "cta": pl.cta,
            "beats": [{"inicio_s": b.inicio_s, "fin_s": b.fin_s, "nombre": b.nombre, "descripcion": _corto(b.imagen)}
                      for b in pl.beats],
            "restricciones": [_corto(x) for x in pl.legal]}


def aplicar(ref: str, pid: str, reemplazar: bool = False) -> dict:
    pl = plantilla(pid)
    p = proy.cargar(ref)
    nicho = cargar_cliente(p.cliente_id).nicho
    avisos = []
    if pl.nicho != nicho:
        avisos.append({"codigo": "PLANTILLA_DE_OTRO_NICHO", "mensaje_es": f"La plantilla es de «{pl.nicho}» y el "
                                                                          f"cliente es «{nicho}»."})
    actual = mod_brief.cargar(ref)
    campos = dict(actual["campos"]) if actual else {}
    respetados = []
    for k, v in campos_de(pl).items():
        previo = campos.get(k)
        if previo and previo["estado"] == "confirmado" and not reemplazar:
            respetados.append(k)
            continue
        campos[k] = {"valor": v, "estado": "inferido", "origen": "agente"}
    faltan = [mod_brief.CAMPOS[k][0] for k, (_, _, oblig) in mod_brief.CAMPOS.items() if oblig and k not in campos]
    destino = carpeta(ref) / "brief.borrador.json"
    destino.parent.mkdir(parents=True, exist_ok=True)
    with almacen.bloqueo(destino):
        almacen.escribir_json_atomico(destino, {"campos": campos})
    return {"borrador": str(destino), "plantilla": resumen(pl), "faltan_preguntar": faltan,
            "respetados": respetados, "_advertencias": avisos}


def resumen(pl: Plantilla) -> dict:
    return {"id": pl.id, "nombre": pl.nombre, "nicho": pl.nicho, "formato": pl.formato, "duracion_s": pl.duracion_s,
            "estilo_corte": pl.estilo_corte, "asl_s": list(pl.asl_s), "personalidad": pl.personalidad,
            "musica": pl.musica, "look": pl.look,
            "beats": [f"{b.inicio_s:g}–{b.fin_s:g} s {b.nombre}" for b in pl.beats],
            "legal": list(pl.legal), "fuente": pl.fuente}


# --- CLI ---------------------------------------------------------------------------------------
def cli_listar(args) -> dict:
    lista = listar(args.nicho)
    lineas = [f"🎬 {x.id}: {x.nombre} · {x.duracion_s:g} s · {x.formato} · {x.estilo_corte}" for x in lista]
    return {"plantillas": [resumen(x) for x in lista], "resumen_es": "\n".join(lineas) or "No hay plantillas."}


def cli_mostrar(args) -> dict:
    pl = plantilla(args.id)
    r = resumen(pl)
    texto = [f"🎬 {pl.nombre} ({pl.id}) — {pl.duracion_s:g} s · {pl.formato} · ritmo {pl.asl_s[0]:g}–{pl.asl_s[1]:g} s "
             f"por plano · {pl.personalidad}", *(f"• {b}" for b in r["beats"]),
             f"🎵 {pl.musica} · 🎨 {pl.look}", *(f"⚖︎ {x}" for x in pl.legal), f"Fuente: {pl.fuente}"]
    return {"plantilla": r, "resumen_es": "\n".join(texto)}


def cli_aplicar(args) -> dict:
    r = aplicar(args.proyecto, args.id, args.reemplazar)
    partes = [f"📝 Borrador del brief desde «{r['plantilla']['nombre']}» en {r['borrador']}.",
              "Todo lo que salió de la plantilla está INFERIDO: confírmalo con el usuario."]
    if r["respetados"]:
        partes.append(f"Respeté lo que ya confirmaste: {', '.join(r['respetados'])}.")
    if r["faltan_preguntar"]:
        partes.append(f"Falta preguntar: {', '.join(r['faltan_preguntar'])}. Complétalo y guárdalo con "
                      "`evp brief guardar --archivo <borrador>`.")
    return {**r, "resumen_es": "\n".join(partes)}

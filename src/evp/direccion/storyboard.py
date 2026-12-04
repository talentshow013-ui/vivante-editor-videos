"""Storyboard con beats al segundo (FR-503): qué se ve, qué se dice, qué gráfico (y por qué) y las notas legales.

- `esqueleto`: sale de los beats del brief APROBADO (puerta 1 vigente) y lleva las notas legales del nicho.
- `guardar`: valida bloques ordenados, sin solapes ni huecos, que cubren la duración del brief (±10 %).
- `pagina`: página local estática (sin red y SIN scripts; CSP por hash) con miniaturas de las tomas extraídas en la
  mini VM, incrustadas como data: (nunca rutas a Drive).
"""

from __future__ import annotations

import base64
import hashlib
import html
import json
import subprocess
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError

from evp import config
from evp.direccion import brief as mod_brief
from evp.direccion import carpeta
from evp.errores import ErrorInterno, ErrorValidacion
from evp.modelo_base import Modelo, Sha256, TextoNFC
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.proyecto.clientes import cargar_cliente
from evp.seguridad.contenedor import Montaje, por_defecto

OPEN_BIN = "/usr/bin/open"
HUECO_MAX_S = 0.5
MAX_MINIATURAS = 60
NOTAS_LEGALES = {
    "clinica_estetica": ["Leyenda «Resultados individuales. Pueden variar.» (Ley 1480)",
                         "Credencial del profesional si aparece (Ley 23 de 1981)",
                         "Sin menores; antes/después sin retoque"],
    "clinica_medica": ["Credencial del profesional: nombre, especialidad, universidad y registro (Ley 23 de 1981)",
                       "Sin promesas de resultado ni marcas de medicamentos"],
    "inmobiliario": ["Preventa: área privada (m²), precio en COP y ubicación (Circular SIC 004 de 2024)",
                     "Renders rotulados como «imagen de referencia»"],
}


class Toma(Modelo):
    medio_id: Sha256
    tiempo_s: float = Field(ge=0)


class GraficoSB(Modelo):
    tipo: Literal["rotulo", "titulo", "cifra", "legal", "subtitulos"]
    texto: TextoNFC = Field(min_length=1, max_length=300)
    motivo: TextoNFC = Field(min_length=3, max_length=300)


class Bloque(Modelo):
    id: str = Field(pattern=r"^b[0-9]{2,3}$")
    inicio_s: float = Field(ge=0)
    fin_s: float = Field(gt=0)
    beat: TextoNFC | None = Field(default=None, max_length=40)
    imagen: TextoNFC = Field(min_length=3, max_length=600)
    toma: Toma | None = None
    audio: TextoNFC = Field(min_length=3, max_length=600)
    grafico: GraficoSB | None = None
    legal: list[TextoNFC] = Field(default_factory=list, max_length=10)


class Storyboard(Modelo):
    tipo: Literal["evp_storyboard"]
    version: Literal[1] = 1
    brief_huella: Sha256
    bloques: list[Bloque] = Field(min_length=1, max_length=120)


def ruta(ref: str) -> Path:
    return carpeta(ref) / "storyboard.json"


def huella(sb: dict) -> str:
    return almacen.sha256_de_json({k: v for k, v in sb.items() if k not in ("huella", "actualizado")})


def cargar(ref: str) -> dict | None:
    r = ruta(ref)
    return almacen.leer_json(r) if r.exists() else None


def _brief_aprobado(ref: str) -> dict:
    from evp.direccion import puertas

    if puertas.estado(ref)["brief"]["estado"] != "vigente":
        raise ErrorValidacion("PUERTA_ANTERIOR_NO_VIGENTE", "El storyboard sale del brief APROBADO: primero aprueba "
                                                            "el brief (puerta 1).")
    return mod_brief.cargar(ref)


def esqueleto(ref: str) -> dict:
    b = _brief_aprobado(ref)
    p = proy.cargar(ref)
    nicho = cargar_cliente(p.cliente_id).nicho
    beats = b["campos"]["beats"]["valor"]
    duracion = b["campos"]["duracion_s"]["valor"]
    sugerencias = _sugerencias(b)
    bloques = []
    for i, bt in enumerate(beats, 1):
        fin = bt["fin_s"] if i < len(beats) else max(bt["fin_s"], duracion)
        inicio = bloques[-1]["fin_s"] if bloques else 0.0
        s = sugerencias.get(bt["nombre"])
        bloques.append({"id": f"b{i:02d}", "inicio_s": inicio, "fin_s": fin, "beat": bt["nombre"],
                        "imagen": s.imagen if s else f"Por definir: {bt['descripcion'] or bt['nombre']}",
                        "toma": None, "audio": s.sonido if s else "Por definir",
                        "grafico": s.grafico.model_dump() if s and s.grafico else None,
                        "legal": list(s.legal) if s else []})
    notas = NOTAS_LEGALES.get(nicho, [])
    if notas:
        bloques[-1]["legal"] = list(dict.fromkeys([*bloques[-1]["legal"], *notas]))[:10]
    sb = {"tipo": "evp_storyboard", "version": 1, "brief_huella": b["huella"], "bloques": bloques}
    borrador = carpeta(ref) / "storyboard.borrador.json"
    with almacen.bloqueo(borrador):
        almacen.escribir_json_atomico(borrador, sb)
    return {"borrador": str(borrador), "storyboard": sb}


def _sugerencias(b: dict) -> dict:
    """Beats de la plantilla del brief (fase 6), por nombre: qué se ve, qué suena, gráfico con motivo y legal."""
    pid = b["campos"].get("plantilla", {}).get("valor")
    if not pid:
        return {}
    from evp.plantillas.catalogo import PLANTILLAS

    pl = PLANTILLAS.get(pid)
    return {x.nombre: x for x in pl.beats} if pl else {}


def validar(ref: str, datos: dict) -> dict:
    try:
        sb = Storyboard.model_validate(datos)
    except ValidationError as e:
        if any("grafico" in map(str, x["loc"]) and "motivo" in map(str, x["loc"]) for x in e.errors()):
            raise ErrorValidacion("GRAFICO_SIN_MOTIVO", "Cada gráfico del storyboard necesita su motivo (Q33).") from e
        detalle = "; ".join(f"{'.'.join(map(str, x['loc']))}: {x['msg']}" for x in e.errors()[:5])
        raise ErrorValidacion("STORYBOARD_INVALIDO", f"Storyboard inválido: {detalle}") from e
    b = mod_brief.cargar(ref)
    if b is None:
        raise ErrorValidacion("SIN_BRIEF", "El storyboard necesita un brief (`evp brief guardar`).")
    if sb.brief_huella != b["huella"]:
        raise ErrorValidacion("STORYBOARD_DE_OTRO_BRIEF", "Este storyboard se hizo sobre otra versión del brief: "
                                                          "genera el esqueleto de nuevo (`evp storyboard esqueleto`).")
    ids = [x.id for x in sb.bloques]
    if len(set(ids)) != len(ids):
        raise ErrorValidacion("STORYBOARD_INVALIDO", "Hay bloques con el mismo id.")
    fin_previo = 0.0
    for x in sb.bloques:
        if x.fin_s <= x.inicio_s:
            raise ErrorValidacion("STORYBOARD_INVALIDO", f"El bloque {x.id} termina antes de empezar.")
        if x.inicio_s < fin_previo - 1e-6:
            raise ErrorValidacion("BLOQUES_SOLAPADOS", f"El bloque {x.id} se solapa con el anterior o está fuera de "
                                                       "orden.")
        if x.inicio_s - fin_previo > HUECO_MAX_S + 1e-6:
            raise ErrorValidacion("HUECO_EN_STORYBOARD", f"Antes del bloque {x.id} quedan "
                                                         f"{x.inicio_s - fin_previo:.1f} s sin nada.")
        fin_previo = x.fin_s
    duracion = b["campos"]["duracion_s"]["valor"]
    if abs(fin_previo - duracion) > 0.1 * duracion + 1e-6:
        raise ErrorValidacion("DURACION_FUERA_DEL_BRIEF", f"El storyboard dura {fin_previo:g} s y el brief pide "
                                                          f"{duracion:g} s (±10 %).")
    p = proy.cargar(ref)
    medios = {m.id: m for m in p.medios}
    for x in sb.bloques:
        if x.toma is not None:
            m = medios.get(x.toma.medio_id)
            if m is None or (m.datos_tecnicos and x.toma.tiempo_s > m.datos_tecnicos.duracion_s):
                raise ErrorValidacion("TOMA_NO_EXISTE", f"La toma del bloque {x.id} no existe en el proyecto.")
    return sb.model_dump(mode="json")


def guardar(ref: str, datos: dict) -> dict:
    sb = validar(ref, datos)
    sb["huella"] = huella(sb)
    destino = ruta(ref)
    with almacen.bloqueo(destino):
        almacen.escribir_json_atomico(destino, sb)
    (carpeta(ref) / "storyboard.borrador.json").unlink(missing_ok=True)
    return sb


def decisiones(sb: dict, b: dict | None) -> dict:
    beats = {x["nombre"] for x in (b or {}).get("campos", {}).get("beats", {}).get("valor", [])}
    pediste = [f"beat «{x['beat']}» ({x['inicio_s']:g}–{x['fin_s']:g} s)" for x in sb["bloques"] if x["beat"] in beats]
    decidi = []
    for x in sb["bloques"]:
        if x["grafico"]:
            g = x["grafico"]
            decidi.append(f"{x['id']}: {g['tipo']} «{g['texto'][:40]}» — {g['motivo']}")
        if x["toma"]:
            decidi.append(f"{x['id']}: toma en {x['toma']['tiempo_s']:g} s — {x['imagen'][:60]}")
    return {"pediste": pediste, "decidi_yo": decidi}


# --- Página ------------------------------------------------------------------------------------
def _miniaturas(ref: str, sb: dict) -> dict[str, str]:
    """bloque → data:image/jpeg;base64 (extraída del proxy dentro de la mini VM, sin red)."""
    from evp.render.ejecutar import _entrada_de

    p = proy.cargar(ref)
    medios = {m.id: m for m in p.medios}
    tmp = carpeta(ref) / ".miniaturas"
    tmp.mkdir(parents=True, exist_ok=True)
    salida: dict[str, str] = {}
    try:
        for x in [b for b in sb["bloques"] if b["toma"]][:MAX_MINIATURAS]:
            m = medios[x["toma"]["medio_id"]]
            entrada = _entrada_de(ref, m, "previsualizacion")
            if not entrada.exists():
                continue
            destino = f"{x['id']}.jpg"
            r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
                "ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{x['toma']['tiempo_s']:.3f}",
                "-i", f"/entrada/{entrada.name}", "-frames:v", "1", "-vf", "scale=320:-2", "-q:v", "4",
                f"/salida/{destino}"], montajes=[Montaje(entrada.parent, "/entrada")], salida_rw=tmp, timeout_s=300)
            if r.codigo != 0 or not (tmp / destino).exists():
                raise ErrorInterno("MINIATURA_FALLIDA", f"No se pudo sacar la miniatura del bloque {x['id']}.")
            salida[x["id"]] = "data:image/jpeg;base64," + base64.b64encode((tmp / destino).read_bytes()).decode()
    finally:
        for f in tmp.glob("*.jpg"):
            f.unlink(missing_ok=True)
        if tmp.exists() and not any(tmp.iterdir()):
            tmp.rmdir()
    return salida


CSS = """*{box-sizing:border-box;margin:0}body{font:15px/1.45 Helvetica,Arial,sans-serif;
background:#111;color:#eee;padding:24px}h1{font-size:20px;margin-bottom:4px}p.sub{color:#aaa;margin-bottom:20px}
.b{display:grid;grid-template-columns:200px 1fr;gap:16px;padding:14px 0;border-top:1px solid #333}
.t{color:#9ab;font-variant-numeric:tabular-nums}.img{width:200px;aspect-ratio:16/9;background:#222;object-fit:cover;
border-radius:4px}.v{aspect-ratio:9/16;width:120px}.k{color:#888;font-size:12px;text-transform:uppercase;
letter-spacing:.06em;margin-top:6px}.legal{color:#e9c46a}@media(max-width:640px){.b{grid-template-columns:1fr}}"""


def _e(t: str) -> str:
    return html.escape(t, quote=True)


def construir_pagina(sb: dict, titulo: str, miniaturas: dict[str, str]) -> str:
    filas = []
    for x in sb["bloques"]:
        img = (f'<img class="img" alt="toma del bloque {_e(x["id"])}" src="{miniaturas[x["id"]]}">'
               if x["id"] in miniaturas else '<div class="img"></div>')
        g = x["grafico"]
        filas.append(
            f'<section class="b">{img}<div><div class="t">{_e(x["id"])} · {x["inicio_s"]:.1f}–{x["fin_s"]:.1f} s'
            + (f" · {_e(x['beat'])}" if x["beat"] else "") + "</div>"
            f'<div class="k">Imagen</div><div>{_e(x["imagen"])}</div>'
            f'<div class="k">Audio</div><div>{_e(x["audio"])}</div>'
            + (f'<div class="k">Gráfico</div><div>{_e(g["tipo"])}: «{_e(g["texto"])}» — {_e(g["motivo"])}</div>'
               if g else "")
            + "".join(f'<div class="legal">⚖︎ {_e(n)}</div>' for n in x["legal"]) + "</div></section>")
    estilo = "'sha256-" + base64.b64encode(hashlib.sha256(CSS.encode()).digest()).decode() + "'"
    csp = f"default-src 'none'; img-src data:; style-src {estilo}; base-uri 'none'; form-action 'none'"
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" '
            f'content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="{csp}">'
            f"<title>Storyboard</title><style>{CSS}</style></head><body><h1>{_e(titulo)}</h1>"
            f'<p class="sub">{len(sb["bloques"])} bloques · {sb["bloques"][-1]["fin_s"]:.1f} s · archivo local, sin '
            f"red</p>{''.join(filas)}</body></html>")


def pagina(ref: str, abrir: bool = False) -> dict:
    sb = cargar(ref)
    if sb is None:
        raise ErrorValidacion("SIN_STORYBOARD", "Primero guarda el storyboard (`evp storyboard guardar`).")
    p = proy.cargar(ref)
    destino = carpeta(ref) / "storyboard.html"
    contenido = construir_pagina(sb, f"Storyboard — {p.nombre}", _miniaturas(ref, sb))
    with almacen.bloqueo(destino):
        almacen.escribir_bytes_atomico(destino, contenido.encode("utf-8"))
    if abrir:
        subprocess.run([OPEN_BIN, str(destino)], check=False, timeout=30)
    return {"pagina": str(destino), "resumen_es": f"🎬 Storyboard listo en {destino} (local, sin red)."}


# --- CLI ---------------------------------------------------------------------------------------
def _leer(archivo: str) -> dict:
    a = Path(archivo).expanduser()
    if not a.is_file() or a.is_symlink() or a.stat().st_size > 500_000:
        raise ErrorValidacion("STORYBOARD_INVALIDO", "No encuentro el storyboard (o es un enlace o es muy grande).")
    try:
        return json.loads(a.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as e:
        raise ErrorValidacion("STORYBOARD_INVALIDO", "El archivo del storyboard no es JSON válido.") from e


def cli_esqueleto(args) -> dict:
    r = esqueleto(args.proyecto)
    return {**r, "resumen_es": f"🎬 Esqueleto con {len(r['storyboard']['bloques'])} bloques en {r['borrador']}. "
                               "Complétalo (imagen, audio, gráfico con motivo) y guárdalo con "
                               "`evp storyboard guardar`."}


def cli_guardar(args) -> dict:
    sb = guardar(args.proyecto, _leer(args.archivo))
    return {"storyboard": sb, "resumen_es": f"✅ Storyboard guardado: {len(sb['bloques'])} bloques."}


def cli_mostrar(args) -> dict:
    from evp.direccion import puertas

    sb = cargar(args.proyecto)
    if sb is None:
        raise ErrorValidacion("SIN_STORYBOARD", "Este proyecto aún no tiene storyboard.")
    est = puertas.estado(args.proyecto)["storyboard"]
    return {"storyboard": sb, "puerta": est, "resumen_es": f"🎬 {len(sb['bloques'])} bloques · puerta 2: "
                                                         f"{est['estado']}."}


def cli_pagina(args) -> dict:
    return pagina(args.proyecto, args.abrir)

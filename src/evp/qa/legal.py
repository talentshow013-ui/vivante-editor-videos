"""Checklist legal por nicho — Colombia (conocimiento/04 §5.10; FR-401 a FR-406). NO es asesoría legal.

Detecta y FRENA riesgos antes de entregar:
- en el texto que queda en el video (palabras vigentes, con su tiempo de programa) y en los gráficos;
- lo que la máquina no puede saber lo confirma el usuario (queda registrado, atado a la huella del contenido);
- un riesgo aceptado con nota marca la entrega como «PENDIENTE REVISIÓN LEGAL» (§5.9 regla 8).
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from datetime import UTC, datetime

from evp.errores import ErrorValidacion
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy

SALUD = {"clinica_estetica", "clinica_medica"}


def _plano(texto: str) -> str:
    """Minúsculas sin tildes (para comparar), conservando ñ."""
    t = unicodedata.normalize("NFD", texto.lower().replace("ñ", "\0"))
    return "".join(c for c in t if unicodedata.category(c) != "Mn").replace("\0", "ñ")


VETADAS = [  # conocimiento/04 §5.10 palabras_vetadas + Ley 1480 (engaño) + riesgo de obligación de resultado
    (r"\bgarantiz\w*", "promete una garantía de resultado"),
    (r"\bsin (ningun )?riesgos?\b", "niega los riesgos"),
    (r"\bsin dolor\b", "promete ausencia de dolor"),
    (r"\bperfect[oa]s?\b", "promete un resultado perfecto"),
    (r"\bmilagr\w*", "lenguaje milagroso"),
    (r"\b100 ?(%|por ?ciento)", "promesa absoluta (100 %)"),
    (r"\bresultados? (permanentes?|definitivos?|garantizados?|inmediatos?)\b", "promete el resultado"),
    (r"\bpara siempre\b", "promete permanencia"),
    (r"\bcero (riesgos?|efectos|complicaciones)\b", "niega riesgos o efectos"),
    (r"\bsin efectos secundarios\b", "niega efectos secundarios"),
]
SUPERLATIVOS = [(r"\b(el|la|los|las) mejor(es)?\b", "superlativo sin sustento"),
                (r"\bnumero uno\b|\bn[°º.]? ?1\b", "superlativo sin sustento"),
                (r"\bunic[oa]s? en\b", "exclusividad sin sustento")]
MEDICAMENTOS = r"\b(botox|dysport|xeomin|juvederm|restylane|radiesse|sculptra|profhilo|belotero|ellanse)\b"
PROMOCION = r"\b(descuento|promocion|oferta|gratis|2x1|rebaja|\d+ ?% ?(de descuento|off|dcto))\b"
CONDICIONES = r"\b(valid[oa]|vigencia|hasta el|aplican (condiciones|restricciones)|cupos|terminos|condiciones)\b"
VARIAR = r"(resultados (pueden )?varia|pueden variar|resultados individuales)"
UNIVERSIDAD = r"\buniversidad\b|\bu\. ?\w+|\buniv\b|\bpontificia\b"
REGISTRO = r"\b(rm|r\.m\.|reg(istro)?\.?( medico)?|rethus|t\.?p\.?|tarjeta profesional)\s*[:#nº°.]*\s*\d{3,}"
PREVENTA = r"\b(preventa|sobre planos|lanzamiento|separa (tu|con)|separacion)\b"
AREA = r"\d+([.,]\d+)?\s?(m²|m2|mts?2|metros cuadrados)"
UBICACION = r"\b(ubicacion|ubicado|barrio|calle|carrera|cra\.?|cl\.?|avenida|av\.|km|sector|municipio|vereda)\b"

HUMANOS = {
    "sin_pantallas_ni_documentos": "No se ven pantallas, historias clínicas ni documentos con datos personales",
    "mayores_de_18": "Todas las personas que aparecen son mayores de 18 años (Ley 1799 de 2016)",
    "antes_despues_protocolo": "No hay antes/después, o cumple el protocolo (misma luz y ángulo, sin retoque, rótulo "
                               "de tiempo, consentimiento)",
    "testimonio_pagado_declarado": "Si hay testimonio pagado o con vínculo, se declara «Publicidad» (guía SIC)",
    "profesional_con_credencial": "No aparece ningún profesional de la salud sin su rótulo con credencial",
    "renders_rotulados": "Renders, staging virtual o cielos reemplazados llevan «Imagen de referencia»",
    "dron_operador_certificado": "Las tomas con dron las hizo un operador certificado (RAC 100)",
    "contenido_sintetico_declarado": "La voz (o imagen) generada con IA se declara al publicar (etiqueta de contenido "
                                     "sintético de la plataforma) y NO se presenta como un paciente ni como el "
                                     "profesional (conocimiento/04 §5.8 y §5.9)",
}


@dataclass
class Item:
    id: str
    tipo: str            # auto | humano
    resultado: str       # pasa | falla | pendiente | no_aplica | aceptado_con_riesgo
    detalle: str
    hallazgos: list[dict] = field(default_factory=list)


def _textos(lt, m, palabras: dict[str, list[dict]]) -> tuple[list[dict], list[dict]]:
    """(palabras vigentes en programa [{t, texto}], gráficos [{id, tipo, texto, t, fuente}])."""
    vigentes = []
    for mid in {t.medio_id for t in m.tramos}:
        for w in palabras.get(mid, []):
            t = m.programa_de(mid, w["inicio_s"])
            if t is not None:
                vigentes.append({"t": round(t, 3), "texto": w["texto"]})
    vigentes.sort(key=lambda x: x["t"])
    posicion = {w["id"]: (mid, w["inicio_s"]) for mid, ws in palabras.items() for w in ws}
    graficos = []
    for g in lt.graficos:
        origen = posicion.get(getattr(g.ancla, "palabra_id", None)) if hasattr(g.ancla, "palabra_id") else \
            (g.ancla.medio_id, g.ancla.tiempo_origen_s)
        t = m.programa_de(*origen) if origen else None
        graficos.append({"id": g.id, "tipo": g.tipo, "texto": " · ".join(g.textos), "t": t, "fuente": g.fuente,
                         "textos": list(g.textos)})
    return vigentes, graficos


def _buscar(patron: str, vigentes: list[dict], graficos: list[dict]) -> list[dict]:
    hallazgos = []
    # Frases que cruzan palabras: ventana deslizante de 5 palabras.
    for i in range(len(vigentes)):
        ventana = " ".join(_plano(x["texto"]) for x in vigentes[i:i + 5])
        primera = _plano(vigentes[i]["texto"])
        m = re.search(patron, ventana)
        if m and m.start() < len(primera) + 1:
            hallazgos.append({"t_s": vigentes[i]["t"], "texto": " ".join(x["texto"] for x in vigentes[i:i + 5]),
                              "origen": "voz"})
    for g in graficos:
        if re.search(patron, _plano(g["texto"])):
            hallazgos.append({"t_s": g["t"], "texto": g["texto"], "origen": f"gráfico {g['id']}"})
    return hallazgos


def huella_contenido(lt) -> str:
    return almacen.sha256_de_json({"medios": sorted({c.medio_id for p in lt.pistas for c in p.clips}),
                                   "graficos": [[g.id, g.tipo, list(g.textos)] for g in lt.graficos]})


def _ruta(ref: str):
    return proy.carpeta(ref) / "legal.json"


def cargar_confirmaciones(ref: str) -> dict:
    ruta = _ruta(ref)
    return almacen.leer_json(ruta) if ruta.exists() else {"confirmaciones": {}}


def evaluar(ref: str, lt, m, palabras: dict[str, list[dict]], nicho: str, estado_musica: str | None = None) -> dict:
    vigentes, graficos = _textos(lt, m, palabras)
    items: list[Item] = []
    salud = nicho in SALUD
    # Comunes
    sin_fuente = [g for g in graficos if g["tipo"] == "cifra" and not (g["fuente"] or "").strip()]
    items.append(Item("datos_con_fuente", "auto", "falla" if sin_fuente else "pasa",
                      "Cada precio o cifra necesita su fuente (constitución VI: un dato sin fuente no se usa)",
                      [{"t_s": g["t"], "texto": g["texto"], "origen": f"gráfico {g['id']}"} for g in sin_fuente]))
    if estado_musica is not None:
        items.append(Item("musica_licencia_cubre_uso", "auto", "pasa" if estado_musica == "vigente" else "falla",
                          f"Licencia de la música: {estado_musica}"))
    if salud:
        h = _buscar("|".join(p for p, _ in VETADAS), vigentes, graficos)
        items.append(Item("palabras_vetadas", "auto", "falla" if h else "pasa",
                          "Promesas de resultado o negación de riesgos (Ley 1480 art. 29–30; publicidad médica ética)",
                          h))
        h = _buscar("|".join(p for p, _ in SUPERLATIVOS), vigentes, graficos)
        items.append(Item("superlativos", "auto", "pendiente" if h else "pasa",
                          "Superlativos («el mejor», «único en…»): necesitan sustento verificable; confirma o corta",
                          h))
        h = _buscar(MEDICAMENTOS, vigentes, graficos)
        items.append(Item("sin_marca_medicamento_formula", "auto", "falla" if h else "pasa",
                          "Marcas de medicamentos de fórmula o dispositivos de uso profesional (INVIMA)", h))
        promo = _buscar(PROMOCION, vigentes, graficos) + [
            {"t_s": g["t"], "texto": g["texto"], "origen": f"gráfico {g['id']}"}
            for g in graficos if g["tipo"] == "cifra"]
        condiciones = [g for g in graficos if g["tipo"] == "legal" and re.search(CONDICIONES, _plano(g["texto"]))]
        items.append(Item("promo_terms_ley1480_art33", "auto",
                          "no_aplica" if not promo else ("pasa" if condiciones else "falla"),
                          "Precio o promoción: tiempo, modo, lugar y requisitos en un texto legal (Ley 1480 art. 33)",
                          promo if not condiciones else []))
        rotulos = [g for g in graficos if g["tipo"] == "rotulo"]
        incompletos = []
        for g in rotulos:
            t = _plano(" ".join(g["textos"][1:]))
            faltan = [n for n, pat in (("universidad", UNIVERSIDAD), ("registro", REGISTRO)) if not re.search(pat, t)]
            especialidad = re.sub(f"{UNIVERSIDAD}|{REGISTRO}|[·|,-]", " ", t).strip()
            if not especialidad:
                faltan.append("especialidad")
            if faltan:
                incompletos.append({"t_s": g["t"], "texto": g["texto"], "origen": f"gráfico {g['id']}",
                                    "faltan": faltan})
        items.append(Item("credencial_ley23_art56", "auto",
                          "no_aplica" if not rotulos else ("falla" if incompletos else "pasa"),
                          "Rótulo del profesional: nombre, especialidad, universidad y registro (Ley 23 de 1981 "
                          "art. 56)", incompletos))
        if nicho == "clinica_estetica":
            varia = [g for g in graficos if g["tipo"] == "legal" and re.search(VARIAR, _plano(g["texto"]))]
            items.append(Item("riesgos_y_resultados_varian", "auto", "pasa" if varia else "falla",
                              "Leyenda «Resultados individuales. Pueden variar.» en un texto legal"))
        humanos = ["sin_pantallas_ni_documentos", "mayores_de_18", "antes_despues_protocolo",
                   "testimonio_pagado_declarado"]
        if not rotulos:
            humanos.append("profesional_con_credencial")
    elif nicho == "inmobiliario":
        preventa = _buscar(PREVENTA, vigentes, graficos)
        if preventa:
            texto_g = " ".join(_plano(g["texto"]) for g in graficos)
            faltan = [n for n, ok in (("área privada (m²)", re.search(AREA, texto_g)),
                                      ("precio en COP", any(g["tipo"] == "cifra" for g in graficos) or "$" in texto_g),
                                      ("ubicación", re.search(UBICACION, texto_g))) if not ok]
            items.append(Item("preventa_area_privada_precio_COP_ubicacion", "auto", "falla" if faltan else "pasa",
                              "Preventa: área privada, precio de referencia en COP y ubicación (Circular SIC 004 de "
                              "2024)" + (f"; faltan: {', '.join(faltan)}" if faltan else ""), preventa[:3]))
        humanos = ["sin_pantallas_ni_documentos", "renders_rotulados", "dron_operador_certificado"]
    else:
        humanos = ["sin_pantallas_ni_documentos"]
    if any(md.sintetico for md in proy.cargar(ref).medios):   # fase 7: voz o lienzo generados en el equipo
        humanos.append("contenido_sintetico_declarado")
    confirmaciones = cargar_confirmaciones(ref).get("confirmaciones", {})
    huella = huella_contenido(lt)
    for h in humanos:
        c = confirmaciones.get(h)
        vigente = c and c.get("huella") == huella
        items.append(Item(h, "humano", "pasa" if vigente else "pendiente", HUMANOS[h],
                          [{"nota": c.get("nota"), "fecha": c.get("fecha")}] if vigente else []))
    for it in items:  # riesgos aceptados por el usuario con nota (quedan marcados)
        c = confirmaciones.get(it.id)
        if it.tipo == "auto" and it.resultado in ("falla", "pendiente") and c and c.get("huella") == huella \
                and c.get("acepta_riesgo"):
            it.resultado = "aceptado_con_riesgo"
            it.hallazgos.append({"nota": c.get("nota"), "fecha": c.get("fecha")})
    estados = {i.resultado for i in items}
    estado = "falla" if "falla" in estados else ("pendiente" if "pendiente" in estados else "pasa")
    return {"nicho": nicho, "estado": estado, "pendiente_revision_legal": "aceptado_con_riesgo" in estados,
            "items": [i.__dict__ for i in items], "huella_contenido": huella,
            "aviso": "No es asesoría legal: validar con un abogado (constitución VI)."}


def confirmar(ref: str, item: str, nota: str | None, acepta_riesgo: bool, lt) -> dict:
    """Solo por instrucción explícita del usuario. Queda atada a la huella del contenido actual."""
    if not acepta_riesgo and item not in HUMANOS:
        raise ErrorValidacion("ITEM_NO_CONFIRMABLE", f"«{item}» no es una confirmación humana. Opciones: "
                                                     f"{', '.join(HUMANOS)}. Para aceptar un riesgo automático usa "
                                                     "--acepto-riesgo con una nota.")
    if acepta_riesgo and not (nota or "").strip():
        raise ErrorValidacion("FALTA_NOTA", "Aceptar un riesgo legal exige una nota (quién lo revisó y por qué).")
    ruta = _ruta(ref)
    with almacen.bloqueo(ruta):
        datos = cargar_confirmaciones(ref)
        datos["confirmaciones"][item] = {"huella": huella_contenido(lt), "nota": nota, "acepta_riesgo": acepta_riesgo,
                                         "fecha": datetime.now(UTC).isoformat(timespec="seconds"),
                                         "por": "usuario"}
        almacen.escribir_json_atomico(ruta, datos)
    return datos["confirmaciones"][item]


# --- Orquestación y CLI ------------------------------------------------------------------------
def para_proyecto(ref: str, version: int | None = None, estados: tuple[str, ...] = ("aprobado",)) -> dict:
    from evp.linea_tiempo import versiones
    from evp.proyecto import licencias
    from evp.proyecto.clientes import cargar_cliente
    from evp.render.ejecutar import construir_montaje

    lt = versiones.cargar_version(ref, version) if version else versiones.actual(ref)
    p = proy.cargar(ref)
    m, _, palabras = construir_montaje(ref, lt, estados)
    musica = licencias.estado(p.cliente_id, lt.musica.medio_id, "redes") if lt.musica else None
    return evaluar(ref, lt, m, palabras, cargar_cliente(p.cliente_id).nicho, musica)


def _resumen(r: dict) -> str:
    iconos = {"pasa": "✅", "falla": "⛔", "pendiente": "⏳", "no_aplica": "—", "aceptado_con_riesgo": "⚠️"}
    lineas = [f" {iconos[i['resultado']]} {i['id']}: {i['detalle']}" +
              "".join(f"\n      · {h.get('texto', h.get('nota', ''))} ({h.get('origen', '')} {h.get('t_s', '')})"
                      for h in i["hallazgos"][:3]) for i in r["items"]]
    cabeza = {"pasa": "✅ Checklist legal completo.", "pendiente": "⏳ Checklist legal con confirmaciones pendientes.",
              "falla": "⛔ Checklist legal con riesgos que hay que corregir."}[r["estado"]]
    return cabeza + "\n" + "\n".join(lineas) + f"\n {r['aviso']}"


def cli_revisar(args) -> dict:
    r = para_proyecto(args.proyecto)
    return {**r, "resumen_es": _resumen(r)}


def cli_confirmar(args) -> dict:
    from evp.linea_tiempo import versiones

    c = confirmar(args.proyecto, args.item, args.nota, args.acepto_riesgo, versiones.actual(args.proyecto))
    texto = ("⚠️ Riesgo aceptado por el usuario: la entrega saldrá marcada «PENDIENTE REVISIÓN LEGAL»."
             if args.acepto_riesgo else f"✅ Confirmado por el usuario: {HUMANOS.get(args.item, args.item)}.")
    return {"confirmacion": c, "resumen_es": texto}

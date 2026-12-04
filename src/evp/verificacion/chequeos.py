"""Chequeos obligatorios del informe de verificación (FR-039, FR-040, contracts/informes.md)."""

from __future__ import annotations

from collections.abc import Callable

from evp import config

Resultado = tuple[str, object, str]  # (pasa|falla|no_aplica, valor, esperado)


def _color(ctx: dict) -> Resultado:
    c = ctx["tecnico"]["color"]
    valor = "/".join(str(c.get(k)) for k in ("primarios", "transferencia", "matriz", "rango"))
    return ("pasa" if valor == "bt709/bt709/bt709/tv" else "falla", valor, "bt709/bt709/bt709/tv")


def _loudness(ctx: dict) -> Resultado:
    lo = ctx["loudness"]
    tol = config.CONFIG.loudness["redes"].tolerancia_lu
    ok = abs(lo["integrado_lufs"] - lo["objetivo"]["I"]) <= tol
    return ("pasa" if ok else "falla", lo["integrado_lufs"], f"{lo['objetivo']['I']} ±{tol}")


def _true_peak(ctx: dict) -> Resultado:
    lo = ctx["loudness"]
    return ("pasa" if lo["true_peak_dbtp"] <= lo["objetivo"]["TP"] else "falla", lo["true_peak_dbtp"],
            f"≤ {lo['objetivo']['TP']}")


def _48k(ctx: dict) -> Resultado:
    f = ctx["tecnico"]["audio"]["frecuencia_hz"]
    return ("pasa" if f == 48000 else "falla", f, 48000)


def _sincronia(ctx: dict) -> Resultado:
    s = ctx["sincronia"]
    return ("pasa" if s["desfase_s"] <= s["limite_s"] else "falla", s["desfase_s"], f"≤ {s['limite_s']}")


def _integridad(ctx: dict) -> Resultado:
    """Lo DECODIFICADO, no lo que declara el contenedor (demo 2026-09-30: decía 15 s de audio y había 9 s)."""
    i = ctx.get("integridad")
    if not i:
        return ("no_aplica", "sin medición", "cuadros y audio completos")
    ok = i["cuadros"] == i["cuadros_esperados"] and abs(i["audio_s"] - i["video_s"]) <= i["limite_s"]
    return ("pasa" if ok else "falla", f"{i['cuadros']}/{i['cuadros_esperados']} cuadros · audio {i['audio_s']} s de "
            f"{i['video_s']} s", "todos los cuadros y el audio completo (± 1 cuadro)")


def _voz(ctx: dict) -> Resultado:
    v = ctx.get("voz")
    if not v or not v.get("aplica"):
        return ("no_aplica", (v or {}).get("motivo", "sin medición"), "voz completa y en sincronía")
    ok = v["ventanas_sin_voz"] == 0 and abs(v["desfase_max_s"]) <= v["limite_s"]
    valor = (f"desfase máx. {1000 * v['desfase_max_s']:+.1f} ms en {v['ventanas']} s con voz"
             + (f" · falta la voz en {v['sin_voz_en_s']} s" if v["ventanas_sin_voz"] else ""))
    return ("pasa" if ok else "falla", valor, f"sin tramos sin voz y desfase ≤ {1000 * v['limite_s']:.0f} ms")


def _clics(ctx: dict) -> Resultado:
    c = ctx["clics"]
    return ("pasa" if not c["fallidos"] else "falla", c["fallidos"], "sin clics")


def _bool(clave: str, esperado: str) -> Callable[[dict], Resultado]:
    return lambda ctx: ("pasa" if ctx[clave] else "falla", ctx[clave], esperado)


def _consentimiento(ctx: dict) -> Resultado:
    v = ctx["consentimiento"]
    return ({"no_aplica": "no_aplica", "vigente": "pasa"}.get(v, "falla"), v, "vigente o no aplica")


# --- Fase 2 (no aplican si el render no tiene room tone, música o J/L) -------------------------
def _huecos(ctx: dict) -> Resultado:
    h = ctx.get("huecos")
    if not h or not h.get("aplica"):
        return ("no_aplica", (h or {}).get("motivo", "sin room tone"), "sin huecos bajo el ruido de sala")
    return ("pasa" if not h["fallidos"] else "falla", h["fallidos"], f"≥ piso − 10 dB (piso {h['piso_dbfs']} dBFS)")


def _bombeo(ctx: dict) -> Resultado:
    b = ctx.get("bombeo")
    if not b or not b.get("aplica"):
        return ("no_aplica", "sin música", "0 subidas en huecos < 1,2 s")
    return ("pasa" if not b["bombeos"] else "falla", b["bombeos"], "0 subidas en huecos < 1,2 s")


def _licencia(ctx: dict) -> Resultado:
    v = ctx.get("licencia_musica", "no_aplica")
    return ({"no_aplica": "no_aplica", "vigente": "pasa"}.get(v, "falla"), v, "licencia vigente para el uso")


def _final_musica(ctx: dict) -> Resultado:
    f = ctx.get("final_musica")
    if not f or not f.get("aplica"):
        return ("no_aplica", None, "final natural alineado")
    return ("pasa" if abs(f["desfase_s"]) <= f["limite_s"] else "falla", f["desfase_s"], f"≤ {f['limite_s']} s")


def _duracion_brief(ctx: dict) -> Resultado:
    b = ctx.get("brief")
    if not b:
        return ("no_aplica", None, "±10 % de la duración del brief")
    desvio = (b["final_s"] - b["objetivo_s"]) / b["objetivo_s"]
    return ("pasa" if abs(desvio) <= 0.10 + 1e-9 else "falla", round(100 * desvio, 1),
            f"±10 % de {b['objetivo_s']:g} s")


def _ritmo(ctx: dict) -> Resultado:
    r = ctx.get("ritmo")
    if not r:
        return ("no_aplica", None, "ASL de la plantilla ±25 %")
    a, b = r["rango"]
    return ("pasa" if 0.75 * a - 1e-9 <= r["asl_s"] <= 1.25 * b + 1e-9 else "falla", r["asl_s"],
            f"{0.75 * a:.2f}–{1.25 * b:.2f} s por plano")


def _split(ctx: dict) -> Resultado:
    s = ctx.get("split")
    if not s or not s.get("aplica"):
        return ("no_aplica", None, "30–60 %")
    ok = 30 <= s["porcentaje"] <= 60
    return ("pasa" if ok else "falla", s["porcentaje"], "30–60 % de los cortes de diálogo")


def _graficos(ctx: dict) -> Resultado:
    g = ctx.get("graficos")
    if not g:
        return ("no_aplica", "sin gráficos", "0 fallos de auditoría")
    fallos = [f"{x['regla']} {x.get('detalle', '')}" for x in g.get("fallos_auditoria", [])]
    return ("pasa" if not fallos else "falla", fallos, "0 fallos (ocupación, tamaño, zona segura, fuentes)")


def _legal(ctx: dict) -> Resultado:
    lg = ctx.get("legal")
    if not lg:
        return ("no_aplica", "sin checklist", "sin riesgos legales")
    malos = [i["id"] for i in lg["items"] if i["resultado"] == "falla"]
    pendientes = [i["id"] for i in lg["items"] if i["resultado"] == "pendiente"]
    if malos:
        return ("falla", malos, "sin riesgos legales (conocimiento/04 §5.10)")
    if pendientes:
        return ("pendiente", pendientes, "confirmaciones del usuario (se exigen al entregar)")
    return ("pasa", "completo" + (" · PENDIENTE REVISIÓN LEGAL" if lg.get("pendiente_revision_legal") else ""),
            "sin riesgos legales")


def _img(clave: str, esperado: str) -> Callable[[dict], Resultado]:
    def chequeo(ctx: dict) -> Resultado:
        im = ctx.get("imagen")
        if not im:
            return ("no_aplica", None, esperado)
        v = im.get(clave)
        if clave == "destellos":
            return ("falla" if v["falla"] else "pasa", v["maximo_por_segundo"], esperado)
        if clave == "contraste":
            if not v:
                return ("no_aplica", "sin texto", esperado)
            malos = [f"{x['elemento']} {x['razon']}:1" for x in v if x["falla"]]
            return ("falla" if malos else "pasa", malos or min((x["razon"] or 99) for x in v), esperado)
        return ("falla" if v else "pasa", v, esperado)
    return chequeo


def _privacidad(ctx: dict) -> Resultado:
    pv = ctx.get("privacidad")
    if not pv:
        return ("no_aplica", "sin datos de salud", "caras de terceros difuminadas o con consentimiento")
    if pv["sin_detectar"]:
        return ("falla", f"sin revisar: {', '.join(pv['sin_detectar'])}", "`evp privacidad detectar`")
    if pv["sin_decidir"]:
        return ("falla", f"caras sin consentimiento: {', '.join(pv['sin_decidir'])}",
                "difuminar o marcar con consentimiento")
    return ("pasa", f"{pv['difuminadas']} difuminada(s)", "caras de terceros difuminadas o con consentimiento")


def _revisor(ctx: dict) -> Resultado:
    rv = ctx.get("revisor")
    if rv is None:
        return ("no_aplica", "previsualización", "revisión independiente del máster")
    if not rv:
        return ("pendiente", "sin revisar", "`evp revisor paquete` + subagente revisor-video")
    serios = [h for h in rv["hallazgos"] if h["severidad"] in ("alta", "media")]
    if rv["veredicto"] == "corregir" or serios:
        return ("falla", [f"cuadro {h['cuadro']}: {h['regla']}" for h in serios][:5], "sin hallazgos altos o medios")
    return ("pasa", rv["modalidad"], "revisión independiente del máster")


INFORMATIVOS = {"final_musica", "porcentaje_split", "duracion_brief", "ritmo_plantilla"}

CATALOGO: dict[str, tuple[str, Callable[[dict], Resultado]]] = {
    "etiquetas_color_bt709": ("Etiquetas de color Rec.709 (no se verá «lavado»)", _color),
    "loudness_integrado": ("Loudness integrado del destino", _loudness),
    "true_peak": ("True peak máximo", _true_peak),
    "frecuencia_48k": ("Audio a 48 kHz", _48k),
    "sincronia_av": ("Sincronía audio–video", _sincronia),
    "integridad_av": ("Todos los cuadros y todo el audio (decodificados)", _integridad),
    "voz_intacta": ("Voz completa y sincronizada (onda contra onda)", _voz),
    "sin_clics_en_cortes": ("Sin clics en los cortes", _clics),
    "cortes_fuera_de_palabras": ("Ningún corte dentro de una palabra", _bool("cortes_fuera_de_palabras", "sí")),
    "aislamiento_sin_red": ("Render aislado y sin red", _bool("aislamiento_sin_red", "sí")),
    "medios_huella_vigente": ("Medios originales intactos", _bool("medios_huella_vigente", "sí")),
    "consentimiento_vigente": ("Consentimiento del titular vigente", _consentimiento),
    "sin_huecos_room_tone": ("Sin huecos de silencio en los cortes (room tone)", _huecos),
    "sin_bombeo": ("La música no bombea entre palabras", _bombeo),
    "licencia_musica": ("Música con licencia para este uso", _licencia),
    "final_musica": ("Final de la música alineado con el video", _final_musica),
    "porcentaje_split": ("Cortes J/L en el rango de oficio", _split),
    "graficos_anti_ia": ("Gráficos auditados en el cuadro (no se ven IA)", _graficos),
    "checklist_legal": ("Checklist legal del nicho (Colombia)", _legal),
    "sin_destellos": ("Sin destellos peligrosos (WCAG 2.3.1)", _img("destellos", "≤ 3 destellos por segundo")),
    "sin_cuadros_negros": ("Sin cuadros negros sueltos", _img("cuadros_negros", "ninguno")),
    "sin_cuadros_fantasma": ("Sin cuadros fantasma en los cortes", _img("cuadros_fantasma", "ninguno")),
    "sin_tramos_muy_cortos": ("Sin tramos de menos de 4 cuadros", _img("tramos_cortos", "ninguno")),
    "contraste_texto": ("Contraste del texto sobre el metraje", _img("contraste", "≥ 4,5:1 (≥ 3:1 títulos)")),
    "privacidad_caras": ("Privacidad: caras de terceros (Ley 1581)", _privacidad),
    "revision_independiente": ("Revisor independiente con contexto limpio", _revisor),
    "duracion_brief": ("Duración cerca de la del brief (FR-509)", _duracion_brief),
    "ritmo_plantilla": ("Ritmo de corte de la plantilla del nicho (FR-608)", _ritmo),
}


def evaluar(ctx: dict) -> dict:
    resultados, motivos = [], []
    for id_, (nombre, funcion) in CATALOGO.items():
        estado, valor, esperado = funcion(ctx)
        obligatorio = id_ not in INFORMATIVOS
        resultados.append({"id": id_, "nombre": nombre, "obligatorio": obligatorio, "resultado": estado,
                           "valor": valor, "esperado": esperado})
        if estado == "falla" and obligatorio:
            motivos.append(id_)
    return {"chequeos": resultados, "veredicto": "no_entregable" if motivos else "entregable",
            "motivos": motivos}

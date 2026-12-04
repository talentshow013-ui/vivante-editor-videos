"""Filtro de privacidad: caras de terceros (Ley 1581 de 2012; FR-409 a FR-411). Todo local.

1. evp-media (FFmpeg 9.0.2) decodifica el proxy a cuadros crudos RGB a 4 cuadros por segundo.
2. evp-vision (YuNet, sin red) detecta caras en esos cuadros. Nunca abre el video.
3. El host agrupa las detecciones en PISTAS por persona (IoU) y propone como titular la de mayor presencia.
4. En el render, las pistas elegidas se difuminan en tiempo de PROGRAMA (sendcmd + crop + boxblur + overlay).
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from evp import config
from evp import linea_tiempo as lt_ops
from evp.errores import ErrorInterno, ErrorValidacion
from evp.linea_tiempo.modelo import LineaTiempo
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.render import reencuadre
from evp.seguridad.contenedor import Montaje, por_defecto

VERSION = "caras1"
FPS_MUESTREO = 4
LADO_LARGO = 640
IOU_MIN = 0.25
PERDIDA_MAX_S = 1.0
MARGEN = 0.3


def carpeta(ref: str) -> Path:
    return proy.carpeta(ref) / "privacidad"


def _iou(a: list[float], b: list[float]) -> float:
    ax0, ay0, ax1, ay1 = a[0], a[1], a[0] + a[2], a[1] + a[3]
    bx0, by0, bx1, by1 = b[0], b[1], b[0] + b[2], b[1] + b[3]
    iw, ih = max(0.0, min(ax1, bx1) - max(ax0, bx0)), max(0.0, min(ay1, by1) - max(ay0, by0))
    inter = iw * ih
    union = a[2] * a[3] + b[2] * b[3] - inter
    return inter / union if union > 0 else 0.0


def rastrear(detecciones: list[dict], fps: float, ancho: int, alto: int) -> list[dict]:
    """Agrupa detecciones por cuadro en pistas por persona. Coordenadas normalizadas 0–1."""
    pistas: list[dict] = []
    activas: list[dict] = []
    for d in detecciones:
        t = d["n"] / fps
        cajas = [[c[0] / ancho, c[1] / alto, c[2] / ancho, c[3] / alto, c[4]] for c in d["caras"]]
        activas = [p for p in activas if t - p["muestras"][-1][0] <= PERDIDA_MAX_S + 1e-9]
        usadas: set[int] = set()
        for c in sorted(cajas, key=lambda c: -c[2] * c[3]):
            candidatas = [(i, _iou(p["muestras"][-1][1:5], c[:4])) for i, p in enumerate(activas) if i not in usadas]
            i, mejor = max(candidatas, key=lambda x: x[1], default=(None, 0.0))
            if i is not None and mejor >= IOU_MIN:
                activas[i]["muestras"].append([round(t, 3), *[round(v, 5) for v in c]])
                usadas.add(i)
            else:
                nueva = {"id": f"t{len(pistas) + 1:02d}", "muestras": [[round(t, 3), *[round(v, 5) for v in c]]]}
                pistas.append(nueva)
                activas.append(nueva)
                usadas.add(len(activas) - 1)
    for p in pistas:
        m = p["muestras"]
        p["presencia_s"] = round(len(m) / fps, 3)
        p["area_media"] = round(sum(x[3] * x[4] for x in m) / len(m), 5)
        p["desde_s"], p["hasta_s"] = m[0][0], m[-1][0]
    return pistas


def principal(pistas: list[dict]) -> str | None:
    return max(pistas, key=lambda p: (p["presencia_s"] * p["area_media"], -int(p["id"][1:])))["id"] if pistas else None


def detectar(ref: str, medio_id: str) -> dict:
    p = proy.cargar(ref)
    medio = proy.medio(p, medio_id)
    if medio.tipo != "video" or not medio.datos_tecnicos or not medio.datos_tecnicos.video:
        raise ErrorValidacion("MEDIO_SIN_VIDEO", "Solo se buscan caras en medios de video.")
    nombre = medio.derivados.get("proxy") or medio.derivados.get("copia_trabajo")
    entrada = proy.carpeta(ref) / "ingesta" / medio.id / nombre if nombre else Path(medio.ruta_origen)
    ancho_o, alto_o = medio.datos_tecnicos.video.ancho, medio.datos_tecnicos.video.alto
    if abs(medio.datos_tecnicos.video.rotacion_grados) % 180 == 90:
        ancho_o, alto_o = alto_o, ancho_o
    escala = LADO_LARGO / max(ancho_o, alto_o)
    ancho, alto = int(round(ancho_o * escala / 2) * 2), int(round(alto_o * escala / 2) * 2)
    tmp = carpeta(ref) / f".tmp-{medio.id[:16]}"
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "salida").mkdir(parents=True)
    try:
        c = por_defecto()
        filtro = f"fps={FPS_MUESTREO},scale={ancho}:{alto}:flags=area,format=rgb24"
        r = c.ejecutar(config.IMAGEN_MEDIA, ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i",
                                             f"/entrada/{entrada.name}", "-an", "-vf", filtro, "-f", "rawvideo",
                                             "/salida/cuadros.rgb"],
                       montajes=[Montaje(entrada.parent, "/entrada")], salida_rw=tmp, timeout_s=6 * 3600)
        if r.codigo != 0:
            raise ErrorInterno("CUADROS_FALLIDOS", "No se pudieron extraer cuadros para buscar caras.")
        modelos = config.carpeta_modelos()
        r = c.ejecutar(config.IMAGEN_VISION, ["caras", "/entrada/cuadros.rgb", str(ancho), str(alto),
                                              "/modelos/yunet/face_detection_yunet_2023mar.onnx", "/salida/caras.json"],
                       montajes=[Montaje(tmp, "/entrada"), Montaje(modelos, "/modelos")], salida_rw=tmp / "salida",
                       timeout_s=6 * 3600)
        if r.codigo != 0 or not (tmp / "salida" / "caras.json").exists():
            raise ErrorInterno("CARAS_FALLIDAS", "Falló la detección de caras (evp-vision).",
                               {"final": r.errores[-600:]})
        detecciones = json.loads((tmp / "salida" / "caras.json").read_text(encoding="utf-8"))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    pistas = rastrear(detecciones, FPS_MUESTREO, ancho, alto)
    datos = {"version": VERSION, "medio_id": medio.id, "fps_muestreo": FPS_MUESTREO, "muestras": len(detecciones),
             "pistas": pistas, "principal": principal(pistas)}
    ruta = carpeta(ref) / f"{medio.id}.json"
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, datos)
    return datos


def cargar(ref: str, medio_id: str) -> dict | None:
    ruta = carpeta(ref) / f"{medio_id}.json"
    return almacen.leer_json(ruta) if ruta.exists() else None


def medios_de_video(lt: LineaTiempo) -> list[str]:
    ids = [c.medio_id for p in lt.pistas if p.tipo == "video" for c in p.clips]
    ids += [b.medio_id for b in lt.inserciones]
    return list(dict.fromkeys(ids))


def _clave(medio_id: str, pista: str) -> str:
    return f"{medio_id}:{pista}"


def estado(ref: str, lt: LineaTiempo) -> dict:
    """Para la verificación: qué medios faltan por revisar y qué pistas quedan sin decidir."""
    sin_detectar, sin_decidir = [], []
    for mid in medios_de_video(lt):
        d = cargar(ref, mid)
        if d is None:
            sin_detectar.append(mid[:12])
            continue
        for p in d["pistas"]:
            k = _clave(mid, p["id"])
            if p["id"] != d["principal"] and k not in lt.privacidad.difuminar and k not in lt.privacidad.consentidas:
                sin_decidir.append(f"{mid[:12]}:{p['id']}")
    return {"sin_detectar": sin_detectar, "sin_decidir": sin_decidir,
            "difuminadas": len(lt.privacidad.difuminar)}


def _resolver_clave(ref: str, clave: str) -> str:
    try:
        prefijo, pista = clave.split(":")
    except ValueError as e:
        raise ErrorValidacion("PISTA_INVALIDA", "Usa <medio>:<pista>, p. ej. 3fa9c1d2e8b7:t02.") from e
    p = proy.cargar(ref)
    medio = proy.medio(p, prefijo)
    d = cargar(ref, medio.id)
    if d is None or not any(x["id"] == pista for x in d["pistas"]):
        raise ErrorValidacion("PISTA_NO_EXISTE",
                              f"No existe la pista {pista} en ese medio (`evp privacidad detectar`).")
    return _clave(medio.id, pista)


def decidir(ref: str, claves: list[str], accion: str) -> dict:
    completas = [_resolver_clave(ref, k) for k in claves]

    def cambio(lt: LineaTiempo, _palabras: dict) -> str:
        dif, con = set(lt.privacidad.difuminar), set(lt.privacidad.consentidas)
        for k in completas:
            if accion == "difuminar":
                dif.add(k)
                con.discard(k)
            else:
                con.add(k)
                dif.discard(k)
        lt.privacidad.difuminar, lt.privacidad.consentidas = sorted(dif), sorted(con)
        return f"Privacidad: {accion} {len(completas)} pista(s)"

    _, info = lt_ops._operar(ref, "usuario" if accion == "consentir" else "agente", cambio)
    return {"version": info["version"], "claves": completas}


def plan_difuminado(ref: str, lt: LineaTiempo, m, ancho: int, alto: int) -> list[dict]:
    """Pistas a difuminar en tiempo de programa: tamaño fijo, posiciones por cuadro e intervalos visibles."""
    salida = []
    f = float(m.fps)
    for k in lt.privacidad.difuminar:
        mid, pista = k.split(":")
        d = cargar(ref, mid)
        p = next((x for x in (d or {}).get("pistas", []) if x["id"] == pista), None)
        if p is None:
            continue
        muestras = p["muestras"]
        piezas = sorted((pz for pz in m.video if pz.medio_id == mid), key=lambda pz: pz.desde_s)
        # Tamaño fijo del parche: el mayor factor de ampliación (reencuadre o punch-in) de este medio.
        fx = max([reencuadre.mapear(pz, pz.desde_s, 0.5, 0.5)[2] for pz in piezas] or [1.0])
        fy = max([reencuadre.mapear(pz, pz.desde_s, 0.5, 0.5)[3] for pz in piezas] or [1.0])
        w = min(ancho, int(max(x[3] for x in muestras) * fx * ancho * (1 + 2 * MARGEN) / 2) * 2 + 2)
        h = min(alto, int(max(x[4] for x in muestras) * fy * alto * (1 + 2 * MARGEN) / 2) * 2 + 2)
        posiciones = []
        for (t0, x0, y0, w0, h0, _), (t1, x1, y1, w1, h1, _) in zip(muestras, [*muestras[1:], muestras[-1]],
                                                                    strict=False):
            fin = t1 if t1 - t0 <= PERDIDA_MAX_S else t0 + 1 / FPS_MUESTREO
            paso = 1 / f
            t = t0
            while t < max(fin, t0 + paso) - 1e-9:
                a = (t - t0) / (t1 - t0) if t1 > t0 else 0.0
                cx = x0 + (x1 - x0) * a + (w0 + (w1 - w0) * a) / 2
                cy = y0 + (y1 - y0) * a + (h0 + (h1 - h0) * a) / 2
                prog = m.programa_de_cualquiera(mid, t)
                pieza = next((pz for pz in piezas if pz.desde_s - 1e-9 <= t < pz.desde_s + pz.cuadros / f), None)
                if prog is not None and pieza is not None:
                    ox, oy, _, _ = reencuadre.mapear(pieza, t, cx, cy)   # mismo recorte que el render
                    px = int(max(0, min(ancho - w, ox * ancho - w / 2)))
                    py = int(max(0, min(alto - h, oy * alto - h / 2)))
                    posiciones.append((round(prog, 4), px, py))
                t += paso
        if not posiciones:
            continue
        posiciones.sort()
        intervalos, inicio, previo = [], posiciones[0][0], posiciones[0][0]
        for t, *_ in posiciones[1:]:
            if t - previo > 2 / f:
                intervalos.append((inicio, previo + 1 / f))
                inicio = t
            previo = t
        intervalos.append((inicio, previo + 1 / f))
        salida.append({"clave": k, "w": w, "h": h, "posiciones": posiciones, "intervalos": intervalos})
    return salida


# --- CLI ---------------------------------------------------------------------------------------
def cli_detectar(args) -> dict:
    from evp.linea_tiempo import versiones

    lt = versiones.actual(args.proyecto)
    medios = [args.medio] if args.medio else medios_de_video(lt)
    resultados = [detectar(args.proyecto, m) for m in medios]
    lineas = []
    for r in resultados:
        for p in r["pistas"]:
            marca = " (titular propuesto)" if p["id"] == r["principal"] else ""
            lineas.append(f" • {r['medio_id'][:12]}:{p['id']} · {p['presencia_s']:.1f} s en pantalla{marca}")
    return {"medios": resultados, "resumen_es": f"🔒 Caras detectadas en el equipo (sin red): "
                                                f"{sum(len(r['pistas']) for r in resultados)} pista(s).\n"
                                                + "\n".join(lineas)}


def cli_difuminar(args) -> dict:
    from evp.linea_tiempo import versiones

    claves = list(args.pista or [])
    if args.todas_menos_principal:
        lt = versiones.actual(args.proyecto)
        for mid in medios_de_video(lt):
            d = cargar(args.proyecto, mid)
            claves += [f"{mid}:{p['id']}" for p in (d or {}).get("pistas", []) if p["id"] != d["principal"]]
    if not claves:
        raise ErrorValidacion("SIN_PISTAS", "Indica --pista <medio>:<pista> o --todas-menos-principal.")
    r = decidir(args.proyecto, claves, "difuminar")
    return {**r, "resumen_es": f"🔒 {len(r['claves'])} cara(s) se difuminarán en el render."}


def cli_consentir(args) -> dict:
    r = decidir(args.proyecto, list(args.pista), "consentir")
    return {**r, "resumen_es": f"✅ {len(r['claves'])} pista(s) marcadas con consentimiento por el usuario."}

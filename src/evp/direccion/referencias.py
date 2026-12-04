"""Estilo de la empresa aprendido de sus videos de referencia (FR-507, research R503). Todo local y sin red.

Los videos de `02-referencias` se leen EN SOLO LECTURA (nunca se tocan; los «solo en línea» de Drive se rechazan) y
se identifican por SHA-256. FFmpeg (evp-media, sin red) entrega cuadros de 64×36 a la cadencia estándar; la
detección de cortes y las métricas se calculan aquí, deterministas:
- corte = pico local de max(Δluminancia/0,08, Δhistograma/0,35) ≥ 1 que supera 3× la mediana de su entorno. La
  Δluminancia se compensa por movimiento (el mejor desplazamiento de ±2 px): un paneo o un temblor no son cortes;
- planos, ASL, CV de la duración de los planos, cortes por minuto, loudness integrado, formato y color medio;
- estilo sugerido: ASL < 2,2 s → redes · 2,2–4,5 s → youtube · > 4,5 s o plano secuencia → premium.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import numpy as np

from evp import config
from evp.errores import ErrorInterno, ErrorValidacion
from evp.ingesta import drive, huella, sonda
from evp.ingesta.sonda import cadencia_estandar
from evp.proyecto import almacen
from evp.proyecto.clientes import cargar_cliente, carpeta_cliente
from evp.seguridad.contenedor import Montaje, por_defecto

VERSION = "ref1"
ANCHO, ALTO = 64, 36
UMBRAL_LUMA, UMBRAL_HIST = 0.08, 0.35
VECINDAD, SEPARACION_MIN, FACTOR_MEDIANA = 15, 4, 3.0
ASL_REDES, ASL_PREMIUM = 2.2, 4.5
EXT = {".mov", ".mp4", ".m4v"}
FORMATOS = {"9:16": 9 / 16, "16:9": 16 / 9, "4:5": 4 / 5, "1:1": 1.0}


def _luma(rgb: np.ndarray) -> np.ndarray:
    x = rgb.astype(np.float32) / 255.0
    return 0.2126 * x[..., 0] + 0.7152 * x[..., 1] + 0.0722 * x[..., 2]


def _dif_compensada(a: np.ndarray, b: np.ndarray, m: int = 2) -> np.ndarray:
    """Diferencia media |b − a| con el mejor desplazamiento de ±m px (a y b: (n, alto, ancho))."""
    alto, ancho = a.shape[1:]
    centro = b[:, m:alto - m, m:ancho - m]
    mejor = None
    for dy in range(-m, m + 1):
        for dx in range(-m, m + 1):
            d = np.abs(centro - a[:, m + dy:alto - m + dy, m + dx:ancho - m + dx]).mean(axis=(1, 2))
            mejor = d if mejor is None else np.minimum(mejor, d)
    return mejor


def puntajes(cuadros: np.ndarray) -> np.ndarray:
    """cuadros (n, alto, ancho, 3) uint8 → puntaje de corte por cuadro (el cuadro i abre un plano nuevo)."""
    n = len(cuadros)
    s = np.zeros(n, dtype=np.float64)
    previo_y = previo_h = None
    for a in range(0, n, 2000):
        y = _luma(cuadros[a:a + 2000])
        h = np.stack([np.histogram(f, bins=16, range=(0, 1))[0] for f in y]).astype(np.float64)
        h /= h.sum(axis=1, keepdims=True)
        if previo_y is not None:
            y = np.concatenate([previo_y[None], y])
            h = np.concatenate([previo_h[None], h])
        d = _dif_compensada(y[:-1], y[1:])
        dh = 0.5 * np.abs(np.diff(h, axis=0)).sum(axis=1)
        inicio = a if previo_y is not None else a + 1
        s[inicio:inicio + len(d)] = np.maximum(d / UMBRAL_LUMA, dh / UMBRAL_HIST)
        previo_y, previo_h = y[-1], h[-1]
    return s


def detectar_cortes(s: np.ndarray) -> list[int]:
    candidatos = []
    for i in range(1, len(s)):
        if s[i] < 1:
            continue
        a, b = max(1, i - 2), min(len(s), i + 3)
        if s[i] < s[a:b].max():
            continue
        entorno = np.concatenate([s[max(1, i - VECINDAD):i], s[i + 1:i + 1 + VECINDAD]])
        if len(entorno) and s[i] <= FACTOR_MEDIANA * float(np.median(entorno)):
            continue
        candidatos.append(i)
    cortes: list[int] = []
    for i in candidatos:  # separación mínima: gana el más fuerte
        if cortes and i - cortes[-1] < SEPARACION_MIN:
            if s[i] > s[cortes[-1]]:
                cortes[-1] = i
            continue
        cortes.append(i)
    return cortes


def estilo_para(asl_s: float, cortes: int) -> str:
    if cortes == 0 or asl_s > ASL_PREMIUM:
        return "premium"
    return "redes" if asl_s < ASL_REDES else "youtube"


def formato_de(ancho: int, alto: int) -> str:
    r = ancho / alto
    nombre, valor = min(FORMATOS.items(), key=lambda kv: abs(kv[1] - r))
    return nombre if abs(valor - r) / valor <= 0.08 else "otro"


def metricas(cuadros: np.ndarray, fps: float) -> dict:
    n = len(cuadros)
    if n < 2:
        raise ErrorValidacion("REFERENCIA_MUY_CORTA", "La referencia es demasiado corta para analizarla.")
    cortes = detectar_cortes(puntajes(cuadros))
    bordes = [0, *cortes, n]
    duraciones = np.diff(bordes) / fps
    total = n / fps
    rgb = np.zeros(3)
    sat = brillo = 0.0
    for a in range(0, n, 2000):
        x = cuadros[a:a + 2000].astype(np.float64) / 255.0
        rgb += x.reshape(-1, 3).sum(axis=0)
        mx, mn = x.max(axis=3), x.min(axis=3)
        sat += float(np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0).sum())
        brillo += float(_luma(cuadros[a:a + 2000]).sum())
    pixeles = n * cuadros.shape[1] * cuadros.shape[2]
    medio = np.clip(np.round(255 * rgb / pixeles), 0, 255).astype(int)
    asl = total / len(duraciones)
    return {"cortes_s": [round(c / fps, 3) for c in cortes], "planos": len(duraciones), "asl_s": round(asl, 3),
            "cv": round(float(duraciones.std() / duraciones.mean()), 3) if len(duraciones) > 1 else 0.0,
            "cortes_por_minuto": round(len(cortes) / (total / 60), 2),
            "color_medio": "#{:02x}{:02x}{:02x}".format(*medio), "brillo": round(brillo / pixeles, 3),
            "saturacion": round(sat / pixeles, 3), "estilo_sugerido": estilo_para(asl, len(cortes))}


# --- Análisis de un archivo --------------------------------------------------------------------
def _ruta_estilo(cliente_id: str) -> Path:
    return carpeta_cliente(cliente_id) / "estilo_referencias.json"


def cargar(cliente_id: str) -> dict:
    r = _ruta_estilo(cliente_id)
    return almacen.leer_json(r) if r.exists() else {"videos": {}, "resumen": None}


def _dentro(ruta: Path, base: Path) -> bool:
    try:
        ruta.resolve().relative_to(base.resolve())
        return True
    except ValueError:
        return False


def _cuadros(ruta: Path, fps: str, tmp: Path) -> np.ndarray:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"/entrada/{ruta.name}", "-an", "-sn", "-dn",
        "-vf", f"fps={fps},scale={ANCHO}:{ALTO}:flags=area,format=rgb24", "-f", "rawvideo", "/salida/ref.rgb"],
        montajes=[Montaje(ruta.parent, "/entrada")], salida_rw=tmp, timeout_s=3600)
    if r.codigo != 0:
        raise ErrorInterno("REFERENCIA_FALLIDA", f"No se pudo leer la referencia «{ruta.name}».",
                           {"final": r.errores[-500:]})
    datos = np.fromfile(tmp / "ref.rgb", dtype=np.uint8)
    (tmp / "ref.rgb").unlink(missing_ok=True)
    return datos.reshape(-1, ALTO, ANCHO, 3)


def analizar_archivo(cliente_id: str, ruta: Path, espera_drive_s: float = 5.0) -> tuple[str, dict]:
    c = cargar_cliente(cliente_id)
    ruta = Path(ruta)
    if ruta.is_symlink() or not ruta.is_file():
        raise ErrorValidacion("REFERENCIA_INVALIDA", f"«{ruta.name}» no es un archivo (o es un enlace).")
    if not _dentro(ruta, Path(c.carpeta_medios)):
        raise ErrorValidacion("REFERENCIA_FUERA_DE_LA_CARPETA", "Las referencias se leen solo desde la carpeta del "
                                                                "cliente en Drive.")
    ok, mensaje = drive.disponible(ruta, espera_drive_s)
    if not ok:
        raise ErrorValidacion("ARCHIVO_SOLO_EN_LINEA", mensaje)
    sha = huella.sha256_archivo(ruta)
    previo = cargar(cliente_id)["videos"].get(sha)
    if previo and previo.get("version") == VERSION:
        return sha, previo
    dt = sonda.sondear(ruta)
    if dt.video is None:
        raise ErrorValidacion("REFERENCIA_SIN_VIDEO", f"«{ruta.name}» no tiene video.")
    v = dt.video
    fps = v.fps_destino or cadencia_estandar(v.fps_promedio or 30.0)
    num, _, den = fps.partition("/")
    fps_f = float(num) / float(den or 1)
    ancho, alto = (v.alto, v.ancho) if abs(v.rotacion_grados) % 180 == 90 else (v.ancho, v.alto)
    tmp = carpeta_cliente(cliente_id) / ".tmp-referencias"
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        m = metricas(_cuadros(ruta, fps, tmp), fps_f)
    finally:
        for f in tmp.glob("*"):
            f.unlink(missing_ok=True)
        tmp.rmdir()
    loudness = None
    if dt.audio:
        from evp.verificacion.informe import _loudness_final

        try:
            loudness = _loudness_final(ruta)["integrado_lufs"]
        except ErrorInterno:
            loudness = None
    datos = {"nombre": ruta.name, "duracion_s": round(dt.duracion_s, 3), "ancho": ancho, "alto": alto,
             "formato": formato_de(ancho, alto), "fps": round(fps_f, 3), **m,
             "loudness_lufs": None if loudness is None or loudness == float("-inf") else round(loudness, 1),
             "version": VERSION, "analizado": datetime.now(UTC).isoformat(timespec="seconds")}
    return sha, datos


def resumir(videos: dict) -> dict | None:
    if not videos:
        return None
    asl = float(np.median([v["asl_s"] for v in videos.values()]))
    cortes = sum(len(v["cortes_s"]) for v in videos.values())
    return {"videos": len(videos), "asl_mediana_s": round(asl, 3), "estilo_sugerido": estilo_para(asl, cortes),
            "cortes_por_minuto_mediana": round(float(np.median([v["cortes_por_minuto"] for v in videos.values()])),
                                               2),
            "formatos": sorted({v["formato"] for v in videos.values()}),
            "loudness_mediana_lufs": (round(float(np.median(x)), 1) if (x := [v["loudness_lufs"] for v in
                                                                              videos.values()
                                                                              if v["loudness_lufs"] is not None])
                                      else None)}


def analizar(cliente_id: str, archivos: list[Path] | None = None, espera_drive_s: float = 5.0) -> dict:
    c = cargar_cliente(cliente_id)
    if not archivos:
        carpeta = Path(c.carpeta_medios) / "02-referencias"
        archivos = sorted(p for p in carpeta.rglob("*") if p.suffix.lower() in EXT and not p.is_symlink()
                          and not drive.es_temporal(p.name)) if carpeta.exists() else []
    if not archivos:
        raise ErrorValidacion("SIN_REFERENCIAS", "No hay videos de referencia en 02-referencias.")
    resultados = [analizar_archivo(cliente_id, Path(a), espera_drive_s) for a in archivos]
    ruta = _ruta_estilo(cliente_id)
    with almacen.bloqueo(ruta):
        estilo = cargar(cliente_id)
        for sha, datos in resultados:
            estilo["videos"][sha] = datos
        estilo["resumen"] = resumir(estilo["videos"])
        almacen.escribir_json_atomico(ruta, estilo)
    return {"analizados": [{"sha256": s[:12], **{k: d[k] for k in ("nombre", "planos", "asl_s", "cortes_por_minuto",
                                                                   "formato", "estilo_sugerido")}}
                           for s, d in resultados], "resumen": estilo["resumen"]}


def estilo_sugerido(cliente_id: str) -> tuple[str, str] | None:
    """(estilo, motivo) si hay referencias analizadas."""
    r = cargar(cliente_id).get("resumen")
    if not r:
        return None
    asl = f"{r['asl_mediana_s']:.1f}".replace(".", ",")
    return r["estilo_sugerido"], (f"sugerido por {r['videos']} video(s) de referencia de la marca (duración media "
                                  f"de plano: {asl} s)")


# --- CLI ---------------------------------------------------------------------------------------
def cli_analizar(args) -> dict:
    r = analizar(args.cliente, [Path(a) for a in args.archivo] if args.archivo else None)
    s = r["resumen"]
    lineas = [f"🎞️ {x['nombre']}: {x['planos']} planos · ASL {x['asl_s']:.2f} s · {x['cortes_por_minuto']:.0f} "
              f"cortes/min · {x['formato']} → {x['estilo_sugerido']}" for x in r["analizados"]]
    lineas.append(f"✅ Estilo de la marca: «{s['estilo_sugerido']}» (ASL mediano {s['asl_mediana_s']:.2f} s en "
                  f"{s['videos']} video(s)).")
    return {**r, "resumen_es": "\n".join(lineas)}


def cli_mostrar(args) -> dict:
    e = cargar(args.cliente)
    s = e.get("resumen")
    return {"estilo": e, "resumen_es": (f"Estilo «{s['estilo_sugerido']}» · ASL mediano {s['asl_mediana_s']:.2f} s · "
                                        f"{s['videos']} referencia(s) · formatos {', '.join(s['formatos'])}."
                                        if s else "Este cliente aún no tiene referencias analizadas.")}

"""Informe de ingesta (FR-015, contracts/informes.md). Sin datos personales."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from evp.proyecto import almacen
from evp.proyecto.medios import DatosTecnicos


def construir(medio_id: str, nombre: str, veredicto: str, dt: DatosTecnicos, conversiones: list[dict],
              derivados: list[dict], verificaciones: dict, muestras: list[dict], advertencias: list[dict],
              herramientas: dict) -> dict:
    return {
        "tipo": "informe_ingesta", "esquema_version": "1.0.0", "medio_id": medio_id,
        "nombre_original": nombre, "veredicto": veredicto,
        "datos_tecnicos": dt.model_dump(mode="json"), "conversiones": conversiones,
        "derivados": derivados, "verificaciones": verificaciones, "muestras": muestras,
        "advertencias": advertencias, "herramientas": herramientas,
        "creado": datetime.now(UTC).isoformat(timespec="seconds"),
    }


def a_markdown(inf: dict) -> str:
    icono = {"listo": "✅", "revision": "⚠️", "rechazado": "⛔"}[inf["veredicto"]]
    dt = inf["datos_tecnicos"]
    v = dt.get("video") or {}
    lineas = [f"# {icono} Ingesta: {inf['nombre_original']}", "",
              f"- Veredicto: **{inf['veredicto']}**",
              f"- Duración: {dt['duracion_s']:.2f} s"]
    if v:
        lineas.append(f"- Video: {v.get('ancho')}×{v.get('alto')}, {v.get('fps_promedio') or '?'} fps"
                      f"{' (VFR)' if v.get('vfr') else ''}, HDR: {v.get('hdr')}, log: {v.get('log')}")
    for c in inf["conversiones"]:
        lineas.append(f"- Conversión: {c['tipo']}")
    ver = inf["verificaciones"]
    lineas.append(f"- Original intacto: {'sí' if ver.get('original_intacto') else 'NO'}")
    if "desfase_av_final_s" in ver:
        lineas.append(f"- Desfase audio–video final: {ver['desfase_av_final_s'] * 1000:.1f} ms "
                      f"(límite {ver['limite_desfase_s'] * 1000:.1f} ms)")
    for a in inf["advertencias"]:
        lineas.append(f"- ⚠️ {a['mensaje_es']}")
    return "\n".join(lineas) + "\n"


def guardar(carpeta: Path, inf: dict) -> None:
    ruta = carpeta / "informe.json"
    md = carpeta / "informe.md"
    with almacen.bloqueo(ruta), almacen.bloqueo(md):
        almacen.escribir_json_atomico(ruta, inf)
        almacen.escribir_bytes_atomico(md, a_markdown(inf).encode("utf-8"))

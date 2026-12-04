"""Descarga y verifica los modelos de MODELOS.lock y los recursos gráficos de RECURSOS.lock.

Es el ÚNICO código del proyecto que usa la red en tiempo de instalación. Los modelos quedan en
~/EditorVideosPro/modelos/<id>/ y los recursos en ~/EditorVideosPro/recursos/<id>/, en solo lectura.
Nunca se acepta un archivo cuya huella no coincida. De npm solo se bajan tarballs (no se ejecuta npm).
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import os
import stat
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

LOCK = Path(__file__).with_name("MODELOS.lock")
LOCK_RECURSOS = Path(__file__).with_name("RECURSOS.lock")
HF = "https://huggingface.co"
NPM = "https://registry.npmjs.org"
MAX_TARBALL = 50 * 1024 * 1024
BLOQUE = 8 * 1024 * 1024


def carpeta_modelos() -> Path:
    base = Path(os.environ.get("EVP_HOME", Path.home() / "EditorVideosPro"))
    return base / "modelos"


def carpeta_recursos() -> Path:
    base = Path(os.environ.get("EVP_HOME", Path.home() / "EditorVideosPro"))
    return base / "recursos"


def leer_lock(ruta: Path = LOCK) -> dict:
    with ruta.open(encoding="utf-8") as f:
        return json.load(f)


def git_blob_sha1(ruta: Path) -> str:
    tam = ruta.stat().st_size
    h = hashlib.sha1(usedforsecurity=False)
    h.update(f"blob {tam}\0".encode())
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(BLOQUE), b""):
            h.update(bloque)
    return h.hexdigest()


def sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(BLOQUE), b""):
            h.update(bloque)
    return h.hexdigest()


def verificar_archivo(ruta: Path, esperado: dict) -> tuple[bool, str]:
    """Compara tamaño y huella (sha256 o git_blob_sha1) contra la entrada del lock."""
    if ruta.stat().st_size != esperado["tamano_bytes"]:
        return False, f"tamaño {ruta.stat().st_size} ≠ {esperado['tamano_bytes']}"
    if "sha256" in esperado:
        real = sha256(ruta)
        return (real == esperado["sha256"], f"sha256 {real}")
    if "git_blob_sha1" in esperado:
        real = git_blob_sha1(ruta)
        return (real == esperado["git_blob_sha1"], f"git_blob_sha1 {real}")
    return False, "la entrada del lock no tiene huella"


def _descargar(url: str, destino_tmp: Path) -> None:
    if not url.startswith(f"{HF}/"):
        raise SystemExit(f"⛔ URL no permitida: solo se descarga desde {HF}/")
    peticion = urllib.request.Request(url, headers={"User-Agent": "evp-descargar/0.1"})  # noqa: S310 (https verificado arriba)
    with urllib.request.urlopen(peticion, timeout=60) as r, destino_tmp.open("wb") as f:  # noqa: S310
        for bloque in iter(lambda: r.read(BLOQUE), b""):
            f.write(bloque)


def descargar_archivo(repo: str, revision: str, entrada: dict, carpeta: Path) -> dict:
    destino = carpeta / Path(entrada["archivo"]).name  # «onnx/model.onnx» del repo → «model.onnx» en local
    if destino.exists():
        ok, detalle = verificar_archivo(destino, entrada)
        if ok:
            return {"archivo": entrada["archivo"], "ok": True, "detalle": "ya existía y es válido"}
        raise SystemExit(f"⛔ {destino} existe pero NO coincide ({detalle}). Revísalo a mano.")
    url = f"{HF}/{repo}/resolve/{revision}/{entrada['archivo']}"
    carpeta.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=carpeta, prefix=".descarga-", delete=False) as t:
        tmp = Path(t.name)
    try:
        _descargar(url, tmp)
        ok, detalle = verificar_archivo(tmp, entrada)
        if not ok:
            raise SystemExit(f"⛔ Huella incorrecta para {entrada['archivo']}: {detalle}. Abortado.")
        os.replace(tmp, destino)
        destino.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
        return {"archivo": entrada["archivo"], "ok": True, "detalle": detalle}
    finally:
        tmp.unlink(missing_ok=True)


def descargar_referencia_equivalencia(modelo: dict, carpeta_tmp: Path) -> Path:
    """Descarga el pytorch_model.bin de referencia (solo para verificar equivalencia; luego se borra)."""
    ref = modelo["verificacion_equivalencia"]
    entrada = {"archivo": ref["referencia_archivo"], "tamano_bytes": ref["referencia_tamano_bytes"],
               "sha256": ref["referencia_sha256"]}
    descargar_archivo(ref["referencia_repo"], ref["referencia_revision"], entrada, carpeta_tmp)
    return carpeta_tmp / ref["referencia_archivo"]


def bloquear_carpeta(carpeta: Path) -> None:
    for p in carpeta.rglob("*"):
        if p.is_file():
            p.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
    for p in sorted([carpeta, *[d for d in carpeta.rglob("*") if d.is_dir()]], reverse=True):
        p.chmod(stat.S_IRUSR | stat.S_IXUSR | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)


def desbloquear_carpeta(carpeta: Path) -> None:
    if carpeta.exists():
        carpeta.chmod(stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)


def descargar_todo(confirmo: bool) -> list[dict]:
    if not confirmo:
        raise SystemExit("Este paso usa internet para bajar modelos. Repite con --confirmo.")
    lock = leer_lock()
    base = carpeta_modelos()
    resultados = []
    for m in lock["modelos"]:
        carpeta = base / m["id"]
        desbloquear_carpeta(carpeta)
        for entrada in m["archivos"]:
            r = descargar_archivo(m["repo"], m["revision"], entrada, carpeta)
            r["modelo"] = m["id"]
            resultados.append(r)
        bloquear_carpeta(carpeta)
    return resultados


def verificar_todo() -> list[dict]:
    """Verificación sin red: tamaños, huellas y permisos de solo lectura."""
    lock = leer_lock()
    base = carpeta_modelos()
    salida = []
    for m in lock["modelos"]:
        carpeta = base / m["id"]
        for entrada in m["archivos"]:
            ruta = carpeta / Path(entrada["archivo"]).name
            if not ruta.exists():
                salida.append({"modelo": m["id"], "archivo": entrada["archivo"], "ok": False,
                               "detalle": "falta"})
                continue
            ok, detalle = verificar_archivo(ruta, entrada)
            solo_lectura = not (ruta.stat().st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
            salida.append({"modelo": m["id"], "archivo": entrada["archivo"], "ok": ok,
                           "solo_lectura": solo_lectura, "detalle": detalle})
    return salida


# --- Recursos gráficos (tarballs de npm, sin ejecutar npm) -------------------------------------
def _bajar_tarball(url: str) -> bytes:
    if not url.startswith(f"{NPM}/") or not url.endswith(".tgz"):
        raise SystemExit(f"⛔ URL no permitida: solo tarballs de {NPM}/")
    peticion = urllib.request.Request(url, headers={"User-Agent": "evp-descargar/0.1"})  # noqa: S310 (https verificado arriba)
    with urllib.request.urlopen(peticion, timeout=120) as r:  # noqa: S310
        datos = r.read(MAX_TARBALL + 1)
    if len(datos) > MAX_TARBALL:
        raise SystemExit("⛔ Tarball demasiado grande: abortado.")
    return datos


def extraer_recurso(recurso: dict, datos: bytes, carpeta: Path) -> list[dict]:
    """Verifica el tarball (tamaño, sha256, integridad npm) y extrae SOLO los miembros listados, cada uno con su
    huella. Nunca usa extractall: cada miembro se lee como bytes y se escribe con su nombre base."""
    if len(datos) != recurso["tamano_bytes"] or hashlib.sha256(datos).hexdigest() != recurso["sha256"]:
        raise SystemExit(f"⛔ Huella incorrecta del paquete {recurso['id']}. Abortado.")
    integridad = "sha512-" + base64.b64encode(hashlib.sha512(datos).digest()).decode()
    if integridad != recurso["integridad_npm"]:
        raise SystemExit(f"⛔ La integridad npm de {recurso['id']} no coincide. Abortado.")
    carpeta.mkdir(parents=True, exist_ok=True)
    salida = []
    with tarfile.open(fileobj=io.BytesIO(datos), mode="r:gz") as t:
        for entrada in recurso["archivos"]:
            miembro = t.getmember(entrada["miembro"])
            if not miembro.isfile() or miembro.size != entrada["tamano_bytes"]:
                raise SystemExit(f"⛔ Miembro inesperado en {recurso['id']}: {entrada['miembro']}")
            contenido = t.extractfile(miembro).read()
            if hashlib.sha256(contenido).hexdigest() != entrada["sha256"]:
                raise SystemExit(f"⛔ Huella incorrecta de {entrada['miembro']}. Abortado.")
            destino = carpeta / Path(entrada["miembro"]).name
            if destino.exists():
                destino.chmod(stat.S_IRUSR | stat.S_IWUSR)
            destino.write_bytes(contenido)
            destino.chmod(stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
            salida.append({"recurso": recurso["id"], "archivo": destino.name, "ok": True})
    return salida


def descargar_recursos(confirmo: bool) -> list[dict]:
    if not confirmo:
        raise SystemExit("Este paso usa internet para bajar recursos gráficos. Repite con --confirmo.")
    lock = leer_lock(LOCK_RECURSOS)
    base = carpeta_recursos()
    resultados = []
    for r in lock["recursos"]:
        carpeta = base / r["id"]
        if all(x["ok"] for x in _verificar_recurso(r, carpeta)):
            resultados += [{"recurso": r["id"], "archivo": Path(a["miembro"]).name, "ok": True,
                            "detalle": "ya existía y es válido"} for a in r["archivos"]]
            continue
        desbloquear_carpeta(carpeta)
        resultados += extraer_recurso(r, _bajar_tarball(r["tarball"]), carpeta)
        bloquear_carpeta(carpeta)
    return resultados


def _verificar_recurso(r: dict, carpeta: Path) -> list[dict]:
    salida = []
    for a in r["archivos"]:
        ruta = carpeta / Path(a["miembro"]).name
        if not ruta.exists():
            salida.append({"recurso": r["id"], "archivo": ruta.name, "ok": False, "detalle": "falta"})
            continue
        ok = ruta.stat().st_size == a["tamano_bytes"] and sha256(ruta) == a["sha256"]
        solo_lectura = not (ruta.stat().st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH))
        salida.append({"recurso": r["id"], "archivo": ruta.name, "ok": ok, "solo_lectura": solo_lectura})
    return salida


def verificar_recursos() -> list[dict]:
    lock = leer_lock(LOCK_RECURSOS)
    return [x for r in lock["recursos"] for x in _verificar_recurso(r, carpeta_recursos() / r["id"])]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Descarga y verifica los modelos de MODELOS.lock")
    p.add_argument("--confirmo", action="store_true", help="autoriza el uso de internet")
    p.add_argument("--solo-verificar", action="store_true", help="no descarga; verifica lo que hay")
    p.add_argument("--recursos", action="store_true", help="recursos gráficos (RECURSOS.lock) en vez de modelos")
    a = p.parse_args(argv)
    if a.recursos:
        res = verificar_recursos() if a.solo_verificar else descargar_recursos(a.confirmo)
    else:
        res = verificar_todo() if a.solo_verificar else descargar_todo(a.confirmo)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0 if all(r["ok"] for r in res) else 1


if __name__ == "__main__":
    sys.exit(main())

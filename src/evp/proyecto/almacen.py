"""Persistencia segura: escritura atómica bajo bloqueo exclusivo y hash canónico de JSON."""

from __future__ import annotations

import contextlib
import fcntl
import hashlib
import json
import os
import tempfile
import threading
import time
from collections.abc import Iterator
from pathlib import Path
from typing import Any

_bloqueos_activos = threading.local()


def _activos() -> set[str]:
    if not hasattr(_bloqueos_activos, "rutas"):
        _bloqueos_activos.rutas = set()
    return _bloqueos_activos.rutas


def leer_json(ruta: Path) -> Any:
    with Path(ruta).open(encoding="utf-8") as f:
        return json.load(f)


def json_canonico(datos: Any) -> str:
    return json.dumps(datos, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_de_json(datos: Any) -> str:
    return hashlib.sha256(json_canonico(datos).encode("utf-8")).hexdigest()


@contextlib.contextmanager
def bloqueo(ruta: Path, timeout_s: float = 30.0) -> Iterator[None]:
    """Bloqueo exclusivo (fcntl) asociado a `ruta`. Reentrante dentro del mismo hilo."""
    ruta = Path(ruta)
    clave = str(ruta.resolve())
    if clave in _activos():
        yield
        return
    ruta.parent.mkdir(parents=True, exist_ok=True)
    archivo_lock = ruta.with_name(f".{ruta.name}.lock")
    fd = os.open(archivo_lock, os.O_RDWR | os.O_CREAT, 0o600)
    limite = time.monotonic() + timeout_s
    try:
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= limite:
                    raise TimeoutError(f"otro proceso está escribiendo {ruta.name}") from None
                time.sleep(0.05)
        _activos().add(clave)
        try:
            yield
        finally:
            _activos().discard(clave)
            fcntl.flock(fd, fcntl.LOCK_UN)
    finally:
        os.close(fd)


def escribir_bytes_atomico(ruta: Path, contenido: bytes) -> None:
    ruta = Path(ruta)
    if str(ruta.resolve()) not in _activos():
        raise RuntimeError(f"escritura de {ruta.name} sin bloqueo: usa almacen.bloqueo(ruta)")
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=ruta.parent, prefix=f".{ruta.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(contenido)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, ruta)
        dir_fd = os.open(ruta.parent, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(tmp)
        raise


def escribir_json_atomico(ruta: Path, datos: Any) -> None:
    texto = json.dumps(datos, ensure_ascii=False, indent=2, sort_keys=False) + "\n"
    escribir_bytes_atomico(ruta, texto.encode("utf-8"))

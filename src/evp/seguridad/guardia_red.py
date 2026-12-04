"""Guardia de red irrevocable para el orquestador (constitución II, research R17).

Instala un audit hook de Python (PEP 578). Una vez activo NO se puede quitar: cualquier intento de
conexión IP, resolución DNS, envío a IP, bind a IP o petición urllib lanza PermissionError. Los
sockets locales AF_UNIX siguen permitidos. Los contenedores ya corren con --network none; esto
cubre el proceso del host.
"""

from __future__ import annotations

import socket
import sys

_ACTIVA = False
_INSTALADA = False

_EVENTOS_DNS = {"socket.getaddrinfo", "socket.gethostbyname", "socket.gethostbyaddr",
                "socket.getnameinfo", "socket.gethostbyname_ex"}
_EVENTOS_DIRECCION = {"socket.connect", "socket.sendto", "socket.sendmsg", "socket.bind"}


def _es_direccion_ip(direccion: object) -> bool:
    return isinstance(direccion, tuple)


def _hook(evento: str, argumentos: tuple) -> None:
    if evento in _EVENTOS_DNS:
        raise PermissionError("guardia de red: resolución DNS bloqueada (INTENTO_DE_RED)")
    if evento in _EVENTOS_DIRECCION:
        sock = argumentos[0] if argumentos else None
        direccion = argumentos[1] if len(argumentos) > 1 else None
        familia = getattr(sock, "family", None)
        if familia in (socket.AF_INET, socket.AF_INET6) or _es_direccion_ip(direccion):
            raise PermissionError(f"guardia de red: {evento} a IP bloqueado (INTENTO_DE_RED)")
    if evento == "urllib.Request":
        raise PermissionError("guardia de red: petición urllib bloqueada (INTENTO_DE_RED)")


def activar() -> None:
    """Activa la guardia para el resto de la vida del proceso. Es idempotente e irrevocable."""
    global _ACTIVA, _INSTALADA
    if not _INSTALADA:
        sys.addaudithook(_hook)
        _INSTALADA = True
    _ACTIVA = True


def activa() -> bool:
    return _INSTALADA

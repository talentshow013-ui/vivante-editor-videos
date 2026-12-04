"""Motor Docker (ADR-0015): las MISMAS garantías que apple/container para Windows (WSL2) y Mac Intel.

Toda ejecución va con:
  docker run --rm --pull never --network none --read-only --user 1000:1000 --cap-drop ALL
             --security-opt no-new-privileges --ipc private --pids-limit 4096 --log-driver none
             --cpus N --memory M --memory-swap M --tmpfs /tmp:rw,noexec,nosuid,nodev
             [--name evp-…] --env … --mount type=bind,…,readonly … [--mount type=bind,…,target=/salida]
             evp.invalid/<imagen>:<versión> argumentos…
- Nunca --privileged, nunca --cap-add, nunca el socket de Docker montado, nunca seccomp=unconfined.
- --pull never: si la imagen no está en el equipo, falla; jamás se descarga nada al ejecutar.
- La imagen local debe tener EXACTAMENTE el digest registrado para el motor «docker» en IMAGENES.lock
  (`docker image inspect` → Id).
- Con --network none el contenedor solo tiene la interfaz de loopback: no hay DNS posible (equivale a --no-dns,
  opción que Docker no tiene).
- --log-driver none: lo que imprime el proceso (p. ej. transcripciones) no queda guardado en los registros de Docker.
- El motor debe ser LOCAL (socket unix:// de este equipo), Linux y con seccomp: con un DOCKER_HOST o un contexto
  tcp:// o ssh:// los medios se procesarían en otra máquina, así que ni se le habla.
"""

from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno, ErrorSeguridad
from evp.seguridad.contenedor import MOTOR_DOCKER, Contenedor, Montaje, validar_montajes

VARIABLE_BIN = "EVP_DOCKER_BIN"
# Rutas absolutas conocidas (WSL con integración de Docker Desktop o Docker Engine: /usr/bin/docker;
# Docker Desktop en Mac: /usr/local/bin/docker o ~/.docker/bin/docker). PATH solo como último recurso.
RUTAS_DOCKER = ("/usr/bin/docker", "/usr/local/bin/docker", "/Applications/Docker.app/Contents/Resources/bin/docker")

PIDS_MAX = 4096          # tope de procesos e hilos: corta una bomba de procesos sin estorbar a Chromium ni a ffmpeg
TMPFS = "/tmp:rw,noexec,nosuid,nodev"  # noqa: S108 — /tmp en memoria DENTRO del contenedor, nunca en el host

# `uname -m` del motor → (platform_machine de Linux, plataforma OCI)
_ARQUITECTURAS = {"x86_64": ("x86_64", "linux/amd64"), "amd64": ("x86_64", "linux/amd64"),
                  "aarch64": ("aarch64", "linux/arm64"), "arm64": ("aarch64", "linux/arm64")}


def _ejecutable(ruta: str | Path) -> bool:
    p = Path(ruta)
    return p.is_absolute() and p.is_file() and os.access(p, os.X_OK)


def buscar_docker() -> str | None:
    """Ruta absoluta del cliente `docker` (EVP_DOCKER_BIN la fuerza), o None si no hay."""
    forzado = os.environ.get(VARIABLE_BIN, "").strip()
    if forzado:
        return forzado if _ejecutable(forzado) else None
    for ruta in (*RUTAS_DOCKER, str(Path.home() / ".docker" / "bin" / "docker")):
        if _ejecutable(ruta):
            return ruta
    hallado = shutil.which("docker")
    return str(Path(hallado).resolve()) if hallado else None


def _campo_mount(texto: str) -> str:
    """Docker lee --mount como CSV: un campo con coma o comillas va entre comillas (rutas como «Clínica, Aurora»)."""
    if any(c in texto for c in ',"\n\r'):
        return '"' + texto.replace('"', '""') + '"'
    return texto


def opcion_mount(origen: str, destino: str, solo_lectura: bool) -> str:
    campos = ["type=bind", _campo_mount(f"source={origen}"), _campo_mount(f"target={destino}")]
    if solo_lectura:
        campos.append("readonly")
    return ",".join(campos)


class ContenedorDocker(Contenedor):
    MOTOR = MOTOR_DOCKER
    NOMBRE = "Docker"
    AYUDA_ARRANQUE = ("Abre Docker Desktop (en Windows, con la integración WSL activada para tu Ubuntu), espera a "
                      "que diga «Engine running» y vuelve a intentarlo.")
    PISTA_ARRANQUE = "abre Docker Desktop"
    AYUDA_CONSTRUCTOR = "`docker stop buildx_buildkit_…` (o `docker buildx stop`)"

    def __init__(self, docker_bin: str | None = None, lock: Path = config.IMAGENES_LOCK):
        super().__init__(docker_bin or buscar_docker() or "", lock)
        self._info: dict | None = None
        self._endpoint: str | None = None

    # --- Estado del motor ----------------------------------------------------------------------------------------
    def endpoint(self) -> str:
        """A dónde habla el cliente `docker`: DOCKER_HOST o, si no, el del contexto actual (`docker context`)."""
        host = os.environ.get("DOCKER_HOST", "").strip()
        if host or not self.bin:
            return host
        if self._endpoint is None:
            try:
                r = subprocess.run([self.bin, "context", "inspect", "--format", "{{.Endpoints.docker.Host}}"],
                                   capture_output=True, text=True, timeout=20, check=False)
                self._endpoint = r.stdout.strip() if r.returncode == 0 else ""
            except (OSError, subprocess.TimeoutExpired):
                self._endpoint = ""
        return self._endpoint

    def es_local(self) -> bool:
        """Solo un socket unix:// de ESTE equipo. Un motor tcp:// o ssh:// procesaría los medios en otra máquina."""
        return self.endpoint().startswith("unix://")

    def info(self, refrescar: bool = False) -> dict:
        """`docker info` (JSON) del motor; {} si no responde o no es local (con uno remoto ni se habla).
        Se guarda para no preguntar en cada comando."""
        if self._info is not None and not refrescar:
            return self._info
        datos: dict = {}
        if self.bin and self.es_local():
            try:
                r = subprocess.run([self.bin, "info", "--format", "{{json .}}"], capture_output=True, timeout=20,
                                   check=False)
                if r.returncode == 0:
                    leido = json.loads(r.stdout or b"{}")
                    if isinstance(leido, dict) and not leido.get("ServerErrors"):
                        datos = leido
            except (OSError, subprocess.TimeoutExpired, ValueError):
                datos = {}
        self._info = datos
        return datos

    def problemas(self, info: dict | None = None) -> list[str]:
        """Por qué este Docker NO sirve como aislamiento (lista vacía = sirve)."""
        if not self.bin:
            return ["no se encontró el programa `docker`"]
        if not self.es_local():
            return [f"el motor Docker no es local ({self.endpoint() or 'destino desconocido'}): solo se acepta un "
                    "socket unix:// de este equipo (revisa DOCKER_HOST y `docker context ls`)"]
        info = self.info() if info is None else info
        if not info:
            return ["el motor de Docker no responde"]
        fallas = []
        if info.get("OSType") != "linux":
            fallas.append(f"el motor corre contenedores «{info.get('OSType')}» (deben ser Linux)")
        seguridad = [str(x) for x in info.get("SecurityOptions") or []]
        seccomp = [x for x in seguridad if x.startswith("name=seccomp")]
        if not seccomp or any("profile=unconfined" in x for x in seccomp):
            fallas.append("el motor no aplica seccomp (filtro de llamadas al sistema)")
        if info.get("Architecture") not in _ARQUITECTURAS:
            fallas.append(f"arquitectura del motor desconocida: {info.get('Architecture')}")
        return fallas

    def servicio_activo(self) -> bool:
        self._endpoint = None
        return not self.problemas(self.info(refrescar=True))

    def _exigir_motor_valido(self) -> None:
        fallas = self.problemas()
        if fallas:
            raise ErrorSeguridad("SIN_AISLAMIENTO", f"El motor Docker no sirve como aislamiento: {'; '.join(fallas)}.")

    def diagnostico(self, activo: bool) -> str:
        if activo:
            i = self.info()
            return (f"Docker {i.get('ServerVersion', '?')} en ejecución ({self.plataforma()}, seccomp activo, "
                    f"{i.get('NCPU', '?')} CPU)")
        return "; ".join(self.problemas()) + f" — {self.AYUDA_ARRANQUE}"

    def _sufijo_motor(self) -> str:
        return " para el motor Docker"

    def _arquitectura_y_plataforma(self) -> tuple[str, str]:
        """Del motor (`docker info`); si no responde, la del equipo."""
        maquina = str(self.info().get("Architecture") or platform.machine()).lower()
        return _ARQUITECTURAS.get(maquina, ("x86_64", "linux/amd64"))

    def arquitectura(self) -> str:
        return self._arquitectura_y_plataforma()[0]

    def plataforma(self) -> str:
        return self._arquitectura_y_plataforma()[1]

    def _cpus(self) -> str:
        """Docker se niega si se piden más CPU de las que tiene su máquina virtual: se recorta a las que hay."""
        pedidas = config.CONFIG.recursos.cpus
        try:
            hay = int(self.info().get("NCPU") or 0)
        except (TypeError, ValueError):
            hay = 0
        hay = hay or os.cpu_count() or pedidas
        return str(max(1, min(pedidas, hay)))

    # --- Imágenes --------------------------------------------------------------------------------------------------
    def digest_local(self, referencia: str) -> str | None:
        try:
            r = subprocess.run([self.bin, "image", "inspect", referencia], capture_output=True, timeout=30,
                               check=False)
        except (OSError, subprocess.TimeoutExpired):
            return None
        if r.returncode != 0:
            return None
        d = json.loads(r.stdout)
        d = d[0] if isinstance(d, list) else d
        return d.get("Id")

    # --- Ejecución ---------------------------------------------------------------------------------------------------
    def construir_comando(
        self,
        imagen: str,
        argumentos: list[str],
        montajes: list[Montaje],
        salida_rw: Path | None = None,
        red: str = "none",
        entrypoint: str | None = None,
        interactivo: bool = False,
        nombre: str | None = None,
    ) -> list[str]:
        entradas, salida = validar_montajes(montajes, salida_rw, red)
        cfg = config.CONFIG.recursos
        cmd = [
            self.bin, "run", "--rm", "--pull", "never", "--network", "none", "--read-only",
            "--user", "1000:1000", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--ipc", "private", "--pids-limit", str(PIDS_MAX), "--log-driver", "none",
            "--cpus", self._cpus(), "--memory", cfg.memoria, "--memory-swap", cfg.memoria,
            "--tmpfs", TMPFS,
        ]
        if nombre:
            cmd += ["--name", nombre]
        for clave, valor in sorted(config.ENTORNO_CONTENEDOR.items()):
            cmd += ["--env", f"{clave}={valor}"]
        for origen, destino in entradas:
            cmd += ["--mount", opcion_mount(origen, destino, solo_lectura=True)]
        if salida is not None:
            cmd += ["--mount", opcion_mount(salida, "/salida", solo_lectura=False)]
        if entrypoint:
            cmd += ["--entrypoint", entrypoint]
        if interactivo:
            cmd.append("--interactive")
        cmd.append(self.referencia(imagen))
        cmd += [str(a) for a in argumentos]
        return cmd

    def _ordenes_detener(self, nombre: str) -> list[list[str]]:
        return [["kill", nombre], ["rm", "--force", nombre]]

    # --- Construcción ----------------------------------------------------------------------------------------------
    def comando_construir(self, carpeta: Path, etiqueta: str) -> list[str]:
        self._exigir_motor_valido()   # nunca se construye en un motor remoto o sin seccomp
        # --platform nativa: si una receta o su imagen base no sirven para esta arquitectura, falla en vez de
        # construirse emulada. --load: la imagen queda en el almacén local aunque el constructor sea otro.
        return [self.bin, "build", "--progress", "plain", "--platform", self.plataforma(), "--load",
                "-f", str(carpeta / "Containerfile"), "-t", etiqueta, str(carpeta)]

    def inspeccionar_construida(self, etiqueta: str) -> dict:
        r = subprocess.run([self.bin, "image", "inspect", etiqueta], capture_output=True, text=True, timeout=30,
                           check=False)
        if r.returncode != 0:
            raise ErrorInterno("IMAGEN_NO_ENCONTRADA", f"No se encontró la imagen {etiqueta}.")
        d = json.loads(r.stdout)
        d = d[0] if isinstance(d, list) else d
        digest = str(d.get("Id", ""))
        if not digest.startswith("sha256:"):
            raise ErrorInterno("IMAGEN_SIN_DIGEST", f"Docker no devolvió un digest sha256 para {etiqueta}.")
        if etiqueta not in (d.get("RepoTags") or [etiqueta]):
            raise ErrorSeguridad("IMAGEN_NOMBRE_INSEGURO", f"La imagen construida no lleva la etiqueta {etiqueta}.")
        plataforma = f"{d.get('Os', '?')}/{d.get('Architecture', '?')}"
        if plataforma != self.plataforma():
            raise ErrorSeguridad("IMAGEN_OTRA_ARQUITECTURA",
                                 f"La imagen {etiqueta} quedó para {plataforma} y este equipo es {self.plataforma()}: "
                                 "correría emulada. Hay que re-fijar la receta para esta arquitectura (ADR-0015).")
        return {"referencia": etiqueta, "digest": digest, "motor": MOTOR_DOCKER, "plataforma": plataforma}

    def _constructores_aparte(self) -> list[str]:
        """Constructores BuildKit en contenedor propio (driver docker-container): tienen red y quedan encendidos."""
        try:
            r = subprocess.run([self.bin, "ps", "--filter", "name=buildx_buildkit", "--format", "{{.Names}}"],
                               capture_output=True, text=True, timeout=30, check=False)
        except (OSError, subprocess.TimeoutExpired):
            return []
        return [x for x in r.stdout.split() if x] if r.returncode == 0 else []

    def constructor_encendido(self) -> bool:
        # El constructor por defecto de Docker vive dentro del motor y solo usa la red mientras construye.
        return bool(self._constructores_aparte())

    def detener_constructor(self) -> None:
        for nombre in self._constructores_aparte():
            try:
                subprocess.run([self.bin, "stop", nombre], capture_output=True, timeout=120, check=False)
            except (OSError, subprocess.TimeoutExpired):
                pass

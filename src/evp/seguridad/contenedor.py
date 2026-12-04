"""ÚNICO punto del proyecto que lanza contenedores (constitución II, ADR-0003 y ADR-0015).

Toda ejecución va con: --network none --no-dns --read-only --user 1000:1000 --rm, límites de CPU y
memoria, /tmp en tmpfs, imagen fijada por digest (IMAGENES.lock), montajes de entrada en solo
lectura y como mucho UNA carpeta de salida escribible dentro del espacio de trabajo (EVP_HOME).

Hay dos motores con las MISMAS garantías y la misma API (`Contenedor`):
- apple/container (`Contenedor`, Mac con chip Apple; el de siempre, sin cambios);
- Docker (`ContenedorDocker` en motor_docker.py; Windows con WSL2 y Mac Intel, ADR-0015).
`por_defecto()` elige solo: apple/container si existe y responde, si no Docker si responde. Se puede forzar
con EVP_MOTOR=container|docker.
"""

from __future__ import annotations

import json
import os
import platform
import subprocess
import sys
import uuid
from dataclasses import dataclass
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno, ErrorSeguridad, ErrorValidacion

# Dominio reservado (RFC 2606): jamás resuelve, así que ningún registro puede servir esa imagen.
REGISTRO_LOCAL = "evp.invalid"

MOTOR_APPLE = "container"
MOTOR_DOCKER = "docker"
MOTORES = (MOTOR_APPLE, MOTOR_DOCKER)
VARIABLE_MOTOR = "EVP_MOTOR"


@dataclass(frozen=True)
class Montaje:
    origen: Path
    destino: str
    solo_lectura: bool = True


@dataclass(frozen=True)
class Resultado:
    codigo: int
    stdout: bytes
    stderr: bytes

    @property
    def texto(self) -> str:
        return self.stdout.decode("utf-8", errors="replace")

    @property
    def errores(self) -> str:
        return self.stderr.decode("utf-8", errors="replace")


def _dentro_de(ruta: Path, base: Path) -> bool:
    try:
        ruta.resolve().relative_to(base.resolve())
        return True
    except ValueError:
        return False


def motor_de(entrada: dict) -> str:
    """Motor de una entrada de IMAGENES.lock. Sin campo `motor` = apple/container (todas las de antes)."""
    return entrada.get("motor", MOTOR_APPLE)


def validar_montajes(montajes: list[Montaje], salida_rw: Path | None, red: str) -> tuple[list[tuple[str, str]],
                                                                                         str | None]:
    """Reglas comunes a TODO motor, en este orden: sin red, entradas solo lectura y existentes, salida dentro
    de EVP_HOME. Devuelve las entradas resueltas (origen, destino) y la salida resuelta (ya creada)."""
    if red != "none":
        raise ErrorSeguridad("INTENTO_DE_RED",
                             "Los contenedores de trabajo siempre corren sin red (--network none).")
    entradas = []
    for m in montajes:
        if not m.solo_lectura:
            raise ErrorSeguridad(
                "MONTAJE_ESCRITURA",
                "Solo se permite escribir en la carpeta de salida del proyecto; "
                "los originales y modelos se montan en solo lectura.",
            )
        if not Path(m.origen).exists():
            raise ErrorInterno("MONTAJE_INEXISTENTE", f"No existe la ruta a montar: {Path(m.origen).name}")
        entradas.append((str(Path(m.origen).resolve()), m.destino))
    salida = None
    if salida_rw is not None:
        if not _dentro_de(Path(salida_rw), config.evp_home()):
            raise ErrorSeguridad(
                "SALIDA_FUERA_DE_TRABAJO",
                "La salida de un contenedor debe estar dentro del espacio de trabajo (EVP_HOME).",
            )
        Path(salida_rw).mkdir(parents=True, exist_ok=True)
        salida = str(Path(salida_rw).resolve())
    return entradas, salida


class Contenedor:
    """Motor apple/container (ADR-0003). Las subclases (Docker, ADR-0015) conservan esta misma API."""

    MOTOR = MOTOR_APPLE
    NOMBRE = "apple/container"
    AYUDA_ARRANQUE = "Ejecuta `container system start` y vuelve a intentarlo."
    PISTA_ARRANQUE = "`container system start`"
    AYUDA_CONSTRUCTOR = "`container builder stop`"

    def __init__(self, container_bin: str = config.CONTAINER_BIN, lock: Path = config.IMAGENES_LOCK):
        self.bin = container_bin
        self.lock = Path(lock)

    def servicio_activo(self) -> bool:
        if not Path(self.bin).exists():
            return False
        try:
            r = subprocess.run([self.bin, "system", "status"], capture_output=True, timeout=20,
                               check=False)
        except (OSError, subprocess.TimeoutExpired):
            return False
        return r.returncode == 0 and b"running" in r.stdout

    def diagnostico(self, activo: bool) -> str:
        """Frase para `evp entorno verificar` sobre el estado del motor."""
        return "apple/container en ejecución" if activo else "container system start"

    def _sufijo_motor(self) -> str:
        return ""

    def _registro(self, nombre: str) -> dict:
        try:
            datos = json.loads(self.lock.read_text(encoding="utf-8"))
        except FileNotFoundError:
            datos = {"construidas": []}
        for img in datos.get("construidas", []):
            if (img.get("nombre") == nombre and motor_de(img) == self.MOTOR
                    and str(img.get("digest", "")).startswith("sha256:")):
                return img
        raise ErrorSeguridad(
            "IMAGEN_SIN_DIGEST",
            f"La imagen «{nombre}» no está registrada con su digest en IMAGENES.lock{self._sufijo_motor()}. "
            "Construye las imágenes con `evp entorno construir-imagenes --confirmo`.",
        )

    def referencia(self, nombre: str) -> str:
        """Etiqueta local (evp.invalid/…): nunca `@digest`, que haría a `container` ir al registro."""
        ref = self._registro(nombre)["referencia"]
        if not ref.startswith(f"{REGISTRO_LOCAL}/"):
            raise ErrorSeguridad("IMAGEN_NOMBRE_INSEGURO",
                                 f"La imagen «{nombre}» debe llamarse {REGISTRO_LOCAL}/… para que "
                                 "ningún registro público pueda suplantarla.")
        return ref

    def digest_esperado(self, nombre: str) -> str:
        return self._registro(nombre)["digest"]

    def sandbox_motion(self) -> bool:
        """Si Chromium puede usar su propio sandbox dentro de la mini VM (medido al construir evp-motion, ADR-0005)."""
        return bool(self._registro("evp-motion").get("chromium_sandbox", True))

    def digest_local(self, referencia: str) -> str | None:
        try:
            r = subprocess.run([self.bin, "image", "inspect", referencia], capture_output=True,
                               timeout=30, check=False)
        except (OSError, subprocess.TimeoutExpired):
            return None
        if r.returncode != 0:
            return None
        d = json.loads(r.stdout)
        d = d[0] if isinstance(d, list) else d
        return d["configuration"]["descriptor"]["digest"]

    def verificar_imagen(self, nombre: str) -> str:
        """Comprueba que la imagen local tenga EXACTAMENTE el digest auditado (sin descargar nada)."""
        ref = self.referencia(nombre)
        real = self.digest_local(ref)
        if real is None:
            raise ErrorSeguridad(
                "IMAGEN_NO_LOCAL",
                f"La imagen fijada para «{nombre}» no está en este equipo. No se descarga nada "
                "automáticamente: ejecuta `evp entorno construir-imagenes --confirmo`.",
            )
        if real != self.digest_esperado(nombre):
            raise ErrorSeguridad("IMAGEN_ALTERADA",
                                 f"La imagen local de «{nombre}» no coincide con el digest auditado.")
        return ref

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
            self.bin, "run", "--rm", "--network", "none", "--no-dns", "--read-only",
            "--user", "1000:1000", "--cpus", str(cfg.cpus), "--memory", cfg.memoria,
            "--tmpfs", "/tmp",  # noqa: S108 — /tmp en memoria DENTRO de la mini VM, no en el Mac
        ]
        if nombre:
            cmd += ["--name", nombre]
        for clave, valor in sorted(config.ENTORNO_CONTENEDOR.items()):
            cmd += ["--env", f"{clave}={valor}"]
        for origen, destino in entradas:
            cmd += ["--mount", f"type=bind,source={origen},target={destino},readonly"]
        if salida is not None:
            cmd += ["--mount", f"type=bind,source={salida},target=/salida"]
        if entrypoint:
            cmd += ["--entrypoint", entrypoint]
        if interactivo:
            cmd.append("--interactive")
        cmd.append(self.referencia(imagen))
        cmd += [str(a) for a in argumentos]
        return cmd

    def ejecutar(
        self,
        imagen: str,
        argumentos: list[str],
        montajes: list[Montaje],
        salida_rw: Path | None = None,
        timeout_s: float = 6 * 3600,
        entrada: bytes | None = None,
        entrypoint: str | None = None,
    ) -> Resultado:
        if not self.servicio_activo():
            raise ErrorSeguridad(
                "SIN_AISLAMIENTO",
                f"El entorno aislado ({self.NOMBRE}) no está activo. {self.AYUDA_ARRANQUE} "
                "No se procesa nada fuera del aislamiento.",
            )
        self.verificar_imagen(imagen)
        nombre = f"evp-{uuid.uuid4().hex[:12]}"
        cmd = self.construir_comando(imagen, argumentos, montajes, salida_rw, entrypoint=entrypoint,
                                     interactivo=entrada is not None, nombre=nombre)
        proceso = subprocess.Popen(cmd, stdin=subprocess.PIPE if entrada is not None else subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            out, err = proceso.communicate(input=entrada, timeout=timeout_s)
        except subprocess.TimeoutExpired as e:
            self._detener(nombre, proceso)
            raise ErrorInterno("CONTENEDOR_TIMEOUT", "El proceso aislado superó el tiempo máximo.") from e
        except BaseException:
            self._detener(nombre, proceso)
            raise
        return Resultado(proceso.returncode, out, err)

    def _ordenes_detener(self, nombre: str) -> list[list[str]]:
        return [["kill", nombre], ["delete", "--force", nombre]]

    def _detener(self, nombre: str, proceso: subprocess.Popen) -> None:
        """Detiene la mini VM si la ejecución se interrumpe (Ctrl+C, timeout): nada queda corriendo."""
        for accion in self._ordenes_detener(nombre):
            try:
                subprocess.run([self.bin, *accion], capture_output=True, timeout=30, check=False)
            except (OSError, subprocess.TimeoutExpired):
                pass
        proceso.kill()
        proceso.wait(timeout=30)

    # --- Construcción de imágenes (`evp entorno construir-imagenes`, con red y confirmación) ---------------------
    def arquitectura(self) -> str:
        """`platform_machine` de Linux de las imágenes que construye este motor (apple/container: arm64 nativo)."""
        return "aarch64"

    def comando_construir(self, carpeta: Path, etiqueta: str) -> list[str]:
        cfg = config.CONFIG.recursos
        return [self.bin, "build", "--progress", "plain", "-c", str(cfg.cpus), "-m", cfg.memoria,
                "-f", str(carpeta / "Containerfile"), "-t", etiqueta, str(carpeta)]

    def inspeccionar_construida(self, etiqueta: str) -> dict:
        """Referencia y digest de una imagen recién construida, más los campos propios del motor para el lock."""
        r = subprocess.run([self.bin, "image", "inspect", etiqueta], capture_output=True, text=True,
                           timeout=30, check=False)
        if r.returncode != 0:
            raise ErrorInterno("IMAGEN_NO_ENCONTRADA", f"No se encontró la imagen {etiqueta}.")
        d = json.loads(r.stdout)
        d = d[0] if isinstance(d, list) else d
        return {"referencia": d["configuration"]["name"], "digest": d["configuration"]["descriptor"]["digest"]}

    def constructor_encendido(self) -> bool:
        r = subprocess.run([self.bin, "builder", "status"], capture_output=True, text=True, timeout=30,
                           check=False)
        return r.returncode == 0 and "running" in r.stdout.lower()

    def detener_constructor(self) -> None:
        # El constructor (buildkit) tiene red y muchos recursos: nunca se deja encendido.
        subprocess.run([self.bin, "builder", "stop"], capture_output=True, timeout=120, check=False)


def crear_contenedor(motor: str | None = None) -> Contenedor:
    """Crea el motor indicado o, si no se indica, el que toca en este equipo (ADR-0015):

    1. EVP_MOTOR=container|docker lo fuerza (sin comprobar nada más: si no responde, `ejecutar` se niega);
    2. apple/container si existe /usr/local/bin/container y responde;
    3. Docker si existe el binario y el motor responde;
    4. si ninguno responde: el que esté instalado (para que el error diga cómo arrancarlo).
    """
    from evp.seguridad.motor_docker import ContenedorDocker

    motor = (motor or os.environ.get(VARIABLE_MOTOR, "")).strip().lower()
    if motor:
        if motor not in MOTORES:
            raise ErrorValidacion("MOTOR_DESCONOCIDO",
                                  f"{VARIABLE_MOTOR}={motor} no existe. Usa «container» (apple/container) o «docker».")
        return ContenedorDocker() if motor == MOTOR_DOCKER else Contenedor(config.CONTAINER_BIN)
    apple_instalado = Path(config.CONTAINER_BIN).exists()
    apple = Contenedor(config.CONTAINER_BIN)
    if apple_instalado and apple.servicio_activo():
        return apple
    docker = ContenedorDocker()
    if docker.bin and docker.servicio_activo():
        return docker
    if apple_instalado:
        return apple
    if docker.bin:
        return docker
    return apple if (sys.platform == "darwin" and platform.machine() == "arm64") else docker


_POR_DEFECTO: Contenedor | None = None


def por_defecto() -> Contenedor:
    global _POR_DEFECTO
    if _POR_DEFECTO is None:
        _POR_DEFECTO = crear_contenedor()
    return _POR_DEFECTO

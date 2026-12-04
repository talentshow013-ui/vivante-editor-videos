"""Configuración central: rutas, objetivos de oficio y parámetros de seguridad."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

RAIZ_REPO = Path(__file__).resolve().parents[2]
CONTAINER_BIN = "/usr/local/bin/container"
SANDBOX_EXEC_BIN = "/usr/bin/sandbox-exec"
IMAGENES_LOCK = RAIZ_REPO / "contenedores" / "IMAGENES.lock"
MODELOS_LOCK = RAIZ_REPO / "modelos" / "MODELOS.lock"

# Nombres lógicos de las imágenes (el digest real sale de IMAGENES.lock).
IMAGEN_MEDIA = "evp-media"
IMAGEN_ALINEADOR = "evp-alineador"
IMAGEN_MOTION = "evp-motion"
IMAGEN_VISION = "evp-vision"
IMAGEN_VOZ = "evp-voz"
IMAGEN_SONIDO = "evp-sonido"   # earshot + real-sfx (ADR-0012)

CADENCIAS_ESTANDAR: tuple[tuple[int, int], ...] = (
    (24000, 1001), (24, 1), (25, 1), (30000, 1001), (30, 1),
    (50, 1), (60000, 1001), (60, 1),
)

# Variables de entorno endurecidas para TODO proceso dentro de contenedores.
ENTORNO_CONTENEDOR: dict[str, str] = {
    "HF_HUB_OFFLINE": "1",
    "HF_HUB_DISABLE_TELEMETRY": "1",
    "TRANSFORMERS_OFFLINE": "1",
    "TORCH_FORCE_WEIGHTS_ONLY_LOAD": "1",
    "DO_NOT_TRACK": "1",
    "ORT_DISABLE_TELEMETRY": "1",  # onnxruntime (evp-vision): variable hallada en su binario el 2026-09-28
    "OMP_NUM_THREADS": "8",
}


def evp_home() -> Path:
    return Path(os.environ.get("EVP_HOME", Path.home() / "EditorVideosPro")).expanduser()


def carpeta_clientes() -> Path:
    return evp_home() / "clientes"


def carpeta_modelos() -> Path:
    return evp_home() / "modelos"


@dataclass(frozen=True)
class ObjetivoLoudness:
    integrado_lufs: float = -14.0
    true_peak_dbtp: float = -1.0
    tolerancia_lu: float = 1.0
    # Margen para loudnorm: la codificación AAC sube los picos intermuestra.
    true_peak_loudnorm: float = -1.5
    lra: float = 11.0


@dataclass(frozen=True)
class Umbrales:
    silencio_s: float = 0.3
    respiracion_min_s: float = 0.15
    respiracion_max_s: float = 0.8
    respiracion_sobre_piso_db: float = 6.0
    fundido_ms: float = 10.0
    fundido_min_ms: float = 5.0
    fundido_max_ms: float = 30.0
    pausa_muletilla_s: float = 0.15
    alargamiento_muletilla_s: float = 0.35
    pausa_frase_s: float = 0.7
    retoma_jaccard: float = 0.34
    retoma_ventana_frases: int = 4
    retoma_ventana_s: float = 45.0
    falso_arranque_max_s: float = 4.0
    vfr_desviacion_relativa: float = 0.01
    estabilidad_drive_s: float = 5.0
    clic_umbral_relacion: float = 8.0


@dataclass(frozen=True)
class RecursosContenedor:
    cpus: int = 8
    memoria: str = "8G"
    hilos_codificacion: int = 8


@dataclass(frozen=True)
class Config:
    loudness: dict[str, ObjetivoLoudness] = field(
        default_factory=lambda: {"redes": ObjetivoLoudness(), "youtube": ObjetivoLoudness()}
    )
    umbrales: Umbrales = field(default_factory=Umbrales)
    recursos: RecursosContenedor = field(default_factory=RecursosContenedor)


CONFIG = Config()

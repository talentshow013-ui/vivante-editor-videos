"""Parámetros de oficio por estilo (conocimiento/01 §1.10 y student-kit, reimplementado). FR-202/203."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Estilo:
    nombre: str
    respiracion: tuple[float, float, float]   # base, tras fin de frase, tras pausa larga (s)
    umbral_silencio_s: float                  # huecos menores no se tocan
    inhalacion_max_s: float                   # inhalaciones más largas se quitan enteras
    pre_inicio_s: float                       # aire antes de la primera palabra
    post_final_s: float                       # aire después de la última palabra
    pausa_larga_s: float = 2.0
    colchon_antes_s: float = 0.04
    colchon_despues_s: float = 0.08
    min_quitar_s: float = 0.10
    min_isla_s: float = 0.5
    confianza_min: float = 0.6
    reparto_cola: float = 0.55                # la respiración favorece la cola de la frase anterior

    def respiracion_para(self, hueco_s: float, fin_de_frase: bool) -> float:
        base, frase, larga = self.respiracion
        r = frase if fin_de_frase else base
        return max(r, larga) if hueco_s >= self.pausa_larga_s else r


ESTILOS: dict[str, Estilo] = {
    "redes": Estilo("redes", (0.14, 0.20, 0.24), 0.30, 0.35, 0.15, 0.30),
    "youtube": Estilo("youtube", (0.26, 0.36, 0.45), 0.45, 0.60, 0.25, 0.50),
    "premium": Estilo("premium", (0.45, 0.65, 0.90), 0.80, 0.80, 0.40, 0.80),
}


def estilo(nombre: str) -> Estilo:
    return ESTILOS[nombre]

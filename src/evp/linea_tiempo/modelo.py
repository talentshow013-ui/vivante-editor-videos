"""Modelo de la línea de tiempo — fuente de verdad (constitución III, contracts/linea-de-tiempo.schema.json)."""

from __future__ import annotations

from typing import Literal

from pydantic import Field, model_validator

from evp.modelo_base import Modelo, Origen, Racional, Sha256, TextoNFC

PATRON_PROYECTO = r"^[a-z0-9]+(-[a-z0-9]+)*/[a-z0-9]+(-[a-z0-9]+)*$"


class Resolucion(Modelo):
    ancho: int = Field(ge=16)
    alto: int = Field(ge=16)


class Clip(Modelo):
    id: str = Field(pattern=r"^k[0-9]{4}$")
    medio_id: Sha256
    entrada_s: float = Field(ge=0)
    salida_s: float = Field(ge=0)
    orden: int = Field(ge=0)
    origen: Origen
    bloqueado: bool
    split_s: float = Field(default=0.0, ge=-0.5, le=0.5,
                           description="J/L al ENTRAR en este clip: <0 el audio entra antes, >0 después")


class Pista(Modelo):
    id: str = Field(pattern=r"^p[0-9]{3}$")
    tipo: Literal["video", "audio", "musica", "graficos", "subtitulos"]
    clips: list[Clip]


class Ajuste(Modelo):
    motivo: Literal["sin_ajuste", "limite_palabra", "silencio", "rejilla_cuadros", "limite_clip"]
    delta_inicio_s: float
    delta_fin_s: float


class Motivo(Modelo):
    categoria: Literal["silencio", "muletilla", "retoma", "falso_arranque", "contenido", "duracion", "otro"]
    texto: TextoNFC = Field(min_length=1, max_length=500)


class Corte(Modelo):
    id: str = Field(pattern=r"^c[0-9]{4}$")
    clip_id: str = Field(pattern=r"^k[0-9]{4}$")
    inicio_s: float = Field(ge=0)
    fin_s: float = Field(ge=0)
    inicio_ajustado_s: float = Field(ge=0, description="borde de VIDEO (rejilla de cuadros)")
    fin_ajustado_s: float = Field(ge=0, description="borde de VIDEO (rejilla de cuadros)")
    inicio_audio_s: float = Field(ge=0, description="borde de AUDIO exacto (hueco entre palabras)")
    fin_audio_s: float = Field(ge=0, description="borde de AUDIO exacto (hueco entre palabras)")
    ajuste: Ajuste
    motivo: Motivo
    confianza: float = Field(ge=0, le=1)
    origen: Origen
    estado: Literal["candidato", "aprobado", "rechazado"]
    candidato_id: str | None = Field(default=None, pattern=r"^cand[0-9]{4}$")
    bloqueado: bool
    split_s: float = Field(default=0.0, ge=-0.5, le=0.5,
                           description="J/L: desfase de la transición de audio (<0 J, >0 L, 0 recto)")
    propuesta_id: str | None = Field(default=None, pattern=r"^e[0-9]{4}$")


class ObjetivoPalabra(Modelo):
    palabra_id: str = Field(pattern=r"^w[0-9]{6}$")


class ObjetivoTiempo(Modelo):
    medio_id: Sha256
    tiempo_origen_s: float = Field(ge=0)


class Ancla(Modelo):
    id: str = Field(pattern=r"^a[0-9]{4}$")
    tipo_elemento: Literal["subtitulo", "grafico", "efecto", "marcador"]
    elemento_ref: str = Field(min_length=1)
    objetivo: ObjetivoPalabra | ObjetivoTiempo
    desplazamiento_s: float


class AjustesAudio(Modelo):
    cadena_voz: Literal["ninguna", "natural", "limpieza"] = "natural"
    room_tone: bool = True
    fundido_ms: float = Field(default=10.0, ge=5, le=30)


class PunchIn(Modelo):
    activo: bool = False
    escala: float = Field(default=1.12, ge=1.10, le=1.20)


class Musica(Modelo):
    medio_id: Sha256
    inicio_programa_s: float = Field(default=0.0, ge=0)
    ducking_db: float = Field(default=14.0, ge=12, le=18)
    nivel_relativo_lu: float = Field(default=-4.0, ge=-12, le=0)
    final: Literal["natural", "fundido"] = "natural"
    origen: Origen = "agente"
    bloqueado: bool = False


class Insercion(Modelo):
    """B-roll sobre el plano principal, atado a una palabra o a un tiempo de origen (se mueve con los cortes)."""

    id: str = Field(pattern=r"^b[0-9]{4}$")
    medio_id: Sha256
    entrada_s: float = Field(default=0.0, ge=0)
    ancla: ObjetivoPalabra | ObjetivoTiempo
    desplazamiento_s: float = 0.0
    duracion_s: float = Field(ge=1.2, le=8.0)
    audio: Literal["ambiente", "silencio"] = "ambiente"
    nivel_ambiente_db: float = Field(default=-20.0, ge=-40, le=0)
    ajustar_a_tiempo: bool = True
    origen: Origen
    bloqueado: bool


class Subtitulos(Modelo):
    activo: bool = False
    estilo: Literal["frase", "palabra_clave", "palabra"] | None = None  # None: el de la personalidad
    # «palabra» (1.7.0): 1 palabra por vez, máximo 2 (pedido de Iteria, 2026-10-04)
    max_caracteres_linea: int = Field(default=42, ge=20, le=42)
    max_lineas: int = Field(default=2, ge=1, le=2)


class Grafico(Modelo):
    """Rótulo, título, cifra, texto legal o placa de cierre (acción, marca y contacto), atado a una palabra o a un
    tiempo de origen (fase 3; el cierre y la entrada «compuesta» desde el esquema 1.6.0)."""

    id: str = Field(pattern=r"^g[0-9]{4}$")
    tipo: Literal["rotulo", "titulo", "cifra", "legal", "cierre", "golpe", "tarjeta"]
    textos: list[TextoNFC] = Field(min_length=1, max_length=8)
    ancla: ObjetivoPalabra | ObjetivoTiempo
    desplazamiento_s: float = 0.0
    duracion_s: float | None = Field(default=None, ge=1.0, le=30.0)
    motivo: TextoNFC = Field(min_length=3, max_length=300)
    fuente: TextoNFC | None = Field(default=None, max_length=300,
                                    description="de dónde sale el dato (obligatoria en cifras: fase 4)")
    detras_de_persona: bool = False
    entrada: Literal["animada", "compuesta"] = Field(
        default="animada", description="compuesta: ya está formado en su primer cuadro (el gancho del cuadro 0)")
    plantilla: Literal["lista", "factura", "contador", "chat", "calendario"] | None = Field(
        default=None, description="tarjeta flotante (1.7.0): qué interfaz dibuja")
    pasos: list[ObjetivoPalabra] = Field(
        default_factory=list, max_length=8,
        description="cada paso de la tarjeta (marcar, contar, responder) ocurre al decir su palabra")
    origen: Origen
    bloqueado: bool

    @model_validator(mode="after")
    def _forma(self) -> Grafico:
        maximo = {"tarjeta": 8, "golpe": 2}.get(self.tipo, 3)
        if len(self.textos) > maximo:
            raise ValueError(f"un gráfico «{self.tipo}» lleva como mucho {maximo} textos")
        if (self.tipo == "tarjeta") != (self.plantilla is not None):
            raise ValueError("la plantilla va solo (y siempre) en las tarjetas")
        return self


class Privacidad(Modelo):
    """Pistas de caras (fase 4): `<medio_sha>:tNN`. Las difuminadas se ocultan; las consentidas se dejan."""

    difuminar: list[str] = Field(default_factory=list)
    consentidas: list[str] = Field(default_factory=list)


Personalidad = Literal["clinico_sereno", "lujo_editorial", "cine_epico", "social_premium", "arquitectonico"]


class Motion(Modelo):
    personalidad: Personalidad | None = None   # None: la del perfil de marca (o la del nicho)
    grano: float | None = Field(default=None, ge=0, le=12)
    motion_blur: bool = True
    velo_contraste: bool = True   # velo oscuro suave detrás del texto SOLO donde el fondo no deja leer (FR-408)


class Reencuadre(Modelo):
    """Camarógrafo virtual para sacar vertical (o 4:5, 1:1) de material horizontal (fase 6, FR-604/605)."""
    activo: bool = False
    pista: str | None = Field(default=None, pattern=r"^t[0-9]{2}$")   # None: la persona titular
    zona_muerta: float = Field(default=0.10, ge=0.03, le=0.4)          # fracción del ancho del recorte
    velocidad_max: float = Field(default=0.6, ge=0.1, le=3.0)         # anchos de recorte por segundo
    anticipacion_s: float = Field(default=0.25, ge=0.0, le=1.0)


ESQUEMA_VIGENTE = "1.7.0"


class LineaTiempo(Modelo):
    esquema_version: Literal["1.0.0", "1.1.0", "1.2.0", "1.3.0", "1.4.0", "1.5.0", "1.6.0", "1.7.0"]
    proyecto_id: str = Field(pattern=PATRON_PROYECTO)
    version: int = Field(ge=1)
    fps: Racional
    resolucion: Resolucion
    frecuencia_audio_hz: Literal[48000]
    pistas: list[Pista]
    cortes: list[Corte]
    anclas: list[Ancla]
    audio: AjustesAudio = Field(default_factory=AjustesAudio)
    punch_in: PunchIn = Field(default_factory=PunchIn)
    musica: Musica | None = None
    inserciones: list[Insercion] = Field(default_factory=list)
    subtitulos: Subtitulos = Field(default_factory=Subtitulos)
    graficos: list[Grafico] = Field(default_factory=list)
    motion: Motion = Field(default_factory=Motion)
    privacidad: Privacidad = Field(default_factory=Privacidad)
    reencuadre: Reencuadre = Field(default_factory=Reencuadre)

    def pista_video(self) -> Pista | None:
        return next((p for p in self.pistas if p.tipo == "video"), None)

    def clip(self, clip_id: str) -> Clip | None:
        return next((c for p in self.pistas for c in p.clips if c.id == clip_id), None)

    def corte(self, corte_id: str) -> Corte | None:
        return next((c for c in self.cortes if c.id == corte_id), None)

    def insercion(self, insercion_id: str) -> Insercion | None:
        return next((b for b in self.inserciones if b.id == insercion_id), None)

    def grafico(self, grafico_id: str) -> Grafico | None:
        return next((g for g in self.graficos if g.id == grafico_id), None)


def exportar_esquema() -> dict:
    return LineaTiempo.model_json_schema()

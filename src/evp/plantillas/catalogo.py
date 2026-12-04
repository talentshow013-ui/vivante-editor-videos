"""Catálogo de plantillas por nicho (FR-601). Fuente: `investigacion/conocimiento/04-nichos.md` (§1.3, §2.3, §3.3,
§4.3 y la tabla maestra §6). Son CRITERIO DE OFICIO: el agente las propone y el usuario confirma (todo «inferido»).

Cada beat trae qué se ve, qué texto o gráfico (con su motivo) y qué suena. Los «módulos» de conocimiento/04
(data_card, map_route…) se traducen a los gráficos que existen: rótulo, título, cifra y legal.
"""

from __future__ import annotations

from typing import Literal

from pydantic import Field, model_validator

from evp.modelo_base import Modelo, TextoNFC
from evp.proyecto.clientes import Nicho

VERTICAL = ["reels", "tiktok", "shorts"]
HORIZONTAL = ["youtube", "web"]


class GraficoBeat(Modelo):
    tipo: Literal["rotulo", "titulo", "cifra", "legal"]
    texto: TextoNFC = Field(min_length=1, max_length=200)
    motivo: TextoNFC = Field(min_length=3, max_length=300)


class BeatPlantilla(Modelo):
    inicio_s: float = Field(ge=0)
    fin_s: float = Field(gt=0)
    nombre: TextoNFC = Field(min_length=2, max_length=40)
    imagen: TextoNFC = Field(min_length=3, max_length=600)
    sonido: TextoNFC = Field(min_length=3, max_length=300)
    grafico: GraficoBeat | None = None
    legal: list[TextoNFC] = Field(default_factory=list)


class Plantilla(Modelo):
    id: str = Field(pattern=r"^[a-z]+\.[a-z_]+$")
    nicho: Nicho
    nombre: TextoNFC
    formato: Literal["9:16", "16:9"]
    plataformas: list[Literal["reels", "tiktok", "shorts", "youtube", "whatsapp", "web", "tv"]]
    duracion_s: float = Field(gt=0)
    estilo_corte: Literal["redes", "youtube", "premium"]
    asl_s: tuple[float, float]
    personalidad: Literal["clinico_sereno", "lujo_editorial", "arquitectonico", "cine_epico", "social_premium"]
    musica: TextoNFC
    look: TextoNFC
    cta: TextoNFC
    beats: list[BeatPlantilla] = Field(min_length=2)
    legal: list[TextoNFC] = Field(default_factory=list)
    fuente: TextoNFC

    @model_validator(mode="after")
    def _beats_cubren(self) -> Plantilla:
        previo = 0.0
        for b in self.beats:
            if abs(b.inicio_s - previo) > 1e-6 or b.fin_s <= b.inicio_s:
                raise ValueError(f"{self.id}: beat «{b.nombre}» no sigue al anterior")
            previo = b.fin_s
        if abs(previo - self.duracion_s) > 1e-6:
            raise ValueError(f"{self.id}: los beats no cubren la duración")
        if self.asl_s[0] > self.asl_s[1]:
            raise ValueError(f"{self.id}: ASL al revés")
        return self


def _b(a, b, nombre, imagen, sonido, grafico=None, legal=()):
    return {"inicio_s": a, "fin_s": b, "nombre": nombre, "imagen": imagen, "sonido": sonido,
            "grafico": None if grafico is None else {"tipo": grafico[0], "texto": grafico[1], "motivo": grafico[2]},
            "legal": list(legal)}


DATOS: list[dict] = [
    # --- Inmobiliario (§1.3) ---
    {"id": "inmobiliario.teaser_lujo", "nicho": "inmobiliario", "nombre": "Teaser de lujo", "formato": "9:16",
     "plataformas": VERTICAL, "duracion_s": 25, "estilo_corte": "redes", "asl_s": (1.5, 2.5),
     "personalidad": "lujo_editorial", "musica": "Cinemático minimalista o lounge, 80–122 BPM",
     "look": "airy_luxury: saturación −10, contraste suave, interior cálido y exterior frío",
     "cta": "Agenda tu visita privada", "fuente": "conocimiento/04 §1.3A",
     "legal": ["Datos (m², precio) tomados de una ficha escrita del cliente", "Edición digital rotulada",
               "Permiso del dron y autorizaciones de imagen"],
     "beats": [
         _b(0, 1.5, "gancho", "La imagen más fuerte EN MOVIMIENTO: dron sobre la piscina hacia la vista, o la puerta "
            "que revela la sala a doble altura", "Primer golpe de la música o whoosh ambiental; sin logo"),
         _b(1.5, 4, "llegada", "Fachada al atardecer o la llegada", "Arranca la música",
            ("titulo", "Casa · El Poblado", "Ubicar al espectador sin gritar")),
         _b(4, 12, "espacios", "4 a 6 planos de los espacios estrella (sala, cocina, suite con vista, detalle del baño),"
            " 1,2–2 s cada uno, cortados en el tiempo fuerte", "Ritmo de la música"),
         _b(12, 18, "pausa sensorial", "Macros de materiales (vetas de mármol, madera), una mano que abre la cava, "
            "cortinas que se corren; planos de 2–3 s", "Breakdown musical y foley sutil"),
         _b(18, 22, "remate", "Dron que se aleja al atardecer y muestra el entorno", "Crescendo"),
         _b(22, 25, "tarjeta final", "Tarjeta con datos (habitaciones, baños, m², precio o «Precio a consulta») y el "
            "agente", "Cierre musical limpio", ("cifra", "Precio a consulta", "Dato clave del inmueble, con fuente"),
            ["Mínimo 2,5–3 s en pantalla"]),
     ]},
    {"id": "inmobiliario.pelicula", "nicho": "inmobiliario", "nombre": "Película del inmueble", "formato": "16:9",
     "plataformas": HORIZONTAL, "duracion_s": 90, "estilo_corte": "youtube", "asl_s": (2.5, 4.0),
     "personalidad": "arquitectonico", "musica": "Cinemático minimalista, 80–110 BPM", "look": "airy_luxury",
     "cta": "Agenda tu visita", "fuente": "conocimiento/04 §1.3B",
     "legal": ["Tiempos a puntos de interés verificados", "Datos con fuente escrita"],
     "beats": [
         _b(0, 5, "apertura en frío", "Detalle o dron: promete calidad desde el primer plano", "Ambiente y primer tema"),
         _b(5, 12, "ubicación", "Dron del barrio + mapa con pin", "Música en construcción",
            ("titulo", "Barrio · Ciudad", "Ubicar el inmueble"), ["Tiempos a puntos de interés verificados"]),
         _b(12, 20, "llegada", "Llegada, fachada y entrada; revelación de la puerta", "Música"),
         _b(20, 55, "interior", "Recorrido lógico de una visita: entrada → zona social → cocina → terraza → zona privada "
            "→ suite → baños, manteniendo la dirección del movimiento entre cortes", "Música y ambiente"),
         _b(55, 70, "amenidades", "Exteriores y amenidades: piscina, BBQ, gimnasio, zonas comunes", "Música"),
         _b(70, 80, "estilo de vida", "Atardecer y hora azul con las luces interiores encendidas", "Música en su punto "
            "emocional"),
         _b(80, 90, "tarjeta final", "Datos, plano arquitectónico animado 2–3 s y el agente", "Cierre musical",
            ("cifra", "Área · Precio", "Datos del inmueble con fuente")),
     ]},
    {"id": "inmobiliario.preventa", "nicho": "inmobiliario", "nombre": "Anuncio de preventa", "formato": "9:16",
     "plataformas": VERTICAL, "duracion_s": 30, "estilo_corte": "redes", "asl_s": (1.5, 2.5),
     "personalidad": "social_premium", "musica": "Corporativo optimista, 100–120 BPM", "look": "clean_bright",
     "cta": "Separa tu apartamento", "fuente": "conocimiento/04 §1.3C y §5.2",
     "legal": ["Área privada construida, precio de referencia en COP y ubicación exacta (Circular SIC 004 de 2024)",
               "«Imagen de referencia» en cada render"],
     "beats": [
         _b(0, 2, "gancho", "Dron del lote o de la ciudad con la oferta", "Golpe musical",
            ("cifra", "Desde $XXX millones COP · Entrega 2028", "La oferta es el gancho (con fuente)")),
         _b(2, 8, "ubicación", "Mapa con ruta y tiempos reales", "Música", None, ["Tiempos reales y verificables"]),
         _b(8, 18, "renders", "Renders o apartamento modelo", "Música",
            ("legal", "Imagen de referencia", "Todo render se rotula (SIC 004/2024)")),
         _b(18, 24, "confianza", "Obra real, proyectos entregados y fiducia", "Música",
            None, ["Datos del cliente con fuente"]),
         _b(24, 30, "oferta y CTA", "Oferta, CTA y línea legal", "Cierre",
            ("legal", "Área privada construida · Precio de referencia en COP · Ubicación",
             "Requisito de la preventa (SIC 004/2024)")),
     ]},
    # --- Clínica estética (§2.3) ---
    {"id": "estetica.explicativo", "nicho": "clinica_estetica", "nombre": "Explicativo de procedimiento",
     "formato": "9:16", "plataformas": VERTICAL, "duracion_s": 60, "estilo_corte": "youtube", "asl_s": (1.5, 6.0),
     "personalidad": "clinico_sereno", "musica": "Pop suave o lo-fi, 85–110 BPM",
     "look": "clinical_natural (sin suavizado de piel)", "cta": "Agenda tu valoración médica",
     "fuente": "conocimiento/04 §2.3A",
     "legal": ["Credencial completa (Ley 23 de 1981, art. 56)", "Riesgos y «los resultados varían»",
               "Sin nombres comerciales de medicamentos de fórmula", "Modelos mayores de 18"],
     "beats": [
         _b(0, 2, "gancho", "Mito o pregunta SOBRE EL PROCEDIMIENTO (nunca sobre el espectador): «3 mitos del ácido "
            "hialurónico»", "Primer golpe suave", ("titulo", "3 mitos del …", "Gancho sin atributos personales")),
         _b(2, 8, "credencial", "El médico en cámara", "Voz", ("rotulo", "Dr(a). Nombre · Especialidad · Universidad · "
            "RM", "Credencial obligatoria (Ley 23, art. 56)")),
         _b(8, 18, "punto 1", "B-roll: consulta y marcación", "Voz + música baja"),
         _b(18, 28, "punto 2", "B-roll: macro del equipo o diagrama anatómico", "Voz + música baja"),
         _b(28, 40, "punto 3", "B-roll de apoyo al tercer punto", "Voz + música baja"),
         _b(40, 50, "riesgos", "El médico en cámara", "Voz",
            ("legal", "Como todo procedimiento médico tiene riesgos. Los resultados varían según cada paciente.",
             "Riesgos y resultados que varían (Ley 1480)")),
         _b(50, 60, "CTA", "Sede y contacto", "Cierre suave", ("legal", "Resultados individuales. Pueden variar.",
                                                               "Leyenda obligatoria en estética")),
     ]},
    {"id": "estetica.testimonio", "nicho": "clinica_estetica", "nombre": "Testimonio / viaje del paciente",
     "formato": "9:16", "plataformas": VERTICAL, "duracion_s": 75, "estilo_corte": "premium", "asl_s": (2.0, 4.0),
     "personalidad": "clinico_sereno", "musica": "Piano y pads, 70–95 BPM", "look": "clinical_premium_cool",
     "cta": "Agenda tu valoración", "fuente": "conocimiento/04 §2.3C",
     "legal": ["Consentimiento escrito de imagen y de dato sensible (Ley 1581)", "Testimonio pagado = declarado",
               "Antes/después solo con el protocolo de §2.4", "Nada gráfico"],
     "beats": [
         _b(0, 10, "motivación", "La paciente en sus palabras (sin guion leído)", "Voz; música entra suave"),
         _b(10, 25, "valoración", "Valoración y plan con el médico", "Voz + música"),
         _b(25, 40, "el día", "Llegada y preparación; NADA gráfico", "Voz + música"),
         _b(40, 55, "recuperación", "La recuperación honesta: inflamación, tiempos, cuidados", "Voz"),
         _b(55, 68, "hoy", "Cómo se siente hoy (antes/después solo si cumple el protocolo)", "Voz + música sube"),
         _b(68, 75, "legal", "Plano de cierre", "Cierre", ("legal", "Experiencia individual. Los resultados varían. "
                                                          "La paciente autorizó el uso de su imagen.",
                                                          "Texto legal del testimonio")),
     ]},
    # --- Clínica médica (§3.3) ---
    {"id": "medica.mito", "nicho": "clinica_medica", "nombre": "Mito vs realidad", "formato": "9:16",
     "plataformas": VERTICAL, "duracion_s": 35, "estilo_corte": "youtube", "asl_s": (2.0, 4.0),
     "personalidad": "clinico_sereno", "musica": "Ambiental o corporativo ligero, 80–105 BPM",
     "look": "clinical_warm_neutral", "cta": "Agenda tu cita", "fuente": "conocimiento/04 §3.3A",
     "legal": ["Credencial del profesional", "Sin promesas de curación", "Radiografías anonimizadas"],
     "beats": [
         _b(0, 2, "mito", "«MITO: …» en pantalla y reacción del médico", "Golpe suave",
            ("titulo", "MITO: …", "Plantear el mito")),
         _b(2, 5, "credencial", "El médico en cámara", "Voz", ("rotulo", "Dr(a). Nombre · Especialidad · Universidad · "
                                                               "RM", "Credencial obligatoria (Ley 23)")),
         _b(5, 25, "explicación", "Explicación con 1–2 apoyos visuales (diagrama, radiografía ANONIMIZADA)", "Voz"),
         _b(25, 30, "qué hacer", "Lo práctico", "Voz"),
         _b(30, 35, "CTA", "CTA suave", "Cierre", ("legal", "Contenido educativo. No reemplaza la consulta médica.",
                                                  "Aviso educativo obligatorio")),
     ]},
    {"id": "medica.primera_cita", "nicho": "clinica_medica", "nombre": "Qué esperar en tu primera cita",
     "formato": "9:16", "plataformas": VERTICAL, "duracion_s": 45, "estilo_corte": "youtube", "asl_s": (2.0, 4.0),
     "personalidad": "clinico_sereno", "musica": "Ambiental, 80–105 BPM", "look": "clinical_warm_neutral",
     "cta": "Agenda tu primera cita", "fuente": "conocimiento/04 §3.3B",
     "legal": ["Pacientes que aparezcan: consentimiento o actores", "Pantallas y documentos sin datos"],
     "beats": [
         _b(0, 5, "llegada", "POV de la llegada", "Tono de tranquilidad"),
         _b(5, 12, "recepción", "Recepción y documentos (sin datos en pantalla)", "Ambiente"),
         _b(12, 18, "sala de espera", "Sala de espera", "Ambiente"),
         _b(18, 35, "consulta", "El médico saluda y explica", "Voz"),
         _b(35, 40, "salida", "Salida con el plan claro", "Música"),
         _b(40, 45, "CTA", "Sede y cómo agendar", "Cierre", ("titulo", "Agenda tu primera cita", "Cierre con la acción")),
     ]},
    {"id": "medica.especialista", "nicho": "clinica_medica", "nombre": "Presentación del especialista (documental)",
     "formato": "16:9", "plataformas": HORIZONTAL, "duracion_s": 90, "estilo_corte": "premium",
     "asl_s": (2.0, 4.0), "personalidad": "clinico_sereno", "musica": "Ambiental, 80–105 BPM",
     "look": "clinical_warm_neutral", "cta": "Agenda tu cita", "fuente": "conocimiento/04 §3.3C",
     "legal": ["Credencial completa", "Caso tipo anonimizado", "Sociedades científicas solo si están acreditadas"],
     "beats": [
         _b(0, 8, "apertura", "B-roll trabajando + la primera frase en off (por qué eligió la especialidad)", "Voz en off"),
         _b(8, 15, "credencial", "Rostro del especialista", "Voz", ("rotulo", "Dr(a). Nombre · Especialidad · "
                                                                   "Universidad · RM", "Credencial obligatoria")),
         _b(15, 60, "entrevista", "Entrevista intercalada con B-roll (consulta, equipos, equipo humano)", "Voz + música"),
         _b(60, 80, "enfoque", "Un caso tipo ANONIMIZADO o su enfoque de atención", "Voz"),
         _b(80, 90, "cierre", "Sede, cómo agendar y logo", "Cierre musical"),
     ]},
    # --- Cine / marca (§4.3) ---
    {"id": "cine.trailer", "nicho": "cine_marca", "nombre": "Tráiler en tres actos", "formato": "16:9",
     "plataformas": HORIZONTAL, "duracion_s": 90, "estilo_corte": "youtube", "asl_s": (0.3, 4.0),
     "personalidad": "cine_epico", "musica": "Híbrida orquestal de tráiler con stems",
     "look": "film_contrast + grano 35 mm, 24 fps", "cta": "En cines · Fecha", "fuente": "conocimiento/04 §4.3A",
     "legal": ["Licencias de sincronización y máster", "Permisos de talento y locaciones",
               "Declarar IA si hay contenido sintético realista"],
     "beats": [
         _b(0, 5, "apertura en frío", "1–2 planos contundentes", "Golpe o silencio abrupto"),
         _b(5, 10, "tarjeta de marca", "Logo sobrio", "Tono bajo"),
         _b(10, 35, "acto 1", "Mundo, protagonista, deseo; planos de 2–4 s", "Música escasa, diálogo o VO"),
         _b(35, 40, "giro", "Corte seco (stopdown)", "Silencio → golpe"),
         _b(40, 70, "acto 2", "Escalada: planos de 1–2 s + tarjetas de texto intercaladas", "Risers, percusión en aumento",
            ("titulo", "Tarjeta de texto", "Puntuar la escalada")),
         _b(70, 82, "acto 3", "Clímax en montaje: cortes de 0,3–0,8 s en los golpes", "Braams y hits"),
         _b(82, 85, "título", "Silencio de ~2 s → tarjeta de título", "Golpe final", ("titulo", "TÍTULO", "El título")),
         _b(85, 90, "button", "El remate: frase, gag o mirada + fecha", "Cierre", ("titulo", "Fecha", "Fecha / CTA")),
     ]},
    {"id": "cine.pelicula_marca", "nicho": "cine_marca", "nombre": "Película de marca / manifiesto", "formato": "16:9",
     "plataformas": HORIZONTAL, "duracion_s": 60, "estilo_corte": "premium", "asl_s": (2.0, 5.0),
     "personalidad": "cine_epico", "musica": "Piano, cuerdas o cover licenciado", "look": "film_soft",
     "cta": "Logo + tagline", "fuente": "conocimiento/04 §4.3B",
     "legal": ["Licencias de música", "Permisos de talento"],
     "beats": [
         _b(0, 5, "apertura poética", "Primera línea en off sobre una imagen íntima", "Voz en off + piano"),
         _b(5, 40, "construcción", "Momentos humanos y producto en contexto (nunca «en vitrina»)", "Música que crece"),
         _b(40, 50, "cumbre", "La imagen emocional cumbre", "Punto alto de la música"),
         _b(50, 55, "tagline", "Plano de respiro", "Música baja", ("titulo", "Tagline", "La frase de la marca")),
         _b(55, 60, "logo", "Logo y logo sonoro", "Logo sonoro"),
     ]},
    {"id": "cine.teaser_lanzamiento", "nicho": "cine_marca", "nombre": "Teaser de lanzamiento", "formato": "9:16",
     "plataformas": VERTICAL, "duracion_s": 20, "estilo_corte": "redes", "asl_s": (1.0, 2.0),
     "personalidad": "cine_epico", "musica": "Pulso electrónico + hits", "look": "film_contrast",
     "cta": "Fecha de lanzamiento", "fuente": "conocimiento/04 §4.3C",
     "legal": ["Licencias de música", "Declarar IA si hay contenido sintético realista"],
     "beats": [
         _b(0, 12, "misterio", "Macros, siluetas y barridos de luz sobre el producto", "Pulso creciente"),
         _b(12, 16, "revelación", "El producto completo", "Golpe"),
         _b(16, 20, "fecha", "Fecha y CTA", "Cierre", ("titulo", "DD.MM", "La fecha es el mensaje")),
     ]},
]

PLANTILLAS: dict[str, Plantilla] = {d["id"]: Plantilla.model_validate(d) for d in DATOS}


def listar(nicho: str | None = None) -> list[Plantilla]:
    return [p for p in PLANTILLAS.values() if nicho is None or p.nicho == nicho]

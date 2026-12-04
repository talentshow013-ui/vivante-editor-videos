"""Gráficos y subtítulos → elementos y tweens (la especificación que revisan los chequeos anti-IA). Pura.

Recetas de oficio (conocimiento/02 §3.11 y §6.2):
- Rótulo: la barra entra primero (scaleX desde la izquierda), el nombre 3 cuadros después con máscara (es el
  protagonista) y el cargo 2 cuadros después al 70 %. Hold ≥ max(hold de la personalidad, 2× lectura). La salida
  dura el 75 % de la entrada, acelera y mueve el grupo entero.
- Título: líneas con máscara y escalonado de la personalidad; la primera es la protagonista.
- Cifra: el contenedor entra, el número cuenta con la curva de llegada larga y la etiqueta entra 2 cuadros después.
- Subtítulo: aparece y desaparece por opacidad (sin rebote ni escala), con curvas de la marca.
- Cierre: la acción entra con máscara (protagonista), la barra de acento a mitad de su entrada, la marca 3 cuadros
  después y el contacto 2 más al 72 %. No sale: se queda hasta el último cuadro del video.
- Entrada «compuesta»: el gráfico ya está formado en su primer cuadro (el gancho del cuadro 0, que es la miniatura).
Todos los tiempos van en la rejilla de cuadros y cada tween lleva su motivo (Q33).
"""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass, field

from evp.graficos import tokens as tk
from evp.graficos.subtitulos import Bloque


@dataclass
class Tween:
    elemento: str
    selector: str
    desde: dict
    hasta: dict
    inicio_s: float
    duracion_s: float
    curva: str
    rol: str          # hero | apoyo | texto
    motivo: str
    tipo: str = "entrada"   # entrada | salida | contador

    @property
    def fin_s(self) -> float:
        return self.inicio_s + self.duracion_s


@dataclass
class Elemento:
    id: str
    capa: str         # subtitulos | graficos
    tipo: str         # subtitulo | rotulo | titulo | cifra
    inicio_s: float   # empieza a verse (inicio de la entrada)
    fin_s: float      # deja de verse (fin de la salida)
    hold: tuple[float, float]   # tramo quieto y completo (para la auditoría)
    datos: dict = field(default_factory=dict)
    caracteres: int = 0


@dataclass
class Especificacion:
    ancho: int
    alto: int
    fps: float
    duracion_s: float
    personalidad: str
    elementos: list[Elemento] = field(default_factory=list)
    tweens: list[Tween] = field(default_factory=list)
    velos: list[dict] = field(default_factory=list)   # velos de contraste medidos sobre el programa (velo.py)
    palabras: list[dict] = field(default_factory=list)  # voz en tiempo de programa (si hay subtítulos): sincronía

    def a_dict(self) -> dict:
        return {"ancho": self.ancho, "alto": self.alto, "fps": self.fps, "duracion_s": self.duracion_s,
                "personalidad": self.personalidad, "elementos": [asdict(e) for e in self.elementos],
                "tweens": [asdict(t) for t in self.tweens], "velos": list(self.velos)}


def _r(t: float, fps: float) -> float:
    return round(tk.a_rejilla(t, fps), 6)


def _techo(t: float, fps: float) -> float:
    """Redondea HACIA ARRIBA a la rejilla: el hold nunca queda por debajo del mínimo de lectura."""
    return round(math.ceil(t * fps - 1e-6) / fps, 6)


def _cuadros(n: int, fps: float) -> float:
    return n / fps


def rotulo(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float,
           alto: int, duracion: float | None = None, motivo: str = "") -> tuple[Elemento, list[Tween]]:
    nombre, cargo = textos[0], (textos[1] if len(textos) > 1 else "")
    d_barra = max(_cuadros(10, fps), _r(0.4 * p.k * plat, fps))
    d_nombre = tk.duracion("m", p, fps, plat, p.distancia_vh)
    d_cargo = tk.duracion("s", p, fps, plat, p.distancia_vh)
    t0 = _r(inicio, fps)
    t_nombre = _r(t0 + _cuadros(3, fps), fps)
    t_cargo = _r(t_nombre + _cuadros(2, fps), fps)
    fin_entrada = max(t0 + d_barra, t_nombre + d_nombre, t_cargo + d_cargo)
    caracteres = len(nombre) + len(cargo)
    hold = max(tk.hold_lectura(caracteres, p), (duracion or 0) - (fin_entrada - t0))
    d_salida = max(_cuadros(8, fps), _r(tk.SALIDA_RATIO * d_nombre, fps))
    t_salida = _techo(fin_entrada + hold, fps)
    dy = round(p.distancia_vh / 100 * alto)
    razon = motivo or "Identifica a quien habla"
    tw = [
        Tween(gid, f"#{gid} .barra", {"scaleX": 0}, {"scaleX": 1}, t0, d_barra, p.entrada_hero, "apoyo",
              "La barra ancla el rótulo y abre espacio al nombre"),
        Tween(gid, f"#{gid} .nombre", {"yPercent": 105, "opacity": 0}, {"yPercent": 0, "opacity": 1}, t_nombre,
              d_nombre, p.entrada_hero, "hero", razon),
        Tween(gid, f"#{gid} .cargo", {"y": dy, "opacity": 0}, {"y": 0, "opacity": 0.72}, t_cargo, d_cargo,
              p.entrada, "apoyo", "El cargo acompaña al nombre con menos peso"),
        Tween(gid, f"#{gid}", {"opacity": 1, "y": 0}, {"opacity": 0, "y": round(dy * 0.5)}, t_salida, d_salida,
              p.salida, "apoyo", "Sale antes de que el espectador lo lea dos veces", "salida"),
    ]
    el = Elemento(gid, "graficos", "rotulo", t0, _r(t_salida + d_salida, fps), (fin_entrada, t_salida),
                  {"nombre": nombre, "cargo": cargo}, caracteres)
    return el, tw


def titulo(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float, alto: int,
           duracion: float | None = None, motivo: str = "") -> tuple[Elemento, list[Tween]]:
    t0 = _r(inicio, fps)
    dy = round(p.distancia_vh / 100 * alto)
    tw, fin_entrada = [], t0
    for i, _ in enumerate(textos):
        ti = _r(t0 + i * p.stagger_lineas_s, fps)
        d = tk.duracion("m" if i == 0 else "s", p, fps, plat, p.distancia_vh)
        tw.append(Tween(gid, f"#{gid} .linea-{i}", {"yPercent": 105, "opacity": 0}, {"yPercent": 0, "opacity": 1},
                        ti, d, p.entrada_hero if i == 0 else p.entrada, "hero" if i == 0 else "apoyo",
                        (motivo or "Presenta la idea clave") if i == 0 else "Completa el título escalonado"))
        fin_entrada = max(fin_entrada, ti + d)
    caracteres = sum(len(x) for x in textos)
    hold = max(tk.hold_lectura(caracteres, p), (duracion or 0) - (fin_entrada - t0))
    d_salida = max(_cuadros(8, fps), _r(tk.SALIDA_RATIO * tw[0].duracion_s, fps))
    t_salida = _techo(fin_entrada + hold, fps)
    tw.append(Tween(gid, f"#{gid}", {"opacity": 1, "y": 0}, {"opacity": 0, "y": -round(dy * 0.5)}, t_salida,
                    d_salida, p.salida, "apoyo", "Despeja el cuadro para el siguiente beat", "salida"))
    el = Elemento(gid, "graficos", "titulo", t0, _r(t_salida + d_salida, fps), (fin_entrada, t_salida),
                  {"lineas": list(textos)}, caracteres)
    return el, tw


def formato_cop(valor: int) -> str:
    return "$" + f"{int(valor):,}".replace(",", ".")


def cifra(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float, alto: int,
          duracion: float | None = None, motivo: str = "") -> tuple[Elemento, list[Tween]]:
    valor = int("".join(ch for ch in textos[0] if ch.isdigit()) or 0)
    etiqueta = textos[1] if len(textos) > 1 else ""
    t0 = _r(inicio, fps)
    d_caja = tk.duracion("s", p, fps, plat, p.distancia_vh)
    d_cuenta = tk.duracion("l", p, fps, plat, 10)
    t_etiqueta = _r(t0 + _cuadros(2, fps), fps)
    dy = round(p.distancia_vh / 100 * alto)
    tw = [
        Tween(gid, f"#{gid} .valor", {"y": dy, "opacity": 0}, {"y": 0, "opacity": 1}, t0, d_caja, p.entrada, "apoyo",
              "El dato aparece antes de contar"),
        Tween(gid, f"#{gid} .valor", {"v": 0}, {"v": valor}, t0, d_cuenta, p.entrada_hero, "hero",
              motivo or "El precio se construye para que se recuerde", "contador"),
        Tween(gid, f"#{gid} .etiqueta", {"opacity": 0}, {"opacity": 0.72}, t_etiqueta, d_caja, p.entrada, "apoyo",
              "La etiqueta explica el dato sin competir"),
    ]
    fin_entrada = max(t0 + d_cuenta, t_etiqueta + d_caja)
    caracteres = len(formato_cop(valor)) + len(etiqueta)
    hold = max(tk.hold_lectura(caracteres, p), 1.5, (duracion or 0) - (fin_entrada - t0))
    d_salida = max(_cuadros(8, fps), _r(tk.SALIDA_RATIO * d_caja, fps))
    t_salida = _techo(fin_entrada + hold, fps)
    tw.append(Tween(gid, f"#{gid}", {"opacity": 1}, {"opacity": 0}, t_salida, d_salida, p.salida, "apoyo",
                    "El dato se retira cuando ya se leyó", "salida"))
    el = Elemento(gid, "graficos", "cifra", t0, _r(t_salida + d_salida, fps), (fin_entrada, t_salida),
                  {"valor": valor, "texto_final": formato_cop(valor), "etiqueta": etiqueta}, caracteres)
    return el, tw


def legal(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float, alto: int,
          duracion: float | None = None, motivo: str = "") -> tuple[Elemento, list[Tween]]:
    """Texto legal (condiciones, "resultados pueden variar"): legible, quieto y sin protagonismo.
    Hold ≥ max(3 s, caracteres/12 + 1 s) (conocimiento/03 §2.5 y conocimiento/04 §5.10)."""
    t0 = _r(inicio, fps)
    d_in = tk.duracion("s", p, fps, plat, 2.0)
    caracteres = sum(len(x) for x in textos)
    hold = max(3.0, caracteres / 12 + 1.0, (duracion or 0) - d_in)
    t_salida = _techo(t0 + d_in + hold, fps)
    d_salida = max(_cuadros(8, fps), _r(tk.SALIDA_RATIO * d_in, fps))
    tw = [Tween(gid, f"#{gid}", {"opacity": 0}, {"opacity": 1}, t0, d_in, p.entrada, "apoyo",
                motivo or "Información legal obligatoria, legible y sin competir"),
          Tween(gid, f"#{gid}", {"opacity": 1}, {"opacity": 0}, t_salida, d_salida, p.salida, "apoyo",
                "Se retira después de poder leerse", "salida")]
    el = Elemento(gid, "graficos", "legal", t0, _r(t_salida + d_salida, fps), (t0 + d_in, t_salida),
                  {"lineas": list(textos)}, caracteres)
    return el, tw


def lectura_cierre(caracteres: int) -> float:
    """Tiempo mínimo de la placa de cierre ya formada: una lectura a 13 caracteres/s + 0,5 s (y nunca menos de 2 s).
    No es el doble de lectura de un título: la acción se lee primero y el video vuelve a empezar (bucle)."""
    return max(2.0, caracteres / tk.LECTURA_TITULOS_CPS + 0.5)


def cierre(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float, alto: int,
           duracion: float | None = None, motivo: str = "") -> tuple[Elemento, list[Tween]]:
    """Placa de cierre: `textos` = [acción, marca, contacto opcional]. `duracion`: lo que queda de video (el render
    la calcula) — la placa no tiene salida."""
    accion, marca = textos[0], (textos[1] if len(textos) > 1 else "")
    contacto = textos[2] if len(textos) > 2 else ""
    t0 = _r(inicio, fps)
    dy = round(p.distancia_vh / 100 * alto)
    d_accion = tk.duracion("m", p, fps, plat, p.distancia_vh)
    d_barra = max(_cuadros(10, fps), _r(0.4 * p.k * plat, fps))
    d_marca = tk.duracion("s", p, fps, plat, p.distancia_vh)
    t_barra = _r(t0 + d_accion / 2, fps)
    t_marca = _r(t_barra + _cuadros(3, fps), fps)
    t_contacto = _r(t_marca + _cuadros(2, fps), fps)
    tw = [
        Tween(gid, f"#{gid} .accion", {"yPercent": 105, "opacity": 0}, {"yPercent": 0, "opacity": 1}, t0, d_accion,
              p.entrada_hero, "hero", motivo or "La acción que queremos que haga quien mira"),
        Tween(gid, f"#{gid} .barra", {"scaleX": 0}, {"scaleX": 1}, t_barra, d_barra, p.entrada, "apoyo",
              "El acento de marca separa la acción de la firma"),
        Tween(gid, f"#{gid} .marca", {"yPercent": 105, "opacity": 0}, {"yPercent": 0, "opacity": 1}, t_marca, d_marca,
              p.entrada, "apoyo", "La marca firma la pieza"),
    ]
    if contacto:
        tw.append(Tween(gid, f"#{gid} .contacto", {"y": dy, "opacity": 0}, {"y": 0, "opacity": 0.72}, t_contacto,
                        d_marca, p.entrada, "apoyo", "Dónde escribir o encontrar a la marca"))
    fin_entrada = max(t.fin_s for t in tw)
    caracteres = len(accion) + len(marca) + len(contacto)
    fin = _techo(fin_entrada + lectura_cierre(caracteres), fps)
    if duracion:
        fin = max(fin, _r(t0 + duracion, fps))
    el = Elemento(gid, "graficos", "cierre", t0, fin, (fin_entrada, fin),
                  {"accion": accion, "marca": marca, "contacto": contacto}, caracteres)
    return el, tw


def compuesto(el: Elemento, tweens: list[Tween]) -> tuple[Elemento, list[Tween]]:
    """Entrada «compuesta»: sin entradas ni contador (se ve formado desde su primer cuadro); la salida no cambia."""
    el.hold = (el.inicio_s, el.hold[1])
    return el, [t for t in tweens if t.tipo == "salida"]


CONSTRUCTORES = {"rotulo": rotulo, "titulo": titulo, "cifra": cifra, "legal": legal, "cierre": cierre}


def subtitulo(sid: str, b: Bloque, p: tk.Personalidad, fps: float) -> tuple[Elemento, list[Tween]]:
    entrada = "std" if "std" in p.curvas else p.entrada
    # «palabra»: entra y sale en 1 cuadro (corte seco, como en los reels de referencia); frases: 3 y 2 cuadros
    n_in, n_out = (1, 1) if b.estilo == "palabra" else (3, 2)
    d_in, d_out = _cuadros(n_in, fps), _cuadros(n_out, fps)
    t0 = _r(b.inicio_s, fps)
    t_out = max(t0 + d_in, _r(b.fin_s - d_out, fps))
    tw = [Tween(sid, f"#{sid}", {"opacity": 0}, {"opacity": 1}, t0, d_in, entrada, "texto",
                "Subtítulo sincronizado con la voz"),
          Tween(sid, f"#{sid}", {"opacity": 1}, {"opacity": 0}, t_out, d_out, p.salida, "texto",
                "Se retira al terminar la frase", "salida")]
    el = Elemento(sid, "subtitulos", "subtitulo", t0, _r(t_out + d_out, fps), (t0 + d_in, t_out),
                  {"lineas": b.lineas, "clave": b.clave, "palabras": b.palabras, "estilo": b.estilo}, b.caracteres)
    return el, tw


# --- Iteria (1.7.0): palabra que golpea y tarjetas flotantes ------------------------------------------------------
def lectura_golpe(caracteres: int) -> float:
    """Una palabra que golpea se lee de un vistazo: una lectura a 13 caracteres/s + 0,3 s (mínimo 0,6 s)."""
    return max(0.6, caracteres / tk.LECTURA_TITULOS_CPS + 0.3)


def golpe(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float, alto: int,
          duracion: float | None = None, motivo: str = "") -> tuple[Elemento, list[Tween]]:
    """`textos` = [GRANDE] o [chica, GRANDE] («pero por» + SUERTE). La grande cae desde 1,35× con la curva de
    llegada larga (protagonista); la chica entra con máscara 2 cuadros antes. Sale rápido, sin quedarse colgada."""
    chica, grande = (textos[0], textos[1]) if len(textos) > 1 else ("", textos[0])
    t0 = _r(inicio, fps)
    d_grande = tk.duracion("m", p, fps, plat, p.distancia_vh)
    d_chica = tk.duracion("s", p, fps, plat, p.distancia_vh)
    tw = []
    if chica:
        tw.append(Tween(gid, f"#{gid} .chica", {"yPercent": 105, "opacity": 0}, {"yPercent": 0, "opacity": 1},
                        max(0.0, _r(t0 - _cuadros(2, fps), fps)), d_chica, p.entrada, "apoyo",
                        "Las palabras de relleno preparan el golpe"))
    tw.append(Tween(gid, f"#{gid} .grande", {"scale": 1.35, "opacity": 0}, {"scale": 1, "opacity": 1}, t0, d_grande,
                    p.entrada_hero, "hero", motivo or "La palabra que la voz enfatiza"))
    tw.append(Tween(gid, f"#{gid} .raya", {"scaleX": 0}, {"scaleX": 1}, _r(t0 + d_grande / 2, fps), d_chica,
                    p.entrada, "apoyo", "El subrayado de la marca firma la palabra"))
    fin_entrada = max(t.fin_s for t in tw)
    caracteres = len(chica) + len(grande)
    hold = max(lectura_golpe(caracteres), (duracion or 0) - (fin_entrada - t0))
    t_salida = _techo(fin_entrada + hold, fps)
    d_salida = max(_cuadros(6, fps), _r(tk.SALIDA_RATIO * d_chica, fps))
    tw.append(Tween(gid, f"#{gid}", {"opacity": 1, "y": 0}, {"opacity": 0, "y": -round(alto * 0.01)}, t_salida,
                    d_salida, p.salida, "apoyo", "Se va antes de la siguiente idea", "salida"))
    el = Elemento(gid, "graficos", "golpe", min(t.inicio_s for t in tw), _r(t_salida + d_salida, fps),
                  (fin_entrada, t_salida), {"chica": chica, "grande": grande}, caracteres)
    return el, tw


def _pasos_en(pasos_s: list[float], n: int, desde: float, hasta: float, fps: float) -> list[float]:
    """Tiempos de los `n` pasos de una tarjeta: los de sus palabras; si faltan, repartidos en el tramo quieto."""
    salida = [_r(t, fps) for t in pasos_s[:n]]
    faltan = n - len(salida)
    if faltan > 0:
        a = salida[-1] if salida else desde
        paso = max(_cuadros(6, fps), (hasta - a) / (faltan + 1))
        salida += [_r(a + paso * (k + 1), fps) for k in range(faltan)]
    return salida


def tarjeta(gid: str, textos: list[str], inicio: float, p: tk.Personalidad, fps: float, plat: float, alto: int,
            duracion: float | None = None, motivo: str = "", plantilla: str = "lista",
            pasos_s: list[float] | None = None) -> tuple[Elemento, list[Tween]]:
    """Tarjeta flotante con una interfaz (lista, factura, contador, chat o calendario). La tarjeta entra como
    protagonista; cada paso (marcar, contar, responder, sellar) ocurre cuando la voz dice su palabra."""
    t0 = _r(inicio, fps)
    dy = round(p.distancia_vh / 100 * alto)
    d_in = tk.duracion("m", p, fps, plat, p.distancia_vh)
    d_s = tk.duracion("s", p, fps, plat, p.distancia_vh)
    tw = [Tween(gid, f"#{gid}", {"y": dy, "opacity": 0, "scale": 0.96}, {"y": 0, "opacity": 1, "scale": 1}, t0, d_in,
                p.entrada_hero, "hero", motivo or "Muestra lo que la voz explica")]
    titulo, items = textos[0], list(textos[1:])
    hold_min = 1.5 + 0.5 * max(1, len(items))
    hold = max(hold_min, (duracion or 0) - d_in)
    fin_hold = t0 + d_in + hold
    n_pasos = {"lista": len(items), "calendario": len(items), "contador": len(items), "chat": len(items),
               "factura": min(2, max(0, len(items) - 1))}[plantilla]
    pasos = _pasos_en(pasos_s or [], n_pasos, t0 + d_in, fin_hold - 0.3, fps)
    if plantilla in ("lista", "calendario", "factura"):
        for i, _ in enumerate(items if plantilla != "factura" else items[:1]):
            tw.append(Tween(gid, f"#{gid} .fila-{i}", {"y": round(dy * 0.4), "opacity": 0}, {"y": 0, "opacity": 1},
                            _r(t0 + _cuadros(4 + 2 * i, fps), fps), d_s, p.entrada, "apoyo", "Las filas se arman"))
    if plantilla in ("lista", "calendario"):
        for i, t in enumerate(pasos):
            tw.append(Tween(gid, f"#{gid} .fila-{i} .marca", {"scale": 0, "opacity": 0}, {"scale": 1, "opacity": 1},
                            t, _cuadros(6, fps), p.entrada, "apoyo", "Se marca al decirlo"))
    elif plantilla == "contador":
        for i, t in enumerate(pasos):
            tw.append(Tween(gid, f"#{gid} .num-{i}", {"yPercent": 60, "opacity": 0}, {"yPercent": 0, "opacity": 1}, t,
                            _cuadros(6, fps), p.entrada, "apoyo", "Cuenta al ritmo de la voz"))
            if i + 1 < len(pasos):
                tw.append(Tween(gid, f"#{gid} .num-{i}", {"yPercent": 0, "opacity": 1},
                                {"yPercent": -60, "opacity": 0}, pasos[i + 1], _cuadros(5, fps), p.salida, "apoyo",
                                "Deja paso al número siguiente", "salida"))
    elif plantilla == "chat":
        for i, t in enumerate(pasos):
            tw.append(Tween(gid, f"#{gid} .msg-{i}", {"y": round(dy * 0.3), "opacity": 0, "scale": 0.92},
                            {"y": 0, "opacity": 1, "scale": 1}, t, _cuadros(7, fps), p.entrada, "apoyo",
                            "El mensaje llega cuando se dice"))
    elif plantilla == "factura":
        if pasos:
            tw.append(Tween(gid, f"#{gid} .sello", {"scale": 1.5, "opacity": 0}, {"scale": 1, "opacity": 1},
                            pasos[0], _cuadros(8, fps), p.entrada_hero, "apoyo", "El sello cae al decir el cobro"))
        if len(pasos) > 1:
            tw.append(Tween(gid, f"#{gid} .cuerpo", {"opacity": 1}, {"opacity": 0.3}, pasos[1], _cuadros(9, fps),
                            "std" if "std" in p.curvas else p.entrada, "apoyo", "Después del cobro, nada más"))
            tw.append(Tween(gid, f"#{gid} .nota", {"y": round(dy * 0.3), "opacity": 0}, {"y": 0, "opacity": 1},
                            pasos[1], _cuadros(8, fps), p.entrada, "apoyo", "Lo que falta: el seguimiento"))
    t_salida = _techo(max(fin_hold, max((t.fin_s for t in tw), default=fin_hold) + 0.4), fps)
    d_salida = max(_cuadros(8, fps), _r(tk.SALIDA_RATIO * d_in, fps))
    tw.append(Tween(gid, f"#{gid}", {"opacity": 1, "y": 0}, {"opacity": 0, "y": -round(dy * 0.5)}, t_salida, d_salida,
                    p.salida, "apoyo", "Despeja el cuadro para la siguiente idea", "salida"))
    el = Elemento(gid, "graficos", "tarjeta", t0, _r(t_salida + d_salida, fps), (t0 + d_in, t_salida),
                  {"plantilla": plantilla, "titulo": titulo, "items": items}, sum(len(x) for x in textos))
    return el, tw


CONSTRUCTORES["golpe"] = golpe
CONSTRUCTORES["tarjeta"] = tarjeta

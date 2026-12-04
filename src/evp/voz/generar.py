"""Guion → narración local en español latino (FR-701/702/705/708). Sin red: todo corre en la mini VM evp-voz.

1. El guion se normaliza para el habla y se parte en frases (`texto.py`).
2. evp-voz genera cada frase (Chatterbox Multilingual es-mx-latam, marca de agua Perth siempre) con una semilla
   fija por frase: misma entrada → mismo audio.
3. Cada frase pasa un control de calidad (voz presente, sin recorte, duración razonable para su texto). Si falla, se
   regenera con otra semilla (máx. 3 intentos) y si no se logra, se avisa.
4. Se recortan los bordes, se ponen las pausas del estilo entre frases (más larga al final de párrafo) y un piso de
   ruido muy bajo (−72 dBFS): nada de silencio digital, que suena a máquina y rompe el room tone.
5. Resultado: `generados/voz-<huella>/narracion.wav` (48 kHz, 24 bits) y `voz.json` (qué es sintético y cómo se hizo).
   Todo por huella de contenido: repetir el mismo pedido reutiliza el resultado.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

from evp import config
from evp.audio import wav
from evp.errores import ErrorInterno, ErrorValidacion
from evp.ingesta import carpeta_generados
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.seguridad.contenedor import Montaje, por_defecto
from evp.seguridad.registro import Registro
from evp.voz import texto as tx

VERSION = "voz2"   # voz2: cfg por estilo (sereno más pausado)
SR_MODELO = 24000
SR_SALIDA = 48000
@dataclass(frozen=True)
class EstiloVoz:
    pausa: tuple[float, float]   # pausa entre frases (s)
    exageracion: float           # energía de la entonación
    cfg: float                   # guía de Chatterbox: más bajo = entrega más pausada y deliberada


ESTILOS = {
    "sereno": EstiloVoz((0.45, 0.70), 0.40, 0.30),     # autoridad tranquila: salud, marca premium
    "natural": EstiloVoz((0.30, 0.45), 0.50, 0.50),
    "energico": EstiloVoz((0.18, 0.30), 0.65, 0.50),
}
PAUSA_PARRAFO_EXTRA_S = 0.25
ENTRADA_S, COLA_S = 0.35, 0.8
PISO_DBFS = -72.0
MAX_INTENTOS = 3
MAX_FRASES = 400
MARCA_MINIMA = 0.9   # detección de la marca Perth en cada frase (1,0 = presente)
PLANTILLAS_TESTIMONIO = {"estetica.testimonio"}   # la voz de un paciente nunca se sintetiza (conocimiento/04 §5.9)


# --- Control de calidad y ensamblado (puro) -------------------------------------------------------
def bordes_de_voz(x: np.ndarray, sr: int) -> tuple[int, int] | None:
    """Primer y último cuadro de 10 ms con voz (umbral relativo al máximo), con colchón de 40/80 ms."""
    n = sr // 100
    if len(x) < n:
        return None
    marcos = x[: len(x) // n * n].reshape(-1, n)
    energia = np.sqrt((marcos ** 2).mean(axis=1))
    umbral = max(1e-4, 0.05 * float(energia.max()))
    activos = np.nonzero(energia > umbral)[0]
    if len(activos) == 0:
        return None
    a = max(0, activos[0] * n - int(0.04 * sr))
    b = min(len(x), (activos[-1] + 1) * n + int(0.08 * sr))
    return a, b


def calidad(x: np.ndarray, sr: int, texto: str) -> tuple[bool, str]:
    """¿La frase generada sirve? Voz presente, sin recorte y duración plausible para el texto."""
    b = bordes_de_voz(x, sr)
    if b is None:
        return False, "sin voz"
    voz = x[b[0]:b[1]]
    dur = len(voz) / sr
    letras = sum(ch.isalpha() for ch in texto)
    if float(np.sqrt((voz ** 2).mean())) < 0.005:
        return False, "voz demasiado baja"
    if float((np.abs(voz) >= 0.999).mean()) > 0.001:
        return False, "recorte digital"
    if dur < max(0.3, letras / 25):
        return False, f"demasiado corta para el texto ({dur:.2f} s)"
    if dur > letras / 5 + 1.5:
        return False, f"demasiado larga para el texto ({dur:.2f} s): posible repetición"
    return True, "ok"


def pausa_s(estilo: str, indice: int, semilla: int, tipo: str) -> float:
    """Pausa determinista dentro del rango del estilo (varía un poco entre frases, como una persona)."""
    a, b = ESTILOS[estilo].pausa
    h = int(hashlib.sha256(f"{semilla}:{indice}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    return round(a + (b - a) * h + (PAUSA_PARRAFO_EXTRA_S if tipo == "parrafo" else 0.0), 3)


def ensamblar(tramos: list[np.ndarray], pausas: list[float], sr: int, semilla: int) -> np.ndarray:
    partes = [np.zeros(int(ENTRADA_S * sr), np.float32)]
    for i, t in enumerate(tramos):
        partes.append(t.astype(np.float32))
        partes.append(np.zeros(int((pausas[i] if i < len(pausas) else COLA_S) * sr), np.float32))
    y = np.concatenate(partes)
    return np.clip(y + piso_de_ruido(len(y), semilla), -1.0, 1.0)   # piso suave, no «hiss» agudo


def piso_de_ruido(n: int, semilla: int) -> np.ndarray:
    rng = np.random.default_rng(semilla)
    ruido = np.convolve(rng.standard_normal(n).astype(np.float32), np.ones(8, np.float32) / 8, mode="same")
    return ruido * (10 ** (PISO_DBFS / 20)) / max(1e-9, float(np.sqrt((ruido ** 2).mean())))


def alargar(ruta: Path, objetivo_s: float, semilla: int) -> Path:
    """Completa la narración hasta `objetivo_s` con el MISMO piso de ruido (nunca silencio digital): el espacio queda
    para el cierre de marca. Si ya dura eso o más, devuelve la misma ruta."""
    x, sr = wav.leer(ruta)
    x = x.mean(axis=1) if x.ndim == 2 else x
    falta = int(round(objetivo_s * sr)) - len(x)
    if falta <= 0:
        return ruta
    destino = ruta.with_name(f"{ruta.stem}-{objetivo_s:.2f}s.wav")
    if not destino.exists():
        y = np.concatenate([x, piso_de_ruido(falta, semilla + 1)]).astype(np.float32)
        wav.escribir(destino, y[:, None], sr, "s24")
    return destino


# --- Orquestación ----------------------------------------------------------------------------------
def _contenedor_voz(trabajo: Path, frases: list[dict], exageracion: float, cfg: float = 0.5) -> dict:
    modelos = config.carpeta_modelos()
    pedido = {"modelos": {"base": "/modelos/chatterbox", "latam": "/modelos/chatterbox-es-latam"}, "idioma": "es",
              "exageracion": exageracion, "cfg": cfg, "temperatura": 0.8, "hilos": config.CONFIG.recursos.cpus,
              "frases": frases}
    (trabajo / "pedido.json").write_text(json.dumps(pedido, ensure_ascii=False), encoding="utf-8")
    r = por_defecto().ejecutar(config.IMAGEN_VOZ, ["/salida/pedido.json"],
                               montajes=[Montaje(modelos / "chatterbox", "/modelos/chatterbox"),
                                         Montaje(modelos / "chatterbox-es-latam", "/modelos/chatterbox-es-latam")],
                               salida_rw=trabajo, timeout_s=6 * 3600)
    (trabajo / "pedido.json").unlink(missing_ok=True)
    lineas = [x for x in r.texto.strip().splitlines() if x.startswith("{")]
    estado = json.loads(lineas[-1]) if lineas else {"ok": False, "error": r.errores[-500:]}
    if r.codigo != 0 or not estado.get("ok") or not (trabajo / "informe.json").exists():
        raise ErrorInterno("VOZ_FALLIDA", f"Falló la generación de voz: {estado.get('error', 'sin detalle')}")
    return json.loads((trabajo / "informe.json").read_text(encoding="utf-8"))


def _remuestrear(trabajo: Path, origen: str, destino: str) -> None:
    r = por_defecto().ejecutar(config.IMAGEN_MEDIA, [
        "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", f"/salida/{origen}", "-af", "aresample=48000",
        "-ar", str(SR_SALIDA), "-ac", "1", "-c:a", "pcm_s24le", f"/salida/{destino}"], montajes=[], salida_rw=trabajo,
        timeout_s=3600)
    if r.codigo != 0:
        raise ErrorInterno("VOZ_FALLIDA", "No se pudo pasar la narración a 48 kHz.", {"final": r.errores[-400:]})


def _comprobar_uso(ref: str) -> None:
    from evp.direccion import brief

    b = brief.cargar(ref)
    plantilla = ((b or {}).get("campos", {}).get("plantilla") or {}).get("valor")
    if plantilla in PLANTILLAS_TESTIMONIO:
        raise ErrorValidacion("VOZ_SINTETICA_NO_PERMITIDA", "Un testimonio es la voz REAL de la paciente: nunca se "
                                                            "sintetiza (conocimiento/04 §5.9). Usa su grabación.")


def generar(ref: str, guion: str, estilo: str = "natural", semilla: int | None = None) -> dict:
    if estilo not in ESTILOS:
        raise ErrorValidacion("ESTILO_DE_VOZ_INVALIDO", f"Estilos: {', '.join(ESTILOS)}.")
    proy.cargar(ref)
    _comprobar_uso(ref)
    frases = tx.frases(guion)
    if not frases:
        raise ErrorValidacion("GUION_VACIO", "El guion no tiene texto para leer.")
    if len(frases) > MAX_FRASES:
        raise ErrorValidacion("GUION_MUY_LARGO", f"El guion tiene {len(frases)} frases (máx. {MAX_FRASES}).")
    huella = hashlib.sha256(json.dumps([VERSION, estilo, semilla, [(f.texto, f.pausa) for f in frases]],
                                       ensure_ascii=False).encode()).hexdigest()
    semilla = semilla if semilla is not None else int(huella[:8], 16) % (2 ** 31)
    carpeta = carpeta_generados(ref) / f"voz-{huella[:12]}"
    if (carpeta / "narracion.wav").exists() and (carpeta / "voz.json").exists():
        return {**almacen.leer_json(carpeta / "voz.json"), "ruta": str(carpeta / "narracion.wav"), "reutilizada": True}
    trabajo = carpeta_generados(ref) / f".tmp-voz-{huella[:12]}"
    shutil.rmtree(trabajo, ignore_errors=True)
    trabajo.mkdir(parents=True)
    ev = ESTILOS[estilo]
    try:
        pendientes = {i: 0 for i in range(len(frases))}
        tramos: dict[int, np.ndarray] = {}
        motivos: dict[int, str] = {}
        marca: dict[int, float] = {}
        tiempos = []
        while pendientes:
            lote = [{"id": f"f{i:03d}", "texto": frases[i].texto, "semilla": semilla + i + 1000 * k}
                    for i, k in pendientes.items()]
            informe = _contenedor_voz(trabajo, lote, ev.exageracion, ev.cfg)
            tiempos.append(informe.get("carga_s", 0))
            marcas = {x["id"]: float(x.get("marca_agua", 0.0)) for x in informe.get("frases", [])}
            siguientes = {}
            for i, k in pendientes.items():
                x, sr = wav.leer(trabajo / f"f{i:03d}.wav")
                x = x.mean(axis=1) if x.ndim == 2 else x
                ok, motivo = calidad(x, sr, frases[i].texto)
                marca[i] = marcas.get(f"f{i:03d}", 0.0)
                if marca[i] < MARCA_MINIMA:   # FR-702: voz sintética sin marca de agua verificada, nunca
                    ok, motivo = False, "marca de agua no verificada"
                    if k + 1 >= MAX_INTENTOS:
                        raise ErrorInterno("MARCA_DE_AGUA_FALLIDA", f"La frase {i + 1} no quedó con la marca de agua "
                                                                    "verificada tras 3 intentos: no se entrega.")
                if ok or k + 1 >= MAX_INTENTOS:
                    b = bordes_de_voz(x, sr) or (0, len(x))
                    tramos[i] = x[b[0]:b[1]]
                    if not ok:
                        motivos[i] = motivo
                else:
                    siguientes[i] = k + 1
                (trabajo / f"f{i:03d}.wav").unlink(missing_ok=True)
            pendientes = siguientes
        pausas = [pausa_s(estilo, i, semilla, f.pausa) for i, f in enumerate(frases)]
        y = ensamblar([tramos[i] for i in range(len(frases))], pausas[:-1], SR_MODELO, semilla)
        wav.escribir(trabajo / "narracion24.wav", y[:, None], SR_MODELO, "f32")
        _remuestrear(trabajo, "narracion24.wav", "narracion.wav")
        (trabajo / "narracion24.wav").unlink(missing_ok=True)
        (trabajo / "informe.json").unlink(missing_ok=True)
        lock = {m["id"]: m["revision"] for m in json.loads((config.RAIZ_REPO / "modelos" / "MODELOS.lock")
                                                           .read_text(encoding="utf-8"))["modelos"]}
        datos = {"tipo": "voz", "version": VERSION, "estilo": estilo, "semilla": semilla,
                 "exageracion": ev.exageracion, "cfg": ev.cfg,
                 "modelo": "Chatterbox Multilingual V3 + es-mx-latam (Resemble AI, MIT)",
                 "revisiones": {"chatterbox": lock.get("chatterbox"), "es-latam": lock.get("chatterbox-es-latam")},
                 "marca_de_agua": "Perth (Resemble AI), inaudible, siempre activa",
                 "frases": [{"texto": f.texto, "pausa_despues_s": pausas[i] if i < len(frases) - 1 else COLA_S,
                             "duracion_s": round(len(tramos[i]) / SR_MODELO, 3), "marca_agua": marca[i],
                             **({"aviso": motivos[i]} if i in motivos else {})} for i, f in enumerate(frases)],
                 "duracion_s": round(len(y) / SR_MODELO, 3), "huella": huella,
                 "creado": datetime.now(UTC).isoformat(timespec="seconds")}
        with almacen.bloqueo(trabajo / "voz.json"):
            almacen.escribir_json_atomico(trabajo / "voz.json", datos)
        shutil.rmtree(carpeta, ignore_errors=True)
        trabajo.rename(carpeta)
    except BaseException:
        shutil.rmtree(trabajo, ignore_errors=True)
        raise
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("voz_generada", cantidad=len(frases),
                                                              duracion_s=datos["duracion_s"])
    return {**datos, "ruta": str(carpeta / "narracion.wav"), "reutilizada": False,
            "_advertencias": [{"codigo": "FRASE_CON_AVISO", "mensaje_es": f"Frase {i + 1}: {m} (tras "
                                                                          f"{MAX_INTENTOS} intentos). Escúchala."}
                              for i, m in motivos.items()]}

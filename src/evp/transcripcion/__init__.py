"""Transcripción local en español (US3): whisper.cpp → alineación CTC → silencios → candidatos.

Nunca crea cortes (FR-023): todo lo que detecta queda como candidato «pendiente».
"""

from __future__ import annotations

import shutil
import unicodedata
import wave
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

import numpy as np
from pydantic import Field

from evp.errores import ErrorValidacion
from evp.modelo_base import Modelo, TextoNFC
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.seguridad.registro import Registro
from evp.transcripcion import alineador, muletillas, retomas, silencios, whisper


class Palabra(Modelo):
    id: str = Field(pattern=r"^w[0-9]{6}$")
    texto: TextoNFC
    inicio_s: float = Field(ge=0)
    fin_s: float = Field(ge=0)
    confianza: float = Field(ge=0, le=1)
    alineada: bool = False
    corregida: dict | None = None   # {antes, por, fecha}: corrección de texto (los tiempos no cambian)


class Frase(Modelo):
    desde_palabra: str
    hasta_palabra: str
    inicio_s: float
    fin_s: float
    texto: TextoNFC


class Region(Modelo):
    tipo: Literal["silencio", "respiracion", "sonido_no_transcrito"]
    inicio_s: float
    fin_s: float
    energia_db: float


class Rango(Modelo):
    inicio_s: float
    fin_s: float


class Candidato(Modelo):
    id: str = Field(pattern=r"^cand[0-9]{4}$")
    tipo: Literal["muletilla", "retoma", "falso_arranque", "silencio_largo", "sonido_no_transcrito"]
    rango: Rango
    conserva: Rango | None = None
    palabras: list[str] = Field(default_factory=list)
    confianza: float = Field(ge=0, le=1)
    motivo: TextoNFC
    estado: Literal["pendiente", "convertido_en_corte", "descartado"] = "pendiente"


class Transcripcion(Modelo):
    medio_id: str
    idioma: str = "es"
    modelo: dict
    alineador: dict | None
    palabras: list[Palabra]
    frases: list[Frase]
    regiones: list[Region]
    candidatos: list[Candidato]
    advertencias: list[str] = Field(default_factory=list)
    creado: str


def ruta_transcripcion(ref: str, medio_id: str) -> Path:
    return proy.carpeta(ref) / "transcripciones" / f"{medio_id}.json"


def cargar(ref: str, medio_id: str) -> Transcripcion:
    ruta = ruta_transcripcion(ref, medio_id)
    if not ruta.exists():
        raise ErrorValidacion("SIN_TRANSCRIPCION", "Ese medio todavía no está transcrito.")
    return Transcripcion.model_validate(almacen.leer_json(ruta))


def guardar(ref: str, tr: Transcripcion) -> None:
    ruta = ruta_transcripcion(ref, tr.medio_id)
    with almacen.bloqueo(ruta):
        almacen.escribir_json_atomico(ruta, tr.model_dump(mode="json"))


def _f0_mediana(x: np.ndarray, sr: int) -> float | None:
    """F0 aproximada por autocorrelación (80–400 Hz) en tramos con voz."""
    if len(x) < sr // 10:
        return None
    n = int(0.04 * sr)
    valores = []
    for i in range(0, len(x) - n, n):
        tramo = x[i:i + n] - np.mean(x[i:i + n])
        if np.sqrt(np.mean(tramo ** 2)) < 0.01:
            continue
        ac = np.correlate(tramo, tramo, mode="full")[n - 1:]
        lo, hi = int(sr / 400), int(sr / 80)
        if hi >= len(ac) or ac[0] <= 0:
            continue
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] / ac[0] > 0.3:
            valores.append(sr / k)
    return float(np.median(valores)) if valores else None


def _varias_voces(wav: Path, frases_: list[list[dict]]) -> bool:
    with wave.open(str(wav), "rb") as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768.0
    f0s = [f for f in (_f0_mediana(x[int(fr[0]["inicio_s"] * sr):int(fr[-1]["fin_s"] * sr)], sr)
                       for fr in frases_) if f]
    if len(f0s) < 4:
        return False
    f0s = sorted(f0s)
    corte = max(range(1, len(f0s)), key=lambda i: f0s[i] / f0s[i - 1])
    bajos, altos = f0s[:corte], f0s[corte:]
    return (len(bajos) >= 2 and len(altos) >= 2 and float(np.median(altos)) / float(np.median(bajos)) > 1.45)


def transcribir_medio(ref: str, medio_id: str, sin_alineador: bool = False) -> Transcripcion | None:
    p = proy.cargar(ref)
    medio = proy.medio(p, medio_id)
    audio = proy.carpeta(ref) / "ingesta" / medio.id / medio.derivados.get("audio_trabajo", "")
    if medio.sin_voz or "audio_trabajo" not in medio.derivados or not audio.exists():
        return None
    tmp = proy.carpeta(ref) / "transcripciones" / f".tmp-{medio.id}"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    try:
        wav = whisper.preparar_audio_16k(audio, tmp)
        datos, log = whisper.ejecutar_whisper(tmp)
        palabras, segmentos = whisper.palabras_y_segmentos(datos, whisper.mapa_vad(log))
        if not palabras:
            _marcar_sin_voz(ref, medio.id)
            return None
        with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
            p = proy.cargar(ref)
            for w in palabras:
                w["id"] = p.contadores.siguiente("palabra")
                w["alineada"] = False
            proy.guardar(p)
        if not sin_alineador:
            alineador.alinear(tmp, palabras, segmentos)
        for a, b in zip(palabras, palabras[1:], strict=False):
            if b["inicio_s"] < a["fin_s"]:
                b["inicio_s"] = a["fin_s"]
            if b["fin_s"] <= b["inicio_s"]:
                b["fin_s"] = b["inicio_s"] + 0.01
        energia = silencios.energia_db(wav)
        silencios.refinar_finales(palabras, energia)
        regiones = silencios.detectar(palabras, energia)
        crudos = muletillas.detectar(palabras) + retomas.detectar(palabras) + silencios.candidatos(regiones)
        crudos.sort(key=lambda c: c["rango"]["inicio_s"])
        fs = retomas.frases(palabras)
        advertencias = ["multiples_voces"] if _varias_voces(wav, fs) else []
        if retomas.palabras_estiradas(palabras):
            advertencias.append("palabras_estiradas")
        with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
            p = proy.cargar(ref)
            for c in crudos:
                c["id"] = p.contadores.siguiente("candidato")
            for m in p.medios:
                if m.id == medio.id:
                    m.transcrito = True
            proy.guardar(p)
        tr = Transcripcion(
            medio_id=medio.id,
            modelo={"nombre": "ggml-large-v3-turbo", "sha256": _sha_lock("whisper-large-v3-turbo")},
            alineador=None if sin_alineador else {"nombre": "wav2vec2-large-xlsr-53-spanish",
                                                  "sha256": _sha_lock("wav2vec2-es")},
            palabras=[Palabra(**{k: w[k] for k in ("id", "texto", "inicio_s", "fin_s", "confianza", "alineada")})
                      for w in palabras],
            frases=[Frase(desde_palabra=f[0]["id"], hasta_palabra=f[-1]["id"], inicio_s=f[0]["inicio_s"],
                          fin_s=f[-1]["fin_s"], texto=" ".join(x["texto"] for x in f)) for f in fs],
            regiones=[Region(**r) for r in regiones],
            candidatos=[Candidato(**c) for c in crudos],
            advertencias=advertencias,
            creado=datetime.now(UTC).isoformat(timespec="seconds"))
        guardar(ref, tr)
        Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento(
            "transcripcion_completa", medio_id=medio.id, cantidad=len(tr.palabras))
        return tr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _sha_lock(modelo_id: str) -> str:
    from evp import entorno

    lock = entorno._descargar_mod().leer_lock()
    m = next(x for x in lock["modelos"] if x["id"] == modelo_id)
    return next(a["sha256"] for a in m["archivos"] if "sha256" in a)


def _marcar_sin_voz(ref: str, medio_id: str) -> None:
    with almacen.bloqueo(proy.carpeta(ref) / "proyecto.json"):
        p = proy.cargar(ref)
        for m in p.medios:
            if m.id == medio_id:
                m.sin_voz = True
        proy.guardar(p)


def transcribir(ref: str, medio_id: str | None = None, todos: bool = False,
                sin_alineador: bool = False) -> dict:
    p = proy.cargar(ref)
    ids = [m.id for m in p.medios if m.estado in ("listo", "revision")] if todos or medio_id is None \
        else [proy.medio(p, medio_id).id]
    hechas, omitidos = [], []
    for mid in ids:
        tr = transcribir_medio(ref, mid, sin_alineador)
        if tr is None:
            omitidos.append(mid)
        else:
            hechas.append(tr.model_dump(mode="json"))
    adv = [{"codigo": "SIN_VOZ", "mensaje_es": f"El medio {m[:12]}… no tiene voz: se omitió."} for m in omitidos]
    for t in hechas:
        if "multiples_voces" in t["advertencias"]:
            adv.append({"codigo": "MULTIPLES_VOCES",
                        "mensaje_es": "Parece haber más de una voz; esta fase asume un hablante principal."})
        if "palabras_estiradas" in t["advertencias"]:
            tramos = ", ".join(f"«{w['texto']}» {w['inicio_s']:.1f}–{w['fin_s']:.1f} s" for w in retomas.palabras_estiradas(t["palabras"]))
            adv.append({"codigo": "PALABRAS_ESTIRADAS",
                        "mensaje_es": f"Palabras demasiado largas (puede faltar texto: falso arranque o retoma). Vuelve a escuchar: {tramos}."})
    total_c = sum(len(t["candidatos"]) for t in hechas)
    return {"transcripciones": hechas, "_advertencias": adv,
            "resumen_es": f"✅ {len(hechas)} transcripción(es) local(es); {total_c} candidato(s) para revisar "
                          "(no se aplicó ningún corte)."}


def listar_candidatos(ref: str, tipo: str | None = None, estado: str | None = None) -> list[dict]:
    p = proy.cargar(ref)
    salida = []
    for m in p.medios:
        ruta = ruta_transcripcion(ref, m.id)
        if not ruta.exists():
            continue
        tr = cargar(ref, m.id)
        posicion = {w.id: i for i, w in enumerate(tr.palabras)}
        for c in tr.candidatos:
            if (tipo and c.tipo != tipo) or (estado and c.estado != estado):
                continue
            idx = [posicion[i] for i in c.palabras if i in posicion]
            if idx:
                a, b = min(idx), max(idx)
            else:
                a = b = next((i for i, w in enumerate(tr.palabras) if w.inicio_s >= c.rango.inicio_s),
                             len(tr.palabras) - 1)
            contexto = " ".join(w.texto for w in tr.palabras[max(0, a - 5):b + 6])
            salida.append({**c.model_dump(mode="json"), "medio_id": m.id, "contexto": contexto})
    return salida


def descartar_candidato(ref: str, candidato_id: str) -> dict:
    p = proy.cargar(ref)
    for m in p.medios:
        ruta = ruta_transcripcion(ref, m.id)
        if not ruta.exists():
            continue
        tr = cargar(ref, m.id)
        for c in tr.candidatos:
            if c.id == candidato_id:
                c.estado = "descartado"
                guardar(ref, tr)
                return {"candidato": candidato_id, "estado": "descartado",
                        "resumen_es": f"Candidato {candidato_id} descartado."}
    raise ErrorValidacion("CANDIDATO_NO_EXISTE", f"No existe el candidato {candidato_id}.")


# --- CLI ---------------------------------------------------------------------------------------
def cli_transcribir(args) -> dict:
    return transcribir(args.proyecto, args.medio, args.todos, args.sin_alineador)


def corregir_palabra(ref: str, palabra_id: str, texto: str, origen: str = "agente") -> dict:
    """Corrige el TEXTO de una palabra (nombre de marca, «pyme», una cifra mal oída). Los tiempos no cambian, así que
    el corte, los subtítulos y los gráficos anclados siguen donde estaban. Queda el antes y quién lo cambió."""
    from datetime import UTC, datetime

    nuevo = unicodedata.normalize("NFC", (texto or "").strip())
    if not nuevo or len(nuevo) > 40 or any(ch.isspace() for ch in nuevo):
        raise ErrorValidacion("PALABRA_INVALIDA", "Escribe UNA palabra (hasta 40 caracteres, sin espacios), con su "
                                                  "puntuación si la lleva.")
    p = proy.cargar(ref)
    for m in p.medios:
        ruta = ruta_transcripcion(ref, m.id)
        if not ruta.exists():
            continue
        with almacen.bloqueo(ruta):
            tr = Transcripcion.model_validate(almacen.leer_json(ruta))
            indice = next((i for i, w in enumerate(tr.palabras) if w.id == palabra_id), None)
            if indice is None:
                continue
            w = tr.palabras[indice]
            antes = w.texto
            try:
                w.texto = nuevo
            except ValueError as e:
                raise ErrorValidacion("PALABRA_INVALIDA", f"Texto no permitido: {e}") from e
            w.corregida = {"antes": (w.corregida or {}).get("antes", antes), "por": origen,
                           "fecha": datetime.now(UTC).isoformat(timespec="seconds")}
            posicion = {x.id: i for i, x in enumerate(tr.palabras)}
            for f in tr.frases:
                a, b = posicion.get(f.desde_palabra), posicion.get(f.hasta_palabra)
                if a is not None and b is not None and a <= indice <= b:
                    f.texto = " ".join(x.texto for x in tr.palabras[a:b + 1])
            almacen.escribir_json_atomico(ruta, tr.model_dump(mode="json"))
        Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("palabra_corregida", medio_id=m.id)
        return {"palabra": palabra_id, "antes": antes, "ahora": nuevo, "medio": m.id,
                "resumen_es": f"✏️ «{antes}» → «{nuevo}» ({palabra_id}); los tiempos no cambian."}
    raise ErrorValidacion("PALABRA_NO_EXISTE", f"No encuentro la palabra {palabra_id} en las transcripciones.")


def cli_corregir(args) -> dict:
    return corregir_palabra(args.proyecto, args.palabra, args.texto, args.origen)


def cli_candidatos_listar(args) -> dict:
    lista = listar_candidatos(args.proyecto, args.tipo, args.estado)
    lineas = [f" • [{c['id']}] {c['tipo']} ({c['confianza']:.2f}): {c['motivo']} — «…{c['contexto']}…»"
              for c in lista]
    detalle = ("\n" + "\n".join(lineas)) if lineas else ""
    return {"candidatos": lista, "resumen_es": f"{len(lista)} candidato(s).{detalle}"}


def cli_candidatos_descartar(args) -> dict:
    return descartar_candidato(args.proyecto, args.candidato)

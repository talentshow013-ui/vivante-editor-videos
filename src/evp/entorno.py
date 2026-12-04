"""`evp entorno …` y `evp modelos …`: verificación del entorno aislado e instalación explícita."""

from __future__ import annotations

import hashlib
import importlib.util
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

from evp import config
from evp.errores import ErrorInterno, ErrorValidacion
from evp.proyecto import almacen
from evp.seguridad import guardia_red
from evp.seguridad.contenedor import REGISTRO_LOCAL, Contenedor, motor_de, por_defecto

VERSION_IMAGENES = "0.1.0"
RECETAS = {
    config.IMAGEN_MEDIA: config.RAIZ_REPO / "contenedores" / "evp-media",
    config.IMAGEN_ALINEADOR: config.RAIZ_REPO / "contenedores" / "evp-alineador",
    config.IMAGEN_MOTION: config.RAIZ_REPO / "contenedores" / "evp-motion",
    config.IMAGEN_VISION: config.RAIZ_REPO / "contenedores" / "evp-vision",
    config.IMAGEN_VOZ: config.RAIZ_REPO / "contenedores" / "evp-voz",
    config.IMAGEN_SONIDO: config.RAIZ_REPO / "contenedores" / "evp-sonido",
}


def _descargar_mod():
    ruta = config.RAIZ_REPO / "modelos" / "descargar.py"
    spec = importlib.util.spec_from_file_location("evp_modelos_descargar", ruta)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _chequeo(id_: str, ok: bool, detalle: str) -> dict:
    return {"id": id_, "resultado": "pasa" if ok else "falla", "detalle": detalle}


def _filevault() -> tuple[bool, str]:
    try:
        r = subprocess.run(["/usr/bin/fdesetup", "status"], capture_output=True, text=True,
                           timeout=15, check=False)
    except OSError as e:
        return False, f"no se pudo consultar FileVault ({e.__class__.__name__})"
    return "FileVault is On" in r.stdout, r.stdout.strip()


POWERSHELL_WSL = "/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe"
# Lectura SIN permisos de administrador del estado de BitLocker de C: (donde viven los discos de WSL y Docker).
# 1 = activado; 2 = desactivado; 3 = cifrando; 4 = descifrando; 5 = suspendido; 0 = no cifrable.
_ORDEN_BITLOCKER = ("(New-Object -ComObject Shell.Application).NameSpace('C:').Self"
                    ".ExtendedProperty('System.Volume.BitLockerProtection')")


def _es_wsl() -> bool:
    try:
        return "microsoft" in Path("/proc/sys/kernel/osrelease").read_text(encoding="utf-8").lower()
    except OSError:
        return False


def _bitlocker_wsl() -> tuple[bool, str]:
    try:
        r = subprocess.run([POWERSHELL_WSL, "-NoProfile", "-NonInteractive", "-Command", _ORDEN_BITLOCKER],
                           capture_output=True, text=True, timeout=30, check=False)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, (f"no se pudo consultar BitLocker desde WSL ({e.__class__.__name__}): revisa a mano "
                       "Configuración → Privacidad y seguridad → Cifrado del dispositivo")
    valor = r.stdout.strip()
    if valor == "1":
        return True, "BitLocker activo en C: (Windows; ahí viven los discos de WSL y Docker)"
    return False, (f"BitLocker NO está activo en C: (estado {valor or 'desconocido'}): actívalo en Configuración → "
                   "Privacidad y seguridad → Cifrado del dispositivo")


def _cifrado_disco() -> tuple[bool, str]:
    """El disco del equipo debe estar cifrado: FileVault en Mac, BitLocker en Windows (desde WSL)."""
    if sys.platform == "darwin":
        return _filevault()
    if _es_wsl():
        return _bitlocker_wsl()
    return False, "este sistema no sabe comprobar el cifrado del disco: confírmalo a mano (LUKS o equivalente)"


def _constructor_encendido(c: Contenedor) -> bool:
    return c.constructor_encendido()


def verificar(c: Contenedor | None = None) -> dict:
    c = c or por_defecto()
    chequeos = []
    activo = c.servicio_activo()
    chequeos.append(_chequeo("container_activo", activo, c.diagnostico(activo)))
    imagenes_ok = activo
    detalle_img = []
    for nombre in RECETAS:
        try:
            ref = c.referencia(nombre)
        except Exception as e:  # noqa: BLE001
            imagenes_ok = False
            detalle_img.append(f"{nombre}: {getattr(e, 'codigo', 'sin registro')}")
            continue
        digest = c.digest_esperado(nombre)
        real = c.digest_local(ref) if activo else None
        if real != digest:
            imagenes_ok = False
            detalle_img.append(f"{nombre}: digest local {real} ≠ {digest}")
        else:
            detalle_img.append(f"{nombre}: {digest[:19]}…")
    chequeos.append(_chequeo("imagenes_digest", imagenes_ok, "; ".join(detalle_img)))

    sin_red, detalle_red = False, "no evaluado (sin contenedor o imagen)"
    if activo and imagenes_ok:
        r = c.ejecutar(config.IMAGEN_MEDIA, [
            "bash", "-c",
            "timeout 5 bash -c 'exec 3<>/dev/tcp/1.1.1.1/80' 2>/dev/null && echo CONECTA || echo SIN_RED",
        ], montajes=[], timeout_s=120)
        sin_red = "SIN_RED" in r.texto and "CONECTA" not in r.texto
        detalle_red = "el intento de red dentro del contenedor falló, como debe" if sin_red else r.texto
    chequeos.append(_chequeo("contenedor_sin_red", sin_red, detalle_red))

    modelos = _descargar_mod().verificar_todo()
    chequeos.append(_chequeo("modelos_sha256", all(m["ok"] for m in modelos),
                             f"{sum(m['ok'] for m in modelos)}/{len(modelos)} archivos verificados"))
    chequeos.append(_chequeo("modelos_solo_lectura", all(m.get("solo_lectura") for m in modelos),
                             "archivos de modelos sin permiso de escritura"))
    recursos = _descargar_mod().verificar_recursos()
    chequeos.append(_chequeo("recursos_sha256", all(r["ok"] and r.get("solo_lectura") for r in recursos),
                             f"{sum(r['ok'] for r in recursos)}/{len(recursos)} recursos gráficos verificados"))
    constructor = _constructor_encendido(c) if activo else False
    chequeos.append(_chequeo("constructor_apagado", not constructor,
                             "el constructor de imágenes (con red) está apagado" if not constructor
                             else f"el constructor de imágenes sigue encendido: {c.AYUDA_CONSTRUCTOR}"))
    fv, detalle_fv = _cifrado_disco()
    chequeos.append(_chequeo("filevault", fv, detalle_fv))
    chequeos.append(_chequeo("guardia_red", guardia_red.activa(),
                             "guardia de red irrevocable activa en este proceso"))
    listo = all(ch["resultado"] == "pasa" for ch in chequeos)
    fallidos = [ch["id"] for ch in chequeos if ch["resultado"] != "pasa"]
    resumen = ("✅ Entorno listo: aislado, sin red, modelos íntegros." if listo
               else f"⛔ Entorno NO listo. Falla: {', '.join(fallidos)}")
    return {"chequeos": chequeos, "listo": listo, "modelos": modelos, "resumen_es": resumen}


def _sha256_receta(carpeta: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(carpeta.iterdir()):
        if p.is_file():
            h.update(p.name.encode())
            h.update(p.read_bytes())
    return h.hexdigest()


_MARCA_MAQUINA = re.compile(r"""platform_machine\s*==\s*['"]([^'"]+)['"]""")


def arquitecturas_fijadas(carpeta: Path) -> set[str]:
    """Arquitecturas (platform_machine) a las que están fijadas TODAS las dependencias de una receta.

    Vacío = sirve para cualquiera (sin requirements.txt o con alguna dependencia sin marca de arquitectura).
    Las recetas exportadas con `environments = [... platform_machine == 'aarch64']` solo traen los hashes de arm64:
    en otra arquitectura pip las saltaría TODAS en silencio y la imagen saldría vacía (ADR-0015)."""
    req = carpeta / "requirements.txt"
    if not req.is_file():
        return set()
    maquinas: set[str] = set()
    hay_requisitos = False
    for linea in req.read_text(encoding="utf-8").splitlines():
        if not linea or linea[0] in " \t#-":
            continue
        hay_requisitos = True
        encontradas = _MARCA_MAQUINA.findall(linea)
        if not encontradas:
            return set()
        maquinas.update(encontradas)
    return maquinas if hay_requisitos else set()


def receta_incompatible(nombre: str, arquitectura: str) -> str | None:
    fijadas = arquitecturas_fijadas(RECETAS[nombre])
    if fijadas and arquitectura not in fijadas:
        return (f"sus dependencias (requirements.txt) están fijadas solo para {', '.join(sorted(fijadas))} y este "
                f"motor construye para {arquitectura}: hay que re-fijar los hashes para {arquitectura} (ADR-0015)")
    return None


def probar_sandbox_chromium(c: Contenedor) -> bool:
    """¿Puede Chromium usar su propio sandbox dentro de la mini VM? (sin --no-sandbox; ADR-0005)."""
    r = c.ejecutar(config.IMAGEN_MOTION, ["--headless", "--disable-gpu", "--user-data-dir=/tmp/p",
                                          "--dump-dom", "about:blank"], montajes=[], timeout_s=120,
                   entrypoint="chromium-headless-shell")
    return r.codigo == 0 and "<body>" in r.texto


def construir_imagenes(confirmo: bool, c: Contenedor | None = None, solo: str | None = None) -> dict:
    if not confirmo:
        raise ErrorValidacion("FALTA_CONFIRMACION",
                              "Construir imágenes descarga software de internet. Repite con --confirmo.")
    if solo is not None and solo not in RECETAS:
        raise ErrorValidacion("IMAGEN_DESCONOCIDA", f"Imágenes: {', '.join(RECETAS)}.")
    c = c or por_defecto()
    arquitectura = c.arquitectura()
    if solo is not None and (motivo := receta_incompatible(solo, arquitectura)):
        raise ErrorValidacion("RECETA_OTRA_ARQUITECTURA", f"No se puede construir {solo}: {motivo}.")
    resultados, omitidas = [], []
    for nombre, carpeta in RECETAS.items():
        if solo is not None and nombre != solo:
            continue
        if motivo := receta_incompatible(nombre, arquitectura):
            omitidas.append({"nombre": nombre, "motivo": motivo})
            continue
        etiqueta = f"{REGISTRO_LOCAL}/{nombre}:{VERSION_IMAGENES}"
        r = subprocess.run(c.comando_construir(carpeta, etiqueta), capture_output=True, text=True, check=False)
        if r.returncode != 0:
            raise ErrorInterno("CONSTRUCCION_FALLIDA", f"Falló la construcción de {nombre}.",
                               {"final_log": r.stderr[-2000:] or r.stdout[-2000:]})
        entrada = registrar_imagen(nombre, etiqueta, c)
        if nombre == config.IMAGEN_MOTION:
            entrada = registrar_imagen(nombre, etiqueta, c, {"chromium_sandbox": probar_sandbox_chromium(c)})
        resultados.append({"nombre": nombre, "referencia": etiqueta, **{k: v for k, v in entrada.items()
                                                                       if k == "chromium_sandbox"}})
    # El constructor (buildkit) tiene red y muchos recursos: nunca se deja encendido.
    c.detener_constructor()
    salida = {"imagenes": resultados, "resumen_es": "✅ Imágenes construidas y registradas por digest."}
    if omitidas:
        salida["omitidas"] = omitidas
        nombres = ", ".join(o["nombre"] for o in omitidas)
        salida["resumen_es"] = (f"⚠️ {len(resultados)} imágenes construidas y registradas por digest; "
                                f"{len(omitidas)} omitidas por arquitectura ({nombres}): hay que re-fijar sus "
                                "hashes para este equipo (ADR-0015).")
    return salida


def registrar_imagen(nombre: str, etiqueta: str, c: Contenedor | None = None, extra: dict | None = None) -> dict:
    """Registra en IMAGENES.lock el digest real de una imagen construida localmente (una entrada por motor)."""
    c = c or por_defecto()
    datos = c.inspeccionar_construida(etiqueta)
    entrada = {"nombre": nombre, "referencia": datos["referencia"], "digest": datos["digest"],
               "fecha": date.today().isoformat(), "receta_sha256": _sha256_receta(RECETAS[nombre]),
               **{k: v for k, v in datos.items() if k not in ("referencia", "digest")}, **(extra or {})}
    with almacen.bloqueo(config.IMAGENES_LOCK):
        lock = almacen.leer_json(config.IMAGENES_LOCK)
        lock["construidas"] = [x for x in lock.get("construidas", [])
                               if not (x["nombre"] == nombre and motor_de(x) == c.MOTOR)]
        lock["construidas"].append(entrada)
        almacen.escribir_json_atomico(config.IMAGENES_LOCK, lock)
    return entrada


# --- CLI ---------------------------------------------------------------------------------------
def cli_verificar(_args) -> dict:
    return verificar()


def cli_construir_imagenes(args) -> dict:
    return construir_imagenes(args.confirmo, solo=getattr(args, "solo", None))


def cli_recursos_descargar(args) -> dict:
    if not args.confirmo:
        raise ErrorValidacion("FALTA_CONFIRMACION",
                              "Descargar recursos gráficos (GSAP y fuentes) usa internet. Repite con --confirmo.")
    res = _descargar_mod().descargar_recursos(True)
    return {"recursos": res, "resumen_es": f"✅ {len(res)} archivos de recursos verificados (sha512 + sha256)."}


def cli_recursos_verificar(_args) -> dict:
    res = _descargar_mod().verificar_recursos()
    ok = all(r["ok"] and r.get("solo_lectura") for r in res)
    return {"recursos": res, "listo": ok,
            "resumen_es": "✅ Recursos íntegros y en solo lectura." if ok else "⛔ Hay recursos con problemas."}


def cli_modelos_descargar(args) -> dict:
    if not args.confirmo:
        raise ErrorValidacion("FALTA_CONFIRMACION",
                              "Descargar modelos usa internet. Repite con --confirmo.")
    res = _descargar_mod().descargar_todo(True)
    return {"modelos": res, "resumen_es": f"✅ {len(res)} archivos de modelos verificados."}


def cli_modelos_verificar(_args) -> dict:
    res = _descargar_mod().verificar_todo()
    ok = all(r["ok"] and r.get("solo_lectura") for r in res)
    return {"modelos": res, "listo": ok,
            "resumen_es": "✅ Modelos íntegros y en solo lectura." if ok else "⛔ Hay modelos con problemas."}

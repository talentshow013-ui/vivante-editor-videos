#!/usr/bin/env python3
"""Renderizador de composiciones HTML+GSAP a PNG con alfa, DENTRO de evp-motion (sin red).

- Habla con chromium-headless-shell por `--remote-debugging-pipe` (fd 3 y 4): sin WebSocket, sin puertos.
- La composición es un único HTML autocontenido (GSAP y fuentes incrustados); se carga desde /comp (solo lectura).
- Cada cuadro: `window.__evp.seek(t)` + dos requestAnimationFrame + `Page.captureScreenshot` con fondo transparente.
- Plan por capa, calculado en el orquestador: renderizar (r), copiar un cuadro idéntico (c) o transparente (v).
- Cualquier excepción de JavaScript en la página aborta el render (nada de cuadros "a medias").
Solo biblioteca estándar de Python.
"""

from __future__ import annotations

import base64
import fcntl
import json
import os
import select
import struct
import subprocess
import sys
import time
import zlib

CHROME = "/usr/bin/chromium-headless-shell"
FLAGS = [
    "--remote-debugging-pipe", "--user-data-dir=/tmp/chrome-perfil", "--disk-cache-dir=/tmp/chrome-cache",
    "--no-first-run", "--no-default-browser-check", "--disable-background-networking", "--disable-component-update",
    "--disable-sync", "--disable-default-apps", "--disable-extensions", "--disable-domain-reliability",
    "--disable-client-side-phishing-detection", "--disable-breakpad", "--disable-crash-reporter", "--no-pings",
    "--disable-features=Translate,OptimizationHints,MediaRouter,DialMediaRouteProvider,"
    "AutofillServerCommunication,CertificateTransparencyComponentUpdater,InterestFeedContentSuggestions",
    "--force-color-profile=srgb", "--font-render-hinting=none", "--hide-scrollbars", "--mute-audio",
    "--disable-gpu", "--disable-dev-shm-usage", "--run-all-compositor-stages-before-draw",
    "--disable-threaded-animation", "--disable-threaded-scrolling", "--disable-checker-imaging",
    "--disable-lcd-text", "--disable-renderer-backgrounding", "--disable-background-timer-throttling",
    "--disable-backgrounding-occluded-windows", "--proxy-server=127.0.0.1:9", "--proxy-bypass-list=<-loopback>",
]
TIEMPO_MAX_S = 120


class ErrorRender(RuntimeError):
    pass


class CDP:
    def __init__(self, sandbox: bool):
        def alto(fd: int) -> int:  # se mueve cada extremo a fd ≥ 10 para que 3 y 4 queden libres
            nuevo = fcntl.fcntl(fd, fcntl.F_DUPFD_CLOEXEC, 10)
            os.close(fd)
            return nuevo

        lectura_chrome, escritura_nuestra = (alto(x) for x in os.pipe())
        lectura_nuestra, escritura_chrome = (alto(x) for x in os.pipe())
        os.dup2(lectura_chrome, 3)   # Chromium lee las órdenes del fd 3
        os.dup2(escritura_chrome, 4)  # y escribe las respuestas en el fd 4
        args = [CHROME, *FLAGS, *([] if sandbox else ["--no-sandbox"]), "about:blank"]
        entorno = {"HOME": "/tmp", "XDG_CONFIG_HOME": "/tmp/.config", "XDG_CACHE_HOME": "/tmp/.cache",
                   "PATH": "/usr/bin:/bin", "LANG": "C.UTF-8"}
        self.proceso = subprocess.Popen(args, pass_fds=(3, 4), stdin=subprocess.DEVNULL,
                                        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, env=entorno)
        for fd in (3, 4, lectura_chrome, escritura_chrome):
            os.close(fd)
        self.escribir, self.leer = escritura_nuestra, lectura_nuestra
        self.buffer = b""
        self.siguiente = 0
        self.eventos: list[dict] = []

    def _mensaje(self, limite: float) -> dict:
        while b"\0" not in self.buffer:
            restante = limite - time.monotonic()
            if restante <= 0:
                raise ErrorRender("Chromium no respondió a tiempo")
            listo, _, _ = select.select([self.leer], [], [], restante)
            if not listo:
                continue
            bloque = os.read(self.leer, 1 << 22)
            if not bloque:
                errores = self.proceso.stderr.read().decode("utf-8", "replace")[-1500:] if self.proceso.stderr else ""
                raise ErrorRender(f"Chromium terminó inesperadamente: {errores}")
            self.buffer += bloque
        crudo, self.buffer = self.buffer.split(b"\0", 1)
        return json.loads(crudo)

    def enviar(self, metodo: str, params: dict | None = None, sesion: str | None = None) -> dict:
        self.siguiente += 1
        mensaje = {"id": self.siguiente, "method": metodo, "params": params or {}}
        if sesion:
            mensaje["sessionId"] = sesion
        datos = json.dumps(mensaje).encode() + b"\0"
        while datos:
            datos = datos[os.write(self.escribir, datos):]
        limite = time.monotonic() + TIEMPO_MAX_S
        while True:
            m = self._mensaje(limite)
            if m.get("id") == self.siguiente:
                if "error" in m:
                    raise ErrorRender(f"{metodo}: {m['error'].get('message')}")
                return m.get("result", {})
            self.eventos.append(m)
            if m.get("method") == "Runtime.exceptionThrown":
                detalle = m["params"]["exceptionDetails"]
                raise ErrorRender(f"excepción de JavaScript en la composición: {detalle.get('text')} "
                                  f"{detalle.get('exception', {}).get('description', '')[:300]}")

    def cerrar(self) -> None:
        try:
            self.enviar("Browser.close")
        except (ErrorRender, OSError):
            pass
        try:
            self.proceso.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proceso.kill()


def png_transparente(ancho: int, alto: int) -> bytes:
    fila = b"\x00" + b"\x00" * (ancho * 4)
    datos = zlib.compress(fila * alto, 9)

    def bloque(tipo: bytes, contenido: bytes) -> bytes:
        return struct.pack(">I", len(contenido)) + tipo + contenido + struct.pack(">I", zlib.crc32(tipo + contenido))

    return (b"\x89PNG\r\n\x1a\n" + bloque(b"IHDR", struct.pack(">IIBBBBB", ancho, alto, 8, 6, 0, 0, 0))
            + bloque(b"IDAT", datos) + bloque(b"IEND", b""))


def evaluar(cdp: CDP, sesion: str, expresion: str, promesa: bool = False):
    r = cdp.enviar("Runtime.evaluate", {"expression": expresion, "awaitPromise": promesa, "returnByValue": True},
                   sesion)
    if "exceptionDetails" in r:
        raise ErrorRender(f"error evaluando la composición: {r['exceptionDetails'].get('text')}")
    return r.get("result", {}).get("value")


def main() -> int:
    trabajo = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "/comp/trabajo.json", encoding="utf-8"))
    ancho, alto = int(trabajo["ancho"]), int(trabajo["alto"])
    inicio = time.monotonic()
    cdp = CDP(bool(trabajo.get("sandbox", True)))
    informe = {"capas": {}, "auditoria": None}
    try:
        objetivo = cdp.enviar("Target.createTarget", {"url": "about:blank"})["targetId"]
        sesion = cdp.enviar("Target.attachToTarget", {"targetId": objetivo, "flatten": True})["sessionId"]
        cdp.enviar("Runtime.enable", {}, sesion)
        cdp.enviar("Page.enable", {}, sesion)
        cdp.enviar("Emulation.setDeviceMetricsOverride",
                   {"width": ancho, "height": alto, "deviceScaleFactor": 1, "mobile": False}, sesion)
        cdp.enviar("Emulation.setDefaultBackgroundColorOverride", {"color": {"r": 0, "g": 0, "b": 0, "a": 0}}, sesion)
        cdp.enviar("Page.navigate", {"url": "file://" + trabajo["html"]}, sesion)
        listo = evaluar(cdp, sesion, "new Promise(r => { const f = () => (window.__evp && document.readyState === "
                                     "'complete') ? document.fonts.ready.then(() => r(true)) : setTimeout(f, 20); f(); })",
                        promesa=True)
        if listo is not True:
            raise ErrorRender("la composición no terminó de cargar")
        informe["fuentes"] = evaluar(cdp, sesion, "window.__evp.fuentes()")
        transparente = png_transparente(ancho, alto)
        for capa in trabajo["capas"]:
            carpeta = os.path.join("/salida", capa["nombre"])
            os.makedirs(carpeta, exist_ok=True)
            vacio = os.path.join(carpeta, "vacio.png")
            with open(vacio, "wb") as f:
                f.write(transparente)
            evaluar(cdp, sesion, f"window.__evp.capa({json.dumps(capa['nombre'])})")
            renderizados = 0
            for n, accion in enumerate(capa["acciones"]):
                destino = os.path.join(carpeta, f"{n:06d}.png")
                if accion[0] == "v":
                    os.link(vacio, destino)
                elif accion[0] == "c":
                    os.link(os.path.join(carpeta, f"{int(accion[1]):06d}.png"), destino)
                else:
                    evaluar(cdp, sesion, f"window.__evp.seek({float(accion[1])!r})")
                    evaluar(cdp, sesion, "new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => "
                                         "r(true))))", promesa=True)
                    png = cdp.enviar("Page.captureScreenshot", {"format": "png", "fromSurface": True,
                                                                "captureBeyondViewport": False}, sesion)["data"]
                    with open(destino, "wb") as f:
                        f.write(base64.b64decode(png))
                    renderizados += 1
            os.unlink(vacio)
            informe["capas"][capa["nombre"]] = {"cuadros": len(capa["acciones"]), "renderizados": renderizados}
        if trabajo.get("auditar"):
            informe["auditoria"] = [
                {**a, "resultado": evaluar(cdp, sesion, f"window.__evp.auditar({float(a['t'])!r}, "
                                                        f"{json.dumps(a['capa'])})")}
                for a in trabajo["auditar"]]
        informe["navegador"] = cdp.enviar("Browser.getVersion").get("product")
        informe["segundos"] = round(time.monotonic() - inicio, 2)
    except ErrorRender as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        return 2
    finally:
        cdp.cerrar()
    print(json.dumps({"ok": True, **informe}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

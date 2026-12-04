"""Openverse (WordPress) → efectos de sonido con licencia libre, con crédito y hash (ADR-0012).

    uv run --no-project python -I openverse.py buscar "whoosh" [--n 10] [--musica] [--con-credito]
    uv run --no-project python -I openverse.py bajar <id> [<id> …] [--con-credito]

- Solo HTTPS, TLS verificado (contexto por defecto), sin claves y sin datos del usuario (User-Agent genérico).
- Licencias: por defecto SOLO cc0 y pdm (sin crédito obligatorio). --con-credito añade «by» (crédito obligatorio:
  queda en CREDITOS.md para la descripción del video). Nunca NC (no comercial), ND (sin derivadas) ni SA.
- Lo descargado es DATO NO CONFIABLE: aquí solo se guarda (tamaño máx. 30 MB, tipo audio/*); todo procesamiento va
  en el contenedor evp-sonido / evp-media sin red.
- Destino: MATERIAL/5_RECURSOS/efectos_sonido/openverse/ + registro.json + CREDITOS.md.
"""
import argparse
import hashlib
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.openverse.org/v1/audio/"
UA = {"User-Agent": "EditorVideosPro/1.0 (herramienta local)"}
DEST = Path.home() / "EditorVideosPro/MATERIAL/5_RECURSOS/efectos_sonido/openverse"
MAX = 30 * 1024 * 1024
LIBRES, CON_CREDITO = {"cc0", "pdm"}, {"by"}
EXT = {"mp3", "wav", "flac", "ogg", "oga", "m4a", "aif", "aiff"}


def _get(url, tipo="application/json"):
    if not url.startswith("https://"):
        raise SystemExit(f"solo https: {url[:80]}")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        ct = r.headers.get("Content-Type", "")
        if tipo == "application/json" and "json" not in ct:
            raise SystemExit(f"respuesta inesperada ({ct})")
        if tipo == "audio" and not (ct.startswith("audio/") or ct in ("application/ogg", "application/octet-stream")):
            raise SystemExit(f"no es audio ({ct})")
        n = int(r.headers.get("Content-Length") or 0)
        if n > MAX:
            raise SystemExit(f"archivo demasiado grande ({n / 1e6:.1f} MB)")
        data = r.read(MAX + 1)
        if len(data) > MAX:
            raise SystemExit("archivo demasiado grande")
        return data


def permitidas(con_credito):
    return LIBRES | (CON_CREDITO if con_credito else set())


def buscar(q, n, musica, con_credito):
    p = {"q": q, "license": ",".join(sorted(permitidas(con_credito))), "page_size": str(min(n, 20)),
         "mature": "false"}
    if musica: p["category"] = "music"
    else: p["source"] = "freesound"   # en Openverse los efectos de Freesound no traen categoría
    d = json.loads(_get(API + "?" + urllib.parse.urlencode(p)))
    print(f"{d.get('result_count', 0)} resultados para «{q}» ({p['license']})")
    for r in d.get("results", []):
        dur = (r.get("duration") or 0) / 1000
        print(f"  {r['id']}  {dur:5.1f}s  {r.get('license', '?'):4}  {r.get('filetype') or '?':4}  "
              f"{(r.get('title') or '')[:48]:48}  · {(r.get('creator') or '?')[:24]} · {r.get('source', '')}")


def _slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:40] or "sonido"


def bajar(ids, con_credito):
    DEST.mkdir(parents=True, exist_ok=True)
    reg_p = DEST / "registro.json"
    reg = json.loads(reg_p.read_text()) if reg_p.exists() else []
    for i in ids:
        if not re.fullmatch(r"[0-9a-f-]{36}", i):
            print("id inválido:", i); continue
        m = json.loads(_get(API + i + "/"))
        lic = (m.get("license") or "").lower()
        if lic not in permitidas(con_credito):
            print(f"✗ {i}: licencia «{lic}» no permitida (usa --con-credito solo para «by»)"); continue
        ext = (m.get("filetype") or Path(urllib.parse.urlparse(m["url"]).path).suffix.lstrip(".")).lower()
        ext = {"mp32": "mp3"}.get(ext, ext)   # Jamendo llama «mp32» a su MP3 de 192 kbps; se guarda como .mp3 y solo lo lee ffmpeg en el contenedor
        if ext not in EXT:
            print(f"✗ {i}: formato «{ext}» no permitido"); continue
        data = _get(m["url"], "audio")
        f = DEST / f"{_slug(m.get('title') or '')}-{i[:8]}.{ext}"
        f.write_bytes(data)
        e = {"id": i, "archivo": f.name, "sha256": hashlib.sha256(data).hexdigest(), "titulo": m.get("title"),
             "autor": m.get("creator"), "licencia": lic, "version_licencia": m.get("license_version"),
             "url_licencia": m.get("license_url"), "pagina": m.get("foreign_landing_url"), "fuente": m.get("source"),
             "atribucion": m.get("attribution"), "fecha": time.strftime("%Y-%m-%d")}
        reg = [x for x in reg if x["id"] != i] + [e]
        print(f"✓ {f.name}  ({len(data) / 1e3:.0f} kB, {lic})")
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    lineas = ["# Créditos de sonidos de Openverse", "", "Los «by» exigen crédito en la descripción del video.", ""]
    lineas += [f"- **{x['archivo']}** — {x['atribucion'] or x['titulo']} · licencia {x['licencia'].upper()}"
               + (" (crédito obligatorio)" if x["licencia"] == "by" else "") for x in reg]
    (DEST / "CREDITOS.md").write_text("\n".join(lineas) + "\n")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Efectos con licencia libre desde Openverse")
    s = a.add_subparsers(dest="cmd", required=True)
    b = s.add_parser("buscar"); b.add_argument("q"); b.add_argument("--n", type=int, default=10)
    b.add_argument("--musica", action="store_true"); b.add_argument("--con-credito", action="store_true")
    d = s.add_parser("bajar"); d.add_argument("ids", nargs="+"); d.add_argument("--con-credito", action="store_true")
    x = a.parse_args()
    if x.cmd == "buscar":
        buscar(x.q, x.n, x.musica, x.con_credito)
    else:
        bajar(x.ids, x.con_credito)
    sys.exit(0)

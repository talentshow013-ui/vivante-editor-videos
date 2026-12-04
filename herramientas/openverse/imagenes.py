"""Openverse → FOTOS con licencia libre (Wikimedia, Flickr…), con crédito y hash. Hermano de openverse.py (sonidos).

    uv run --no-project python -I imagenes.py buscar "fiscalia general de la nacion" [--n 20] [--con-credito] [--fuente wikimedia]
    uv run --no-project python -I imagenes.py bajar <id> [<id> …] [--con-credito] [--nombre fiscalia]
    uv run --no-project python -I imagenes.py cbuscar "Fiscalía General de la Nación"     (directo en Wikimedia Commons)
    uv run --no-project python -I imagenes.py cbajar <pageid> [<pageid> …] [--nombre fiscalia] [--ancho 2400]

- Solo HTTPS, TLS verificado, sin claves ni datos del usuario (User-Agent genérico).
- Licencias: por defecto SOLO cc0 y pdm. --con-credito añade «by» (queda en CREDITOS.md para la descripción del video).
  Nunca NC, ND ni SA (un video que la usa sería obra derivada y tendría que heredar la licencia).
- Lo descargado es DATO NO CONFIABLE: aquí solo se guarda (máx. 30 MB, image/jpeg|png|webp); todo procesamiento va en
  el contenedor evp-media sin red.
- Destino: MATERIAL/5_RECURSOS/imagenes_libres/ + registro.json + CREDITOS.md.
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

API = "https://api.openverse.org/v1/images/"
UA = {"User-Agent": "EditorVideosPro/1.0 (herramienta local)"}
DEST = Path.home() / "EditorVideosPro/MATERIAL/5_RECURSOS/imagenes_libres"
MAX = 30 * 1024 * 1024
LIBRES, CON_CREDITO = {"cc0", "pdm"}, {"by"}
TIPOS = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}


def _get(url, imagen=False, intentos=5):
    """GET con reintentos: Wikimedia responde 429 si se piden miniaturas seguidas (14-nov) → espera Retry-After o 10·2^k s."""
    import urllib.error
    for k in range(intentos):
        try:
            return _get1(url, imagen)
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == intentos - 1:
                raise
            espera = int(e.headers.get("Retry-After") or 0) or 10 * 2 ** k
            print(f"  429 (demasiadas peticiones): espero {espera} s…", flush=True); time.sleep(min(espera, 120))


def _get1(url, imagen=False):
    if not url.startswith("https://"):
        raise SystemExit(f"solo https: {url[:80]}")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        ct = r.headers.get("Content-Type", "").split(";")[0].strip()
        if not imagen and "json" not in ct:
            raise SystemExit(f"respuesta inesperada ({ct})")
        if imagen and ct not in TIPOS:
            raise SystemExit(f"no es imagen ({ct})")
        n = int(r.headers.get("Content-Length") or 0)
        if n > MAX:
            raise SystemExit(f"archivo demasiado grande ({n / 1e6:.1f} MB)")
        data = r.read(MAX + 1)
        if len(data) > MAX:
            raise SystemExit("archivo demasiado grande")
        return (data, TIPOS.get(ct)) if imagen else data


COMMONS = "https://commons.wikimedia.org/w/api.php"


def _lic_commons(meta):
    """Licencia de Commons → cc0 | pdm | by | None (SA, NC, ND y cualquier otra quedan fuera)."""
    corto = (meta.get("LicenseShortName", {}).get("value") or "").strip().lower()
    if re.search(r"\b(sa|nc|nd)\b|share|noncommercial|noderiv|gfdl|fal", corto):
        return None
    if corto.startswith("cc0") or corto in ("cc-zero",):
        return "cc0"
    if corto.startswith("public domain") or corto.startswith("pd"):
        return "pdm"
    if re.fullmatch(r"cc[ -]by[ -]?\d(\.\d)?", corto):
        return "by"
    return None


def _txt(meta, k):
    return re.sub(r"<[^>]+>", "", meta.get(k, {}).get("value") or "").strip()


def _commons(params):
    p = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime", **params}
    return json.loads(_get(COMMONS + "?" + urllib.parse.urlencode(p))).get("query", {}).get("pages", {})


def cbuscar(q, n, con_credito):
    pages = _commons({"generator": "search", "gsrsearch": q, "gsrnamespace": "6", "gsrlimit": str(min(n, 40)),
                      "iiurlwidth": "320"})
    ok = permitidas(con_credito)
    for pg in sorted(pages.values(), key=lambda x: x.get("index", 0)):
        ii = (pg.get("imageinfo") or [{}])[0]
        lic = _lic_commons(ii.get("extmetadata", {}))
        marca = "OK " if lic in ok else "-- "
        print(f"{marca}{pg['pageid']:>10}  {ii.get('width', 0):>5}x{ii.get('height', 0):<5} {lic or 'no':4} "
              f"{pg['title'][5:70]:65} · {_txt(ii.get('extmetadata', {}), 'Artist')[:20]}")
        if lic in ok:
            print(f"      {ii.get('thumburl', '')}")


def cbajar(ids, con_credito, nombre, ancho, original=False):
    DEST.mkdir(parents=True, exist_ok=True)
    reg_p = DEST / "registro.json"
    reg = json.loads(reg_p.read_text()) if reg_p.exists() else []
    pages = _commons({"pageids": "|".join(i for i in ids if i.isdigit()), "iiurlwidth": str(ancho)})
    for k, i in enumerate(ids):
        pg = pages.get(i)
        if not pg:
            print("no existe:", i); continue
        ii = (pg.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata", {})
        lic = _lic_commons(meta)
        if lic not in permitidas(con_credito):
            print(f"✗ {i}: licencia «{_txt(meta, 'LicenseShortName')}» no permitida"); continue
        if k: time.sleep(3)   # una miniatura a la vez (límite de Wikimedia)
        data, ext = _get(ii["url"] if original else (ii.get("thumburl") or ii["url"]), imagen=True)   # --original: el archivo completo (la miniatura de Commons topa en 3840 px)
        base = (_slug(nombre) + (f"_{k + 1}" if len(ids) > 1 else "")) if nombre else _slug(pg["title"][5:])
        f = DEST / f"{base}-c{i}.{ext}"
        f.write_bytes(data)
        autor = _txt(meta, "Artist")
        e = {"id": f"commons-{i}", "archivo": f.name, "sha256": hashlib.sha256(data).hexdigest(), "titulo": pg["title"],
             "autor": autor, "licencia": lic, "version_licencia": _txt(meta, "LicenseShortName"),
             "url_licencia": _txt(meta, "LicenseUrl"), "pagina": ii.get("descriptionurl"), "fuente": "wikimedia_commons",
             "atribucion": f"«{pg['title'][5:]}» por {autor or 'autor desconocido'}, {_txt(meta, 'LicenseShortName')}, "
                           f"vía Wikimedia Commons ({ii.get('descriptionurl')})", "fecha": time.strftime("%Y-%m-%d")}
        reg = [x for x in reg if x["id"] != e["id"]] + [e]
        print(f"✓ {f.name}  ({len(data) / 1e3:.0f} kB, {lic})")
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    _creditos(reg)


def _creditos(reg):
    lineas = ["# Créditos de fotos libres", "", "Las «by» exigen crédito en la descripción del video.", ""]
    lineas += [f"- **{x['archivo']}** — {x['atribucion'] or x['titulo']} · licencia {x['licencia'].upper()}"
               + (" (crédito obligatorio)" if x["licencia"] == "by" else "") for x in reg]
    (DEST / "CREDITOS.md").write_text("\n".join(lineas) + "\n")


def permitidas(con_credito):
    return LIBRES | (CON_CREDITO if con_credito else set())


def buscar(q, n, con_credito, fuente):
    p = {"q": q, "license": ",".join(sorted(permitidas(con_credito))), "page_size": str(min(n, 20)), "mature": "false"}
    if fuente:
        p["source"] = fuente
    d = json.loads(_get(API + "?" + urllib.parse.urlencode(p)))
    print(f"{d.get('result_count', 0)} resultados para «{q}» ({p['license']})")
    for r in d.get("results", []):
        print(f"  {r['id']}  {r.get('width') or 0:>5}x{r.get('height') or 0:<5} {r.get('license', '?'):4}  "
              f"{(r.get('title') or '')[:52]:52} · {(r.get('creator') or '?')[:20]} · {r.get('source', '')}")
        print(f"      {r.get('thumbnail') or ''}")


def _slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")[:40] or "imagen"


def bajar(ids, con_credito, nombre):
    DEST.mkdir(parents=True, exist_ok=True)
    reg_p = DEST / "registro.json"
    reg = json.loads(reg_p.read_text()) if reg_p.exists() else []
    for k, i in enumerate(ids):
        if not re.fullmatch(r"[0-9a-f-]{36}", i):
            print("id inválido:", i); continue
        m = json.loads(_get(API + i + "/"))
        lic = (m.get("license") or "").lower()
        if lic not in permitidas(con_credito):
            print(f"✗ {i}: licencia «{lic}» no permitida (usa --con-credito solo para «by»)"); continue
        data, ext = _get(m["url"], imagen=True)
        base = _slug(nombre) + (f"_{k + 1}" if nombre and len(ids) > 1 else "") if nombre else _slug(m.get("title") or "")
        f = DEST / f"{base}-{i[:8]}.{ext}"
        f.write_bytes(data)
        e = {"id": i, "archivo": f.name, "sha256": hashlib.sha256(data).hexdigest(), "titulo": m.get("title"),
             "autor": m.get("creator"), "licencia": lic, "version_licencia": m.get("license_version"),
             "url_licencia": m.get("license_url"), "pagina": m.get("foreign_landing_url"), "fuente": m.get("source"),
             "atribucion": m.get("attribution"), "fecha": time.strftime("%Y-%m-%d")}
        reg = [x for x in reg if x["id"] != i] + [e]
        print(f"✓ {f.name}  ({len(data) / 1e3:.0f} kB, {lic})")
    reg_p.write_text(json.dumps(reg, ensure_ascii=False, indent=1))
    _creditos(reg)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Fotos con licencia libre desde Openverse")
    s = a.add_subparsers(dest="cmd", required=True)
    b = s.add_parser("buscar"); b.add_argument("q"); b.add_argument("--n", type=int, default=20)
    b.add_argument("--con-credito", action="store_true"); b.add_argument("--fuente", default="")
    d = s.add_parser("bajar"); d.add_argument("ids", nargs="+"); d.add_argument("--con-credito", action="store_true")
    d.add_argument("--nombre", default="")
    cb = s.add_parser("cbuscar"); cb.add_argument("q"); cb.add_argument("--n", type=int, default=25)
    cb.add_argument("--con-credito", action="store_true")
    cd = s.add_parser("cbajar"); cd.add_argument("ids", nargs="+"); cd.add_argument("--con-credito", action="store_true")
    cd.add_argument("--nombre", default=""); cd.add_argument("--ancho", type=int, default=2400); cd.add_argument("--original", action="store_true")
    x = a.parse_args()
    if x.cmd == "buscar":
        buscar(x.q, x.n, x.con_credito, x.fuente)
    elif x.cmd == "cbuscar":
        cbuscar(x.q, x.n, x.con_credito)
    elif x.cmd == "cbajar":
        cbajar(x.ids, x.con_credito, x.nombre, x.ancho, x.original)
    else:
        bajar(x.ids, x.con_credito, x.nombre)
    sys.exit(0)

"""Catálogo legible por categoría para la skill arsenal: un .md por tipo, desde arsenal.json.
Uso: python3 -I generar_md.py <arsenal.json> <carpeta_catalogo>"""
import json, sys
from pathlib import Path
cat = json.loads(Path(sys.argv[1]).read_text()); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
NOM = {"objeto3d": ("objetos_3d", "Objetos y 3D"), "tarjeta_ui": ("tarjetas_ui", "Tarjetas, UI y vidrio"), "foto_imagen": ("fotos_imagenes", "Fotos e imágenes"),
       "persona": ("persona", "Con la persona (mate, órbita, detrás/delante)"), "grafico": ("graficos", "Gráficos, íconos, mapas, contadores"),
       "texto_objeto": ("texto_objeto", "Texto que es objeto (palabra gigante, 3D, ventana)"), "fondo_luz": ("fondos_luz", "Fondos y luz"),
       "efecto_imagen": ("efectos_imagen", "Efectos de imagen (color, destellos, desenfoque)"), "transicion": ("transiciones", "Transiciones"),
       "camara": ("camara", "Cámara"), "ritmo": ("ritmo", "Ritmo y estructura"), "sonido": ("sonido", "Sonido")}
CLI = {"todos": "todos", "iteria": "Iteria", "constructora": "la constructora", "abogado": "abogado", "joyeria": "la joyería", "vivante": "Vivante", "detectives": "la agencia de detectives"}
def est(e):
    k = (e.get("en_kit") or "").strip()
    return "**POR CONSTRUIR**" if not k else (f"a medias → `{k}`" if k.lower().startswith("parcial") else f"en el kit → `{k}`")
filas = []
for c, (f, titulo) in NOM.items():
    es = sorted([e for e in cat if e.get("categoria") == c], key=lambda e: (bool(e.get("no_copiar")), -int(e.get("impacto") or 0), -int(e.get("veces") or 1), e["id"]))
    if not es: continue
    n_kit = sum(1 for e in es if e.get("en_kit") and not str(e["en_kit"]).lower().startswith("parcial")); n_par = sum(1 for e in es if str(e.get("en_kit") or "").lower().startswith("parcial"))
    L = [f"# {titulo}", "", f"{len(es)} técnicas: {n_kit} en el kit, {n_par} a medias, {len(es) - n_kit - n_par} por construir. Ordenadas por impacto (●●● = golpe fuerte o muy repetido en las refs). Las de «NO copiar» van al final.", "",
         "Clip de cada una: `~/EditorVideosPro/herramientas/motion_kit/biblioteca/arsenal/arsenal.html` (filtra por tipo). Refs = `carpeta__video @ segundo` (las tiras están en `cache/estudio_total/tiras/`).", ""]
    for e in es:
        refs = " · ".join((f"{r.get('video')} @ {r.get('seg')}" if r.get("seg") is not None else str(r.get("video"))) for r in (e.get("refs") or [])[:5])
        extra = len(e.get("refs") or []) - 5
        L += [f"## {e['id']} · {e.get('nombre','')}{'  ⛔ NO COPIAR' if e.get('no_copiar') else ''}", "",
              f"{'●' * int(e.get('impacto') or 1)} · {est(e)} · sirve: {', '.join(CLI.get(x, x) for x in (e.get('sirve_para') or ['todos']))}{' · en ' + str(e['veces']) + ' refs' if (e.get('veces') or 0) > 1 else ''}", "",
              f"**Qué es:** {e.get('que_es','')}", "", f"**Receta:** {e.get('receta','')}", ""]
        if e.get("sonido"): L += [f"**Sonido:** {e['sonido']}", ""]
        if e.get("nota_juan"): L += [f"**Juan:** {e['nota_juan']}", ""]
        L += [f"**Refs:** {refs}{f' (+{extra})' if extra > 0 else ''}", ""]
    (out / f"{f}.md").write_text("\n".join(L))
    filas.append((f, titulo, len(es), n_kit, n_par))
print("\n".join(f"{f}.md · {t}: {n} ({k} kit, {p} a medias, {n-k-p} faltan)" for f, t, n, k, p in filas))

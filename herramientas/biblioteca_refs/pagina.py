"""Regenera biblioteca.html de una skill-biblioteca leyendo las tablas de videos/*/FICHA.md. Uso: python3 pagina.py <carpeta_skill>"""
import html, re, sys
from pathlib import Path
B = Path(sys.argv[1]); filas = []
for ficha in sorted(B.glob("videos/*/FICHA.md")):
    vid = ficha.parent.name; t = ficha.read_text(); tit = t.splitlines()[0].lstrip("# ")
    cods = re.findall(r"^\| \*\*(C\d\d)\*\* \| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$", t, re.M); tarj = []
    for c, nom, donde, nums, motor, son, cuando in cods:
        nom = re.sub(r"\*\*", "", nom); vs = (ficha.parent / "img" / f"{c}_vs.jpg").exists(); foto = f"videos/{vid}/img/{c}.jpg"
        tarj.append(f'<div class="c"><div class="k">{vid[:4]}·{c}{" <b>✓ validado</b>" if vs else ""}</div><h3>{html.escape(nom)}</h3><img src="{foto}" loading="lazy">'
                    + (f'<img src="videos/{vid}/img/{c}_vs.jpg" loading="lazy" class="vs">' if vs and c != "C16" else "")
                    + f'<p><i>Cuándo:</i> {html.escape(cuando)}</p><p><i>Números:</i> {html.escape(nums)}</p><p><i>Motor:</i> <code>{html.escape(motor.replace("`", ""))}</code></p><p><i>Sonido:</i> {html.escape(son)}</p></div>')
    filas.append(f'<section><h2>{html.escape(tit)}</h2><p class="sub">{len(cods)} códigos · ficha: videos/{vid}/FICHA.md</p><div class="g">{"".join(tarj)}</div></section>')
css = ("body{font-family:-apple-system,BlinkMacSystemFont,'SF Pro Display',sans-serif;background:#0d1320;color:#eef1f6;margin:0;padding:28px}h1{font-size:30px;margin:0 0 4px;letter-spacing:-.5px}"
       ".top{color:#9aa4ba;margin-bottom:22px}h2{font-size:22px;border-left:5px solid #F70C43;padding-left:12px}.sub{color:#9aa4ba;margin-top:-8px}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:18px}"
       ".c{background:#161e2e;border:1px solid #26314a;border-radius:18px;padding:14px}.c img{width:100%;border-radius:10px;display:block;margin:8px 0}.c img.vs{border:2px solid #F70C43}.k{font-weight:700;color:#F70C43}"
       ".k b{color:#3ddc84;font-size:12px;margin-left:6px}h3{margin:4px 0;font-size:18px}p{margin:5px 0;font-size:13.5px;line-height:1.35;color:#cfd6e4}i{color:#8b96ad;font-style:normal}code{color:#ffd38a;font-size:12.5px}")
(B / "biblioteca.html").write_text(f'<!doctype html><meta charset="utf-8"><title>{B.name}</title><style>{css}</style><h1>{B.name} · nuestra skill tipo Glow</h1>'
                                   f'<div class="top">Pídelo por código: «DgP3·C01 en "zonas sociales"». Foto = 3 cuadros de la referencia; borde rojo = REF arriba vs NUESTRO abajo (validado).</div>{"".join(filas)}')
print("página:", B / "biblioteca.html", sum(t.count('class="c"') for t in filas), "tarjetas")

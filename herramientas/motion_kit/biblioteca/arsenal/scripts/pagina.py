"""Página visual del arsenal: cada técnica con su clip en movimiento, filtros por tipo, cliente y estado en el kit.
Uso: python3 -I pagina.py [arsenal.json] [salida.html]  (los clips van en clips/ junto al html)"""
import html, json, sys
from pathlib import Path
A = Path(__file__).resolve().parent.parent   # biblioteca/arsenal
cat = json.loads(Path(sys.argv[1] if len(sys.argv) > 1 else Path(str(Path.home()) + "/EditorVideosPro/.claude/skills/arsenal/arsenal.json")).read_text())
out = Path(sys.argv[2] if len(sys.argv) > 2 else A / "arsenal.html")
clips = {p.name for p in (out.parent / "clips").glob("*.mp4")}
NOM = {"objeto3d": "Objetos y 3D", "tarjeta_ui": "Tarjetas, UI y vidrio", "foto_imagen": "Fotos e imágenes", "persona": "Con la persona",
       "grafico": "Gráficos, íconos, mapas", "texto_objeto": "Texto que es objeto", "fondo_luz": "Fondos y luz", "efecto_imagen": "Efectos de imagen",
       "transicion": "Transiciones", "camara": "Cámara", "ritmo": "Ritmo y estructura", "sonido": "Sonido"}
CLI = {"todos": "Todos", "iteria": "Iteria", "constructora": "la constructora", "abogado": "Abogado", "joyeria": "la joyería", "vivante": "Vivante", "detectives": "la agencia de detectives"}
e_ = html.escape
def estado(e):
    k = (e.get("en_kit") or "").strip()
    if not k: return "falta", "Por construir"
    if k.lower().startswith("parcial"): return "parcial", "Parcial"
    return "kit", "En el kit"
cards = []
for e in sorted(cat, key=lambda e: (list(NOM).index(e.get("categoria")) if e.get("categoria") in NOM else 99, -int(e.get("impacto") or 0), e.get("nombre", ""))):
    est, et = estado(e); cl = e.get("sirve_para") or ["todos"]
    vids = "".join(f'<video src="clips/{c}" muted loop playsinline preload="metadata"></video>' for c in (f"{e['id']}_1.mp4", f"{e['id']}_2.mp4") if c in clips)
    refs = " · ".join(e_(f"{r.get('video')} @ {r.get('seg')} s" if r.get("seg") is not None else str(r.get("video"))) for r in e.get("refs", [])[:6])
    nj = e.get("nota_juan") or ""
    cards.append(f'''<article class="c {est}{' odia' if 'odia' in nj.lower() else ''}" data-cat="{e_(e.get('categoria',''))}" data-est="{est}" data-cli="{e_(' '.join(cl))}" data-imp="{e.get('impacto',1)}">
<div class="v">{vids or '<div class="sin">sin clip</div>'}</div>
<div class="t"><b>{e_(e.get('nombre',''))}</b> <span class="id">{e_(e['id'])}</span></div>
<div class="m"><span class="b {est}">{et}{(': ' + e_(e['en_kit'])) if est != 'falta' else ''}</span> <span class="imp">{'●' * int(e.get('impacto') or 1)}</span> {' '.join(f'<span class="cli">{e_(CLI.get(x, x))}</span>' for x in cl)}</div>
<p>{e_(e.get('que_es',''))}</p>
<details><summary>Receta</summary><p>{e_(e.get('receta',''))}</p>{('<p>🔊 ' + e_(e['sonido']) + '</p>') if e.get('sonido') else ''}<p class="r">{refs}</p></details>
{('<p class="nj">' + e_(nj) + '</p>') if nj else ''}
</article>''')
fil = lambda k, d: "".join(f'<button data-{k}="{a}">{b}</button>' for a, b in d.items())
out.write_text(f'''<!doctype html><html lang="es"><meta charset="utf-8"><title>Arsenal de Juan · motions, efectos y sonidos</title>
<style>body{{background:#0d0d10;color:#eee;font:14px -apple-system,system-ui;margin:0;padding:18px}}h1{{margin:0 0 4px}}.f{{margin:8px 0;display:flex;flex-wrap:wrap;gap:6px}}
button{{background:#222;color:#ddd;border:1px solid #333;border-radius:14px;padding:5px 11px;cursor:pointer}}button.on{{background:#E3192F;color:#fff;border-color:#E3192F}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin-top:12px}}.c{{background:#17171c;border:1px solid #26262d;border-radius:12px;padding:10px}}
.c.odia{{opacity:.55;border-color:#5a1a1a}}.v{{display:flex;gap:4px;justify-content:center;background:#000;border-radius:8px;min-height:120px}}video{{max-height:300px;max-width:50%;border-radius:6px}}
.sin{{color:#555;align-self:center}}.t{{margin-top:8px;font-size:15px}}.id{{color:#777;font-size:11px}}.m{{margin:5px 0;font-size:12px}}.b{{padding:2px 7px;border-radius:9px}}
.b.kit{{background:#11402a;color:#6fe3a5}}.b.parcial{{background:#4a3b0c;color:#f3cf5b}}.b.falta{{background:#4a1418;color:#ff8a8f}}.imp{{color:#E3192F}}.cli{{background:#262633;border-radius:8px;padding:1px 6px;margin-left:3px}}
p{{margin:6px 0;color:#ccc}}.r{{color:#888;font-size:11px}}.nj{{color:#f3cf5b;font-size:12px}}summary{{cursor:pointer;color:#9ab}}#n{{color:#999}}</style>
<h1>Arsenal · motions, efectos y sonidos</h1><div id="n"></div>
<div class="f">Tipo: <button data-cat="*" class="on">Todo</button>{fil('cat', NOM)}</div>
<div class="f">Cliente: <button data-cli="*" class="on">Todos</button>{fil('cli', {k: v for k, v in CLI.items() if k != 'todos'})}</div>
<div class="f">Estado: <button data-est="*" class="on">Todo</button>{fil('est', {'kit': 'En el kit', 'parcial': 'Parcial', 'falta': 'Por construir'})} <button id="imp3">Solo impacto ●●●</button> <button id="play">▶ Reproducir los visibles</button></div>
<div class="g">{''.join(cards)}</div>
<script>
const F={{cat:'*',cli:'*',est:'*'}};let s3=false;
function ap(){{let n=0;document.querySelectorAll('.c').forEach(c=>{{const ok=(F.cat=='*'||c.dataset.cat==F.cat)&&(F.est=='*'||c.dataset.est==F.est)&&(F.cli=='*'||c.dataset.cli.includes(F.cli)||c.dataset.cli.includes('todos'))&&(!s3||c.dataset.imp=='3');c.style.display=ok?'':'none';n+=ok}});document.getElementById('n').textContent=n+' técnicas · pasa el mouse sobre un clip para verlo; clic para oírlo'}}
document.querySelectorAll('button[data-cat],button[data-cli],button[data-est]').forEach(b=>b.onclick=()=>{{const k=Object.keys(b.dataset)[0];F[k]=b.dataset[k];b.parentNode.querySelectorAll('button[data-'+k+']').forEach(x=>x.classList.toggle('on',x==b));ap()}});
document.getElementById('imp3').onclick=e=>{{s3=!s3;e.target.classList.toggle('on',s3);ap()}};
document.getElementById('play').onclick=()=>document.querySelectorAll('.c').forEach(c=>{{if(c.style.display!='none')c.querySelectorAll('video').forEach(v=>v.play())}});
document.querySelectorAll('video').forEach(v=>{{v.onmouseenter=()=>v.play();v.onmouseleave=()=>v.pause();v.onclick=()=>{{v.muted=!v.muted;v.play()}}}});ap();
</script></html>''')
print(out, len(cards), "técnicas,", sum(1 for c in cards if "<video" in c), "con clip")

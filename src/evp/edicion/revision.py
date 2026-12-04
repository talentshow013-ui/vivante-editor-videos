"""Página local de revisión de cortes y aplicación de decisiones (research R208, FR-211 a FR-215).

La página es UN archivo estático (`revision/eNNNN/index.html`) que se abre con file://. No hay servidor
(la guardia de red prohíbe `bind`) ni red: la política de contenido solo permite su propio script y estilo
(por hash) y medios locales. El texto de la transcripción entra al DOM con `textContent`. Las decisiones
se exportan a un JSON sin texto que se aplica con `evp revision aplicar` (todo o nada, origen usuario).
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import subprocess
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError

from evp import edicion
from evp import linea_tiempo as lt_ops
from evp.errores import ErrorValidacion
from evp.linea_tiempo import versiones
from evp.modelo_base import Modelo
from evp.proyecto import almacen
from evp.proyecto import proyecto as proy
from evp.seguridad.registro import Registro

MAX_BYTES = 1_000_000
OPEN_BIN = "/usr/bin/open"


class Decision(Modelo):
    corte: str = Field(pattern=r"^c[0-9]{4}$")
    estado: Literal["aprobado", "rechazado"]


class Decisiones(Modelo):
    tipo: Literal["evp_decisiones_revision"]
    version: Literal[1]
    proyecto: str = Field(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*/[a-z0-9]+(-[a-z0-9]+)*$")
    propuesta_id: str = Field(pattern=r"^e[0-9]{4}$")
    huella_propuesta: str = Field(pattern=r"^[a-f0-9]{64}$")
    decisiones: list[Decision] = Field(max_length=5000)


ESTILO = """
:root{--fondo:#111214;--panel:#1a1c1f;--linea:#2a2d31;--texto:#e8e6e1;--suave:#9a978f;--queda:#3f8f5a;
--quita:#b3483d;--pendiente:#c8963a;--rechazado:#4a4d52;--acento:#d9d4c7}
*{box-sizing:border-box}html,body{margin:0;background:var(--fondo);color:var(--texto);
font:14px/1.45 "Inter","Helvetica Neue",Arial,sans-serif}
header{padding:16px 24px;border-bottom:1px solid var(--linea);display:flex;gap:24px;align-items:baseline;flex-wrap:wrap}
h1{font-size:16px;font-weight:600;margin:0;letter-spacing:.01em}.dato{color:var(--suave)}
main{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;padding:16px 24px}
section{background:var(--panel);border:1px solid var(--linea);border-radius:6px;padding:12px}
h2{font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:.08em;color:var(--suave);margin:0 0 8px}
video{width:100%;background:#000;border-radius:4px;display:block}
.barra{position:relative;height:18px;background:var(--queda);border-radius:3px;margin:10px 0 4px;cursor:pointer}
.tramo{position:absolute;top:0;bottom:0}.tramo.aprobado{background:var(--quita)}
.tramo.pendiente{background:var(--pendiente)}.tramo.rechazado{background:repeating-linear-gradient(
45deg,var(--rechazado) 0 4px,transparent 4px 8px)}.cabezal{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--acento)}
.controles{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
button{background:#23262a;color:var(--texto);border:1px solid var(--linea);border-radius:4px;padding:6px 10px;
font:inherit;cursor:pointer}button:hover{border-color:var(--suave)}button.si{border-color:var(--queda)}
button.no{border-color:var(--quita)}label{color:var(--suave);display:flex;gap:6px;align-items:center}
#lista{grid-column:1/-1}table{width:100%;border-collapse:collapse}td,th{padding:6px 8px;border-bottom:1px solid var(--linea);
text-align:left;vertical-align:top}th{color:var(--suave);font-weight:500;font-size:12px}tr.activa{background:#202328}
td.ctx{color:var(--suave)}td.ctx b{color:var(--texto);font-weight:600}.estado{font-size:12px;padding:2px 6px;border-radius:3px}
.estado.aprobado{background:var(--quita)}.estado.pendiente{background:var(--pendiente);color:#111}
.estado.rechazado{background:var(--rechazado)}footer{padding:8px 24px 24px;color:var(--suave)}
@media (max-width:900px){main{grid-template-columns:1fr}}
"""

SCRIPT = r"""
(function(){
"use strict";
var D=JSON.parse(document.getElementById("datos").textContent);
var estado={};D.cortes.forEach(function(c){estado[c.id]=c.estado==="candidato"?"pendiente":c.estado;});
var clipActual=D.clips.length?D.clips[0].id:null;
var orig=document.getElementById("original"),edit=document.getElementById("editado");
var virtual=document.getElementById("virtual");
function el(t,cls,txt){var e=document.createElement(t);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e;}
function clip(id){for(var i=0;i<D.clips.length;i++)if(D.clips[i].id===id)return D.clips[i];return null;}
function cargarClip(id,t){var c=clip(id);if(!c)return;clipActual=id;if(orig.getAttribute("src")!==c.src){orig.setAttribute("src",c.src);}
 orig.addEventListener("loadedmetadata",function f(){orig.removeEventListener("loadedmetadata",f);orig.currentTime=t||c.entrada;},{once:true});
 if(orig.readyState>0)orig.currentTime=t||c.entrada;pintarBarra();}
function cortesDe(id){return D.cortes.filter(function(c){return c.clip===id;});}
function pintarBarra(){var b=document.getElementById("barra");b.textContent="";var c=clip(clipActual);if(!c)return;
 var dur=c.salida-c.entrada;cortesDe(clipActual).forEach(function(k){var t=el("div","tramo "+estado[k.id]);
 t.style.left=(100*(k.ini-c.entrada)/dur)+"%";t.style.width=Math.max(0.3,100*(k.fin-k.ini)/dur)+"%";t.title=k.id;b.appendChild(t);});
 var cab=el("div","cabezal");cab.id="cabezal";b.appendChild(cab);}
function saltarA(k){cargarClip(k.clip,Math.max(clip(k.clip).entrada,k.ini-0.5));
 if(edit&&D.editado&&k.edit_ini!==null){edit.currentTime=Math.max(0,k.edit_ini-0.5);}
 document.querySelectorAll("tr.activa").forEach(function(r){r.classList.remove("activa");});
 var fila=document.getElementById("f-"+k.id);if(fila)fila.classList.add("activa");}
function decidir(id,e){estado[id]=e;var s=document.getElementById("s-"+id);s.className="estado "+e;s.textContent=e;pintarBarra();resumen();}
function resumen(){var n={aprobado:0,rechazado:0,pendiente:0};Object.keys(estado).forEach(function(k){n[estado[k]]++;});
 document.getElementById("resumen").textContent=n.aprobado+" aprobados · "+n.rechazado+" rechazados · "+n.pendiente+" pendientes";}
function tabla(){var cuerpo=document.getElementById("filas");D.cortes.forEach(function(k){var tr=el("tr");tr.id="f-"+k.id;
 tr.appendChild(el("td","",k.id));var st=el("span","estado "+estado[k.id],estado[k.id]);st.id="s-"+k.id;var td=el("td");td.appendChild(st);tr.appendChild(td);
 tr.appendChild(el("td","",k.categoria));tr.appendChild(el("td","",k.confianza.toFixed(2)));
 var ctx=el("td","ctx");ctx.appendChild(document.createTextNode(k.antes+" "));ctx.appendChild(el("b","","["+(k.dentro||"···")+"]"));
 ctx.appendChild(document.createTextNode(" "+k.despues));tr.appendChild(ctx);tr.appendChild(el("td","",k.motivo));
 var acc=el("td");var si=el("button","si","Aprobar");si.addEventListener("click",function(ev){ev.stopPropagation();decidir(k.id,"aprobado");});
 var no=el("button","no","Rechazar");no.addEventListener("click",function(ev){ev.stopPropagation();decidir(k.id,"rechazado");});
 acc.appendChild(si);acc.appendChild(no);tr.appendChild(acc);tr.addEventListener("click",function(){saltarA(k);});cuerpo.appendChild(tr);});}
function tick(){if(clipActual){var c=clip(clipActual),t=orig.currentTime;var cab=document.getElementById("cabezal");
 if(cab)cab.style.left=(100*(t-c.entrada)/(c.salida-c.entrada))+"%";
 if(virtual.checked&&!orig.paused){var ks=cortesDe(clipActual);for(var i=0;i<ks.length;i++){var k=ks[i];
  if(estado[k.id]!=="rechazado"&&t>=k.ini&&t<k.fin-0.01){orig.currentTime=k.fin;break;}}
  if(t>=c.salida-0.02){var idx=D.clips.indexOf(c);if(idx+1<D.clips.length){cargarClip(D.clips[idx+1].id);orig.play();}}}}
 requestAnimationFrame(tick);}
document.getElementById("barra").addEventListener("click",function(ev){var c=clip(clipActual);var r=this.getBoundingClientRect();
 orig.currentTime=c.entrada+(ev.clientX-r.left)/r.width*(c.salida-c.entrada);});
document.getElementById("todos").addEventListener("click",function(){D.cortes.forEach(function(k){if(estado[k.id]==="pendiente")decidir(k.id,"aprobado");});});
document.getElementById("seguros").addEventListener("click",function(){D.cortes.forEach(function(k){if(estado[k.id]==="pendiente"&&k.confianza>=0.8)decidir(k.id,"aprobado");});});
document.getElementById("exportar").addEventListener("click",function(){
 var dec=Object.keys(estado).filter(function(k){return estado[k]!=="pendiente";}).sort().map(function(k){return {corte:k,estado:estado[k]};});
 var datos={tipo:"evp_decisiones_revision",version:1,proyecto:D.proyecto,propuesta_id:D.propuesta_id,huella_propuesta:D.huella,decisiones:dec};
 var blob=new Blob([JSON.stringify(datos,null,1)],{type:"application/json"});var a=document.createElement("a");
 a.href=URL.createObjectURL(blob);a.download="decisiones-"+D.propuesta_id+".json";document.body.appendChild(a);a.click();
 setTimeout(function(){URL.revokeObjectURL(a.href);a.remove();},1000);
 document.getElementById("exportado").textContent="Decisiones exportadas ("+dec.length+"). Dile al agente: «aplica decisiones-"+D.propuesta_id+".json».";});
document.addEventListener("keydown",function(ev){if(ev.target.tagName==="INPUT")return;if(ev.code==="Space"){ev.preventDefault();orig.paused?orig.play():orig.pause();}});
var sel=document.getElementById("clips");D.clips.forEach(function(c,i){var o=el("option","","Clip "+(i+1));o.value=c.id;sel.appendChild(o);});
sel.addEventListener("change",function(){cargarClip(sel.value);});
tabla();resumen();if(clipActual)cargarClip(clipActual);requestAnimationFrame(tick);
})();
"""


def _hash_csp(texto: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(texto.encode("utf-8")).digest()).decode("ascii") + "'"


def _json_seguro(datos: dict) -> str:
    return (json.dumps(datos, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e")
            .replace("&", "\\u0026").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029"))


def _escapar(texto: str) -> str:
    return (texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def construir_pagina(datos: dict) -> str:
    csp = ("default-src 'none'; script-src " + _hash_csp(SCRIPT) + "; style-src " + _hash_csp(ESTILO)
           + "; media-src file: 'self'; img-src 'self' data:; base-uri 'none'; form-action 'none'; frame-ancestors 'none'")
    editado = (f'<video id="editado" controls preload="metadata" src="{_escapar(datos["editado"])}"></video>'
               if datos.get("editado") else '<p class="dato">Sin render de la propuesta (se creó con --sin-render).</p>')
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="no-referrer"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Revisión {_escapar(datos["propuesta_id"])}</title><style>{ESTILO}</style></head>
<body>
<header><h1>Revisión de cortes · propuesta {_escapar(datos["propuesta_id"])}</h1>
<span class="dato">Estilo {_escapar(datos["estilo"])}</span><span class="dato" id="resumen"></span></header>
<main>
<section><h2>Original</h2><video id="original" controls preload="metadata"></video>
<div class="barra" id="barra"></div>
<div class="controles"><select id="clips"></select>
<label><input type="checkbox" id="virtual" checked> Saltar lo cortado (previsualización)</label></div></section>
<section><h2>Editado (render de la propuesta)</h2>{editado}</section>
<section id="lista"><h2>Cortes</h2>
<div class="controles"><button id="todos" class="si">Aprobar todos los pendientes</button>
<button id="seguros">Aprobar los de confianza ≥ 0,80</button><button id="exportar">Exportar decisiones</button>
<span class="dato" id="exportado"></span></div>
<table><thead><tr><th>Corte</th><th>Estado</th><th>Tipo</th><th>Conf.</th><th>Contexto</th><th>Motivo</th><th></th></tr></thead>
<tbody id="filas"></tbody></table></section>
</main>
<footer>Archivo local sin conexión a internet. Clic en un corte: salta 0,5 s antes. Espacio: reproducir o pausar.
Rojo = se quita · ámbar = pendiente · rayado = rechazado · verde = queda.</footer>
<script id="datos" type="application/json">{_json_seguro(datos)}</script>
<script>{SCRIPT}</script>
</body></html>
"""


def _datos(ref: str, pid: str, render: dict | None) -> dict:
    prop = edicion.cargar_propuesta(ref, pid)
    lt = versiones.actual(ref)
    carpeta = proy.carpeta(ref) / "revision" / prop["id"]
    p = proy.cargar(ref)
    medios = {m.id: m for m in p.medios}
    clips = []
    for c in sorted(lt.pista_video().clips, key=lambda x: x.orden):
        m = medios[c.medio_id]
        nombre = m.derivados.get("proxy") or m.derivados.get("copia_trabajo")
        destino = proy.carpeta(ref) / "ingesta" / m.id / nombre if nombre else Path(m.ruta_origen)
        clips.append({"id": c.id, "medio_id": c.medio_id, "src": os.path.relpath(destino, carpeta),
                      "entrada": c.entrada_s, "salida": c.salida_s})
    filas = edicion.mostrar(ref, prop["id"])["cortes"]
    _, palabras = lt_ops._contexto(ref)
    from evp.render.ejecutar import construir_montaje

    try:
        mt, _, _ = construir_montaje(ref, lt, ("aprobado", "candidato"))
    except ErrorValidacion:
        mt = None
    cortes = []
    clip_de = {c.id: c for c in lt.cortes}
    for f in filas:
        k = clip_de[f["corte"]]
        clip = lt.clip(k.clip_id)
        ws = palabras.get(clip.medio_id, [])
        antes = " ".join(w["texto"] for w in ws if w["fin_s"] <= k.inicio_ajustado_s + 1e-6)[-80:]
        dentro = " ".join(w["texto"] for w in ws
                          if k.inicio_audio_s - 1e-6 <= w["inicio_s"] and w["fin_s"] <= k.fin_audio_s + 1e-6)
        despues = " ".join(w["texto"] for w in ws if w["inicio_s"] >= k.fin_ajustado_s - 1e-6)[:80]
        edit_ini = mt.programa_de(clip.medio_id, max(clip.entrada_s, k.inicio_ajustado_s - 1 / float(mt.fps))) \
            if mt else None
        cortes.append({"id": k.id, "clip": k.clip_id, "ini": k.inicio_ajustado_s, "fin": k.fin_ajustado_s,
                       "estado": k.estado, "categoria": k.motivo.categoria, "motivo": k.motivo.texto,
                       "confianza": k.confianza, "antes": antes, "dentro": dentro[:120], "despues": despues,
                       "split": k.split_s, "edit_ini": edit_ini})
    editado = None
    if render and render.get("ruta"):
        editado = os.path.relpath(render["ruta"], carpeta)
    return {"proyecto": ref, "propuesta_id": prop["id"], "huella": prop["huella"], "estilo": prop["estilo"],
            "clips": clips, "editado": editado, "cortes": cortes}


def crear(ref: str, pid: str | None = None, sin_render: bool = False) -> dict:
    prop = edicion.cargar_propuesta(ref, pid)
    render = None
    if not sin_render:
        from evp.render.ejecutar import render as renderizar

        render = renderizar(ref, "previsualizacion", estados=("aprobado", "candidato"), proposito="revision")
    datos = _datos(ref, prop["id"], render)
    carpeta = proy.carpeta(ref) / "revision" / prop["id"]
    ruta = carpeta / "index.html"
    with almacen.bloqueo(ruta):
        almacen.escribir_bytes_atomico(ruta, construir_pagina(datos).encode("utf-8"))
    Registro(proy.carpeta(ref) / "logs" / "evp.jsonl").evento("revision_creada", cantidad=len(datos["cortes"]))
    return {"pagina": str(ruta), "propuesta_id": prop["id"], "render_id": render["id"] if render else None,
            "resumen_es": f"🖥️ Página de revisión lista (archivo local, sin internet): {ruta}\n"
                          "   Ábrela con `evp revision abrir`, decide y pulsa «Exportar decisiones»."}


def abrir(ref: str, pid: str | None = None) -> dict:
    prop = edicion.cargar_propuesta(ref, pid)
    ruta = proy.carpeta(ref) / "revision" / prop["id"] / "index.html"
    if not ruta.exists():
        raise ErrorValidacion("SIN_PAGINA", "Primero crea la página (`evp revision crear`).")
    subprocess.run([OPEN_BIN, str(ruta)], check=False, timeout=30)
    return {"pagina": str(ruta), "resumen_es": "🖥️ Página abierta en el navegador (archivo local)."}


def leer_decisiones(archivo: Path) -> Decisiones:
    archivo = Path(archivo).expanduser()
    if not archivo.is_file() or archivo.is_symlink():
        raise ErrorValidacion("DECISIONES_INVALIDAS", "No encuentro el archivo de decisiones (o es un enlace).")
    if archivo.stat().st_size > MAX_BYTES:
        raise ErrorValidacion("DECISIONES_INVALIDAS", "El archivo de decisiones es demasiado grande (máx. 1 MB).")
    try:
        return Decisiones.model_validate(json.loads(archivo.read_text(encoding="utf-8")))
    except (ValueError, ValidationError) as e:
        raise ErrorValidacion("DECISIONES_INVALIDAS", "El archivo de decisiones no tiene el formato de la página "
                                                      "de revisión (o fue alterado).") from e


def aplicar(ref: str, archivo: Path) -> dict:
    d = leer_decisiones(archivo)
    if d.proyecto != ref:
        raise ErrorValidacion("DECISIONES_DE_OTRO_PROYECTO", "Estas decisiones son de otro proyecto.")
    vigente = edicion.cargar_propuesta(ref)
    if d.propuesta_id != vigente["id"]:
        raise ErrorValidacion("PROPUESTA_NO_VIGENTE",
                              f"Estas decisiones son de la propuesta {d.propuesta_id}, pero la vigente es "
                              f"{vigente['id']}. Vuelve a revisar la página nueva.")
    prop = edicion.cargar_propuesta(ref, d.propuesta_id)
    if d.huella_propuesta != prop["huella"] or edicion.huella_propuesta(prop) != prop["huella"]:
        raise ErrorValidacion("HUELLA_NO_COINCIDE", "La huella de la propuesta no coincide: no se aplica nada.")
    cortes = [x.corte for x in d.decisiones]
    if len(set(cortes)) != len(cortes):
        raise ErrorValidacion("DECISIONES_INVALIDAS", "Hay cortes repetidos en las decisiones.")
    if not cortes:
        raise ErrorValidacion("DECISIONES_VACIAS", "El archivo no trae ninguna decisión.")
    r = edicion.aplicar_decisiones(ref, d.propuesta_id, {x.corte: x.estado for x in d.decisiones})
    return {**r, "resumen_es": f"✅ Decisiones del usuario aplicadas: {len(r['aprobados'])} aprobado(s), "
                               f"{len(r['rechazados'])} rechazado(s) (v{r['version']})."}


# --- CLI ---------------------------------------------------------------------------------------
def cli_crear(args) -> dict:
    return crear(args.proyecto, args.propuesta, args.sin_render)


def cli_abrir(args) -> dict:
    return abrir(args.proyecto, args.propuesta)


def cli_aplicar(args) -> dict:
    return aplicar(args.proyecto, Path(args.archivo))

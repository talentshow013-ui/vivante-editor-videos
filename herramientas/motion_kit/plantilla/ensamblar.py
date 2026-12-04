"""Arma comp/cuerpo.html = motor base del KIT + componentes del KIT + piezas/ de ESTE video.
piezas/: esc.js (ESC, RECT, escena, TR, YC, BH) · fr.js (FR) · ui.html · pintar.js (escenas) · extra.js (opcional: componentes propios del video)."""
import json
from pathlib import Path
B = Path(__file__).resolve().parent; P = B / "piezas"; K = Path.home() / "EditorVideosPro/herramientas/motion_kit"; CONF = json.loads((B / "proyecto.json").read_text())
# lección 16-nov: un // metido en medio de una línea se tragó el código de después (3.ª vez: prep.py, mapaCol, mapa3D) → se revisa ANTES de ensamblar
import re as _re
_PAT, _COD = _re.compile(r"(?<![:\"'])//(.*)$"), _re.compile(r";\s*(fctx|bctx|g|const|let|if|return|for)\b|\)\s*;\s*\w+\(|\}\s*\)\s*;|\.forEach\(|=>\s*\w+\(|\w+\((fctx|g)\s*,")   # V8 (30-nov): un comentario se tragó «[…].forEach(c => destelloDoble(fctx, …))» y el flash de ella desapareció en la V7
_malos = [f"{f.name}:{n}" for f in sorted(P.glob("*.js")) for n, l in enumerate(f.read_text().splitlines(), 1) if (m := _PAT.search(l)) and _COD.search(m.group(1))]
assert not _malos, f"comentario // que se traga código en {_malos}: pásalo al final de la línea o usa /* … */"
# lección 20-nov (VIDEO 8 v1 rechazado: «¿piensas que estamos en Hawái?»): Iteria es una empresa de TECNOLOGÍA → nada de fondos de materia
# «estilo de vida» (lino con palma, madera, boiserie, corcho). Fondos: oscuro tecnológico (cosmos + B-roll de red neuronal) o fondoClaro (blanco + cuadrícula)
if B.name.startswith("iteria"):
    _vida = [f"{f.name}:{n}" for f in (P / "pintar.js", P / "extra.js") if f.exists() for n, l in enumerate(f.read_text().splitlines(), 1)
             if _re.search(r"\b(imLino|imMesa|imBoiserie|imCorcho)\b|tela_lino|mesa_madera|boiserie|corcho", l.split("//")[0])]
    assert not _vida, f"fondo «estilo de vida» en un video de Iteria (empresa de tecnología): {_vida} → usa oscuro tecnológico o fondoClaro"
# 30-nov noche (Juan: «otra vez volvimos a lo mismo… ya me cansé»): un video de la constructora se arma con el SISTEMA DE LA V8 o no se arma.
# 1) colores: letra BLANCA + rojo #F70C43 (nada de #E84D68/#272758 ni texto índigo/azul) · 2) TODA palabra que ella dice está en pantalla (grande o subtítulo): línea «// COBERTURA» · 3) subtítulo subFijo blanco
if (P / "pintar.js").exists():   # TODOS los clientes · 2-dic (abogado v2): «ya se ve como mucho, como si se estuviera escribiendo» → subtítulos PALABRA POR PALABRA (lxPalabras); letra a letra (teclea) máx. 1 momento
    import re as _re2
    _tc = len(_re2.findall(r'ent:\s*"teclea"|vvTeclea\(|lxBuscador\(', (P / "pintar.js").read_text()))
    _lim = 4 if B.name.startswith("inv-") else 1   # la agencia de detectives «caza infieles»: su v1 APROBADA («así como está me gusta», 2-dic) trae 4 (pregunta, buscador, «para saber dónde está su cónyuge», «evite que le sigan diciendo») → manda el video aprobado
    assert _tc <= _lim, f"{_tc} momentos escritos letra a letra (teclea): Juan: «se ve como si se estuviera escribiendo» → subtítulos palabra por palabra con lxPalabras ({_lim} momento(s) de teclea como máximo)"
if B.name.startswith("abogado") and (P / "pintar.js").exists():   # ABOGADO 2-dic (v3 rechazada: «se ve mucho texto, córtalo… detrás de la persona va saliendo… ¿dónde están las skills aprendidas?»)
    import re as _re3
    _pg = (P / "pintar.js").read_text(); _xg = (P / "extra.js").read_text() if (P / "extra.js").exists() else ""
    assert "function oro3D(" in _xg and _re3.search(r"\boro(?:3D|G)\(", _pg), "abogado: el sistema APROBADO es el del C1060 (oro3D detrás de él + 1–3 palabras al pecho): cópialo de biblioteca/abogado-c1060 ANTES de diseñar (motion-pro §1)"
    assert "lxLado(" in _pg and _re3.search(r"\b(?:imagenFull|sala3D|fotoPantalla)\(", _pg), "abogado v5 (Juan: «le quitaste lo de los cuadritos… quitas algo y vuelves a otro… tienes que UNIR TODO»): van JUNTOS los cuadritos al lado de su cara (lxLado), las palabras gigantes detrás y las imágenes a pantalla completa"
    for _blk in _re3.findall(r"lxPalabras\(fctx, t, \{.*?palabras: \[(.*?)\]\}\)|PW\(\{.*?palabras: \[(.*?)\]\}\)", _pg, _re3.S):
        _txt = _blk[0] or _blk[1]; _lin = 1 + _txt.count("salto: true")
        assert _lin <= 3, f"abogado: un bloque de texto con {_lin} líneas (Juan: «se ve mucho texto, córtalo») → máximo 3 líneas (cuadrito al lado); lo demás, palabra gigante detrás de él o imagen: {_txt[:80]}"
    _xa = _xg[_xg.find("function oro3D("):] if "function oro3D(" in _xg else ""   # las piezas del abogado (C1060 y las suyas) van al final de extra.js
    _sl = _re3.findall(r"""(?:px |["'`])SL[A-Z]{1,3}\b""", _pg + _xa)
    assert not _sl and '"SFM"' in _pg, f"abogado v6 (Juan: «¿tú estás utilizando el tipo de letra del abogado? Porque no»): su texto blanco es SF Pro MEDIUM (\"SFM\", −3,5 %) como el C1060, nunca el SF Pro Bold de la constructora (SLB/SLM…): {_sl[:5]}"
if B.name.startswith("vivante") and (P / "pintar.js").exists():   # Vivante 1-dic (Juan sobre la v1: «se ve muy suave… no veo zoom… menos −1… ¿aplicaste todo lo aprendido de subtítulos?»)
    _pv, _ev = (P / "pintar.js").read_text(), (P / "esc.js").read_text()
    assert "window.TRACK = -0.045" in _ev, "Vivante: palabras grandes en SF Pro con −4,5 % (window.TRACK = -0.045 en esc.js)"
    assert "zoomGlow(" in _ev and "patadaGlow(" in _ev, "Vivante: la cámara necesita alejamientos (zoomGlow) y patadas (patadaGlow) — «no veo zoom, acercamientos, alejamientos»"
    _ent = set(_re.findall(r'entrada:\s*"(\w+)"', _pv)) | ({"parGlow"} if "parGlow(" in _pv else set()) | ({"evelyn"} if "vvFrase(" in _pv else set()) | ({"teclea"} if "vvTeclea(" in _pv else set())
    assert len(_ent) >= 5, f"Vivante: solo {len(_ent)} entradas distintas {sorted(_ent)} → alterna el arsenal (estelas, tren, cae, sube, barrido, puerta, ola, par Glow, blur-in de la Dra.)"
    # 4-dic (Juan sobre DuoAge v1: «los errores que corregimos en la constructora… mucho espacio en las letras»): columnas y bloques = PILA PEGADA (vvPila), nunca y a mano
    _amano = [n for n, l in enumerate(_pv.splitlines(), 1) if _re.search(r"\.\.\.(?:DER|IZQ)\b[^;]*\by:\s*\d", l.split("//")[0])]
    assert "vvPila(" in _pv and not _amano, f"Vivante: columna con y a mano en pintar.js:{_amano} → arma el bloque con vvPila (pila pegada: cada línea monta sobre la anterior, sin aire)"
if B.name.startswith("sl-") and (P / "pintar.js").exists():
    _pj = (P / "pintar.js").read_text()
    _malos = sorted({m.upper() for m in _re.findall(r"#(?:E84D68|272758)\b", _pj, _re.I)})
    assert not _malos, f"SL: colores que Juan rechazó {_malos} → usa los de la V8 (blanco + #F70C43)"
    assert not _re.search(r'estiloA?:\s*"(?:indigo|finoI)"', _pj), "SL: texto en índigo (estilo «indigo»/«finoI») → letra BLANCA como la V8"
    assert not _re.search(r"col:\s*(?:INDIGO|GLM|MARINO)\b", _pj), "SL: texto azul/índigo → letra BLANCA como la V8"
    _m = _re.search(r"// COBERTURA subs=([\d,\-]+) grandes=([\d,\-]+)", _pj); assert _m, "SL: falta la línea «// COBERTURA subs=… grandes=…» (cada palabra que dice: grande o subtítulo)"
    _cub = set()
    for _parte in (_m.group(1) + "," + _m.group(2)).split(","):
        _a, _, _b = _parte.partition("-"); _cub.update(range(int(_a), int(_b or _a) + 1))
    _n = len(json.loads((B / "palabras_prog.json").read_text())); _falta = sorted(set(range(_n)) - _cub)
    assert not _falta, f"SL: palabras que ella dice SIN estar en pantalla (ni grandes ni subtítulo): {_falta}"
    assert "subFijo(" in _pj and not _re.search(r"subFijo\([^;]*col:", _pj), "SL: el subtítulo es el subFijo BLANCO de la V8 (sin col)"
    # 30-nov noche (Juan: «son los efectos: cómo salen y aparecen los subtítulos… revisa la skill de 70 mil»): REGLA «Text motion» de Glow → todo texto LLEGA y SE VA con viaje y estela;
    # prohibido aparecer en el sitio (pop-up) o irse con un fundido. En la v5 había 9 fundidos y 4 pop-ups.
    _quietos = sorted(set(_re.findall(r'(?:entrada|salida): "(enfoqueSitio|enfoqueCorto|kicker|fundido|persiana|dgp3Fundido|desenfoque|seco)"', _pj)))
    assert not _quietos, f"SL: textos que aparecen o se funden EN EL SITIO {_quietos} → entrada/salida con viaje (tren, barrido, estela, par que vuela, golpe, tijera, tajadas…)"
    # hueco que encontró la revisión de la fusión de skills: `bloqueEscalera` trae por defecto entradas QUIETAS (kicker, enfoqueSitio, enfoqueCorto) → cada bloque debe decir su entrada con viaje
    for _nom in ("grande", "kicker", "comp"):
        _sin = [m.group(0)[:60] for m in _re.finditer(_nom + r": \{[^{}]*\}", _pj) if "entrada:" not in m.group(0)]
        assert not _sin, f"SL: `{_nom}` de un bloqueEscalera sin `entrada:` (por defecto aparece en el sitio): {_sin[:3]}"
    # hueco que encontró la revisión (30-nov): `animaTexto` sin `entrada` usa `enfoque` (aparece en el sitio) y con `t1` pero sin `salida` usa `desenfoque` (se funde en el sitio)
    _k = 0
    while True:
        _k = _pj.find("animaTexto(fctx, t, {", _k)
        if _k < 0: break
        _a = _pj.index("{", _k); _n = 0; _b = _a
        while True:
            _n += (_pj[_b] == "{") - (_pj[_b] == "}"); _b += 1
            if _n == 0: break
        _blo = _pj[_a:_b]; _k = _b
        assert "entrada:" in _blo, f"SL: animaTexto sin `entrada:` (por defecto aparece en el sitio): {_blo[:70]}"
        assert "t1:" not in _blo or "salida:" in _blo, f"SL: animaTexto con `t1` y sin `salida:` (por defecto se funde en el sitio): {_blo[:70]}"
s = (K / "motor_base.html").read_text()
def cambia(a, b, nuevo):
    global s; i = s.index(a); j = s.index(b, i); s = s[:i] + nuevo + s[j:]
cambia("const BH = [", "// ================= MOTOR =================", "")   # BH del motor sale antes: el de este video vive en esc.js
cambia("function YC(E) {", "const frases = [];", "")   # el YC del motor sale primero: el de este video vive en esc.js
cambia('<div class="capa" id="ui"', '<div class="capa" style="pointer-events:none;z-index:9">', (P / "ui.html").read_text())
cambia("// ================= ESCENAS =================", "// ================= SUBTÍTULOS =================", (P / "esc.js").read_text())
cambia("const FR = [", "const ARREGLO = {};", (P / "fr.js").read_text())
imgs = sorted(p.stem for p in (B / "comp/img").glob("*.jpg"))   # imágenes B/N de fondo disponibles (las pone imgs.py)
i = s.index("const IMGS = ["); j = s.index("\n", i); s = s[:i] + f"const IMGS = {json.dumps(imgs)};" + s[j:]
extra = (P / "extra.js").read_text() if (P / "extra.js").exists() else ""
cambia("let filasInd, filasOfi, filasAg;", "// ================= EFECTOS =================", (K / "componentes/notificaciones_capas.js").read_text() + "\n" + (K / "componentes/recetas_pinterest.js").read_text() + "\n" + (K / "componentes/recetas_113.js").read_text() + "\n" + (K / "componentes/recetas_140.js").read_text() + "\n" + (K / "componentes/recetas_constructora.js").read_text() + "\n" + (K / "componentes/animaciones.js").read_text() + "\n" + (K / "componentes/recetas_nov29.js").read_text() + "\n" + (K / "componentes/recetas_camara.js").read_text() + "\n" + ((K / "componentes/recetas_vivante.js").read_text() if (K / "componentes/recetas_vivante.js").exists() else "") + "\n" + ((K / "componentes/recetas_lujo.js").read_text() if (K / "componentes/recetas_lujo.js").exists() else "") + "\n" + "\n".join(f.read_text() for f in sorted((K / "componentes/biblioteca").glob("*.js"))) + extra + "\n")   # recetas Pinterest 2026-11-11 (06 §10) + recetas de las 113 referencias 2026-11-20 (07) + estudio total de las 140 refs 2026-11-27 (skill motion-creativo) + motor de animaciones de texto 2026-11-28 (animaciones.js)
cambia("// ================= LÍNEA DE TIEMPO", "// ================= PERSONA =================", "")   # la línea de tiempo NLE vive en iteria-v08 (copiar si se usa)
s = s.replace("  // sacudida de cámara en el «boom»\n", "")
i = s.index("  { const db = t - T(12); document.body.style.transform"); j = s.index("\n", i); s = s[:i] + s[j + 1:]
# subtítulos: el anterior se va ANTES de que entre el siguiente (nunca uno encima del otro)
s = s.replace("Math.min(frases[i + 1].a, f.palabras[f.palabras.length - 1].t + 2.4)", "Math.max(f.palabras[f.palabras.length - 1].t + 0.12, Math.min(frases[i + 1].a - 0.14, f.palabras[f.palabras.length - 1].t + 2.4))")
s = s.replace("t < f.b + 0.22;", "t < f.b + 0.13;").replace("const sal = cl((t - f.b) / 0.22);", "const sal = cl((t - f.b) / 0.13);")
s = s.replace("function pintar(t) {", (K / "componentes/telefono.js").read_text() + "\n" + (K / "componentes/split.js").read_text() + "\nfunction pintar(t) {", 1)
cambia("  // 1 · línea de tiempo", "  // cierre con logo", (P / "pintar.js").read_text())
s = s.replace("    if (tok !== turno) return; const G = dibujarPers(t, n, iv, im);", "    if (tok !== turno) return; const G = dibujarPers(t, n, iv, im); if (E.linea && G && G.full) splitIA(t, G);", 1)
s = s.replace("Editamos con IA. Con alma de editor.", CONF.get("cierre", "Agentes que se sienten humanos."))
cambia("const MSG_U =", "const mfx = $(\"#movFx\")", "")
# 27-nov (VIDEO 12) → plantilla 28-nov: si esc.js define SUBS_PROPIOS (los subtítulos SELLADOS de Iteria viven en pintar.js), el motor NO vuelve a llamar pintarSubs(t) al final del cuadro y no los pisa
s = s.replace("  pintarSubs(t);\n  const fl = $(\"#flash\")", "  if (typeof SUBS_PROPIOS === \"undefined\") pintarSubs(t);\n  const fl = $(\"#flash\")", 1)
for falta in ["splitIA(t, G)", "function telefono(", "function pintarNotis(", "const YC" if "function YC" not in (P / "esc.js").read_text() else "function YC"]:
    assert falta in s, f"falta {falta} en el ensamblado"
# 27-nov (VIDEO 12 v1, Juan: «ese color menta de dónde lo sacaste, no es de nuestra empresa»): en Iteria SOLO la paleta exacta → falla si aparece un tono inventado
if B.name.startswith("iteria"):
    _malos_col = sorted({m.lower() for m in _re.findall(r"#(?:00a894|00796b|00b8a3|00c9b1|5fd3c6|7fe8dc)\b", s, _re.I)})
    assert not _malos_col, f"color fuera de la paleta de Iteria: {_malos_col} → usa #00E5CB, #7B5EA7, #0A0A1A, #000, blanco (rojo #FF2B3A solo alertas)"
(B / "comp/cuerpo.html").write_text(s); (B / "comp/motion.html").write_text((K / "cabeza.html").read_text() + s); print("motion.html listo ·", len(s), "bytes · imágenes:", imgs)

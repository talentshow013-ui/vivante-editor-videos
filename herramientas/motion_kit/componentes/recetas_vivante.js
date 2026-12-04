// ================= VIVANTE (1-dic-2026) · el sistema de la Dra. Evelyn Bello (Esencia Dental) con los colores de Vivante =================
// Fuente: motion_kit/biblioteca/estudio_vivante/BIBLIA_VIVANTE.md (18 refs medidas a 30 cps). Colores de Vivante: borgoña + blanco (+ crema y oro de su insignia).
// Juan (1-dic): «hazme algo como tipo la doctora que ya vimos, con los colores de Vivante» · «tarjeticas tipo iPhone, tipo bolitas, 1, 2, 3» · «me gustaba más como tipo la isla».
const VV = {bor: "#6C1627", borO: "#4A0D15", borC: "#93283A", crema: "#F7F0E8", oro: "#C9A45C", tinta: "#2B0A0F", blanco: "#FFFFFF"};
const VV_SOMBRA = {c: "rgba(0,0,0,.38)", blur: 16, dy: 3};          // blanco sobre B-roll
const VV_AURA = {c: "rgba(255,250,244,.85)", blur: 22, dy: 0};       // borgoña sobre pared/piel clara: aura CLARA, nunca halo oscuro (lección SL 30-nov)
function _vvFont(g, fam, fs, trk) { g.font = `${fs}px ${fam}`; g.letterSpacing = `${((trk ?? -0.02) * fs).toFixed(2)}px`; g.wordSpacing = "0px"; g.textBaseline = "alphabetic"; }
function _vvMide(txt, fam, fs, trk) { const [, m] = _glTmp("vvMide", 8, 8); _vvFont(m, fam, fs, trk); return m.measureText(txt).width; }
function _vvAtras(p, s = 1.4) { p = cl(p); return 1 + (s + 1) * Math.pow(p - 1, 3) + s * Math.pow(p - 1, 2); }   // easeOutBack (A §4.3: 1,4)
function _vvExpo(p) { p = cl(p); return p >= 1 ? 1 : 1 - Math.pow(2, -10 * p); }                                     // easeOutExpo (A §4.8)
// estado de un elemento «Evelyn»: NACE EN SU SITIO con desenfoque + opacidad en 4 c (DeNdE: α .30/.60/.85/1 · blur 10/6/2/0) y puede subir (DeCk: 25–40 px en 6–7 c).
// Salida: el mismo perfil al revés en 4 c (+ deriva hacia arriba si salSube). Devuelve null si no se ve.
function _vvEstado(t, t0, t1, o = {}) {
  const n = (t - t0) * 30; if (n < 0) return null;
  let a = n < 3 ? lerp(0.30, 1, n / 3) : 1, b = n < 3 ? lerp(10, 0, n / 3) * (o.blurK ?? 1) : 0, dy = o.sube ? o.sube * (1 - eo(n / 6.5)) : 0;
  if (t1 !== undefined && t1 !== null && t >= t1) { const m = (t - t1) * 30; if (m >= 4) return null; a *= lerp(1, 0.05, m / 4); b = Math.max(b, lerp(0, 12, m / 4)); dy -= (o.salSube ?? 0) * eo(m / 4); }
  return {a, b, dy};
}
function _vvTexto(g, txt, x, y, s, st) { if (!s) return; g.save(); g.globalAlpha = s.a; if (s.b > 0.3) g.filter = `blur(${s.b.toFixed(1)}px)`; _vvFont(g, st.fam, st.fs, st.trk);
  g.textAlign = st.alin || "left"; const sh = st.sombra; if (sh) { g.shadowColor = sh.c; g.shadowBlur = sh.blur; g.shadowOffsetY = sh.dy || 0; }
  g.fillStyle = st.col; g.fillText(txt, x, y + s.dy); g.restore(); }

// ---------- CAPA A · subtítulo base (A §1): bloques de ≤ 2 palabras / ≤ 12 caracteres, cortados por TIEMPO; cambian en seco con la voz ----------
// Variante acumulativa de Df3 (voz de la paciente): cada bloque entra con un blur-in corto de 3 c subiendo 12 px. L = [{txt, a, b, col?, y?}]
function vvSub(g, t, L, o = {}) { const B = L.find(b => t >= b.a && t < b.b); if (!B) return null;
  const n = (t - B.a) * 30, s = {a: n < 3 ? lerp(0.45, 1, n / 3) : 1, b: n < 3 ? lerp(6, 0, n / 3) : 0, dy: (o.sube ?? 12) * (1 - eo(n / 4))};
  _vvTexto(g, B.txt, o.x ?? 540, B.y ?? o.y ?? 1080, s, {fam: o.fam || "SFM", fs: o.fs || 60, trk: -0.02, alin: "center", col: B.col || o.col || VV.blanco, sombra: B.sombra ?? o.sombra});
  return B; }

// ---------- CAPA B + C · frase héroe palabra a palabra + palabra-promesa en serif itálica (A §1, DeNdE@0,30 · DeCk@15,47) ----------
// La frase se MAQUETA antes: cada palabra nace en su lugar final cuando ella la dice. lineas = [[{txt, t, fam, fs, col?, monta?, sube?}, …], …]
// o = {x, y (línea base de la 1.ª), alin, lh, lhMonta, t1 (salida), col, sombra, sube, salSube}
function vvFrase(g, t, o) {
  const todas = o.lineas.flat(); if (t < Math.min(...todas.map(w => w.t)) - 0.05 || (o.t1 != null && t > o.t1 + 0.2)) return null;
  let y = o.y; const L = [];
  o.lineas.forEach((ln, i) => {
    const fsMax = Math.max(...ln.map(w => w.fs));
    if (i > 0) y += fsMax * (ln.some(w => w.monta) ? (o.lhMonta ?? 0.84) : (o.lh ?? 0.94));
    const ws = ln.map(w => ({...w, fam: w.fam || "SFM", ancho: _vvMide(w.txt, w.fam || "SFM", w.fs, w.trk ?? (w.fam === "ISI" ? -0.03 : -0.02))}));
    const total = ws.reduce((s, w, k) => s + w.ancho + (k ? w.fs * 0.24 : 0), 0);
    let x = o.alin === "left" ? o.x : o.alin === "right" ? o.x - total : o.x - total / 2;
    ws.forEach((w, k) => { if (k) x += w.fs * 0.24; L.push({...w, x, y}); x += w.ancho; });
  });
  for (const w of L) _vvTexto(g, w.txt, w.x + (w.dx || 0), w.y + (w.dy || 0), _vvEstado(t, w.t - 1 / 30, o.t1, {sube: w.sube ?? o.sube ?? 0, salSube: o.salSube ?? 0}),
    {fam: w.fam, fs: w.fs, trk: w.trk ?? (w.fam === "ISI" ? -0.03 : -0.02), col: w.col || o.col || VV.blanco, sombra: w.sombra ?? o.sombra});
  return L; }

// ---------- PILA PEGADA (Juan 4-dic, Vivante DuoAge v1: «los errores que corregimos en la constructora… mucho espacio en las letras»; regla C16 del 30-nov) ----------
// Dice DÓNDE va cada línea de una columna o bloque para que MONTE sobre la anterior sin aire, medido con la TINTA real de cada letra:
// el tope de la línea nueva toca la base de la de arriba (pisa un 5 % del tamaño chico) y los palitos de abajo (p, q, y) se meten a medias.
// Las y a mano dejaban 35–70 px de aire entre líneas («como si se hubiera hecho de mala gana»).
// filas = [{txt, fam, fs, ancho, trk}] · o = {y, ancla (qué línea cae en y; 0 = la primera), solape (0,05)} → [{y (línea base), fs (lo que cabe en su ancho), a, d}]
function vvPila(filas, o = {}) { const ov = o.solape ?? 0.05; let prev = null;
  const R = filas.map(f => { const fam = f.fam || "SLB", trk = f.trk ?? (fam === "ISI" ? -0.03 : -0.045); let fs = f.fs;
    const w = _vvMide(f.txt, fam, fs, trk); if (f.ancho && w > f.ancho) fs = Math.floor(fs * f.ancho / w);
    const [, m] = _glTmp("vvPila", 8, 8); _vvFont(m, fam, fs, trk); const me = m.measureText(f.txt);
    const r = {fs, a: me.actualBoundingBoxAscent, d: me.actualBoundingBoxDescent, y: 0};
    if (prev) r.y = prev.y + prev.d * 0.5 + r.a - ov * Math.min(prev.fs, fs);
    prev = r; return r; });
  const dy = (o.y ?? 0) - R[o.ancla || 0].y; for (const r of R) r.y = Math.round(r.y + dy); return R; }

// ---------- palabra que se ESCRIBE letra a letra con fundido + desenfoque por letra (carrusel de la Dra. Evelyn, B §3.1: cada letra en 4 c) ----------
// o = {txt, x, y, fam, fs, col, trk, alin, t0, paso (s entre letras), t1, sube, sombra}. Devuelve el instante en que termina (para el tecleo de sonido).
function vvTeclea(g, t, o) {
  const paso = o.paso ?? 0.05, fin = o.t0 + paso * (o.txt.length - 1) + 0.1; if (t < o.t0 || (o.t1 != null && t > o.t1 + 0.2)) return fin;
  const trk = o.trk ?? -0.03, ancho = _vvMide(o.txt, o.fam, o.fs, trk); let x0 = o.alin === "center" ? o.x - ancho / 2 : o.alin === "right" ? o.x - ancho : o.x;
  for (let i = 0; i < o.txt.length; i++) { const ch = o.txt[i]; if (ch === " ") continue; const xi = x0 + _vvMide(o.txt.slice(0, i), o.fam, o.fs, trk);
    _vvTexto(g, ch, xi, o.y, _vvEstado(t, o.t0 + i * paso, o.t1, {sube: o.sube ?? 0, salSube: o.salSube ?? 0, blurK: 0.7}), {fam: o.fam, fs: o.fs, trk, col: o.col, sombra: o.sombra}); }
  return fin; }

// ---------- raya a mano que TACHA una palabra (se dibuja de izquierda a derecha en 6 c, con temblor de pulso) ----------
function vvTacha(g, t, o) { const n = (t - o.t0) * 30; if (n < 0 || (o.t1 != null && t > o.t1)) return; const q = eo(n / 6), sal = o.t1 != null ? cl((t - o.t1 + 0.13) * 30 / 4) : 0;
  g.save(); g.globalAlpha = 1 - sal; g.strokeStyle = o.col || VV.bor; g.lineWidth = o.ancho || 12; g.lineCap = "round"; g.beginPath();
  for (let k = 0; k <= 40 * q; k++) { const u = k / 40, x = lerp(o.x0, o.x1, u), y = lerp(o.y0, o.y1, u) + 5 * Math.sin(u * 9.4 + 0.7) * (1 - u * 0.4); k ? g.lineTo(x, y) : g.moveTo(x, y); }
  g.stroke(); g.restore(); }

// ---------- «📍 Barranquilla» (Juan 1-dic: siempre, arriba a la DERECHA): cápsula crema con pin borgoña; entra deslizándose desde la derecha (8 c) ----------
function vvPin(g, t, o = {}) { const n = (t - (o.t0 ?? 0.25)) * 30; if (n < 0) return; const e = _vvAtras(n / 8, 1.2), txt = o.txt || "Barranquilla";
  _vvFont(g, "SFM", 34, -0.01); const w = g.measureText(txt).width + 92, h = 64, x = (o.xd ?? 1032) - w + (1 - e) * (w + 80), y = o.y ?? 84;
  g.save(); g.globalAlpha = cl(n / 3) * (o.al ?? 1); g.shadowColor = "rgba(40,10,15,.22)"; g.shadowBlur = 18; g.shadowOffsetY = 4; g.fillStyle = "rgba(247,240,232,.94)"; g.beginPath(); g.roundRect(x, y, w, h, h / 2); g.fill();
  g.shadowColor = "transparent"; g.fillStyle = VV.bor; const px = x + 38, py = y + 30; g.beginPath(); g.arc(px, py - 4, 13, Math.PI * 0.82, Math.PI * 2.18); g.lineTo(px, py + 18); g.closePath(); g.fill();
  g.fillStyle = VV.crema; g.beginPath(); g.arc(px, py - 4, 5, 0, 2 * Math.PI); g.fill(); g.fillStyle = VV.bor; _vvFont(g, "SFM", 34, -0.01); g.fillText(txt, x + 62, y + 44); g.restore(); }

// ---------- BOLITAS 1-2-3 v2 (Juan 1-dic: la v1 «se ve muy IA»: tarjeta crema opaca + borde dorado + discos con degradé = plantilla) → copia LITERAL de la barra de la Dra. Evelyn
// (De2B@3,30–26,4, A §4.3): barra de VIDRIO de verdad (difumina lo que hay detrás, borde 1 px blanco), entra con fundido de 13 c sin moverse; bolitas de color PLANO (sin degradé ni aro),
// cada una nace bajo la anterior y llega en arco a su ranura en 4 c con rebote leve; rótulo L1 sans + L2 serif BLANCOS dentro del vidrio (sobre la toma clara el vidrio va oscurecido).
// o = {y, items: [{n, kick, txt, t, tTxt, col, tcol}], t1, paso, w, h}
function vvBolitas(g, t, o) { const it = o.items, t0 = it[0].t - 0.45; if (t < t0 || (o.t1 != null && t > o.t1 + 0.4)) return;
  const y = o.y, paso = o.paso ?? 300, x0 = 540 - paso * (it.length - 1) / 2, R = o.r ?? 58, W = o.w ?? 940, H = o.h ?? 262, al = cl((t - t0) * 30 / 13) * (o.t1 != null ? 1 - cl((t - o.t1) * 30 / 10) : 1);
  if (al <= 0) return; const F = _glFondo(), x = 540 - W / 2, yb = y - H / 2;
  g.save(); g.globalAlpha = al;
  g.save(); g.shadowColor = "rgba(30,8,12,.28)"; g.shadowBlur = 40; g.shadowOffsetY = 14; g.fillStyle = "rgba(40,14,20,.30)"; g.beginPath(); g.roundRect(x, yb, W, H, 56); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x, yb, W, H, 56); g.clip(); const M = g.getTransform(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = "blur(20px) brightness(.80) saturate(1.1)"; g.drawImage(F, 0, 0); g.filter = "none"; g.setTransform(M);
  g.fillStyle = "rgba(60,18,26,.20)"; g.fillRect(x, yb, W, H); const lu = g.createLinearGradient(x, yb, x, yb + H * 0.5); lu.addColorStop(0, "rgba(255,255,255,.16)"); lu.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = lu; g.fillRect(x, yb, W, H * 0.5); g.restore();
  g.save(); g.strokeStyle = "rgba(255,255,255,.30)"; g.lineWidth = 1.5; g.beginPath(); g.roundRect(x + 0.75, yb + 0.75, W - 1.5, H - 1.5, 56); g.stroke(); g.restore();
  it.forEach((b, i) => { const n = (t - b.t) * 30 + 1; if (n < 0) return; const p = cl(n / 4), e = _vvAtras(p, 1.25);
    const xs = x0 + i * paso, ys = yb + 30 + R, xa = i ? x0 + (i - 1) * paso + 15 : xs - 60, ya = ys + (i ? 15 : 0) + 150;   // nace debajo (y corrida) de la anterior
    const cx = lerp(xa, xs, e), cy = lerp(ya, ys, e) - Math.sin(p * Math.PI) * 50;
    g.save(); g.globalAlpha = al * cl(n / 1.5); g.shadowColor = "rgba(0,0,0,.25)"; g.shadowBlur = 16; g.shadowOffsetY = 5; g.fillStyle = b.col || VV.bor; g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.fill(); g.shadowColor = "transparent";
    if (b.ico) vvIcono(g, b.ico, cx, cy, R * 1.05, b.tcol || VV.blanco, cl((n - 2) / 5)); else { _vvFont(g, "SLB", 58, -0.045); g.textAlign = "center"; g.fillStyle = b.tcol || VV.blanco; g.fillText(String(b.n), cx, cy + 21); } g.restore();
    const nb = n - 4; if (nb > 0 && nb < 9) { g.save(); g.globalAlpha = al * (1 - nb / 9) * 0.6; g.strokeStyle = b.col || VV.bor; g.lineWidth = 4; g.beginPath(); g.arc(xs, ys, R + 6 + nb * 3.5, 0, 2 * Math.PI); g.stroke(); g.restore();   // aura de su color que se abre (v4: la de la Dra. «brilla»)
      g.save(); g.beginPath(); g.arc(xs, ys, R, 0, 2 * Math.PI); g.clip(); const gx = xs - R * 1.4 + 2.8 * R * nb / 9, gl = g.createLinearGradient(gx - 36, ys - R, gx + 36, ys + R);
      gl.addColorStop(0, "rgba(255,255,255,0)"); gl.addColorStop(0.5, "rgba(255,255,255,.75)"); gl.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gl; g.fillRect(xs - R, ys - R, 2 * R, 2 * R); g.restore(); }   // brillo que cruza
    const tl = b.t + 0.12; _vvTexto(g, b.kick, xs, ys + R + 46, _vvEstado(t, tl, null, {sube: 14}), {fam: "SFM", fs: 36, trk: -0.01, alin: "center", col: "rgba(255,255,255,.88)"});
    _vvTexto(g, b.txt, xs, ys + R + 104, _vvEstado(t, (b.tTxt ?? tl + 0.07) - 1 / 30, null, {sube: 22}), {fam: "ISI", fs: b.fs ?? 62, trk: -0.03, alin: "center", col: VV.blanco}); });
  g.restore(); }

// ---------- chip de color con resplandor (A §4.6): el 1.º sube 8 px en 1 c; el 2.º entra girado +8° → 0° en 3 c ----------
function vvChip(g, t, o) { const n = (t - o.t) * 30; if (n < 0 || (o.t1 != null && t > o.t1 + 0.15)) return; const sal = o.t1 != null ? cl((t - o.t1) * 30 / 4) : 0;
  _vvFont(g, "SFM", o.fs ?? 40, -0.01); const w = g.measureText(o.txt).width + 64 + (o.ico ? 44 : 0), h = (o.fs ?? 40) * 1.65;
  g.save(); g.globalAlpha = cl(n / 2) * (1 - sal); g.translate(o.x, o.y - (o.giro ? 0 : 8 * (1 - cl(n)))); g.rotate((o.giro ? 8 * (1 - eo(n / 3)) : 0) * Math.PI / 180 + (o.rot ?? 0) * Math.PI / 180);
  g.shadowColor = o.col === VV.blanco ? "rgba(0,0,0,.25)" : "rgba(110,22,35,.45)"; g.shadowBlur = 22; g.fillStyle = o.col ?? VV.bor; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h / 2); g.fill();
  g.shadowColor = "transparent"; let x = -w / 2 + 32; if (o.ico) { icoDibuja(g, o.ico, x + 16, 0, 34, o.tcol ?? VV.blanco, 1, 2.4); x += 44; }
  g.fillStyle = o.tcol ?? VV.blanco; _vvFont(g, "SFM", o.fs ?? 40, -0.01); g.fillText(o.txt, x, (o.fs ?? 40) * 0.36); g.restore(); }

// ---------- tarjeta ANTES → DESPUÉS v3 (crítico 1-dic: la v2 ocupaba el 83 % del ancho y sus etiquetas de 24 px no se leían) → como DeNdE@6,1–7,8: tarjeta de ~55 % con «Antes / Después»
// GRANDE encima; entra GIRANDO en 3D (12° → 0 en 8 c) o cruza de lado con desenfoque; en tD: glitch RGB 3 c → B/N 5 c → DESPUÉS a color con la exposición igualada (o.ajusteD).
// o = {antes, despues (img), x, y, w, h, t0, tD, t1, ent: "gira"|"der", sal: "izq"|"baja", rotulo: [txtAntes, txtDespues], ajusteD}
function vvAntesDespues(g, t, o) { if (t < o.t0 || t > o.t1 + 0.3) return; const n = (t - o.t0) * 30, m = (t - o.t1) * 30;
  let dx = 0, dy = 0, bl = 0, al = 1, gy = 0;
  if (o.ent === "der") { const q = _vvExpo(n / 9); dx = 700 * (1 - q); bl = 26 * (1 - q); } else { const q = eo(n / 8); gy = 12 * (1 - q); dy = 120 * (1 - q); al = cl(n / 3); }
  if (m > 0) { const q = eio(cl(m / 7)); if (o.sal === "baja") dy += 1100 * q; else { dx -= 1150 * q; bl = Math.max(bl, 26 * q); } }
  const w = o.w, h = o.h, nd = (t - o.tD) * 30, im = nd >= 0 ? o.despues : o.antes;
  g.save(); g.globalAlpha = al; if (bl > 0.5) g.filter = `blur(${bl.toFixed(1)}px)`; g.translate(o.x + dx, o.y + dy);
  if (gy > 0.05) { const c = Math.cos(gy * Math.PI / 180); g.transform(c, 0.18 * Math.sin(gy * Math.PI / 180), 0, 1, 0, 0); }   // giro en 3D alrededor del eje vertical (perspectiva simple)
  const x = -w / 2, y = -h / 2;
  if (o.rotulo) { const rt = nd >= 0 ? o.rotulo[1] : o.rotulo[0], rq = nd >= 0 ? cl(nd / 3) : 1; g.save(); g.globalAlpha *= rq; _vvFont(g, "SLB", 64, -0.045); g.textAlign = "center"; g.shadowColor = "rgba(30,6,10,.55)"; g.shadowBlur = 22; g.shadowOffsetY = 4; g.fillStyle = VV.blanco; g.fillText(rt, 0, y - 34 + 10 * (1 - rq)); g.restore(); }
  g.save(); g.shadowColor = "rgba(40,8,14,.35)"; g.shadowBlur = 44; g.shadowOffsetY = 16; g.fillStyle = VV.crema; g.beginPath(); g.roundRect(x - 8, y - 8, w + 16, h + 16, 30); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 24); g.clip(); const zz = 1.04 - 0.04 * cl(n / 40), cx = x - w * (zz - 1) / 2, cy = y - h * (zz - 1) / 2, aj = nd >= 0 && o.ajusteD ? o.ajusteD + " " : "";
  if (nd >= 0 && nd < 3) { g.filter = aj || "none"; _glCubre(g, im, cx, cy, w * zz, h * zz); g.globalCompositeOperation = "screen"; g.globalAlpha = 0.55;   // glitch RGB ≈ 8 px, 3 c
    g.filter = "sepia(1) saturate(9) hue-rotate(-45deg)"; _glCubre(g, im, cx + 9, cy, w * zz, h * zz); g.filter = "sepia(1) saturate(9) hue-rotate(150deg)"; _glCubre(g, im, cx - 9, cy, w * zz, h * zz);
    g.filter = "none"; g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; }
  else { const gs = nd >= 3 && nd < 8 ? `grayscale(${(1 - (nd - 3) / 5).toFixed(2)})` : ""; const f = (aj + gs).trim(); if (f) g.filter = f; _glCubre(g, im, cx, cy, w * zz, h * zz); }
  g.restore(); g.restore(); }

// ---------- ISLA DINÁMICA de iPhone (Juan 1-dic: «me gustaba más como tipo la isla»): píldora negra que SE EXPANDE (8 c, easeOutBack 1,2) a una tarjeta con la app de Vivante y se recoge al final ----------
// o = {y, t0, t1, titulo, sub, tTit (el título se escribe), boton}
function vvIsla(g, t, o) { if (t < o.t0 || t > o.t1 + 0.45) return; const n = (t - o.t0) * 30, m = (t - o.t1) * 30;
  let p = _vvAtras(cl((n - 5) / 8), 1.2); if (m > 0) p = 1 - eio(cl(m / 7)); const vis = cl(n / 4) * (m > 9 ? 1 - cl((m - 9) / 4) : 1);
  const w = lerp(250, 960, p), h = lerp(74, 206, p), x = 540 - w / 2, y = o.y, r = lerp(37, 62, p);
  g.save(); g.globalAlpha = vis; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 40; g.shadowOffsetY = 12; g.fillStyle = "#050505"; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); g.shadowColor = "transparent";
  const c = cl((p - 0.6) / 0.4) * (m > 0 ? 1 - cl(m / 3) : 1);
  if (c > 0) { g.globalAlpha = vis * c; const ix = x + 40, iy = y + 40, S = 126;
    const gr = g.createLinearGradient(ix, iy, ix, iy + S); gr.addColorStop(0, VV.borC); gr.addColorStop(1, VV.borO); g.fillStyle = gr; g.beginPath(); g.roundRect(ix, iy, S, S, 30); g.fill();
    if (o.logo && o.logo.naturalWidth) { const [sx, sy, sw, sh] = o.logoRect || [0, 0, o.logo.naturalWidth, o.logo.naturalHeight], k2 = 96 / Math.max(sw, sh); g.drawImage(o.logo, sx, sy, sw, sh, ix + S / 2 - sw * k2 / 2, iy + S / 2 - sh * k2 / 2, sw * k2, sh * k2); }   // v3: SU monograma oficial
    else { g.strokeStyle = "rgba(226,196,132,.95)"; g.lineWidth = 3; g.beginPath(); g.arc(ix + S / 2, iy + S / 2, 46, 0, 2 * Math.PI); g.stroke(); _vvFont(g, "ISI", 74, 0); g.textAlign = "center"; g.fillStyle = "#E2C484"; g.fillText("V", ix + S / 2, iy + S / 2 + 25); }
    g.textAlign = "left"; const tx = ix + S + 30; const tit = o.titulo, k = o.tTit != null ? Math.floor(cl((t - o.tTit) / (o.durTit ?? 0.55)) * tit.length) : tit.length;
    _vvFont(g, "SFB", 42, -0.01); g.fillStyle = VV.blanco; g.fillText(tit.slice(0, k), tx, iy + 52);
    if (k < tit.length && Math.floor(t * 4) % 2 === 0) { const cw = g.measureText(tit.slice(0, k)).width; g.fillRect(tx + cw + 4, iy + 18, 4, 44); }
    _vvFont(g, "SFM", 33, -0.01); g.fillStyle = "#B7B7BC"; g.fillText(o.sub, tx, iy + 104);
    if (o.boton) { const q = eo(cl((t - o.boton.t) * 30 / 6)); if (q > 0) { _vvFont(g, "SFB", 30, 0); const bw = g.measureText(o.boton.txt).width + 52, bx = x + w - bw - 36, by = y + h - 76;
      g.globalAlpha = vis * c * q; g.fillStyle = VV.borC; g.beginPath(); g.roundRect(bx, by + 10 * (1 - q), bw, 52, 26); g.fill(); g.fillStyle = VV.blanco; g.fillText(o.boton.txt, bx + 26, by + 36 + 10 * (1 - q)); } } }
  g.restore(); }

// ---------- ENCUESTA tipo iPhone que se RELLENA TECLEANDO (C §3.6 Halida@10,30): la tarjeta nace de una raya (6 c), las opciones caen (4 c c/u), la respuesta se escribe letra a letra,
// el círculo se llena borgoña con un check. o = {x, y, w, t0, preg, tPreg, ops: [{txt, t}], elegida, tTec: [a, b], tOk, t1}
function vvEncuesta(g, t, o) { if (t < o.t0 || t > o.t1 + 0.4) return; const n = (t - o.t0) * 30, m = (t - o.t1) * 30, sal = m > 0 ? eio(cl(m / 8)) : 0;
  const w = o.w ?? 820, x = o.x - w / 2, y0 = o.y, filaH = 104, H = 178 + o.ops.length * (filaH + 16) + 20, hh = lerp(10, H, eo((n - 5) / 7)), ww = w * eo(n / 6);
  g.save(); g.translate(0, 900 * sal); g.globalAlpha = 1 - sal * 0.6;
  g.save(); g.shadowColor = "rgba(40,8,14,.28)"; g.shadowBlur = 50; g.shadowOffsetY = 16; g.fillStyle = "rgba(255,255,255,.97)"; g.beginPath(); g.roundRect(o.x - ww / 2, y0, ww, hh, 40); g.fill(); g.restore();
  if (n > 9) { g.save(); g.beginPath(); g.roundRect(x, y0, w, hh, 40); g.clip();
    _vvTexto(g, "ENCUESTA", x + 56, y0 + 66, _vvEstado(t, o.t0 + 0.3, null), {fam: "SFM", fs: 26, trk: 0.12, col: "#9A8F90"});
    _vvTexto(g, o.preg, x + 54, y0 + 144, _vvEstado(t, o.tPreg, null, {sube: 16}), {fam: "ISI", fs: 74, trk: -0.03, col: VV.bor});
    o.ops.forEach((op, i) => { const ti = op.t, q = eo(cl((t - ti) * 30 / 4)); if (q <= 0) return; const fy = y0 + 178 + i * (filaH + 16) - 40 * (1 - q);
      g.save(); g.globalAlpha = q; const elegida = i === o.elegida, ok = elegida && t >= o.tOk, okq = ok ? eo(cl((t - o.tOk) * 30 / 5)) : 0;
      g.fillStyle = ok ? `rgba(110,22,35,${(0.08 + 0.06 * okq).toFixed(3)})` : "#F4EEEA"; g.beginPath(); g.roundRect(x + 40, fy, w - 80, filaH, 26); g.fill();
      if (ok) { g.strokeStyle = VV.bor; g.lineWidth = 3; g.stroke(); }
      const rx = x + 100, ry = fy + filaH / 2; g.strokeStyle = ok ? VV.bor : "#BFB5B5"; g.lineWidth = 4; g.beginPath(); g.arc(rx, ry, 22, 0, 2 * Math.PI); g.stroke();
      if (ok) { g.fillStyle = VV.bor; g.beginPath(); g.arc(rx, ry, 22 * _vvAtras(okq, 1.6), 0, 2 * Math.PI); g.fill(); g.strokeStyle = VV.blanco; g.lineWidth = 5; g.lineCap = "round"; g.beginPath(); g.moveTo(rx - 10, ry + 1); g.lineTo(rx - 3, ry + 9); g.lineTo(rx + 11, ry - 8); g.stroke();
        if (okq < 1) { g.globalAlpha = 1 - okq; g.strokeStyle = VV.borC; g.lineWidth = 3; g.beginPath(); g.arc(rx, ry, 22 + 40 * okq, 0, 2 * Math.PI); g.stroke(); g.globalAlpha = q; } }
      let txt = op.txt; if (elegida && o.tTec) { const k = Math.floor(cl((t - o.tTec[0]) / (o.tTec[1] - o.tTec[0])) * txt.length); txt = txt.slice(0, k);
        if (t < o.tTec[1] + 0.3 && Math.floor(t * 4) % 2 === 0) { _vvFont(g, "SFM", 44, -0.01); g.fillStyle = VV.borC; g.fillRect(x + 146 + g.measureText(txt).width + 4, ry - 26, 4, 52); } }
      _vvFont(g, "SFM", 44, -0.01); g.fillStyle = ok ? VV.bor : VV.tinta; g.fillText(txt, x + 146, ry + 16); g.restore(); });
    g.restore(); }
  g.restore(); }

// ---------- imagen de la marca (su botón de WhatsApp, su insignia) que NACE: sube + escala + desenfoque (B §1.13: logo 1,55 → 1) ----------
function vvMarca(g, t, o) { const n = (t - o.t0) * 30; if (n < 0 || !o.im || !(o.im.naturalWidth)) return; const q = _vvAtras(cl(n / (o.dur ?? 9)), o.atras ?? 1.25), w = o.w, h = w * o.im.naturalHeight / o.im.naturalWidth;
  const pp = o.pulso != null ? (t - o.pulso) * 30 / 6 : -1, s = lerp(o.de ?? 1.5, 1, q) * (pp > 0 && pp < 1 ? 1 - 0.06 * Math.sin(pp * Math.PI) : 1) * (o.empuje ? 1 + o.empuje * cl((t - o.t0) / 1.8) : 1);
  g.save(); g.globalAlpha = cl(n / 4); const bl = 14 * (1 - cl(n / 5)); if (bl > 0.5) g.filter = `blur(${bl.toFixed(1)}px)`; g.translate(o.x, o.y + (o.sube ?? 60) * (1 - eo(n / 8))); g.rotate(((o.giro ?? 0) * (1 - eo(n / 10))) * Math.PI / 180); g.scale(s, s);
  if (o.sombra) { g.shadowColor = "rgba(40,8,14,.3)"; g.shadowBlur = 40; g.shadowOffsetY = 14; } g.drawImage(o.im, -w / 2, -h / 2, w, h); g.restore(); }

// ---------- íconos de línea blancos para las bolitas (v4, Juan: «si en vez de 1, 2, 3 colocas un ícono, la romperíamos demasiado»; la Dra. Evelyn usa íconos blancos de línea de 3 px) ----------
// firme = rostro que SUBE (flechas de lifting) · definido = contorno de mandíbula marcado · alineado = rostro simétrico con su eje. q < 1 = el trazo se va dibujando.
function vvIcono(g, k, cx, cy, tam, col = "#FFF", q = 1) { if (q <= 0) return; const s = tam / 100; g.save(); g.translate(cx, cy); g.scale(s, s); g.strokeStyle = col; g.fillStyle = col; g.lineWidth = 6.5; g.lineCap = "round"; g.lineJoin = "round";
  const P = new Path2D();
  if (k === "firme") { P.moveTo(-22, 8); P.lineTo(0, -14); P.lineTo(22, 8); P.moveTo(-22, 30); P.lineTo(0, 8); P.lineTo(22, 30); P.moveTo(-34, -32); P.lineTo(34, -32); }
  else if (k === "definido") { P.moveTo(-30, -36); P.bezierCurveTo(-34, 6, -16, 34, 0, 36); P.bezierCurveTo(16, 34, 34, 6, 30, -36); P.moveTo(-12, 18); P.lineTo(0, 24); P.lineTo(12, 18); }
  else if (k === "alineado") { P.moveTo(0, -40); P.lineTo(0, -28); P.moveTo(0, -16); P.lineTo(0, -4); P.moveTo(0, 8); P.lineTo(0, 20); P.moveTo(0, 32); P.lineTo(0, 40); P.moveTo(-10, -30); P.bezierCurveTo(-36, -24, -36, 24, -10, 30); P.moveTo(10, -30); P.bezierCurveTo(36, -24, 36, 24, 10, 30); }
  else if (k === "laser") { P.moveTo(-38, -38); P.lineTo(-14, -14); P.moveTo(-30, -44); P.lineTo(-44, -30); P.moveTo(-6, -6); P.lineTo(10, 10); P.moveTo(26, 26); P.lineTo(30, 30);   // 4-dic DuoAge: haz que pega en un punto + destello
    P.moveTo(20, 0); P.lineTo(36, -6); P.moveTo(0, 20); P.lineTo(-6, 36); P.moveTo(30, 18); P.lineTo(42, 26); P.moveTo(18, 30); P.lineTo(26, 42); }
  else if (k === "luz") { P.arc(0, 0, 15, 0, Math.PI * 2); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, c0 = Math.cos(a), s0 = Math.sin(a); P.moveTo(c0 * 26, s0 * 26); P.lineTo(c0 * 40, s0 * 40); } }   // sol: luz de diodo
  else if (k === "peeling") { P.moveTo(-30, -36); P.lineTo(30, -36); P.lineTo(30, 10); P.lineTo(8, 36); P.lineTo(-30, 36); P.closePath(); P.moveTo(30, 10); P.bezierCurveTo(16, 8, 8, 18, 8, 36); P.moveTo(-18, -18); P.lineTo(14, -18); P.moveTo(-18, -2); P.lineTo(6, -2); }   // capa que se pela
  g.setLineDash([400]); g.lineDashOffset = 400 * (1 - cl(q)); g.stroke(P); g.restore(); }

// ---------- TARJETA DE RESULTADOS QUE GIRA (v4, la jefe: «que los cambios se vean mucho más grandes» · Juan: «súper grande, que gire, que dé vueltas»): casi del ancho de la pantalla;
// entra girando desde abajo (90° → 0 en 10 c) y DA LA VUELTA en cada cambio (180° en 0,36 s, con un pulso de escala): antes → después → antes → después; rótulo grande en cápsula borgoña.
// o = {caras: [{im, rot, ajuste}], vueltas: [t…] (una por cambio), t0, t1, x, y, w, h}
function vvGiraAD(g, t, o) { if (t < o.t0 || t > o.t1 + 0.35) return; const n = (t - o.t0) * 30, m = (t - o.t1) * 30, D = 0.36;
  let k = 0; for (const v of o.vueltas) if (t >= v + D / 2) k++; k = Math.min(k, o.caras.length - 1);
  let ang = 0, pulso = 1; for (const v of o.vueltas) { const p = (t - v) / D; if (p > 0 && p < 1) { ang = Math.PI * eio(p); pulso = 1 + 0.07 * Math.sin(p * Math.PI); } }
  const ent = cl(n / 10), dy = (1 - eo(ent)) * 700 + (m > 0 ? 1200 * eio(cl(m / 8)) : 0), angE = (1 - eo(ent)) * Math.PI / 2;
  const c = Math.cos(ang + angE), sx = Math.abs(c), sk = 0.10 * Math.sin(ang + angE), cara = o.caras[k];
  g.save(); g.translate(o.x, o.y + dy); g.transform(sx * pulso, sk, 0, pulso, 0, 0); const w = o.w, h = o.h, x = -w / 2, y = -h / 2;
  g.save(); g.shadowColor = "rgba(30,6,10,.40)"; g.shadowBlur = 56; g.shadowOffsetY = 20; g.fillStyle = VV.crema; g.beginPath(); g.roundRect(x - 10, y - 10, w + 20, h + 20, 40); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 32); g.clip(); if (cara.ajuste) g.filter = cara.ajuste; const zz = 1.03 + 0.05 * cl((t - o.t0) / 3.4); _glCubre(g, cara.im, x - w * (zz - 1) / 2, y - h * (zz - 1) / 2, w * zz, h * zz); g.filter = "none";
  const sh = 0.5 * (1 - sx); if (sh > 0.02) { g.fillStyle = `rgba(0,0,0,${sh.toFixed(3)})`; g.fillRect(x, y, w, h); } g.restore();   // se oscurece al girar (luz)
  _vvFont(g, "SLB", 58, -0.045); const tw = g.measureText(cara.rot).width + 64; g.fillStyle = VV.bor; g.beginPath(); g.roundRect(x + 26, y + 26, tw, 84, 42); g.fill(); g.fillStyle = VV.blanco; g.fillText(cara.rot, x + 58, y + 88);
  g.restore(); }

// ================= LUJO (la joyería, 1-dic): oro aprobado del reel 1 + piezas de producto =================
const ORO_STOPS = [[0, "#755C29"], [0.16, "#F0CD70"], [0.4, "#B6883A"], [0.5, "#755C29"], [0.6, "#B6883A"], [0.82, "#F0CD70"], [1, "#B6883A"]];
const ORO2 = {tipo: "metal", stops: ORO_STOPS, alto: 0.74};                                  // relleno metálico para animaTexto (acabado)
const SOMBRA_GL = fs => ({c: "rgba(0,0,0,.30)", blur: fs * 0.11, dy: fs * 0.045});            // «la letra dorada flota delante de la pared clara» (reel 1 v3: «se ve muy elegante»)
function _oroGr(g, y0, y1) { const gr = g.createLinearGradient(0, y0, 0, y1); ORO_STOPS.forEach(([p, c]) => gr.addColorStop(p, c)); return gr; }
// ---------- CALENDARIO de iPhone que pasa la hoja: [{dow, mes, dia, t}] · entra con rebote + desenfoque, cada cambio es una hoja que cae (mitad de arriba se dobla) ----------
function vvCalendario(g, t, o) { const L = o.hojas, t0 = L[0].t - 0.25; if (t < t0 || (o.t1 != null && t > o.t1 + 0.3)) return; const n = (t - t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1;
  const w = o.w ?? 330, h = w * 1.06, x = o.x - w / 2, y = o.y - h / 2, e = _vvAtras(cl(n / 9), 1.3), s = lerp(0.55, 1, e) * (m > 0 ? 1 - 0.4 * eio(cl(m / 7)) : 1), al = cl(n / 3) * (m > 0 ? 1 - cl(m / 7) : 1);
  let k = 0; for (let i = 0; i < L.length; i++) if (t >= L[i].t) k = i; const H = L[k], Hp = L[Math.max(0, k - 1)], pf = k ? cl((t - H.t) * 30 / 7) : 1;
  g.save(); g.globalAlpha = al; g.translate(o.x, o.y); g.scale(s, s); g.rotate((o.giro ?? -4) * Math.PI / 180 * (1 - e * 0.5)); g.translate(-o.x, -o.y);
  g.save(); g.shadowColor = "rgba(0,0,0,.30)"; g.shadowBlur = 44; g.shadowOffsetY = 18; g.fillStyle = "#FFFFFF"; g.beginPath(); g.roundRect(x, y, w, h, w * 0.16); g.fill(); g.restore();
  const cara = (Hx, yy0, yy1) => { g.save(); g.beginPath(); g.rect(x, yy0, w, yy1 - yy0); g.clip(); _vvFont(g, "SLB", w * 0.12, 0.02); g.textAlign = "center"; g.fillStyle = o.colDow || "#E0332B"; g.fillText(Hx.dow.toUpperCase(), o.x, y + w * 0.2);
    _vvFont(g, "SLB", w * 0.52, -0.045); g.fillStyle = "#111"; g.fillText(String(Hx.dia), o.x, y + h * 0.72); _vvFont(g, "SLM", w * 0.10, 0); g.fillStyle = "#8E8E93"; g.fillText(Hx.mes.toUpperCase(), o.x, y + h * 0.9); g.restore(); };
  cara(H, y, y + h); if (pf < 1) { const yc = y + h * 0.5, sy = Math.cos(pf * Math.PI / 2); g.save(); g.translate(0, yc); g.scale(1, sy); g.translate(0, -yc); g.fillStyle = "#FFF"; g.fillRect(x, y, w, h * 0.5); cara(Hp, y, yc); g.restore();   // la hoja vieja (mitad de arriba) se dobla
    g.save(); g.globalAlpha = al * 0.25 * (1 - pf); g.fillStyle = "#000"; g.fillRect(x, yc, w, h * 0.5 * (1 - pf)); g.restore(); }
  g.strokeStyle = "rgba(0,0,0,.08)"; g.lineWidth = 2; g.beginPath(); g.moveTo(x + 18, y + h * 0.5); g.lineTo(x + w - 18, y + h * 0.5); g.stroke(); g.restore(); }
// ---------- LÍNEA GUÍA dorada que señala el producto: punto que late → línea que se dibuja (codo) → rótulo dorado que llega ----------
// o = {px, py (punto), cx, cy (codo), lx (fin de la línea horizontal), txt, fs, alin, t0, t1}
function vvLinea(g, t, o) { const n = (t - o.t0) * 30; if (n < 0 || (o.t1 != null && t > o.t1 + 0.2)) return; const m = o.t1 != null ? (t - o.t1) * 30 : -1, al = m > 0 ? 1 - cl(m / 5) : 1;
  g.save(); g.globalAlpha = al; const q1 = eo(cl(n / 5)), q2 = eo(cl((n - 5) / 5));
  const pr = 10 + 4 * Math.sin(n / 4); g.fillStyle = "#F0CD70"; g.shadowColor = "rgba(0,0,0,.4)"; g.shadowBlur = 10; g.beginPath(); g.arc(o.px, o.py, pr * cl(n / 3), 0, 2 * Math.PI); g.fill();
  g.globalAlpha = al * (1 - cl((n % 24) / 24)); g.strokeStyle = "#F0CD70"; g.lineWidth = 3; g.beginPath(); g.arc(o.px, o.py, pr + 26 * cl((n % 24) / 24), 0, 2 * Math.PI); g.stroke(); g.globalAlpha = al;
  g.strokeStyle = _oroGr(g, Math.min(o.py, o.cy) - 20, Math.max(o.py, o.cy) + 20); g.lineWidth = 5; g.lineCap = "round"; g.beginPath(); g.moveTo(o.px, o.py); g.lineTo(lerp(o.px, o.cx, q1), lerp(o.py, o.cy, q1));
  if (q2 > 0) g.lineTo(lerp(o.cx, o.lx, q2), o.cy); g.stroke();
  const fs = o.fs ?? 92, nt = n - 8; if (nt > 0) { const qa = eo(cl(nt / 6)), yb = o.cy - 20 + 30 * (1 - qa); _vvFont(g, o.fam || "SLB", fs, -0.045); g.textAlign = "left"; g.globalAlpha = al * cl(nt / 3);   // el rótulo va ENCIMA del tramo horizontal
    g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = fs * 0.14; g.shadowOffsetY = fs * 0.05; g.fillStyle = _oroGr(g, yb - fs * 0.78, yb); g.fillText(o.txt, Math.min(o.cx, o.lx) + 6, yb); }
  g.restore(); }
// ---------- DESTELLOS de 4 puntas sobre el oro (titilan 0,5 s con giro) ----------
function vvDestellos(g, t, L) { for (const d of L) { const p = (t - d.t) / (d.dur ?? 0.5); if (p <= 0 || p >= 1) continue; const s = Math.sin(p * Math.PI) * (d.s ?? 46), r = p * 1.2;
  g.save(); g.translate(d.x, d.y); g.rotate(r); g.globalCompositeOperation = "lighter"; const gr = g.createRadialGradient(0, 0, 0, 0, 0, s * 0.9); gr.addColorStop(0, "rgba(255,250,225,.95)"); gr.addColorStop(1, "rgba(255,220,140,0)");
  g.fillStyle = gr; g.beginPath(); g.arc(0, 0, s * 0.9, 0, 2 * Math.PI); g.fill(); g.fillStyle = "rgba(255,252,235,.95)"; g.beginPath();
  for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2; g.lineTo(Math.cos(a) * s, Math.sin(a) * s); g.lineTo(Math.cos(a + Math.PI / 4) * s * 0.16, Math.sin(a + Math.PI / 4) * s * 0.16); } g.closePath(); g.fill(); g.restore(); } }

// ---------- cápsula de VIDRIO OSCURO detrás de una línea chica dorada (GL 1-dic: el oro fino no se leía sobre el café blanco y el polo blanco → oro sobre negro, como su caja) ----------
function vvPildora(g, t, o) { if (t < o.t0 - 0.02 || (o.t1 != null && t > o.t1 + 0.2)) return; const a = cl((t - o.t0) * 30 / 5) * (o.t1 != null ? 1 - cl((t - o.t1) * 30 / 5) : 1); if (a <= 0) return;
  const F = _glFondo(); g.save(); g.globalAlpha = a; g.beginPath(); g.roundRect(o.x, o.y, o.w, o.h, o.h / 2); g.clip(); const M = g.getTransform(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = "blur(16px) brightness(.5)"; g.drawImage(F, 0, 0); g.filter = "none"; g.setTransform(M);
  g.fillStyle = "rgba(12,9,4,.42)"; g.fillRect(o.x, o.y, o.w, o.h); g.restore();
  g.save(); g.globalAlpha = a; g.strokeStyle = _oroGr(g, o.y, o.y + o.h); g.lineWidth = 1.6; g.beginPath(); g.roundRect(o.x + 0.8, o.y + 0.8, o.w - 1.6, o.h - 1.6, o.h / 2); g.stroke(); g.restore(); }

// ================= ARSENAL aplicado (4-dic, Vivante DuoAge v3: Juan escogió 4 técnicas del arsenal) =================
// ---------- TR-001 · LATIGAZO CON DESENFOQUE (26 refs; mediana 8 c): la toma A sale a −30 % W con desenfoque 0 → 120 px en 2 c (ease-in), el corte cae en la velocidad
// máxima y la toma B entra desde +30 % W con 120 → 0 px en 3 c (ease-out). Pasada FINAL sobre todo (video + ella + texto: el texto viaja con la imagen). Juan: máx. 4 por video.
// lado: −1 = A se va a la izquierda y B llega desde la derecha · +1 al revés
function vvLatigazo(g, t, c, o = {}) { const nA = (o.nA ?? 2) / 30, nB = (o.nB ?? 3) / 30, L = o.lado ?? -1; if (t < c - nA || t >= c + nB) return;
  let dx, bl; if (t < c) { const q = (t - (c - nA)) / nA; dx = L * 324 * q * q; bl = 120 * q * q; } else { const e = Math.pow(1 - (t - c) / nB, 2); dx = -L * 324 * e; bl = 120 * e; }
  if (bl < 1.5) return; const F = _glFondo(); g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  const pinta = (ox, al) => { g.globalAlpha = al; for (const k of [-1080, 0, 1080]) g.drawImage(F, ox + k, 0); };
  g.filter = `blur(${(bl * 0.06).toFixed(1)}px)`; pinta(dx, 1);                                   // base opaca (tapa la toma quieta de abajo; los bordes se repiten como en un paneo)
  for (let i = 0; i < 10; i++) pinta(dx + (i / 9 - 0.5) * bl, 0.22);                              // desenfoque DIRECCIONAL: 10 copias corridas a lo largo del barrido
  g.restore(); }

// ---------- UI-018 · TARJETA DE VIDRIO CON ANOTACIONES (ref Dra. Evelyn DfKmqvsiIbf 18,7 s · 29,5 s): vidrio CLARO (blanco 12 % + lo de atrás desenfocado 20 px +
// borde 1,5 px blanco 25 %, r 24) que SUBE de abajo a su sitio en 19 c (easeOutExpo: 50 % del recorrido en 4 c; α 0 → 1 en 3 c; sin escala ni giro) y se QUEDA.
// Encima, en la palabra exacta: círculo a mano (5 px, desde las 12 en sentido horario, en 8 c) y rótulo de 34–36 px que entra en 3 c. Sale con el corte o disuelta en 25 c.
// o = {im, x, y (centro final), w, h, t0, t1, foco: [fx, fy, fw] (qué parte de la foto: centro y ancho en px de la foto), circ: {x, y, rx, ry, t} (px de la foto), rot: {txt, t}, col}
function vvNotaVidrio(g, t, o) { const im = o.im; if (t < o.t0 || !im || !(im.naturalWidth || im.width)) return; const n = (t - o.t0) * 30;
  let al = cl(n / 3); if (o.t1 != null && t > o.t1) { const m = (t - o.t1) * 30 / (o.salida ?? 25); if (m >= 1) return; al *= 1 - m; }
  const y = lerp(1920 + o.h / 2 + 40, o.y, _vvExpo(n / 19)), x0 = o.x - o.w / 2, y0 = y - o.h / 2, r = 24, pad = 12, F = _glFondo();
  g.save(); g.globalAlpha *= al;
  g.save(); g.shadowColor = "rgba(40,10,16,.35)"; g.shadowBlur = 44; g.shadowOffsetY = 18; g.fillStyle = "rgba(255,255,255,.14)"; g.beginPath(); g.roundRect(x0, y0, o.w, o.h, r); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x0, y0, o.w, o.h, r); g.clip(); const M = g.getTransform(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = "blur(20px) brightness(1.06)"; g.drawImage(F, 0, 0); g.filter = "none"; g.setTransform(M);
  g.fillStyle = "rgba(255,255,255,.12)"; g.fillRect(x0, y0, o.w, o.h); g.restore();
  const iw = o.w - 2 * pad, ih = o.h - 2 * pad, ix = x0 + pad, iy = y0 + pad, [fx, fy, fw] = o.foco, fh = fw * ih / iw, sx = fx - fw / 2, sy = fy - fh / 2, k = iw / fw;
  const z = 1.08 - 0.08 * _glEo(cl((t - o.t0) / 1.6)), cx = ix + iw / 2, cy = iy + ih / 2;   // la foto respira: 1,08 → 1 adentro del vidrio
  g.save(); g.beginPath(); g.roundRect(ix, iy, iw, ih, r - pad * 0.5); g.clip(); g.translate(cx, cy); g.scale(z, z); g.translate(-cx, -cy);
  g.drawImage(im, sx, sy, fw, fh, ix, iy, iw, ih);
  const C = o.circ; if (C && t >= C.t) { const q = _glEo(cl((t - C.t) * 30 / 8)), a0 = -Math.PI / 2, A = 2 * Math.PI * 1.1 * q, px = ix + (C.x - sx) * k, py = iy + (C.y - sy) * k, rx = C.rx * k, ry = C.ry * k;
    g.save(); g.strokeStyle = o.col || "#FFFFFF"; g.lineWidth = 5; g.lineCap = "round"; g.shadowColor = "rgba(40,8,14,.55)"; g.shadowBlur = 10; g.beginPath();
    for (let s = 0; s <= 72; s++) { const a = a0 + A * s / 72, w = 1 + 0.05 * Math.sin(a * 1.7 + 0.4); const X = px + rx * w * Math.cos(a), Y = py + ry * w * Math.sin(a) + (s / 72) * ry * 0.10; s ? g.lineTo(X, Y) : g.moveTo(X, Y); }   // trazo a mano: no cierra perfecto, baja un poco al final
    g.stroke(); g.restore();
    const R = o.rot; if (R && t >= R.t) { const m = cl((t - R.t) * 30 / 3), fs = 35; g.save(); g.globalAlpha *= m; _vvFont(g, "SLB", fs, -0.02); const tw = g.measureText(R.txt).width, bx = px + rx * 0.62, by = py - ry * 0.95 - 8 * (1 - m);
      g.fillStyle = VV.bor; g.beginPath(); g.roundRect(bx, by - fs * 1.05, tw + 34, fs * 1.5, fs * 0.75); g.fill(); g.fillStyle = "#FFFFFF"; g.fillText(R.txt, bx + 17, by - fs * 0.05); g.restore(); } }
  g.restore();
  g.strokeStyle = "rgba(255,255,255,.25)"; g.lineWidth = 1.5; g.beginPath(); g.roundRect(x0 + 0.75, y0 + 0.75, o.w - 1.5, o.h - 1.5, r); g.stroke();
  g.restore(); }

// ---------- 3D-013 · LA IDEA NACE DE SU BOCA (DawHjT0RX53 1,92 s · Dax4M2AR2nB 24,6 s), en la versión digna de Juan: esfera de VIDRIO LÍQUIDO (no agua) que nace diminuta
// en su boca (aro ≈ 5 % W) y crece SUBIENDO al centro: 40 % W a los 2,4 c, 55 % a los 7,5 c, 80 % W a los 15 c; la toma cae a B/N × 0,35 en 5 c (adentro de la esfera se ve
// a color y aumentado: refracta); adentro se TECLEA la palabra (1 letra por cuadro); espera con vaivén ±10 px y REVIENTA en fragmentos de vidrio en 5 c.
// o = {boca: [x, y] en pantalla, t0, tTxt, tRev, txt, cx, cy (centro final), D (diámetro final, 0,8 W)}
function vvBurbujaBoca(g, t, o) { const n = (t - o.t0) * 30; if (n < 0) return; const nr = (t - o.tRev) * 30; if (nr >= 12) return;
  const F = _glFondo(), D = o.D ?? 864, [bx, by] = o.boca;
  const osc = nr < 0 ? cl(n / 5) : 1 - cl(nr / 5);   // la toma cae a B/N oscuro y vuelve cuando revienta
  if (osc > 0) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = osc; g.filter = "grayscale(1) brightness(.35)"; g.drawImage(F, 0, 0); g.restore(); }
  const K = [[0, 0.05], [2.4, 0.40], [7.5, 0.55], [15, 0.80]]; let fr = 0.80; for (let i = 1; i < K.length; i++) if (n < K[i][0]) { const [a0, v0] = K[i - 1], [a1, v1] = K[i]; fr = lerp(v0, v1, _glEo((n - a0) / (a1 - a0))); break; }
  const d = D * fr / 0.80, p = _vvExpo(n / 15), x = lerp(bx, o.cx, p), y = lerp(by, o.cy, p) + (n > 15 ? 10 * Math.sin(2 * Math.PI * 0.9 * (t - o.t0 - 0.5)) : 0), R = d / 2;
  if (nr < 0 || nr < 2) { const s = nr < 0 ? 1 : 1 + 0.06 * nr / 2, al = nr < 0 ? cl(n / 1.5) : 1 - nr / 2;
    g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = al; g.translate(x, y); g.scale(s, s);
    g.save(); g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 50; g.shadowOffsetY = 20; g.fillStyle = "rgba(255,255,255,.06)"; g.beginPath(); g.arc(0, 0, R, 0, 2 * Math.PI); g.fill(); g.restore();
    g.save(); g.beginPath(); g.arc(0, 0, R, 0, 2 * Math.PI); g.clip(); const m = 1.18; g.filter = "blur(5px) saturate(1.15)"; g.drawImage(F, -x * m, -y * m, 1080 * m, 1920 * m); g.filter = "none"; g.fillStyle = "rgba(255,255,255,.10)"; g.fillRect(-R, -R, d, d);   // refracción: lo de atrás, a color y aumentado
      const rim = g.createRadialGradient(0, 0, R * 0.55, 0, 0, R); rim.addColorStop(0, "rgba(255,255,255,0)"); rim.addColorStop(0.82, "rgba(255,255,255,.10)"); rim.addColorStop(1, "rgba(255,255,255,.55)"); g.fillStyle = rim; g.fillRect(-R, -R, d, d);
      const sh = g.createRadialGradient(0, R * 0.55, R * 0.2, 0, R * 0.55, R); sh.addColorStop(0, "rgba(108,22,39,.10)"); sh.addColorStop(1, "rgba(108,22,39,0)"); g.fillStyle = sh; g.fillRect(-R, -R, d, d);   // un tinte borgoña abajo (su marca)
      g.save(); g.filter = `blur(${(R * 0.04).toFixed(1)}px)`; g.fillStyle = "rgba(255,255,255,.55)"; g.beginPath(); g.ellipse(-R * 0.38, -R * 0.52, R * 0.30, R * 0.12, -0.55, 0, 2 * Math.PI); g.fill(); g.restore();   // brillo especular
      if (o.txt && t >= o.tTxt) { const nl = Math.min(o.txt.length, Math.floor((t - o.tTxt) * 30) + 1), s0 = o.txt.slice(0, nl), fs = Math.floor(240 * (d * 0.70) / Math.max(1, _vvMide(o.txt, "SLB", 240, -0.045)));
        g.save(); _vvFont(g, "SLB", fs, -0.045); g.textAlign = "left"; const w = _vvMide(o.txt, "SLB", fs, -0.045); g.shadowColor = "rgba(40,8,14,.5)"; g.shadowBlur = 20; g.shadowOffsetY = 4; g.fillStyle = "#FFFFFF"; g.fillText(s0, -w / 2, fs * 0.34); g.restore(); }
    g.restore();
    g.strokeStyle = "rgba(255,255,255,.75)"; g.lineWidth = 2; g.beginPath(); g.arc(0, 0, R - 1, 0, 2 * Math.PI); g.stroke(); g.restore(); }
  if (nr >= 0) { g.save(); g.setTransform(1, 0, 0, 1, 0, 0);   // revienta: 18 fragmentos de vidrio que salen del borde girando + un aro de luz
    const q = nr / 12; g.globalAlpha = 1 - q; g.strokeStyle = "rgba(255,255,255,.8)"; g.lineWidth = 3 * (1 - q); g.beginPath(); g.arc(x, y, R * (1 + 0.25 * _glEo(cl(nr / 5))), 0, 2 * Math.PI); g.stroke();
    const rn = k => { const v = Math.sin(k * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };   // azar estable
    for (let i = 0; i < 26; i++) { const a = 2 * Math.PI * rn(i), v = 14 + 44 * rn(i + 50), rr = R * (0.75 + 0.3 * rn(i + 9)) + v * nr * (1 - 0.035 * nr), L = 10 + 58 * Math.pow(rn(i + 90), 1.6), W = L * (0.25 + 0.4 * rn(i + 7)), rot = 6 * rn(i + 3) + nr * (rn(i + 5) - 0.5) * 0.6;
      g.save(); g.translate(x + rr * Math.cos(a), y + rr * Math.sin(a) + 1.4 * nr * nr); g.rotate(rot); g.globalAlpha = (1 - q) * (0.55 + 0.4 * rn(i + 11));
      g.beginPath(); g.moveTo(-L * 0.5, -W * 0.2); g.lineTo(L * (0.1 + 0.3 * rn(i + 13)), -W * 0.5); g.lineTo(L * 0.5, W * 0.1); g.lineTo(-L * (0.1 + 0.2 * rn(i + 17)), W * 0.5); g.closePath();   // astilla de 4 puntas, cada una distinta
      g.fillStyle = "rgba(255,255,255,.28)"; g.fill(); g.strokeStyle = "rgba(255,255,255,.85)"; g.lineWidth = 1.2; g.stroke(); g.restore(); }
    for (let i = 0; i < 30; i++) { const a = 2 * Math.PI * rn(i + 200), rr = R * (0.6 + 0.5 * rn(i + 230)) + (30 + 50 * rn(i + 260)) * nr; g.globalAlpha = (1 - q) * rn(i + 290); g.fillStyle = "#FFFFFF"; g.beginPath(); g.arc(x + rr * Math.cos(a), y + rr * Math.sin(a), 1.5 + 2.5 * rn(i + 320), 0, 2 * Math.PI); g.fill(); }   // chispas
    g.restore(); } }

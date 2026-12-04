// ===== RECETAS DEL 29-NOV · estudio de las 34 refs de subtítulos de Juan (Kelsie Blevins + pines) =====
// Fuente: ~/EditorVideosPro/cache/estudio_nov29/analisis/grupo_1–7/ (7 analistas, lupas a 30 cps).
// Juan: «quiero que edites los videos igual que estos… cómo llegan, cómo salen, cómo llegan de los lados… los zoom».
// Letra (Juan, 29-nov): SLB = SF Pro Bold (#3) para subtítulos y grandes · SLHI = Heavy Italic (#8) para énfasis ·
//   SLUI = Ultralight Italic (#4) solo para cositas pequeñas. Siempre −1 (animaTexto ya lo aplica).
// Se carga DESPUÉS de animaciones.js: amplía ANI_E / ANI_S y agrega piezas compuestas.

// ---------- entradas nuevas (keyframes medidos) ----------
Object.assign(ANI_E, {
  // T1 Kelsie «enfoque en su sitio» (DerKq 0,00 · 1,07): opacidad .10→1 y desenfoque 14→0 en 6 c, escala 1,05→1
  enfoqueSitio: {dur: 6, dir: [0, 0], f: n => { const s = lerp(1.05, 1, eo(n / 5)); return {al: _kf([0.10, 0.25, 0.45, 0.70, 0.90, 1], n), bl: _kf([14, 10, 6, 3, 1, 0], n), sx: s, sy: s}; }},
  // T1 corta (palabras chicas del bloque): .25/.6/.9/1 · 8/3/0/0
  enfoqueCorto: {dur: 4, dir: [0, 0], f: n => ({al: _kf([0.25, 0.6, 0.9, 1], n), bl: _kf([8, 3, 0, 0], n)})},
  // T2 «estela lateral» (DfZrB 0,00 · DeO53 0,00): el borde entra desde −20 % del ancho en 6 c, desenfoque de lado 35→0, expo-out
  estelaIzq: {dur: 6, dir: [1, 0], f: n => ({x: -1080 * 0.20 * _fr(0.55, n, 6), bx: _kf([35, 25, 12, 6, 3, 1, 0], n), al: lerp(0.8, 1, cl(n / 3))})},
  estelaDer: {dur: 6, dir: [-1, 0], f: n => ({x: 1080 * 0.20 * _fr(0.55, n, 6), bx: _kf([35, 25, 12, 6, 3, 1, 0], n), al: lerp(0.8, 1, cl(n / 3))})},
  // T7 «golpe desde cerca» (DfZrB 9,70 «1%»): escala 1,35/1,12/1,03/1 con desenfoque 25/8/2/0, con el corte en el cuadro 0
  golpeCerca: {dur: 4, dir: [0, 0], f: n => { const s = _kf([1.35, 1.12, 1.03, 1], n); return {sx: s, sy: s, bl: _kf([25, 8, 2, 0], n), al: _kf([0.8, 1, 1, 1], n)}; }},
  // T9 «kicker que baja» (Dc_Eq ×9): y −5/−3/−2/−0,5/0 % del alto, opacidad .45→1, desenfoque 4→0; vida = deriva hacia abajo
  kicker: {dur: 5, dir: [0, 0.7], f: n => ({y: -1920 * _kf([0.05, 0.03, 0.02, 0.005, 0], n), al: lerp(0.45, 1, cl(n / 4)), bl: 4 * cl(1 - n / 4)})},
  // T9 inverso (DdGs8 0,00 «Every,»): sube 14 % en 6 c
  subeKicker: {dur: 6, dir: [0, -0.7], f: n => ({y: 1920 * 0.14 * _fr(0.5, n, 6), al: lerp(0.4, 1, cl(n / 4)), bl: 6 * cl(1 - n / 5)})},
  // T8 «brota y sigue creciendo» (DeO53 4,00): escala .65/.82/.90 en 4 c + .90→1 lineal en 11 c; el color llega después
  brotaCrece: {dur: 15, dir: [0, 0], f: n => { const s = n < 3 ? _kf([0.65, 0.82, 0.90], n) : lerp(0.90, 1, (n - 3) / 12); return {sx: s, sy: s, tono: eo(cl(n / 7)), al: cl(0.45 + n / 3)}; }},
  // T6 «revelado en su sitio» (DdGs8 2,40): seco o .3→1 en 2 c, en la posición final reservada
  aparece: {dur: 2, dir: [0, 0], f: n => ({al: _kf([0.3, 1], n)})},
});

// ---------- salidas nuevas ----------
Object.assign(ANI_S, {
  // T3 «estela de salida» (espejo de la entrada, ease-in): x +1/+3/+8/+20/+30/+42 % · desenfoque de lado 4→30
  estelaSale: {dur: 7, f: (n, E, o) => { const d = o.lado || (E.dir && E.dir[0]) || 1; return {x: d * 1080 * _kf([0, 0.01, 0.03, 0.08, 0.20, 0.30, 0.42], n), bx: _kf([0, 4, 10, 20, 30, 30, 30], n), al: _kf([1, 1, 1, 1, 0.7, 0.3, 0], n)}; }},
  // T16 «se deshace» (DerKq 0,93): 1 → .4 → 0 con desenfoque 10 en 2–3 c
  deshace: {dur: 3, f: n => ({al: _kf([1, 0.4, 0], n), bl: _kf([0, 10, 14], n), sx: 1 + 0.02 * n, sy: 1 + 0.02 * n})},
  // T16 fundido largo (DeO53 1,63)
  fundido: {dur: 5, f: n => ({al: _kf([0.8, 0.6, 0.45, 0.25, 0], n)})},
  // T16 «cae y se apaga» (Dc_Eq 22,33): baja 4 % y se apaga en 4 c
  caeApaga: {dur: 4, f: n => ({y: 1920 * 0.04 * eo(n / 4), al: lerp(0.5, 0, n / 4)})},
  // T10 «relevo vertical» (Dc_Eq 13,33): el bloque viejo baja +4 %, se apaga a .5 y se destiñe mientras el nuevo ya entra arriba
  relevo: {dur: 5, f: n => ({y: 1920 * 0.04 * eo(n / 5), al: _kf([1, 0.75, 0.5, 0.25, 0], n), tono: 1 - cl(n / 3), bl: 2 * n / 5})},
  // T5 «estrobo de salida» (DfZrB 1,17): on/off/on/off
  estroboSale: {dur: 4, f: n => ({al: [1, 0, 1, 0][Math.min(3, Math.floor(n))]})},
});

// ---------- medir una palabra igual que animaTexto (−1 entre letras, espacio normal entre palabras) ----------
function _mideNov(txt, fam, fs, wght) {
  const [, m] = _cv113("nov_m", 8, 8); m.font = `${wght ? wght + " " : ""}${fs}px ${fam}`; m.letterSpacing = `${(_trkANI({}) * fs).toFixed(2)}px`; m.wordSpacing = `${(-_trkANI({}) * fs).toFixed(2)}px`;
  return m.measureText(txt).width;
}

// ---------- el texto grande vive EN LA TOMA (Kelsie T14 · «pegado al plano») ----------
// Coordenadas = las de la toma a zoom 1. El zoom de cámara (ZOOM_P/FOCO_P) lo agranda, lo encoge o se lo lleva con ella.
function enPlano(g, fn) {
  const G = window.__G; g.save();
  if (G && G.full && G.s) { const k = G.s / 0.8; g.translate(G.dx, G.dy); g.scale(k, k); }
  try { fn(); } finally { g.restore(); }
}

// ---------- BLOQUE EN ESCALERA (la composición de Kelsie, siempre la misma) ----------
// kicker chico arriba a la izquierda (SLUI o SLB pequeño), pisando la cabeza de la grande (~20 %) · GRANDE (única con color) ·
// complemento abajo a la derecha pisando la base (interlineado −20 %). El kicker entra primero; la grande 4–8 c después; el complemento 2–3 c después.
// o = {t0, t1, x (centro), y (base de la grande), grande: {txt, fam, fs, col, wght, entrada, acabado}, kicker: {txt, fam, fs, col}, comp: {txt, fam, fs, col},
//      adelanto (c, kicker antes de la grande, def 5), retardoComp (c, def 3), salida, sombra, pops}
function bloqueEscalera(g, t, o) {
  const G = o.grande, K = o.kicker, C = o.comp, f0 = o.t0;
  const gfs = G.fs || 220, gfam = G.fam || "SLB";
  let gw = _mideNov(G.txt, gfam, gfs, G.wght); const am = o.anchoMax || 980; const gfsR = gw > am ? Math.floor(gfs * am / gw) : gfs; gw = _mideNov(G.txt, gfam, gfsR, G.wght);
  const izq = o.x - gw / 2, der = o.x + gw / 2, cap = 0.70 * gfsR;
  const sombra = o.sombra === false ? null : (o.sombra || {c: "rgba(0,0,0,.38)", blur: gfsR * 0.10, dy: gfsR * 0.03});
  const sal = o.salida || "deshace", dir = o.dir;
  const tK = f0 - (o.adelanto ?? 5) / 30, tC = f0 + (o.retardoComp ?? 3) / 30;
  if (K) { const kfs = K.fs || Math.round(gfsR * 0.30);
    animaTexto(g, t, {txt: K.txt, x: izq + (K.dx || 0), y: o.y - cap - kfs * 0.08, fs: kfs, fam: K.fam || "SLUI", col: K.col || "#FFFFFF", alin: "left", t0: tK, t1: o.t1, entrada: K.entrada || "kicker", vida: "deriva", salida: sal, dir, sombra: K.sombra ?? (sombra && {c: "rgba(0,0,0,.6)", blur: Math.max(10, kfs * 0.12), dy: kfs * 0.035}), pops: o.pops}); }   // la delgada necesita más sombra (o la del fondo: K.sombra)
  animaTexto(g, t, {txt: G.txt, x: o.x, y: o.y, fs: gfsR, fam: gfam, wght: G.wght, col: G.col || "#FFFFFF", colIni: G.colIni, alin: "center", t0: f0, t1: o.t1, entrada: G.entrada || "enfoqueSitio", vida: G.vida || "deriva", salida: sal, dir, acabado: G.acabado, sombra, anchoMax: am, pops: o.pops});
  if (C) { const cfs = C.fs || Math.round(gfsR * 0.26);
    animaTexto(g, t, {txt: C.txt, x: der + (C.dx || 0), y: o.y + cfs * 0.62, fs: cfs, fam: C.fam || "SLB", col: C.col || "#FFFFFF", alin: "right", t0: tC, t1: o.t1, entrada: C.entrada || "enfoqueCorto", vida: "deriva", salida: sal, dir, sombra: sombra && {...sombra, blur: cfs * 0.12, dy: cfs * 0.04}, pops: o.pops}); }
}

// ---------- CINTA TRANSPORTADORA (DeO53 5,6–6,9): cada palabra entra con estela por un lado y sale por el otro; 1–2 c de solape ----------
// items = [{txt, t0, t1}] ; o = {x, y, fs, fam, col, acento: {i: col}} — los lados se alternan solos
function cintaLateral(g, t, items, o) {
  items.forEach((it, i) => { const deIzq = (i % 2 === 0) !== !!o.empiezaDer;
    animaTexto(g, t, {txt: it.txt, x: o.x, y: o.y, fs: it.fs || o.fs || 170, fam: it.fam || o.fam || "SLB", col: (o.acento && o.acento[i]) || it.col || o.col || "#FFFFFF", alin: "center",
      t0: it.t0, t1: it.t1, entrada: deIzq ? "estelaIzq" : "estelaDer", vida: "deriva", salida: "estelaSale", lado: deIzq ? 1 : -1,
      sombra: o.sombra ?? {c: "rgba(0,0,0,.38)", blur: 18, dy: 6}, anchoMax: o.anchoMax || 980}); });
}

// ---------- SUBTÍTULO CHICO ----------
// T12 corte seco (el 95 % de los subtítulos de Kelsie): 1–2 palabras, SF Pro Bold blanca, en el pecho (y 47–54 %), sin animación ni sonido.
// T13 «se escribe gris → blanco» (Dc_Eq): la palabra nueva entra al 45 % de blanco y llega a 100 % en 2 c; la línea se recentra; máx. 3 palabras.
// pal = [{texto, inicio_s, fin_s}] (palabras del programa) · o = {y, fs, fam, col, modo: "corte" | "gris", max (palabras por línea), oculto: Set de índices, rojo: Set, colRojo, sombra}
function subChico(g, t, pal, o) {
  const max = o.max || 2, fs = o.fs || 58, fam = o.fam || "SLB", y = o.y ?? 1920 * 0.50;
  // trozos: grupos de ≤ max palabras que se cortan en puntuación o pausas > 0,25 s
  if (!subChico._c || subChico._c.pal !== pal || subChico._c.max !== max) { const T = []; let cur = [];
    pal.forEach((w, i) => { cur.push(i); const fin = /[.,;:?!]$/.test(w.texto) || cur.length >= max || (pal[i + 1] && pal[i + 1].inicio_s - w.fin_s > 0.25); if (fin) { T.push(cur); cur = []; } });
    if (cur.length) T.push(cur); subChico._c = {pal, max, T}; }
  const T = subChico._c.T;
  const k = T.findIndex((tr, j) => t >= pal[tr[0]].inicio_s && (j + 1 >= T.length ? t < pal[tr[tr.length - 1]].fin_s + 0.35 : t < pal[T[j + 1][0]].inicio_s));
  if (k < 0) return; const tr = T[k].filter(i => !(o.oculto && o.oculto.has(i))); if (!tr.length) return;
  const vis = o.modo === "gris" ? tr.filter(i => t >= pal[i].inicio_s - 0.02) : tr; if (!vis.length) return;
  const txts = vis.map(i => pal[i].texto.replace(/[.,;:]$/, "").toLowerCase());
  const [, m] = _cv113("nov_sub", 8, 8); m.font = `${fs}px ${fam}`; m.letterSpacing = `${(_trkANI({}) * fs).toFixed(2)}px`;
  const esp = m.measureText(" ").width - _trkANI({}) * fs, ws = txts.map(s => m.measureText(s).width), W = ws.reduce((a, b) => a + b, 0) + esp * (ws.length - 1);
  let x = 540 - W / 2; g.save(); g.font = `${fs}px ${fam}`; g.letterSpacing = `${(_trkANI({}) * fs).toFixed(2)}px`; g.textBaseline = "alphabetic"; g.textAlign = "left";
  const sb = o.sombra ?? {c: "rgba(0,0,0,.45)", blur: fs * 0.14, dy: fs * 0.04}; if (sb) { g.shadowColor = sb.c; g.shadowBlur = sb.blur; g.shadowOffsetY = sb.dy; }
  vis.forEach((i, j) => { let a = 1; if (o.modo === "gris") { const n = (t - pal[i].inicio_s) * 30; a = n < 0 ? 0.45 : lerp(0.45, 1, cl(n / 2)); }
    const rojo = o.rojo && o.rojo.has(i);
    g.fillStyle = rojo ? (o.colRojo || "#F70C43") : `rgba(255,255,255,${a.toFixed(3)})`; if (!rojo && o.col && o.col !== "#FFFFFF") { g.globalAlpha = a; g.fillStyle = o.col; }
    g.fillText(txts[j], x, y); g.globalAlpha = 1; x += ws[j] + esp; });
  g.restore();
}

// ---------- DESTELLO (X1): blanco o cálido entre tomas; la palabra nueva ya viene dentro de la toma entrante ----------
function destelloNov(g, t, t0, o = {}) {
  const n = (t - t0) * 30; if (n < -2 || n > 9) return;
  const a = n < 0 ? lerp(0, 0.6, (n + 2) / 2) : _kf([0.8, 0.55, 0.35, 0.2, 0.1, 0.05, 0.02, 0], n);
  g.save(); g.globalCompositeOperation = "screen"; g.fillStyle = o.calido ? `rgba(255,214,160,${a})` : `rgba(255,255,255,${a})`; g.fillRect(0, 0, 1080, 1920); g.restore();
}

// ---------- TRAZO A MANO (DerKq 57,43): elipse roja de 4 px que se dibuja en 5 c, con una cola que se pasa ----------
function trazoMano(g, t, o) {
  const n = (t - o.t0) * 30; if (n < 0 || (o.t1 && t > o.t1)) return;
  const q = eo(cl(n / 5)), A = 2 * Math.PI * (1.12 * q), rx = o.rx, ry = o.ry, r0 = -0.6;
  g.save(); g.strokeStyle = o.col || "#F70C43"; g.lineWidth = o.ancho || 6; g.lineCap = "round"; if (o.glow) { g.shadowColor = o.col || "#F70C43"; g.shadowBlur = o.glow; } g.beginPath();
  for (let k = 0; k <= 60; k++) { const a = r0 + A * k / 60, w = 1 + 0.06 * Math.sin(a * 1.5); const px = o.x + rx * w * Math.cos(a), py = o.y + ry * w * Math.sin(a) + (k / 60) * ry * 0.12; k ? g.lineTo(px, py) : g.moveTo(px, py); }
  g.stroke(); g.restore();
}

// ---------- CÁMARA (Kelsie C1–C5): multiplicadores para ZOOM_P ----------
// zoom out que encoge el bloque recién armado: 1,40 → 1 en 6 c (ease-in-out), JUSTO después de que el bloque termina de entrar
function camZoomOut(t, tA, de = 1.40, a = 1, n = 6) { const q = (t - tA) * 30 / n; return q < 0 ? de : q >= 1 ? a : lerp(de, a, eio(q)); }
// empuje lento después del golpe: 1 → 1,12 en 11 c (ease-out)
function camEmpuje(t, tA, a = 1.12, n = 11) { const q = (t - tA) * 30 / n; return q <= 0 ? 1 : lerp(1, a, eo(cl(q))); }
// punch-in digital rápido: 1 → 1,25 en 3 c
function camPunch(t, tA, a = 1.25, n = 3) { const q = (t - tA) * 30 / n; return q <= 0 ? 1 : lerp(1, a, eo(cl(q))); }

// ================= SEGUNDA TANDA (grupos 2–7) =================
Object.assign(ANI_E, {
  // E8 «desde el borde con color que se asienta» (DfCU @30,83 «UP»): x −60/−25/−5/0 %, desenfoque de lado 20→0, color frío → acento (o.colIni = azul marino)
  desdeBorde: {dur: 5, dir: [1, 0], f: n => ({x: -1080 * _kf([0.60, 0.25, 0.05, 0.01, 0], n), bx: _kf([20, 12, 5, 2, 0], n), tono: _kf([0, 0.3, 0.7, 0.9, 1], n), al: cl(0.6 + n / 2)})},
  // E9 «desde el lente» (DfCU @48,57): escala 5→1 en 10 c SIN desenfoque, ancla en el centro final
  lente: {dur: 10, dir: [0, 0], f: n => { const s = _kf([5, 3.2, 2, 1.55, 1.4, 1.25, 1.15, 1.08, 1.03, 1], n); return {sx: s, sy: s, al: cl(0.45 + n / 3)}; }},
  // «apila» (1006 @0,17): sube 5 % del alto con frenada, opacidad en 2 c, sin escala; las piezas viejas quietas
  apila: {dur: 6, dir: [0, -0.4], f: n => ({y: 1920 * 0.05 * _fr(0.55, n, 6), al: cl(n / 2 + 0.15)})},
  // línea con estela vertical (DgNP @3,20): desenfoque vertical 20/8/0 y opacidad .4/.8/1 en 3 c
  rayaVertical: {dur: 3, dir: [0, 0], f: n => ({by: _kf([20, 8, 0], n), al: _kf([0.4, 0.8, 1], n)})},
  // E2 «enfoque vertical con meseta» (Casas @24,40 «Tiempo»): 13 c, se queda un rato en 7 px antes de limpiarse
  enfoqueMeseta: {dur: 13, dir: [0, 0], f: n => ({by: _kf([10, 8, 7, 7, 7, 6, 5, 4, 3, 2, 1, 0, 0], n), al: _kf([0.25, 0.40, 0.45, 0.45, 0.45, 0.6, 0.7, 0.8, 0.9, 0.95, 1, 1, 1], n)})},
});
Object.assign(ANI_L, {
  // E5 «parpadeo aleatorio por letra» (Casas @2,20 «Historia»): orden al azar repartido en ~10 c; cada letra prende/apaga 1–2 veces con desenfoque 3→0
  parpadeo: {paso: 10, orden: "azar", dur: 6, dir: [0, 0], f: n => ({al: _kf([0.6, 0, 1, 0.35, 1, 1], n), bl: _kf([3, 2, 1, 1, 0, 0], n)})},
});
Object.assign(ANI_S, {
  // S3 «persiana vertical» (Ded3 @15,0): baja 2 %, desenfoque vertical 6→20, se apaga en 5 c
  persiana: {dur: 5, f: n => ({y: 1920 * 0.02 * eo(n / 5), by: _kf([6, 12, 15, 20, 20], n), al: _kf([1, 0.75, 0.5, 0.25, 0], n)})},
  // S4 «se hunde detrás de ella» (Ded3 @36,57): cae +16 % acelerando con desenfoque 1→18 (la persona va encima)
  hunde: {dur: 6, f: n => ({y: 1920 * _kf([0, 0.02, 0.05, 0.09, 0.13, 0.16], n), bl: _kf([1, 4, 8, 12, 18, 18], n), al: _kf([1, 1, 0.85, 0.6, 0.3, 0], n)})},
  // salida de «salta de lado» (DgNP @3,83): .6/.35/.15/0 en 4 c
  apaga4: {dur: 4, f: n => ({al: _kf([0.6, 0.35, 0.15, 0], n)})},
});

// ---------- FRASE EN SU SITIO, PALABRA POR PALABRA (DdGs8 @2,40 «AND THIS IS IT»): cada palabra aparece con la voz en su posición final reservada ----------
// o = {x (centro de la línea), y, fs, fam, col, palabras: [{txt, t, col?, fam?}], t1, salida, sombra, entrada}
function fraseReservada(g, t, o) {
  const fs = o.fs || 110, fam = o.fam || "SLB", esp = _mideNov(" ", fam, fs) - _trkANI({}) * fs;
  const ws = o.palabras.map(p => _mideNov(p.txt, p.fam || fam, fs)), W = ws.reduce((a, b) => a + b, 0) + esp * (ws.length - 1);
  let x = o.x - W / 2;
  o.palabras.forEach((p, i) => { animaTexto(g, t, {txt: p.txt, x, y: o.y, fs, fam: p.fam || fam, col: p.col || o.col || "#FFFFFF", alin: "left", t0: p.t, t1: o.t1, entrada: o.entrada || "aparece", vida: o.vida || "deriva", dir: o.dir || [0, -0.3], salida: o.salida || "persiana", sombra: o.sombra ?? {c: "rgba(0,0,0,.38)", blur: fs * 0.1, dy: fs * 0.03}, anchoMax: 2000}); x += ws[i] + esp; });
}

// ---------- RELEVO POR LETRAS EN EL MISMO SITIO (Casas @32,80 «Calma → Estatus»): la vieja se apaga letra a letra de izquierda a derecha y la nueva prende con 1 c de desfase; 6 c, sin moverse ----------
// o = {x, y, fs, fam, col, viejo, nuevo, t0 (entra la vieja), tc (relevo), t1 (sale la nueva), sombra, entradaVieja, salida}
function relevoLetras(g, t, o) {
  const fs = o.fs || 200, fam = o.fam || "SLB", nC = (t - o.tc) * 30;
  if (nC < 0) { animaTexto(g, t, {txt: o.viejo, x: o.x, y: o.y, fs, fam, col: o.col, alin: "center", t0: o.t0, entrada: o.entradaVieja || "enfoqueSitio", vida: "quieta", sombra: o.sombra}); return; }
  if (o.t1 !== undefined && t >= o.t1) { animaTexto(g, t, {txt: o.nuevo, x: o.x, y: o.y, fs, fam, col: o.col, alin: "center", t0: o.tc, t1: o.t1, entrada: "seco", vida: "quieta", salida: o.salida || "persiana", sombra: o.sombra}); return; }
  const dib = (txt, aDe) => { const L = [...txt], W = _mideNov(txt, fam, fs); let x = o.x - W / 2;
    g.save(); g.font = `${fs}px ${fam}`; g.letterSpacing = `${(_trkANI({}) * fs).toFixed(2)}px`; g.textBaseline = "alphabetic"; g.fillStyle = o.col || "#FFFFFF";
    const sb = o.sombra ?? {c: "rgba(0,0,0,.38)", blur: fs * 0.1, dy: fs * 0.03}; if (sb) { g.shadowColor = sb.c; g.shadowBlur = sb.blur; g.shadowOffsetY = sb.dy; }
    L.forEach((ch, i) => { const a = aDe(i); if (a > 0.01) { g.globalAlpha = a; g.fillText(ch, x, o.y); } x += _mideNov(L.slice(0, i + 1).join(""), fam, fs) - _mideNov(L.slice(0, i).join(""), fam, fs); });
    g.restore(); };
  dib(o.viejo, i => _kf([1, 0.6, 0.3, 0], nC - i));
  dib(o.nuevo, i => _kf([0, 0.4, 0.7, 1], nC - i - 1));
}

// ---------- COMENTARIOS REALES (Facebook / WhatsApp) que se abren girando en Y (472878 @14,63): 90→0° en 5 c, escalonados; bajan al 50 % cuando entra la palabra grande ----------
// o = {id, tipo: "fb" | "wa", x, y (centro), w, nombre, texto, hace ("2 h"), reacciones, colAv, ini, t0, t1, tBaja}
function _envuelve(x, txt, maxW) { const ps = txt.split(" "), L = []; let cur = ""; for (const p of ps) { const prueba = cur ? cur + " " + p : p; if (x.measureText(prueba).width > maxW && cur) { L.push(cur); cur = p; } else cur = prueba; } if (cur) L.push(cur); return L; }
function comentarioRed(g, t, o) {
  const n = (t - o.t0) * 30; if (n < 0) return;
  let al = 1; if (o.tBaja !== undefined) al = lerp(1, 0.5, cl((t - o.tBaja) * 30 / 2)); if (o.t1 !== undefined) { const ns = (t - o.t1) * 30; if (ns >= 4) return; if (ns > 0) al *= 1 - ns / 4; }
  const w = o.w || 560, P = 28, fsN = 30, fsT = 31, fsM = 24;
  const [, m] = _cv113("nov_cmm", 8, 8); m.font = `${fsT}px SLR`; const lineas = _envuelve(m, o.texto, w - (o.tipo === "fb" ? 150 : 70));
  const hB = (o.tipo === "fb" ? 62 : 58) + lineas.length * fsT * 1.25 + (o.tipo === "wa" ? 26 : 0), h = hB + (o.tipo === "fb" ? 64 : 24) + 2 * P;
  const [T, x] = _cv113("nov_cm_" + o.id, w + 2 * P, h); x.clearRect(0, 0, w + 2 * P, h);
  x.save(); x.shadowColor = "rgba(0,0,0,.25)"; x.shadowBlur = 22; x.shadowOffsetY = 6;
  if (o.tipo === "fb") {
    x.fillStyle = "#FFFFFF"; x.beginPath(); x.roundRect(P, P, w, h - 2 * P, 32); x.fill(); x.restore();
    const ax = P + 26, ay = P + 26; x.fillStyle = o.colAv || "#5B7FD6"; x.beginPath(); x.arc(ax + 34, ay + 34, 34, 0, 2 * Math.PI); x.fill();   // avatar con iniciales (sin caras inventadas)
    x.fillStyle = "#FFF"; x.font = `600 28px SLB`; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(o.ini || o.nombre[0], ax + 34, ay + 36); x.textAlign = "left"; x.textBaseline = "alphabetic";
    const bx = ax + 84, bw = w - 26 - 84 - 20; x.fillStyle = "#F0F2F5"; x.beginPath(); x.roundRect(bx, ay - 4, bw, hB, 30); x.fill();
    x.fillStyle = "#050505"; x.font = `${fsN}px SLB`; x.letterSpacing = "-0.3px"; x.fillText(o.nombre, bx + 24, ay + 38);
    x.font = `${fsT}px SLR`; lineas.forEach((l, i) => x.fillText(l, bx + 24, ay + 38 + 42 + i * fsT * 1.25));
    x.fillStyle = "#65676B"; x.font = `${fsM}px SLB`; x.fillText(`${o.hace || "2 h"}     Me gusta     Responder`, bx + 24, ay - 4 + hB + 38);
    if (o.reacciones) { const rx = bx + bw - 70, ry = ay - 4 + hB - 14; x.save(); x.shadowColor = "rgba(0,0,0,.18)"; x.shadowBlur = 6; x.fillStyle = "#FFF"; x.beginPath(); x.roundRect(rx, ry, 84, 36, 18); x.fill(); x.restore();
      x.fillStyle = "#1877F2"; x.beginPath(); x.arc(rx + 18, ry + 18, 13, 0, 2 * Math.PI); x.fill(); x.fillStyle = "#F33E58"; x.beginPath(); x.arc(rx + 36, ry + 18, 13, 0, 2 * Math.PI); x.fill();
      x.fillStyle = "#65676B"; x.font = `22px SLR`; x.fillText(String(o.reacciones), rx + 54, ry + 26); }
  } else {   // burbuja de WhatsApp (recibida): blanca con colita, nombre de color, hora gris abajo a la derecha
    x.fillStyle = "#FFFFFF"; x.beginPath(); x.roundRect(P + 14, P, w - 14, h - 2 * P, 22); x.fill();
    x.beginPath(); x.moveTo(P + 14, P + 4); x.lineTo(P - 2, P); x.quadraticCurveTo(P + 8, P + 18, P + 14, P + 30); x.fill(); x.restore();
    x.fillStyle = o.colNombre || "#1F7AEC"; x.font = `${fsN}px SLB`; x.letterSpacing = "-0.3px"; x.fillText(o.nombre, P + 40, P + 46);
    x.fillStyle = "#111B21"; x.font = `${fsT}px SLR`; lineas.forEach((l, i) => x.fillText(l, P + 40, P + 46 + 44 + i * fsT * 1.25));
    x.fillStyle = "#667781"; x.font = `22px SLR`; x.textAlign = "right"; x.fillText(o.hora || "10:42 a. m.", P + w - 22, h - P - 16); x.textAlign = "left";
  }
  const ry = _kf([90, 70, 50, 30, 10, 0], n);
  g.save(); g.globalAlpha = al; const X = o.x - (w + 2 * P) / 2, Y = o.y - h / 2;
  if (ry > 0.5) _proyecta3D(g, T, X, Y, 0, ry, 0.5); else g.drawImage(T, X, Y);
  g.restore();
}

// ---------- FOTO REAL QUE SE MATERIALIZA POR BLOQUES (692358 @11,83): marco blanco 4 %, 8 c de entrada (fantasma → mosaico al azar → pixelado → nítida); salida al revés con corrimiento ----------
// o = {id, im (imagen), x, y (centro), w, h, t0, t1, rot (grados), etiqueta}
function fotoPixela(g, t, o) {
  const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 8) return;
  const im = o.im; if (!im || !(im.naturalWidth || im.width)) return;
  const bw = Math.round(o.w * 0.04), W = o.w + 2 * bw, H = o.h + 2 * bw, iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, esc = Math.max(o.w / iw, o.h / ih);
  const [F, fx] = _cv113("nov_fp_" + o.id, W, H); fx.clearRect(0, 0, W, H); fx.fillStyle = "#FFFFFF"; fx.fillRect(0, 0, W, H);
  fx.save(); fx.beginPath(); fx.rect(bw, bw, o.w, o.h); fx.clip(); fx.drawImage(im, bw + (o.w - iw * esc) / 2, bw + (o.h - ih * esc) / 2, iw * esc, ih * esc); fx.restore();
  if (o.etiqueta) { fx.font = `22px SLR`; fx.fillStyle = "rgba(255,255,255,.92)"; fx.shadowColor = "rgba(0,0,0,.6)"; fx.shadowBlur = 6; fx.fillText(o.etiqueta, bw + 14, bw + o.h - 14); fx.shadowBlur = 0; }
  const q = ns >= 0 ? 8 - ns : Math.min(n, 8);   // estado 0..8 (la salida corre al revés)
  const pix = q >= 8 ? 0 : q >= 7 ? 2 : 14;
  let S = F; if (pix) { const [Pq, px] = _cv113("nov_fpq", Math.max(1, Math.round(W / pix)), Math.max(1, Math.round(H / pix))); px.imageSmoothingEnabled = true; px.clearRect(0, 0, Pq.width, Pq.height); px.drawImage(F, 0, 0, Pq.width, Pq.height);
    const [Pb, pb] = _cv113("nov_fpb", W, H); pb.imageSmoothingEnabled = false; pb.clearRect(0, 0, W, H); pb.drawImage(Pq, 0, 0, W, H); S = Pb; }
  g.save(); g.translate(o.x, o.y); g.rotate((o.rot || 0) * Math.PI / 180); g.shadowColor = "rgba(0,0,0,.30)"; g.shadowBlur = 16; g.shadowOffsetY = 8;
  if (q < 1) { g.globalAlpha = 0.3 * cl(q + 0.3); g.fillStyle = "#FFF"; g.fillRect(-W / 2, -H / 2, W, H); }
  else if (q < 7) { const C = 8, R_ = 10, k = Math.round((q - 1) / 6 * C * R_), cw = W / C, ch = H / R_;   // rejilla 8×10 que se enciende al azar (~13 bloques por cuadro)
    const ord = [...Array(C * R_).keys()].sort((a, b) => R(a * 2.71 + 5) - R(b * 2.71 + 5));
    for (let j = 0; j < k; j++) { const b = ord[j], cx_ = b % C, cy_ = Math.floor(b / C), jx = ns >= 0 && R(b * 1.3) > 0.7 ? (R(b * 9.1) - 0.5) * 0.06 * W : 0;
      g.drawImage(S, cx_ * cw, cy_ * ch, cw + 0.5, ch + 0.5, -W / 2 + cx_ * cw + jx, -H / 2 + cy_ * ch, cw + 0.5, ch + 0.5); } }
  else g.drawImage(S, -W / 2, -H / 2);
  g.restore();
}

// ---------- NOTIFICACIÓN iOS BLANCA que llega desde la derecha («lo que se dice, se ve», 877920) ----------
// o = {x, y (centro), w, app, titulo, texto, icono: (ctx, cx, cy, r) => dibuja, t0, t1}
function notiNov(g, t, o) {
  const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 6) return;
  const w = o.w || 860, h = 170, dx = 1080 * 0.6 * _fr(0.62, n, 9) + (ns > 0 ? 1080 * 0.7 * Math.pow(ns / 6, 2) : 0);
  g.save(); g.translate(o.x - w / 2 + dx, o.y - h / 2); g.globalAlpha = cl(0.4 + n / 3) * (ns > 0 ? 1 - ns / 6 : 1);
  g.shadowColor = "rgba(0,0,0,.28)"; g.shadowBlur = 30; g.shadowOffsetY = 10; g.fillStyle = "rgba(250,250,252,.96)"; g.beginPath(); g.roundRect(0, 0, w, h, 44); g.fill(); g.shadowColor = "transparent";
  g.fillStyle = o.colIcono || "#F70C43"; g.beginPath(); g.roundRect(30, 38, 94, 94, 22); g.fill(); if (o.icono) o.icono(g, 77, 85, 30);
  g.fillStyle = "#0B0B0F"; g.font = `34px SLB`; g.letterSpacing = "-0.34px"; g.fillText(o.titulo, 150, 78);
  g.fillStyle = "#3A3A40"; g.font = `31px SLR`; g.fillText(o.texto, 150, 124);
  g.fillStyle = "#8A8A90"; g.font = `24px SLR`; g.textAlign = "right"; g.fillText(o.hora || "ahora", w - 34, 70); g.textAlign = "left";
  g.restore();
}
// huella (para mascotas): 4 dedos + almohadilla, en blanco
function iconoHuella(g, cx, cy, r) { g.save(); g.fillStyle = "#FFFFFF"; [[-0.62, -0.38, 0.22], [-0.22, -0.72, 0.24], [0.22, -0.72, 0.24], [0.62, -0.38, 0.22]].forEach(([a, b, s]) => { g.beginPath(); g.ellipse(cx + a * r, cy + b * r, s * r, s * r * 1.2, 0, 0, 2 * Math.PI); g.fill(); });
  g.beginPath(); g.ellipse(cx, cy + 0.28 * r, 0.52 * r, 0.42 * r, 0, 0, 2 * Math.PI); g.fill(); g.restore(); }

// ---------- TARJETA FINAL LAVADA A BLANCO (673640 @28,87): texto y logo aparecen al 20 % sobre el video; capa blanca 0→100 % en 15 c (lineal) mientras el texto llega al 100 % ----------
// o = {logo (img), lineas: [{txt, fam, fs, col, y, tr (tracking en em)}], logoY, logoW}
function finalLavado(g, t, t0, o) {
  const n = (t - t0) * 30; if (n < 0) return; const q = cl(n / 15);
  g.save(); g.fillStyle = `rgba(255,255,255,${q.toFixed(3)})`; g.fillRect(0, 0, 1080, 1920); g.restore();
  const a = lerp(0.2, 1, q);
  g.save(); g.globalAlpha = a;
  if (o.logo && (o.logo.naturalWidth || o.logo.width)) { const lw = o.logoW || 520, lh = lw * (o.logo.naturalHeight || o.logo.height) / (o.logo.naturalWidth || o.logo.width); g.drawImage(o.logo, 540 - lw / 2, (o.logoY || 760) - lh / 2, lw, lh); }
  (o.lineas || []).forEach(L => { g.font = `${L.fs}px ${L.fam || "SLB"}`; g.letterSpacing = `${((L.tr ?? -0.01) * L.fs).toFixed(2)}px`; g.fillStyle = L.col || "#121C2E"; g.textAlign = "center"; g.fillText(L.txt, 540, L.y); });
  g.restore();
}

// ---------- SUBTÍTULO FIJO (crítico de subtítulos, 30-nov): lista cerrada, tiempos de la VOZ REAL (CTC), corte seco en cuadro entero ----------
// Con render a 60 cps las 2 muestras de un cuadro deben mostrar el MISMO subtítulo (si no, el tmix deja 2 subtítulos encimados): se cuantiza t al cuadro de 30.
// lista = [{txt, a, b}] en segundos · o = {y, fs, fam, sombra}
function subFijo(g, t, lista, o) {
  const tq = Math.floor(t * 30 + 1e-6) / 30, s = lista.find(x => tq >= x.a - 1e-6 && tq < x.b - 1e-6); if (!s) return;
  const fs = o.fs || 54, fam = o.fam || "SLB";
  g.save(); g.font = `${fs}px ${fam}`; g.letterSpacing = `${(_trkANI({}) * fs).toFixed(2)}px`; g.wordSpacing = `${(-_trkANI({}) * fs).toFixed(2)}px`; g.textAlign = "center"; g.textBaseline = "alphabetic";
  const sb = o.sombra ?? {c: "rgba(0,0,0,.55)", blur: fs * 0.16, dy: fs * 0.04}; g.shadowColor = sb.c; g.shadowBlur = sb.blur; g.shadowOffsetY = sb.dy;
  g.fillStyle = o.col || "#FFFFFF"; g.fillText(s.txt, 540, o.y); g.restore();
}

// ================= TERCERA TANDA (30-nov, Juan: «¿dónde están los motions? mientras habla van saliendo cositas, tipo glass… como la doctora») =================
// OBJETO 3D DE VIDRIO que aparece AL LADO de la persona (carrusel dental: stickers 3D que saltan con sobreimpulso; Kelsie T17: pop por objeto).
// o = {im, x, y (centro), w, t0, t1, rot0 (grados de arranque), flota (px, def 6)}
function iconoPop(g, t, o) {
  const im = o.im; if (!im || !(im.naturalWidth || im.width)) return;
  const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 6) return;
  let s = _kf([0.45, 0.78, 0.98, 1.07, 1.03, 1.0], n), al = _kf([0, 0.7, 1], n), bl = _kf([10, 6, 2, 0], n), rot = lerp(o.rot0 ?? -10, 0, eo(cl(n / 7)));
  const v = t - o.t0; const dy = Math.sin(v * 2 * Math.PI * 0.55) * (o.flota ?? 6); rot += Math.sin(v * 2 * Math.PI * 0.4) * 1.6;
  if (ns > 0) { s *= lerp(1, 0.55, eo(ns / 6)); al *= 1 - ns / 6; bl += ns * 2; }
  const w = o.w * s, h = w * (im.naturalHeight || im.height) / (im.naturalWidth || im.width);
  g.save(); g.globalAlpha = cl(al); if (bl > 0.4) g.filter = `blur(${bl.toFixed(1)}px)`;
  g.translate(o.x, o.y + dy); g.rotate(rot * Math.PI / 180); g.shadowColor = "rgba(0,0,0,.32)"; g.shadowBlur = 34; g.shadowOffsetY = 16;
  g.drawImage(im, -w / 2, -h / 2, w, h); g.restore();
}
// TARJETA CON FOTO redondeada que sube detrás de la palabra (la cancha detrás de «tenis»): borde blanco fino, sombra, etiqueta «imagen ilustrativa»
// o = {im, x, y, w, h, t0, t1, r (radio), etiqueta, rot}
function tarjetaFoto(g, t, o) {
  const im = o.im; if (!im || !(im.naturalWidth || im.width)) return;
  const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 7) return;
  let s = lerp(0.86, 1, _fr(0.62, n, 9)) , al = cl(n / 4), bl = 8 * cl(1 - n / 6), dy = 1920 * 0.04 * _fr(0.62, n, 9);
  if (ns > 0) { al *= 1 - ns / 7; bl += ns * 1.6; dy += 1920 * 0.03 * eo(ns / 7); }
  const z = 1 + 0.012 * Math.max(0, t - o.t0), w = o.w * s, h = o.h * s, r = o.r ?? 34;   // dentro de la tarjeta la foto se acerca despacio
  const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, esc = Math.max(w / iw, h / ih) * z;
  g.save(); g.globalAlpha = cl(al); if (bl > 0.4) g.filter = `blur(${bl.toFixed(1)}px)`; g.translate(o.x, o.y + dy); g.rotate((o.rot || 0) * Math.PI / 180);
  g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 40; g.shadowOffsetY = 18; g.fillStyle = "rgba(255,255,255,.9)"; g.beginPath(); g.roundRect(-w / 2 - 5, -h / 2 - 5, w + 10, h + 10, r + 5); g.fill(); g.shadowColor = "transparent";
  g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, r); g.clip(); g.drawImage(im, -iw * esc / 2, -ih * esc / 2, iw * esc, ih * esc);
  if (o.etiqueta) { g.font = "22px SLR"; g.fillStyle = "rgba(255,255,255,.95)"; g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 8; g.textAlign = "left"; g.fillText(o.etiqueta, -w / 2 + 20, h / 2 - 20); }
  g.restore();
}
// ENTRADA «desde el fondo» (Juan: «que venga del fondo, como está en medio de las torres»): de muy lejos (escala 0,1) hacia su sitio en 18 c, desenfoque 10→0, gris → color
Object.assign(ANI_E, {
  desdeFondo: {dur: 18, dir: [0, 0], f: n => { const q = 1 - Math.pow(2, -9 * cl(n / 18)); const s = lerp(0.1, 1, q); return {sx: s, sy: s, bl: 10 * (1 - q), al: lerp(0.25, 1, cl(n / 6)), tono: cl((n - 6) / 8)}; }},
});
// STICKER: borde blanco de papel alrededor del recorte (carrusel dental: «CUÍDAME», labios recortados con borde blanco). Se calcula UNA vez por imagen (lección GL: lienzo() se limpia, no cachear ahí).
function _stickerCanvas(im, b) {
  window.__stk = window.__stk || new Map(); const k = (im.id || im.src) + "|" + b; if (window.__stk.has(k)) return window.__stk.get(k);
  const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, c = document.createElement("canvas"); c.width = iw + 2 * b; c.height = ih + 2 * b; const x = c.getContext("2d");
  for (let a = 0; a < 32; a++) { const an = a / 32 * 2 * Math.PI; x.drawImage(im, b + Math.cos(an) * b, b + Math.sin(an) * b); }   // silueta engordada
  x.globalCompositeOperation = "source-in"; x.fillStyle = "#FFFFFF"; x.fillRect(0, 0, c.width, c.height); x.globalCompositeOperation = "source-over"; x.drawImage(im, b, b);
  window.__stk.set(k, c); return c;
}
function stickerPop(g, t, o) { const im = o.im; if (!im || !(im.naturalWidth || im.width)) return; iconoPop(g, t, {...o, im: _stickerCanvas(im, o.borde ?? 18)}); }

// ================= CUARTA TANDA (30-nov, tarde · Juan sobre la v3: «¿dónde están los motions? que salgan de un lado, del otro, que se combinen») =================
// COMENTARIO EN VIDRIO REAL (Juan: «los mensajes tipo glass, más realista, más chimba»): tarjeta de vidrio iOS que refracta lo de atrás, se voltea al entrar
// o = {tipo: "fb"|"wa", x, y, w, nombre, texto, hace, reacciones, ini, colAv, t0, t1, tBaja, src (canvas de fondo)}
function comentarioVidrio(g, t, o) {
  const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 5) return;
  let al = 1; if (o.tBaja !== undefined) al = lerp(1, 0.5, cl((t - o.tBaja) * 30 / 2)); if (ns > 0) al *= 1 - ns / 5;
  const sx = _kf([0.04, 0.3, 0.62, 0.88, 1.0], n), dy = ns > 0 ? -1920 * 0.02 * eo(ns / 5) : 0;
  const w = o.w || 600, fsN = 30, fsT = 32;
  const [, m] = _cv113("nov_cvm", 8, 8); m.font = `${fsT}px SLR`; const lineas = _envuelve(m, o.texto, w - 150);
  const h = 96 + lineas.length * fsT * 1.22 + (o.tipo === "fb" ? 46 : 30);
  g.save(); g.globalAlpha = cl(al); g.translate(o.x, o.y + dy); g.scale(sx, 1);
  vidrioIOS(g, o.src, -w / 2, -h / 2, w, h, 36, {tinte: o.tinte || "rgba(255,255,255,.16)", blur: 14, br: o.br ?? 1.02});
  const X = -w / 2 + 28, Y = -h / 2 + 30;
  g.fillStyle = o.colAv || "#5B7FD6"; g.beginPath(); g.arc(X + 30, Y + 32, 30, 0, 2 * Math.PI); g.fill();
  g.fillStyle = "#FFF"; g.font = "600 26px SLB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.ini || o.nombre[0], X + 30, Y + 34); g.textAlign = "left"; g.textBaseline = "alphabetic";
  g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 6; g.fillStyle = "#FFFFFF"; g.font = `${fsN}px SLB`; g.letterSpacing = "-0.6px"; g.fillText(o.nombre, X + 78, Y + 24);
  if (o.tipo === "wa") { g.fillStyle = "rgba(255,255,255,.75)"; g.font = "22px SLR"; g.fillText("WhatsApp", X + 78 + m.measureText(o.nombre).width * 0.98 + 14, Y + 23); }
  g.fillStyle = "#FFFFFF"; g.font = `${fsT}px SLR`; lineas.forEach((l, i) => g.fillText(l, X + 78, Y + 66 + i * fsT * 1.22));
  g.fillStyle = "rgba(255,255,255,.78)"; g.font = "23px SLB";
  const yM = Y + 66 + lineas.length * fsT * 1.22 + 8;
  if (o.tipo === "fb") { g.fillText(`${o.hace || "2 h"}    Me gusta    Responder`, X + 78, yM);
    if (o.reacciones) { g.shadowBlur = 0; const rx = w / 2 - 110, ry = yM - 26; g.fillStyle = "#1877F2"; g.beginPath(); g.arc(rx, ry + 12, 14, 0, 2 * Math.PI); g.fill(); g.fillStyle = "#F33E58"; g.beginPath(); g.arc(rx + 20, ry + 12, 14, 0, 2 * Math.PI); g.fill(); g.fillStyle = "#FFF"; g.font = "22px SLR"; g.fillText(String(o.reacciones), rx + 42, ry + 20); } }
  else { g.textAlign = "right"; g.fillText(`${o.hora || "10:42 a. m."}  ✓✓`, w / 2 - 26, yM); g.textAlign = "left"; }
  g.restore();
}
// PELOTA QUE REBOTA DESDE EL FONDO hasta la palabra (Juan: «la pelotica de tenis que se ve desde al fondo saltando hasta llegar a deporte»)
// o = {im, t0, t1 (llega), x0, y0, x1, y1, s0, s1 (radio px lejos/cerca), saltos: [h1, h2, h3] (px)}
function pelotaRebota(g, t, o) {
  const im = o.im; if (!im || !(im.naturalWidth || im.width) || t < o.t0) return; const p = cl((t - o.t0) / (o.t1 - o.t0)); if (t > o.t1 + 0.6) return;
  const S = [0, 0.42, 0.74, 1], H = o.saltos || [260, 150, 80];
  const pos = q => { let k = 0; while (k < 2 && q > S[k + 1]) k++; const u = (q - S[k]) / (S[k + 1] - S[k]); const base = lerp(o.y0, o.y1, q); return {x: lerp(o.x0, o.x1, q), y: base - H[k] * 4 * u * (1 - u), r: lerp(o.s0, o.s1, Math.pow(q, 1.4))}; };
  const fin = t > o.t1 ? cl(1 - (t - o.t1) / 0.3) : 1;
  [0.06, 0.03, 0].forEach((d, i) => { const P = pos(cl(p - d)); g.save(); g.globalAlpha = fin * (i === 2 ? 1 : 0.22 + 0.12 * i); g.translate(P.x, P.y); g.rotate((t - o.t0) * 14 - d * 20); g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = i === 2 ? 14 : 0; g.drawImage(im, -P.r, -P.r, 2 * P.r, 2 * P.r); g.restore(); });
}
// CONFETI de marca (rojo, blanco, azul marino) que revienta desde un punto
function confeti(g, t, t0, cx, cy, o = {}) {
  const n = (t - t0) * 30; if (n < 0 || n > (o.dur || 34)) return; const N = o.n || 46, C = ["#F70C43", "#FFFFFF", "#121C2E", "#F70C43", "#FFD7DF"];
  for (let k = 0; k < N; k++) { const a = R(k * 3.1) * 2 * Math.PI, v = 18 + 26 * R(k * 7.7), x = cx + Math.cos(a) * v * n * 0.9, y = cy + Math.sin(a) * v * n * 0.75 + 0.55 * n * n, rot = n * (0.2 + 0.4 * R(k * 5.3));
    g.save(); g.globalAlpha = cl(1 - n / (o.dur || 34)) * 0.95; g.fillStyle = C[k % C.length]; g.translate(x, y); g.rotate(rot); g.fillRect(-7, -3.5, 14, 7); g.restore(); }
}
// ENTRADA «sale del regalo»: de 0,15 a 1,08 a 1 en 9 c con desenfoque (la palabra nace del regalo que se abre)
Object.assign(ANI_E, {
  delRegalo: {dur: 9, dir: [0, 0], f: n => { const s = _kf([0.15, 0.5, 0.85, 1.06, 1.1, 1.06, 1.02, 1.0, 1.0], n); return {sx: s, sy: s, bl: _kf([12, 8, 4, 1, 0], n), al: _kf([0.4, 0.8, 1], n)}; }},
});
// PERRO QUE CRUZA CORRIENDO de lado a lado (Juan: «un perrito corriendo de lado a lado»): galope (rebote + cabeceo) y estela
function perroCorre(g, t, o) {
  const im = o.im; if (!im || !(im.naturalWidth || im.width)) return; const q = (t - o.t0) / o.dur; if (q < 0 || q > 1) return;
  const w = o.w || 420, h = w * (im.naturalHeight || im.height) / (im.naturalWidth || im.width), dir = o.dir || 1;
  const x = dir > 0 ? lerp(-w * 0.7, 1080 + w * 0.7, q) : lerp(1080 + w * 0.7, -w * 0.7, q), gal = (t - o.t0) * 2 * Math.PI * 3.2;
  const y = o.y - Math.abs(Math.sin(gal)) * 22, rot = Math.sin(gal) * 3.5;
  [[0.10, 0.18], [0.05, 0.3], [0, 1]].forEach(([d, a]) => { g.save(); g.globalAlpha = a; g.translate(x - dir * d * 1080 * 0.9 / o.dur * 0.4, y); g.rotate(rot * Math.PI / 180); if (dir < 0) g.scale(-1, 1);
    if (a === 1) { g.shadowColor = "rgba(0,0,0,.3)"; g.shadowBlur = 18; g.shadowOffsetY = 10; } g.drawImage(im, -w / 2, -h / 2, w, h); g.restore(); });
}
// HUELLITAS que caminan (aparecen una por una, alternadas, y se apagan) — o = {t0, x0, y0, x1, y1, n, paso (s), tam, col}
function huellitas(g, t, o) {
  const N = o.n || 8, paso = o.paso || 0.16, tam = o.tam || 34; for (let k = 0; k < N; k++) { const ta = o.t0 + k * paso, n = (t - ta) * 30; if (n < 0 || n > 40) continue;
    const q = k / (N - 1), side = k % 2 ? 1 : -1, ang = Math.atan2(o.y1 - o.y0, o.x1 - o.x0), x = lerp(o.x0, o.x1, q) - Math.sin(ang) * side * tam * 0.7, y = lerp(o.y0, o.y1, q) + Math.cos(ang) * side * tam * 0.7;
    const s = _kf([0.3, 1.15, 1], n), a = n < 28 ? 1 : 1 - (n - 28) / 12; g.save(); g.globalAlpha = cl(a); g.translate(x, y); g.rotate(ang + Math.PI / 2); g.scale(s, s);
    g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 10; const c = o.col || "#FFFFFF"; g.fillStyle = c; iconoHuellaCol(g, 0, 0, tam, c); g.restore(); }
}
function iconoHuellaCol(g, cx, cy, r, c) { g.fillStyle = c; [[-0.62, -0.38, 0.22], [-0.22, -0.72, 0.24], [0.22, -0.72, 0.24], [0.62, -0.38, 0.22]].forEach(([a, b, s]) => { g.beginPath(); g.ellipse(cx + a * r, cy + b * r, s * r, s * r * 1.2, 0, 0, 2 * Math.PI); g.fill(); });
  g.beginPath(); g.ellipse(cx, cy + 0.28 * r, 0.52 * r, 0.42 * r, 0, 0, 2 * Math.PI); g.fill(); }
// STICKER QUE ENTRA POR UN LADO (familia por la izquierda, amigos por la derecha) con estela, y se queda flotando
function stickerLado(g, t, o) { const im = o.im; if (!im || !(im.naturalWidth || im.width)) return; const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 6) return;
  const S = _stickerCanvas(im, o.borde ?? 18), d = o.desde || -1, q = 1 - _fr(0.6, Math.min(n, 9), 9), dx = d * 760 * (1 - q), w = o.w, h = w * S.height / S.width;
  const dy = Math.sin((t - o.t0) * 2 * Math.PI * 0.5) * 6, al = ns > 0 ? 1 - ns / 6 : 1, rot = d * 10 * (1 - q) + Math.sin((t - o.t0) * 2.4) * 1.5;
  for (const [k, a] of (q < 0.95 ? [[0.5, 0.18], [0.25, 0.3], [0, 1]] : [[0, 1]])) { g.save(); g.globalAlpha = al * a; g.translate(o.x + dx * (1 + k), o.y + dy); g.rotate(rot * Math.PI / 180);
    if (a === 1) { g.shadowColor = "rgba(0,0,0,.32)"; g.shadowBlur = 30; g.shadowOffsetY = 14; } g.drawImage(S, -w / 2, -h / 2, w, h); g.restore(); } }

// ================= QUINTA TANDA (30-nov noche · técnicas de «Glow Caption Reels», comprada por Juan, con letra y colores SL) =================
// COMENTARIO EN VIDRIO OSCURO que llega de un lado, «rueda» como en una esfera (scroll) y sale por el otro lado
// o = {..comentarioVidrio, lado: -1|1, tScroll, v (px/s), yc, R}
function comentarioEsfera(g, t, o) {
  const n = (t - o.t0) * 30; if (n < 0) return; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 8) return;
  const L = o.lado || 1, qE = 1 - _fr(0.62, Math.min(n, 10), 10), dxE = L * 820 * (1 - qE), blE = 16 * (1 - qE);
  const yS = o.tScroll !== undefined && t > o.tScroll ? -(o.v || 60) * (t - o.tScroll) : 0, y = o.y + yS, ang = cl((y - (o.yc ?? 620)) / (o.R || 900), -1.2, 1.2), k = Math.cos(ang);
  const dxS = ns > 0 ? -L * 1080 * 0.9 * Math.pow(ns / 8, 2) : 0, blS = ns > 0 ? 18 * ns / 8 : 0;
  g.save(); g.translate(o.x + dxE + dxS, y); g.scale(lerp(0.82, 1, k), lerp(0.7, 1, k)); g.translate(-o.x, -o.y);
  const bl = Math.max(blE, blS); if (bl > 0.5) g.filter = `blur(${bl.toFixed(1)}px)`; g.globalAlpha = cl(0.35 + k * 0.65) * (ns > 0 ? 1 - ns / 8 : 1);
  comentarioVidrio(g, t, {...o, t0: o.t0 - 1, t1: undefined, tBaja: undefined});
  g.restore();
}
// ABANICO DE FOTOS REALES detrás de la persona (listing cards): textura de pantalla, giro 3D, flotan; entran una por una
// o = {ims: [img…], x, y, w, h, lado (-1 izq | 1 der), t0, t1, stagger, pill}
function abanicoFotos(g, t, o) {
  const ims = o.ims.filter(im => im && (im.naturalWidth || im.width)); if (!ims.length) return; const N = ims.length;
  for (let k = N - 1; k >= 0; k--) { const n = (t - o.t0 - k * (o.stagger ?? 0.1)) * 30; if (n < 0) continue; const ns = o.t1 !== undefined ? (t - o.t1) * 30 : -1; if (ns >= 7) continue;
    const q = 1 - _fr(0.6, Math.min(n, 10), 10), rot = (o.lado || -1) * (6 + k * 9) * q, dx = (o.lado || -1) * k * o.w * 0.34 * q, dy = -k * 18 + Math.sin((t - o.t0) * 2.2 + k) * 6;
    const im = ims[k], iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height, w = o.w, h = o.h, esc = Math.max(w / iw, h / ih) * 1.06;
    g.save(); g.globalAlpha = cl(n / 4) * (ns > 0 ? 1 - ns / 7 : 1); g.translate(o.x + dx, o.y + dy); g.rotate(rot * Math.PI / 180); g.scale(lerp(0.7, 1, q), lerp(0.7, 1, q));
    g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 36; g.shadowOffsetY = 14; g.fillStyle = "#FFF"; g.beginPath(); g.roundRect(-w / 2 - 4, -h / 2 - 4, w + 8, h + 8, 30); g.fill(); g.shadowColor = "transparent";
    g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 26); g.clip(); g.drawImage(im, -iw * esc / 2, -ih * esc / 2, iw * esc, ih * esc);
    g.globalAlpha *= 0.07; g.fillStyle = "#000"; for (let yy = -h / 2; yy < h / 2; yy += 4) g.fillRect(-w / 2, yy, w, 1.4);   // líneas de pantalla
    g.globalAlpha /= 0.07; const yb = -h / 2 + ((t * 0.6 + k * 0.3) % 1.3) * h; const gr = g.createLinearGradient(0, yb - 60, 0, yb + 60); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.5, "rgba(255,255,255,.14)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gr; g.fillRect(-w / 2, yb - 60, w, 120);   // barra de luz que rueda
    if (k === 0 && o.pill) { g.font = "600 24px SLB"; const pw = g.measureText(o.pill).width + 36; g.fillStyle = "rgba(18,28,46,.62)"; g.beginPath(); g.roundRect(-w / 2 + 16, -h / 2 + 16, pw, 44, 22); g.fill(); g.fillStyle = "#FFF"; g.fillText(o.pill, -w / 2 + 34, -h / 2 + 46);
      g.fillStyle = "#F70C43"; g.beginPath(); g.arc(w / 2 - 34, -h / 2 + 38, 16, 0, 2 * Math.PI); g.fill(); }
    g.restore(); }
}
// DESTELLO BLANCO DE LA SILUETA al abrir cada escena (junto con el zoom out): la persona entera se enciende en blanco y se apaga en 5 c
function blinkSilueta(g, t, c) { const n = (t - c) * 30; if (n < 0 || n >= 5) return; const pc = elm("pers"); if (!pc) return;
  window.__blk = window.__blk || document.createElement("canvas"); const B = window.__blk; B.width = 1080; B.height = 1920; const b = B.getContext("2d");
  b.clearRect(0, 0, 1080, 1920); b.drawImage(pc, 0, 0); b.globalCompositeOperation = "source-in"; b.fillStyle = "#FFFFFF"; b.fillRect(0, 0, 1080, 1920); b.globalCompositeOperation = "source-over";
  g.save(); g.globalAlpha = _kf([0.95, 0.7, 0.42, 0.18, 0], n); g.shadowColor = "rgba(255,255,255,.9)"; g.shadowBlur = 30; g.drawImage(B, 0, 0); g.restore(); }
// ZONA RESALTADA (casa/terraza): esquinas que se cierran, flecha punteada que se dibuja desde el texto, pin rojo que late
// o = {t0, t1, box: [x0, y0, x1, y1], desde: [x, y], hasta: [x, y]}
function resaltarZona(g, t, o) { const n = (t - o.t0) * 30; if (n < 0 || (o.t1 !== undefined && t > o.t1)) return; const [x0, y0, x1, y1] = o.box, q = eo(cl(n / 8)), L = 70, pad = 40 * (1 - q);
  g.save(); g.strokeStyle = "#FFFFFF"; g.lineWidth = 7; g.lineCap = "round"; g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 10; g.globalAlpha = cl(n / 3);
  [[x0 - pad, y0 - pad, 1, 1], [x1 + pad, y0 - pad, -1, 1], [x0 - pad, y1 + pad, 1, -1], [x1 + pad, y1 + pad, -1, -1]].forEach(([x, y, sx, sy]) => { g.beginPath(); g.moveTo(x + sx * L, y); g.lineTo(x, y); g.lineTo(x, y + sy * L); g.stroke(); });
  const qa = eo(cl((n - 6) / 12)); if (qa > 0) { const [ax, ay] = o.desde, [bx, by] = o.hasta, cx = (ax + bx) / 2 + 160, cy = (ay + by) / 2; g.setLineDash([18, 14]); g.lineDashOffset = -n * 2; g.lineWidth = 6; g.beginPath(); g.moveTo(ax, ay);
    const N = 30; for (let i = 1; i <= N * qa; i++) { const u = i / N; g.lineTo((1 - u) * (1 - u) * ax + 2 * u * (1 - u) * cx + u * u * bx, (1 - u) * (1 - u) * ay + 2 * u * (1 - u) * cy + u * u * by); } g.stroke(); g.setLineDash([]); }
  if (n > 18) { const [bx, by] = o.hasta, p = 1 + 0.25 * Math.sin((n - 18) / 30 * 2 * Math.PI * 1.5); g.fillStyle = "#F70C43"; g.shadowColor = "rgba(247,12,67,.7)"; g.shadowBlur = 24; g.beginPath(); g.arc(bx, by, 16 * p, 0, 2 * Math.PI); g.fill();
    g.globalAlpha = cl(1 - (p - 1) * 3); g.strokeStyle = "#F70C43"; g.lineWidth = 4; g.beginPath(); g.arc(bx, by, 30 * p, 0, 2 * Math.PI); g.stroke(); }
  g.restore(); }

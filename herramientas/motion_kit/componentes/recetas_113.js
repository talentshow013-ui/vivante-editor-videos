// ===== RECETAS DE LAS 113 REFERENCIAS (2026-11-20) =====
// Catálogo y razones: investigacion/conocimiento/07-biblia-113-referencias.md
// Fichas por referencia (qué muestra, cómo, receta): ~/EditorVideosPro/cache/estudio_113/analisis/grupo_N.md
// Todas son función pura de t (deterministas para render) y dibujan en el contexto g.
// Helpers del motor que usan: cl, lerp, eo, eio, eb, R.
// Una «fuente de imagen» (src) puede ser Image/canvas (se pinta en modo cubrir) o una función (g) que pinta un cuadro de 1080x1920.
// Letra: F113 trae las tres voces; cada proyecto la cambia (abogado: Inter Black; Iteria: Montserrat Black o Tusker; la constructora: SF Pro).
// Prueba sin video: uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/clip.py

const F113 = {
  pesada: px => `${px}px SFB`,
  fina: px => `${px}px SFM`,
  serif: px => `${px}px ISI`,
  detras: px => `${px}px SFB`,
};

const _C113 = {};
function _cv113(k, w = 1080, h = 1920) {
  let c = _C113[k];
  if (!c || c.width !== w || c.height !== h) { c = _C113[k] = document.createElement("canvas"); c.width = w; c.height = h; }
  const x = c.getContext("2d");
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = "source-over"; x.filter = "none"; x.clearRect(0, 0, w, h);
  return [c, x];
}

function _pinta113(g, src, x = 0, y = 0, w = 1080, h = 1920, fx = 0.5, fy = 0.5) {
  if (!src) return;
  if (typeof src === "function") { g.save(); g.translate(x, y); g.scale(w / 1080, h / 1920); src(g); g.restore(); return; }
  const iw = src.naturalWidth || src.videoWidth || src.width, ih = src.naturalHeight || src.videoHeight || src.height;
  if (!iw) return;
  const s = Math.max(w / iw, h / ih);
  g.drawImage(src, x + (w - iw * s) * fx, y + (h - ih * s) * fy, iw * s, ih * s);
}

function _mide113(g, txt, fuente, px, esp = 0) {
  g.save(); g.font = fuente(px); g.letterSpacing = `${(px * esp).toFixed(1)}px`;
  const w = g.measureText(txt).width; g.restore(); return w;
}

// Pesos colombianos con punto de miles, sin depender del idioma del navegador.
const _rgba113 = (hex, a) => { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; };
const _cop113 = v => String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");

function _ajusta113(g, txt, fuente, px, anchoMax, esp = 0) {
  const w = _mide113(g, txt, fuente, px, esp);
  return w > anchoMax ? Math.floor(px * anchoMax / w) : px;
}

function _pildora113(g, txt, cx, cy, o = {}) {
  const {fs = 34, fondo = "#ffffff", col = "#111111", fuente = F113.pesada, pad = 26, esc = 1, al = 1, esp = 0.02} = o;
  if (al <= 0 || esc <= 0) return;
  const w = _mide113(g, txt, fuente, fs, esp) + pad * 2, h = fs * 1.75;
  g.save(); g.globalAlpha *= al; g.translate(cx, cy); g.scale(esc, esc);
  g.shadowColor = "rgba(0,0,0,.28)"; g.shadowBlur = 24; g.shadowOffsetY = 8;
  g.fillStyle = fondo; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h / 2); g.fill();
  g.shadowColor = "transparent"; g.fillStyle = col; g.textAlign = "center"; g.textBaseline = "middle";
  g.font = fuente(fs); g.letterSpacing = `${(fs * esp).toFixed(1)}px`; g.fillText(txt, 0, fs * 0.04);
  g.restore();
}

// Entrada de texto medida en las refs: de borroso a nítido y sube ~14 px en 0,18 s, sin rebote.
function _entra113(t, t0, d = 0.18) {
  const p = eo((t - t0) / d);
  return {a: cl((t - t0) / (d * 0.6)), dy: (1 - p) * 14, blur: (1 - p) * 10, p};
}

// Pinta src recortado por el alfa de mate (la persona u objeto) encima de lo que ya hay.
function _encima113(g, src, mate, k = "enc") {
  const [c, x] = _cv113(k);
  _pinta113(x, src); x.globalCompositeOperation = "destination-in"; _pinta113(x, mate);
  g.drawImage(c, 0, 0);
}

// ---------- 0 · TÍTULO en el sistema APROBADO (VIDEO 2 v2 / VIDEO 4 v5): conector chico normal + clave gigante pesada con sombra o brillo ----------
// Corrección del 20-nov («los títulos están muy mal»): ninguna receta dibuja texto suelto en una sola voz; todas pasan por aquí.
// lineas: [{txt, voz: "p" (conector chico) | "g" (clave gigante) | "e" (clave en el acento con brillo), t0?}]
// Entrada medida en sus refs: borroso → nítido y sube ~12 px en 0,16 s, cada línea 0,18 s después; la clave crece 100 → 104 % mientras se queda; sale borrosa en 0,2 s.
// o: {lineas, x, y (centro del bloque), t0, t1, ancho (máx.), col, acento, osc (texto oscuro sobre fondo claro), fsP, fsG, alinea}
function titulo113(g, t, o) {
  const {lineas, x = 540, y = 960, t0 = 0, t1 = Infinity, ancho = 940, col = "#ffffff", acento = "#00E5CB", osc = false, fsP = 52, fsG = 170, alinea = "center"} = o;
  if (t < t0) return;
  const sal = eio((t - t1) / 0.2);
  if (sal >= 1) return;
  const med = lineas.map(l => {
    const grande = l.voz !== "p", esp = grande ? -0.045 : -0.02, fuente = grande ? F113.pesada : F113.fina;
    const fs = grande ? _ajusta113(g, l.txt, fuente, fsG, ancho, esp) : _ajusta113(g, l.txt, fuente, fsP, ancho, esp);
    return {l, grande, esp, fuente, fs, h: grande ? fs * 0.9 : fs * 1.25};
  });
  const alto = med.reduce((a, m) => a + m.h, 0);
  let yy = y - alto / 2;
  med.forEach((m, i) => {
    const tl = m.l.t0 ?? (t0 + i * 0.18), e = _entra113(t, tl, 0.16);
    yy += m.h;
    if (t < tl) return;
    const crece = m.grande ? 1 + 0.04 * cl((t - tl) / 2.5) : 1, b = e.blur + sal * 12;
    g.save(); g.globalAlpha = e.a * (1 - sal); g.translate(x, yy - m.h * 0.12 + e.dy * 0.85); g.scale(crece, crece);
    g.filter = b > 0.3 ? `blur(${b.toFixed(1)}px)` : "none";
    g.font = m.fuente(m.fs); g.letterSpacing = `${(m.fs * m.esp).toFixed(1)}px`; g.textAlign = alinea; g.textBaseline = "alphabetic";
    const enAcento = m.l.voz === "e";
    if (osc) { g.fillStyle = enAcento ? acento : "#0A0A1A"; }
    else if (enAcento) { g.shadowColor = acento; g.shadowBlur = 34; g.fillStyle = acento; }
    else { g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = m.grande ? 26 : 16; g.shadowOffsetY = m.grande ? 4 : 2; g.fillStyle = col; }
    g.fillText(m.l.txt, 0, 0);
    g.restore();
  });
}

// ---------- 1 · Palabra GIGANTE detrás de la persona (refs 1030057746039338880, 579627414589640807, 1086986060089481965, 680113981252587096) ----------
// Aparece en ~30 de las 113. Variantes: eco (copias hacia abajo solo con borde) y prof (número extruido en 3D).
// o: {fondo, mate, txt, t0, t1, y (línea base), fs, col, fuente, eco, prof, colProf, brillo, anchoMax, esp}
function palabraDetras(g, t, o) {
  const {fondo, mate, txt, t0 = 0, t1 = Infinity, y = 760, fs: fs0 = 420, col = "#F1C611", fuente = F113.detras, eco = 0, prof = 0,
    colProf = "#6b4e00", brillo = 0.4, anchoMax = 1000, esp = -0.04, x = 540} = o;
  _pinta113(g, fondo);
  if (t < t0) return;
  const sal = eio((t - t1) / 0.25);
  if (sal >= 1) return;
  const fs = _ajusta113(g, txt, fuente, fs0, anchoMax, esp), e = _entra113(t, t0, 0.3);
  g.save(); g.textAlign = "center"; g.textBaseline = "alphabetic";
  g.font = fuente(fs); g.letterSpacing = `${(fs * esp).toFixed(1)}px`;
  const yy = y + e.dy * fs / 40 + sal * 40;
  g.globalAlpha = e.a * (1 - sal);
  for (let k = eco; k >= 1; k--) {
    g.save(); g.globalAlpha *= Math.pow(0.55, k) * eo((t - t0 - 0.12 * k) / 0.3);
    g.strokeStyle = col; g.lineWidth = Math.max(2, fs / 90); g.strokeText(txt, x, yy + k * fs * 0.86);
    g.restore();
  }
  g.filter = e.blur + sal * 12 > 0.3 ? `blur(${(e.blur + sal * 12).toFixed(1)}px)` : "none";
  for (let i = Math.round(prof * e.p); i >= 1; i -= 2) { g.fillStyle = colProf; g.fillText(txt, x + i * 0.55, yy + i); }
  g.shadowColor = col; g.shadowBlur = 40 * brillo; g.fillStyle = col; g.fillText(txt, x, yy);
  if (prof) {
    const lg = g.createLinearGradient(0, yy - fs * 0.75, 0, yy);
    lg.addColorStop(0, "rgba(255,255,255,.35)"); lg.addColorStop(0.5, "rgba(255,255,255,0)");
    g.shadowColor = "transparent"; g.fillStyle = lg; g.fillText(txt, x, yy);
  }
  g.restore();
  if (mate) _encima113(g, fondo, mate, "pd");
}

// ---------- 2 · Póster de una idea: materia + luz, palabra gigante DETRÁS, objeto recortado DELANTE, píldora (refs 1086986060089481965, 1008454541576181955, 1147643917677607792) ----------
// o: {fondo, oscuro (0..1), palabra, colPal, obj (imagen con alfa), etiqueta, sobre (rótulo chico arriba), t0, acento, fuente, yObj, hObj}
function posterObjeto(g, t, o) {
  let yPil = 1640;
  const {fondo, oscuro = 0, palabra = "", colPal = "#1b1b1b", obj, etiqueta, sobre, t0 = 0, acento = "#F1C611", fuente = F113.detras,
    yObj = 1000, hObj = 900, wObj = 760, colSobre = "#ffffff"} = o;
  const u = t - t0;
  g.save(); g.translate(540, 960); g.scale(1 + 0.012 * u, 1 + 0.012 * u); g.translate(-540, -960); _pinta113(g, fondo); g.restore();
  if (oscuro > 0) { g.fillStyle = `rgba(0,0,0,${oscuro})`; g.fillRect(0, 0, 1080, 1920); }
  if (sobre) titulo113(g, t, {lineas: [{txt: sobre, voz: "p"}], y: 520, t0: t0 + 0.05, col: colSobre, osc: colSobre === "#0A0A1A"});
  if (palabra) {
    const fs = _ajusta113(g, palabra, fuente, 420, 1040, -0.02), e = _entra113(t, t0, 0.28), z = (1.06 - 0.06 * e.p) * (1 + 0.04 * cl((t - t0) / 3));
    g.save(); g.translate(540, 820); g.scale(z, z); g.globalAlpha = e.a; g.filter = e.blur > 0.3 ? `blur(${e.blur.toFixed(1)}px)` : "none";
    g.textAlign = "center"; g.textBaseline = "middle"; g.font = fuente(fs); g.letterSpacing = `${(-0.02 * fs).toFixed(1)}px`;
    g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 30; g.fillStyle = colPal; g.fillText(palabra, 0, 0); g.restore();
  }
  if (obj && (obj.naturalWidth || obj.width)) {
    const p = eo((u - 0.15) / 0.45);
    if (p > 0) {
      const iw = obj.naturalWidth || obj.width, ih = obj.naturalHeight || obj.height, s = Math.min(wObj / iw, hObj / ih) * (0.94 + 0.06 * p);
      const w = iw * s, h = ih * s, cy = yObj + (1 - p) * 70 + Math.sin(u * 1.3) * 5;
      g.save(); g.globalAlpha = p;
      const sg = g.createRadialGradient(540, cy + h * 0.47, 10, 540, cy + h * 0.47, w * 0.55);
      sg.addColorStop(0, "rgba(0,0,0,.45)"); sg.addColorStop(1, "rgba(0,0,0,0)");
      g.fillStyle = sg; g.save(); g.translate(540, cy + h * 0.47); g.scale(1, 0.16); g.translate(-540, -(cy + h * 0.47));
      g.fillRect(540 - w, cy + h * 0.47 - w, w * 2, w * 2); g.restore();
      g.shadowColor = "rgba(0,0,0,.42)"; g.shadowBlur = 44; g.shadowOffsetY = 26;
      g.drawImage(obj, 540 - w / 2, cy - h / 2, w, h); g.restore();
      yPil = Math.min(1700, yObj + ih * Math.min(wObj / iw, hObj / ih) / 2 + 110);
    }
  }
  if (etiqueta) {
    const p = eb((u - 0.55) / 0.35);
    _pildora113(g, etiqueta, 540, yPil, {fondo: acento, col: "#111", esc: p, al: cl((u - 0.55) / 0.1), fs: 36});
  }
}

// ---------- 3 · Vitrina ANTES / DESPUÉS en dos tarjetas-teléfono + CTA (12 refs: 1081426929296439527, 1110981801843876923, 627337423141930039, 871868809127609271) ----------
// o: {antes, despues (src de cuadro), fondo (src o null = negro con una luz), t0, etiquetas, cta, palabraCta, acento}
function antesDespues(g, t, o) {
  const {antes, despues, fondo, t0 = 0, etiquetas = ["ANTES", "DESPUÉS"], cta = "Comenta", palabraCta = "EDITAR", acento = "#00E5CB"} = o;
  const u = t - t0;
  if (fondo) _pinta113(g, fondo);
  else {
    g.fillStyle = "#08080b"; g.fillRect(0, 0, 1080, 1920);
    const lg = g.createRadialGradient(540, 2050, 50, 540, 2050, 1300);
    lg.addColorStop(0, "rgba(0,229,203,.30)"); lg.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = lg; g.fillRect(0, 0, 1080, 1920);
  }
  const tarjeta = (src, k, cx, cy, w, rot, p, gris) => {
    if (p <= 0) return;
    const [c, x] = _cv113("ad" + k, 540, 960);
    _pinta113(x, src, 0, 0, 540, 960);
    const h = w * 16 / 9;
    g.save(); g.globalAlpha = cl(p * 1.6); g.translate(cx, cy); g.rotate(rot * Math.PI / 180);
    g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 60; g.shadowOffsetY = 30;
    g.fillStyle = "#111"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 38); g.fill(); g.shadowColor = "transparent";
    g.save(); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 38); g.clip();
    if (gris) g.filter = "grayscale(1) contrast(1.05) brightness(.9)";
    g.drawImage(c, -w / 2, -h / 2, w, h); g.restore();
    g.strokeStyle = "rgba(255,255,255,.22)"; g.lineWidth = 3; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 38); g.stroke();
    g.restore();
  };
  const pa = eo(u / 0.5), pd = eo((u - 0.2) / 0.5);
  tarjeta(antes, "a", 285 - (1 - pa) * 420, 860, 460, -7, pa, true);
  tarjeta(despues, "d", 700 + (1 - pd) * 520, 1010, 600, 3.5, pd, false);
  _pildora113(g, etiquetas[0], 230, 400, {fondo: "#2a2a2e", col: "#e8e8e8", esc: eb((u - 0.55) / 0.3), al: cl((u - 0.55) / 0.08), fs: 30, esp: 0.12});
  _pildora113(g, etiquetas[1], 790, 420, {fondo: acento, col: "#06231f", esc: eb((u - 0.75) / 0.3), al: cl((u - 0.75) / 0.08), fs: 30, esp: 0.12});
  const pc = eb((u - 1.0) / 0.35);
  if (pc > 0) {
    const clic = cl((u - 1.65) / 0.12) * (1 - cl((u - 1.8) / 0.15)), esc = pc * (1 - 0.05 * clic);
    g.save(); g.translate(540, 1730); g.scale(esc, esc);
    g.font = F113.fina(40); g.letterSpacing = "0px"; const w1 = g.measureText(cta + " ").width;
    g.font = F113.pesada(44); const w2 = g.measureText(palabraCta).width, w = w1 + w2 + 70, h = 92;
    g.shadowColor = "rgba(0,0,0,.4)"; g.shadowBlur = 30; g.fillStyle = "#fff"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h / 2); g.fill();
    g.shadowColor = "transparent"; g.textBaseline = "middle"; g.textAlign = "left";
    g.fillStyle = "#222"; g.font = F113.fina(40); g.fillText(cta + " ", -w / 2 + 35, 2);
    g.fillStyle = "#000"; g.font = F113.pesada(44); g.fillText(palabraCta, -w / 2 + 35 + w1, 2);
    g.restore();
    const pr = cl((u - 1.65) / 0.45);
    if (pr > 0 && pr < 1) { g.save(); g.strokeStyle = `rgba(255,255,255,${0.6 * (1 - pr)})`; g.lineWidth = 4; g.beginPath(); g.arc(640, 1745, 20 + 90 * pr, 0, 7); g.stroke(); g.restore(); }
    const pcur = eio((u - 1.15) / 0.5), cx = lerp(900, 640, pcur), cy = lerp(1880, 1745, pcur);
    if (u > 1.15) _cursor113(g, cx, cy, 1 - 0.12 * clic);
  }
}

function _cursor113(g, x, y, esc = 1) {
  g.save(); g.translate(x, y); g.scale(esc * 1.6, esc * 1.6);
  g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 8; g.shadowOffsetY = 3;
  g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 30); g.lineTo(7.5, 23); g.lineTo(13, 35); g.lineTo(18, 33); g.lineTo(12.5, 21.5); g.lineTo(22, 21.5); g.closePath();
  g.fillStyle = "#fff"; g.fill(); g.shadowColor = "transparent"; g.strokeStyle = "#000"; g.lineWidth = 1.6; g.stroke(); g.restore();
}

// ---------- 4 · Chat a pantalla completa con la persona detrás; la palabra que dice se resalta al ritmo (ref 1086774953833649800) ----------
// o: {fondo, nombre, mensajes: [{yo, txt, t0, dur}], notis: [{t0, titulo, txt, col, letra}], acento}
function chatPantalla(g, t, o) {
  const {fondo, nombre = "Cliente", mensajes = [], notis = [], acento = "#FFD400", colYo = "#7B5EA7", yBase = 1580, barra = true} = o;
  g.save(); g.filter = "blur(7px) brightness(.42)"; _pinta113(g, fondo, -20, -30, 1120, 1990); g.restore();
  g.fillStyle = "rgba(8,8,12,.35)"; g.fillRect(0, 0, 1080, 1920);
  g.save(); g.textBaseline = "middle"; g.letterSpacing = "0px";
  g.fillStyle = "rgba(255,255,255,.9)"; g.font = F113.fina(72); g.fillText("‹", 40, 205);
  const av = g.createLinearGradient(110, 165, 190, 245); av.addColorStop(0, "#F58529"); av.addColorStop(1, "#DD2A7B");
  g.fillStyle = av; g.beginPath(); g.arc(152, 205, 48, 0, 7); g.fill();
  g.fillStyle = "#fff"; g.font = F113.pesada(36); g.textAlign = "center"; g.fillText(nombre[0], 150, 207); g.textAlign = "left";
  g.font = F113.pesada(44); g.fillText(nombre, 222, 188); g.fillStyle = "rgba(255,255,255,.55)"; g.font = F113.fina(30); g.fillText("Activo ahora", 222, 234);
  g.fillStyle = "rgba(255,255,255,.12)"; g.fillRect(0, 290, 1080, 2);
  g.restore();
  const vis = mensajes.filter(m => t >= m.t0), lin = [];
  g.save(); g.font = F113.fina(46); g.letterSpacing = "0px";
  const capas = vis.map(m => {
    const pals = m.txt.split(" "), filas = [[]]; let ancho = 0;
    pals.forEach((p, i) => {
      const w = g.measureText(p + " ").width;
      if (ancho + w > 720 && filas[filas.length - 1].length) { filas.push([]); ancho = 0; }
      filas[filas.length - 1].push({p, i, x: ancho, w}); ancho += w;
    });
    const wMax = Math.max(...filas.map(f => f.reduce((a, b) => a + b.w, 0)));
    return {m, filas, w: wMax + 60, h: filas.length * 62 + 44};
  });
  let yb = yBase;
  for (let k = capas.length - 1; k >= 0; k--) {
    const c = capas[k], ent = eo((t - c.m.t0) / 0.28);
    yb -= (c.h + 22) * ent; c.y = yb; c.ent = ent; c.viejo = capas.length - 1 - k;
  }
  capas.forEach(c => {
    const {m} = c, x = m.yo ? 1040 - c.w : 40, durM = m.dur || 0.32 * m.txt.split(" ").length, nP = m.txt.split(" ").length;
    const habla = t < m.t0 + durM + 0.15, iAct = Math.floor(cl((t - m.t0) / durM) * nP);
    g.save(); g.globalAlpha = c.ent * (c.viejo >= 2 ? 0.5 : 1); if (c.viejo >= 2) g.filter = "blur(1.5px)";
    g.translate(x + c.w / 2, c.y + c.h / 2); g.scale(0.9 + 0.1 * c.ent, 0.9 + 0.1 * c.ent); g.translate(-(x + c.w / 2), -(c.y + c.h / 2));
    if (m.yo) { const lg = g.createLinearGradient(x, c.y, x + c.w, c.y + c.h); lg.addColorStop(0, colYo); lg.addColorStop(1, "#4F46E5"); g.fillStyle = lg; }
    else g.fillStyle = "rgba(255,255,255,.16)";
    g.beginPath(); g.roundRect(x, c.y, c.w, c.h, 34); g.fill();
    g.textBaseline = "middle";
    c.filas.forEach((f, r) => f.forEach(pw => {
      const px = x + 30 + pw.x, py = c.y + 22 + 31 + r * 62;
      if (habla && pw.i === iAct) {
        g.fillStyle = acento; g.beginPath(); g.roundRect(px - 6, py - 29, pw.w - g.measureText(" ").width + 12, 58, 12); g.fill();
        g.fillStyle = "#111";
      } else g.fillStyle = habla && pw.i > iAct ? "rgba(255,255,255,.42)" : "#fff";
      g.fillText(pw.p, px, py);
    }));
    g.restore();
  });
  g.restore();
  if (barra) { g.save(); g.fillStyle = "rgba(255,255,255,.1)"; g.beginPath(); g.roundRect(40, 1700, 1000, 96, 48); g.fill();
    g.fillStyle = "rgba(255,255,255,.45)"; g.font = F113.fina(34); g.textBaseline = "middle"; g.fillText("Mensaje…", 90, 1750); g.restore(); }
  notis.filter(n => t >= n.t0).forEach((n, i, arr) => {
    const p = eo((t - n.t0) / 0.38), baja = arr.slice(i + 1).reduce((a, m) => a + 168 * eo((t - m.t0) / 0.38), 0), y = -170 + (230 + baja) * p;
    g.save(); g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 40; g.fillStyle = "rgba(34,34,40,.92)";
    g.beginPath(); g.roundRect(40, y, 1000, 150, 38); g.fill(); g.shadowColor = "transparent";
    g.fillStyle = n.col || "#25D366"; g.beginPath(); g.roundRect(70, y + 33, 84, 84, 20); g.fill();
    g.fillStyle = "#fff"; g.font = F113.pesada(44); g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(n.letra || "$", 112, y + 77);
    g.textAlign = "left"; g.font = F113.pesada(32); g.fillText(n.titulo, 180, y + 55);
    g.fillStyle = "rgba(255,255,255,.75)"; g.font = F113.fina(30); g.fillText(n.txt, 180, y + 100);
    g.fillStyle = "rgba(255,255,255,.4)"; g.font = F113.fina(24); g.textAlign = "right"; g.fillText("ahora", 1010, y + 55);
    g.restore();
  });
}

// ---------- 5 · Marca hecha a mano: círculo, subrayado, flecha, tachón, check (refs 977281187918008765, 933230354050316393, 1086986060087480861) ----------
// o: {tipo, x, y, w, h, x2, y2 (punta de la flecha), t0, dur, col, grosor, semilla}
function marcaMano(g, t, o) {
  const {tipo = "circulo", x, y, w = 200, h = 80, x2, y2, t0 = 0, dur = 0.45, col = "#FF2B3A", grosor = 9, semilla = 1} = o;
  const p = eio((t - t0) / dur);
  if (p <= 0) return;
  const pts = [], J = (i, a) => (R(semilla * 31 + i) - 0.5) * a;
  if (tipo === "circulo") {
    const cx = x + w / 2, cy = y + h / 2, rx = w / 2 * 1.1 + 14, ry = h / 2 * 1.18 + 12, a0 = -2.2 + J(1, 0.4);
    for (let i = 0; i <= 70; i++) {
      const q = i / 70, a = a0 + q * Math.PI * 2 * 1.12, k = 1 + 0.035 * Math.sin(3 * a + semilla) + 0.05 * q;
      pts.push([cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k]);
    }
  } else if (tipo === "subrayado") {
    for (let i = 0; i <= 30; i++) { const q = i / 30; pts.push([x + w * q, y + Math.sin(q * 5 + semilla) * 4 + q * 6 + J(i, 2)]); }
  } else if (tipo === "tachon") {
    for (let i = 0; i <= 24; i++) { const q = i / 24; pts.push([x - 10 + (w + 20) * q, y + h * (0.62 - 0.22 * q) + J(i, 3)]); }
  } else if (tipo === "check") {
    pts.push([x, y + h * 0.55], [x + w * 0.35, y + h], [x + w, y]);
  } else if (tipo === "flecha") {
    const mx = (x + x2) / 2, my = (y + y2) / 2, nx = -(y2 - y) * 0.25, ny = (x2 - x) * 0.25;
    for (let i = 0; i <= 30; i++) { const q = i / 30, a = (1 - q) * (1 - q), b = 2 * (1 - q) * q, c = q * q; pts.push([a * x + b * (mx + nx) + c * x2, a * y + b * (my + ny) + c * y2]); }
  }
  const L = [0];
  for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const lim = L[L.length - 1] * cl(p / (tipo === "flecha" ? 0.8 : 1));
  g.save(); g.strokeStyle = col; g.lineCap = "round"; g.lineJoin = "round";
  [[grosor, 1], [grosor * 0.45, 0.5]].forEach(([lw, al], pasada) => {
    g.lineWidth = lw; g.globalAlpha = al; g.beginPath();
    for (let i = 0; i < pts.length && L[i] <= lim; i++) {
      const px = pts[i][0] + (pasada ? 2.5 : 0), py = pts[i][1] + (pasada ? -2 : 0);
      i ? g.lineTo(px, py) : g.moveTo(px, py);
    }
    g.stroke();
  });
  if (tipo === "flecha" && p > 0.8) {
    const q = cl((p - 0.8) / 0.2), n = pts.length - 1, ang = Math.atan2(pts[n][1] - pts[n - 3][1], pts[n][0] - pts[n - 3][0]), l = 46 * q;
    g.globalAlpha = 1; g.lineWidth = grosor; g.beginPath();
    g.moveTo(x2, y2); g.lineTo(x2 - Math.cos(ang - 0.5) * l, y2 - Math.sin(ang - 0.5) * l);
    g.moveTo(x2, y2); g.lineTo(x2 - Math.cos(ang + 0.5) * l, y2 - Math.sin(ang + 0.5) * l); g.stroke();
  }
  g.restore();
}

// ---------- 6 · El que habla se encoge a TARJETA sobre materia + luz y vuelve (8 refs: 675962225366028344, 627337423141930050…) ----------
// o: {fuente (src: la persona), fondo (src: materia), t0, t1, caja: [x, y, w, h], radio, rot, etiqueta, foco: [fx, fy], acento}
function tarjetaHablante(g, t, o) {
  const {fuente, fondo, t0 = 0, t1 = Infinity, caja = [150, 330, 780, 1040], radio = 44, rot = -2, etiqueta, foco = [0.5, 0.3], acento = "#F1C611", luz = true} = o;
  const p = eio((t - t0) / 0.5) * (1 - eio((t - t1) / 0.45));
  if (p <= 0.001) { _pinta113(g, fuente); return; }
  g.save(); g.translate(540, 960); g.scale(1.04 - 0.04 * p, 1.04 - 0.04 * p); g.translate(-540, -960); _pinta113(g, fondo); g.restore();
  if (luz) {
    g.save(); g.globalCompositeOperation = "soft-light"; const lz = g.createLinearGradient(0, 0, 1080, 1500);
    lz.addColorStop(0, "rgba(255,236,200,.9)"); lz.addColorStop(0.55, "rgba(255,236,200,0)"); g.fillStyle = lz; g.fillRect(0, 0, 1080, 1920);
    g.globalCompositeOperation = "source-over"; const vg = g.createRadialGradient(400, 700, 300, 540, 960, 1250);
    vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(10,6,2,.62)"); g.fillStyle = vg; g.fillRect(0, 0, 1080, 1920); g.restore();
  }
  const x = lerp(0, caja[0], p), y = lerp(0, caja[1], p), w = lerp(1080, caja[2], p), h = lerp(1920, caja[3], p), r = radio * p;
  g.save(); g.translate(x + w / 2, y + h / 2); g.rotate(rot * p * Math.PI / 180);
  g.shadowColor = `rgba(0,0,0,${0.5 * p})`; g.shadowBlur = 70; g.shadowOffsetY = 34;
  g.fillStyle = "#000"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, r); g.fill(); g.shadowColor = "transparent";
  g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, r); g.clip();
  const fw = Math.max(w, h * 1080 / 1920), fh = fw * 1920 / 1080;
  _pinta113(g, fuente, -w / 2 - (fw - w) * foco[0], -h / 2 - (fh - h) * foco[1], fw, fh);
  g.restore();
  if (etiqueta) {
    const q = eb((t - t0 - 0.45) / 0.3) * (1 - eio((t - t1) / 0.2));
    _pildora113(g, etiqueta, 540, caja[1] - 70, {fondo: acento, col: "#111", esc: q, al: cl((t - t0 - 0.45) / 0.08), fs: 32, esp: 0.1});
  }
}

// ---------- 7a · Interludio de 1–2 s: UNA palabra o cifra en hoja blanca con luz de ventana o en negro (refs 1134555331144313780, 675962225366028344) ----------
// o: {txt, sub, t0, modo: "blanco"|"negro", col, caja (color de una caja 3D detrás de la palabra), acento, fuente}
function interludio(g, t, o) {
  const {txt, sub, t0 = 0, modo = "blanco", caja, acento = "#F1C611", fuente = F113.pesada} = o;
  const blanco = modo === "blanco", col = o.col || (blanco ? "#141414" : "#ffffff");
  g.fillStyle = blanco ? "#EEEAE3" : "#050505"; g.fillRect(0, 0, 1080, 1920);
  const [c, x] = _cv113("intl", 270, 480);
  if (blanco) {
    x.fillStyle = "rgba(255,250,240,.55)"; x.filter = "blur(14px)";
    for (let i = 0; i < 2; i++) { x.beginPath(); x.moveTo(40 + i * 95, -20); x.lineTo(110 + i * 95, -20); x.lineTo(250 + i * 95, 500); x.lineTo(180 + i * 95, 500); x.fill(); }
    x.filter = "none"; const v = x.createRadialGradient(135, 240, 120, 135, 240, 330); v.addColorStop(0, "rgba(0,0,0,0)"); v.addColorStop(1, "rgba(60,45,30,.35)");
    x.fillStyle = v; x.fillRect(0, 0, 270, 480);
  } else {
    const v = x.createRadialGradient(135, 520, 10, 135, 520, 330); v.addColorStop(0, _rgba113(acento, 0.22)); v.addColorStop(1, "rgba(0,0,0,0)");
    x.fillStyle = v; x.fillRect(0, 0, 270, 480);
  }
  g.save(); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, 1080, 1920); g.restore();
  const fs = _ajusta113(g, txt, fuente, 300, 900, -0.04), e = _entra113(t, t0, 0.22), z = 1.05 - 0.05 * e.p + 0.015 * (t - t0);
  g.save(); g.translate(540, 940); g.scale(z, z);
  g.font = fuente(fs); g.letterSpacing = `${(-0.04 * fs).toFixed(1)}px`; const w = g.measureText(txt).width;
  if (caja) {
    const pc = eo((t - t0 - 0.05) / 0.3), bw = (w + 90) * pc, bh = fs * 1.05, d = 26;
    g.save(); g.rotate(-0.03);
    g.fillStyle = "rgba(0,0,0,.25)"; g.filter = "blur(18px)"; g.fillRect(-bw / 2 + 20, -bh / 2 + 40, bw, bh); g.filter = "none";
    g.fillStyle = "#7d0d14"; g.beginPath(); g.moveTo(-bw / 2, bh / 2); g.lineTo(-bw / 2 + d, bh / 2 + d); g.lineTo(bw / 2 + d, bh / 2 + d); g.lineTo(bw / 2 + d, -bh / 2 + d); g.lineTo(bw / 2, -bh / 2); g.lineTo(bw / 2, bh / 2); g.fill();
    g.fillStyle = caja; g.fillRect(-bw / 2, -bh / 2, bw, bh); g.restore();
  }
  g.globalAlpha = e.a; g.filter = e.blur > 0.3 ? `blur(${e.blur.toFixed(1)}px)` : "none";
  g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = caja ? "#ffffff" : col;
  if (!blanco) { g.shadowColor = acento; g.shadowBlur = 30; }
  g.fillText(txt, 0, fs * 0.03);
  g.restore();
  if (sub) titulo113(g, t, {lineas: [{txt: sub, voz: "p"}], y: 940 - fs * 0.85, t0: t0 + 0.12, osc: blanco});
}

// ---------- 7b · Tríada con zoom progresivo: palabras seguidas, cada una más cerca (ref Dfa05aMOkvb: IMPUTAR / ACUSAR / JUZGAR) ----------
// o: {palabras, t0, paso, fondo (src opcional, se oscurece), col, acento (la última), fuente}
function triada(g, t, o) {
  const {palabras, t0 = 0, paso = 0.55, fondo, col = "#ffffff", acento = "#F1C611", fuente = F113.pesada} = o;
  const i = Math.max(0, Math.min(palabras.length - 1, Math.floor((t - t0) / paso))), u = cl((t - t0 - i * paso) / paso), ult = i === palabras.length - 1;
  const zf = 1 + i * 0.07 + 0.03 * u;
  g.save(); g.translate(540, 900); g.scale(zf, zf); g.translate(-540, -900);
  if (fondo) { _pinta113(g, fondo); g.fillStyle = "rgba(0,0,0,.68)"; g.fillRect(0, 0, 1080, 1920); } else { g.fillStyle = "#000"; g.fillRect(0, 0, 1080, 1920); }
  g.restore();
  if (t < t0) return;
  const txt = palabras[i], z = (1 + i * 0.16) * (1 + 0.05 * u), fs = _ajusta113(g, txt, fuente, 260, 940 / z, -0.03);
  g.save(); g.translate(540, 960); g.scale(z, z); g.textAlign = "center"; g.textBaseline = "middle";
  g.font = fuente(fs); g.letterSpacing = `${(-0.03 * fs).toFixed(1)}px`;
  const b = (1 - cl((t - t0 - i * paso) / 0.07)) * 8; g.filter = b > 0.3 ? `blur(${b.toFixed(1)}px)` : "none";
  if (ult) { g.shadowColor = acento; g.shadowBlur = 40; g.fillStyle = acento; } else g.fillStyle = col;
  g.fillText(txt, 0, 0); g.restore();
}

// ---------- 8 · Documento-prueba: tarjeta con el artículo de la ley y el NÚMERO gigante en el acento (ref DfVpWsmvCeT) ----------
// o: {fondo, numero, ley (rótulo chico), titulo, texto, resaltar (frase exacta dentro de texto), t0, acento, circulo}
function fichaLey(g, t, o) {
  const {fondo, numero, ley = "CÓDIGO PENAL", titulo = "", texto = "", resaltar = "", t0 = 0, acento = "#F1C611", circulo = true} = o;
  const u = t - t0;
  g.save(); g.filter = "blur(10px) brightness(.45)"; _pinta113(g, fondo, -30, -30, 1140, 1980); g.restore();
  g.save(); g.font = F113.fina(36); g.letterSpacing = "0px";
  const pals = texto.split(" "), filas = [[]]; let ancho = 0;
  pals.forEach((p, i) => { const w = g.measureText(p + " ").width; if (ancho + w > 780 && filas[filas.length - 1].length) { filas.push([]); ancho = 0; } filas[filas.length - 1].push({p, i, x: ancho, w}); ancho += w; });
  g.restore();
  const hCard = 200 + filas.length * 50 + 40, yC = 230;
  const r0 = resaltar ? texto.split(" ").findIndex((_, i, a) => a.slice(i).join(" ").startsWith(resaltar)) : -1, r1 = r0 >= 0 ? r0 + resaltar.split(" ").length - 1 : -1;
  const pn = eo((u - 0.25) / 0.45);
  if (pn > 0) {
    const fs = _ajusta113(g, numero, F113.pesada, 430, 760, -0.05);
    g.save(); g.globalAlpha = pn; g.textAlign = "center"; g.textBaseline = "alphabetic"; g.font = F113.pesada(fs); g.letterSpacing = `${(-0.05 * fs).toFixed(1)}px`;
    g.shadowColor = acento; g.shadowBlur = 50; g.fillStyle = acento; g.fillText(numero, 540, yC + hCard + fs * 0.78 + (1 - pn) * 120); g.restore();
    if (circulo) {
      const wN = _mide113(g, numero, F113.pesada, fs, -0.05);
      marcaMano(g, t, {tipo: "circulo", x: 540 - wN / 2, y: yC + hCard + fs * 0.05, w: wN, h: fs * 0.72, t0: t0 + 1.5, col: "#ffffff", grosor: 8, semilla: 3});
    }
  }
  const pc = eo(u / 0.35);
  g.save(); g.globalAlpha = pc; g.translate(0, (1 - pc) * 40);
  g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 50; g.shadowOffsetY = 20; g.fillStyle = "#FBFAF6";
  g.beginPath(); g.roundRect(90, yC, 900, hCard, 30); g.fill(); g.shadowColor = "transparent";
  g.fillStyle = "#8a8a8a"; g.font = F113.fina(26); g.letterSpacing = "6px"; g.textBaseline = "alphabetic"; g.fillText(ley.toUpperCase(), 140, yC + 70);
  g.fillStyle = "#151515"; g.font = F113.pesada(48); g.letterSpacing = "0px"; g.fillText(titulo, 140, yC + 140);
  g.font = F113.fina(36);
  const pr = cl((u - 0.9) / 0.6);
  filas.forEach((f, r) => f.forEach(pw => {
    const px = 140 + pw.x, py = yC + 205 + r * 50;
    if (pw.i >= r0 && pw.i <= r1 && pr > 0) {
      const k = (pw.i - r0) / Math.max(1, r1 - r0 + 1), q = cl((pr - k) * (r1 - r0 + 1));
      g.fillStyle = "rgba(241,198,17,.55)"; g.fillRect(px - 4, py - 34, (pw.w + 2) * q, 46);
    }
    g.fillStyle = "#333"; g.fillText(pw.p, px, py);
  }));
  g.restore();
}

// ---------- 9 · Galería con lámpara: foto en marco dorado bajo un cono de luz; el año escrito en la pared (refs 1086986060093505821, 1086986060087480861; pendiente desde el 31-oct) ----------
// o: {pared (src: pared_boiserie_lampara.jpg), foto (src), t0, anio, leyenda, cx, cy, w, h, gris}
function galeriaLampara(g, t, o) {
  const {pared, foto, t0 = 0, anio, leyenda, cx = 545, cy = 860, w = 470, h = 590, gris = false} = o;
  const u = t - t0, z = 1 + 0.025 * Math.max(0, u);
  g.save(); g.translate(cx, cy); g.scale(z, z); g.translate(-cx, -cy);
  _pinta113(g, pared);
  const fw = w + 2 * 34 + 2 * 44, fh = h + 2 * 34 + 2 * 44, x0 = cx - fw / 2, y0 = cy - fh / 2, pf = eo((u - 0.1) / 0.5);
  g.save(); g.globalAlpha = pf;
  g.shadowColor = "rgba(20,10,0,.6)"; g.shadowBlur = 50; g.shadowOffsetY = 34; g.fillStyle = "#3a2a10"; g.fillRect(x0, y0, fw, fh); g.shadowColor = "transparent";
  const oro = g.createLinearGradient(x0, y0, x0 + fw, y0 + fh);
  [["#6e5114", 0], ["#f3d27a", 0.22], ["#9c7425", 0.45], ["#f7e2a2", 0.62], ["#7d5c1b", 0.85], ["#d9b45a", 1]].forEach(([c, s]) => oro.addColorStop(s, c));
  g.fillStyle = oro; g.fillRect(x0, y0, fw, fh);
  g.strokeStyle = "rgba(60,40,5,.6)"; g.lineWidth = 3; g.strokeRect(x0 + 10, y0 + 10, fw - 20, fh - 20); g.strokeRect(x0 + 30, y0 + 30, fw - 60, fh - 60);
  g.fillStyle = "#EFE8DA"; g.fillRect(x0 + 34, y0 + 34, fw - 68, fh - 68);
  g.fillStyle = "rgba(0,0,0,.25)"; g.fillRect(x0 + 34 + 44 - 3, y0 + 34 + 44 - 3, w + 6, h + 6);
  g.save(); g.beginPath(); g.rect(cx - w / 2, cy - h / 2, w, h); g.clip();
  if (gris) g.filter = "grayscale(1) sepia(.25) contrast(1.05)";
  _pinta113(g, foto, cx - w / 2, cy - h / 2, w, h, 0.5, 0.35); g.restore();
  g.restore();
  const luz = cl((u - 0.05) / 0.12) * (u < 0.22 && u > 0.12 ? 0.6 : 1);
  g.save(); g.globalCompositeOperation = "lighter"; g.globalAlpha = 0.32 * luz;
  const cono = g.createRadialGradient(cx, y0 - 60, 20, cx, y0 + 120, fw * 0.75);
  cono.addColorStop(0, "rgba(255,214,150,.9)"); cono.addColorStop(1, "rgba(255,214,150,0)"); g.fillStyle = cono; g.fillRect(x0 - 200, y0 - 300, fw + 400, fh + 300);
  g.restore();
  if (anio) {
    const e = _entra113(t, t0 + 0.6, 0.35);
    g.save(); g.globalAlpha = e.a * 0.85; g.textAlign = "center"; g.font = F113.serif(230); g.letterSpacing = "0px";
    g.fillStyle = "rgba(255,230,180,.55)"; g.globalCompositeOperation = "soft-light"; g.fillText(anio, cx, y0 + fh + 310 + e.dy);
    g.globalCompositeOperation = "source-over"; g.globalAlpha = e.a * 0.35; g.fillStyle = "#fff3dc"; g.fillText(anio, cx, y0 + fh + 310 + e.dy); g.restore();
  }
  if (leyenda) {
    const e = _entra113(t, t0 + 0.9);
    g.save(); g.globalAlpha = e.a; g.fillStyle = "#F4EFE6"; g.shadowColor = "rgba(0,0,0,.4)"; g.shadowBlur = 12;
    g.font = F113.fina(24); g.letterSpacing = "5px"; const lw = g.measureText(leyenda.toUpperCase()).width + 50;
    g.fillRect(cx - lw / 2, y0 + fh + 40, lw, 56); g.shadowColor = "transparent"; g.fillStyle = "#3b2f1e"; g.textAlign = "center"; g.textBaseline = "middle";
    g.fillText(leyenda.toUpperCase(), cx, y0 + fh + 69); g.restore();
  }
  g.restore();
  if (u < 0.3) { g.fillStyle = `rgba(0,0,0,${0.55 * (1 - luz)})`; g.fillRect(0, 0, 1080, 1920); }
}

// ---------- 10 · Tarjetas que caen y se apilan + un total que cuenta (refs 984106956079596842 «sueldos», 347269821291160838) ----------
// o: {items: [{titulo, valor}], t0, paso, total: {txt, valor, pre, suf}, fondo (src), tema: "claro"|"oscuro", acento, titulo}
function pilaTarjetas(g, t, o) {
  const {items = [], t0 = 0, paso = 0.38, total, fondo, tema = "claro", acento = "#FF2B3A", titulo} = o;
  const claro = tema === "claro";
  if (fondo) _pinta113(g, fondo); else { g.fillStyle = claro ? "#EDEAE4" : "#0b0b10"; g.fillRect(0, 0, 1080, 1920); }
  if (titulo) titulo113(g, t, {lineas: Array.isArray(titulo) ? titulo : [{txt: titulo, voz: "g"}], y: 300, t0, osc: claro, acento, fsG: 120});
  items.forEach((it, i) => {
    const ti = t0 + 0.25 + i * paso, p = cl((t - ti) / 0.42);
    if (p <= 0) return;
    const col = i % 2, fila = Math.floor(i / 2), cx = col ? 790 : 290, cy = 560 + fila * 270, q = eb(p), rot = (R(i * 7 + 3) - 0.5) * 7 * (1 - 0.6 * eo(p));
    g.save(); g.translate(cx, lerp(cy - 520, cy, q)); g.rotate(rot * Math.PI / 180); g.globalAlpha = cl(p * 3);
    g.shadowColor = "rgba(0,0,0,.28)"; g.shadowBlur = 36; g.shadowOffsetY = 16;
    g.fillStyle = claro ? "#ffffff" : "rgba(30,30,38,.92)"; g.beginPath(); g.roundRect(-225, -115, 450, 230, 30); g.fill(); g.shadowColor = "transparent";
    if (!claro) { g.strokeStyle = "rgba(255,255,255,.14)"; g.lineWidth = 2; g.stroke(); }
    g.textAlign = "left"; g.textBaseline = "alphabetic"; g.letterSpacing = "0px";
    g.fillStyle = claro ? "#6b6b6b" : "rgba(255,255,255,.6)"; g.font = F113.fina(32); g.fillText(it.titulo, -185, -30);
    g.fillStyle = claro ? "#121212" : "#fff"; g.font = F113.pesada(58); g.fillText(it.valor, -185, 50);
    g.restore();
  });
  if (total) {
    const tt = t0 + 0.25 + items.length * paso + 0.2, p = eo(((o.tq ?? t) - tt) / 0.9);   // o.tq: tiempo por cuadro final (todo60 no duplica las cifras)
    if (p > 0) {
      const yT = 560 + Math.ceil(items.length / 2) * 270 + 60;
      g.save(); g.globalAlpha = cl((t - tt) / 0.15); g.fillStyle = claro ? "#151515" : "#fff"; g.fillRect(140, yT - 40, 800, 3);
      g.textAlign = "center"; g.font = F113.fina(36); g.letterSpacing = "8px"; g.fillText(total.txt.toUpperCase(), 540, yT + 30);
      const v = Math.round(total.valor * p), s = (total.pre || "") + _cop113(v) + (total.suf || "");
      g.letterSpacing = "-3px"; const fs = _ajusta113(g, s, F113.pesada, 150, 960, -0.02);
      g.font = F113.pesada(fs); g.fillStyle = acento; g.fillText(s, 540, yT + 30 + fs * 0.95); g.restore();
    }
  }
}

// ---------- 11 · Semitono (puntos de periódico) en B/N para material externo; la persona o el logo quedan a color (refs 1129840625297201275, 348606827427218848) ----------
// Sin getImageData (Chromium «ensucia» el lienzo con file://): luminancia por celda + patrón radial y umbral con filter contrast.
// o: {celda (divisor de 1080 y 1920: 8, 10, 12…), tinta, papel, mate (src de lo que queda a color), contraste}
function semitono(g, src, o = {}) {
  const {celda = 12, papel = "#EDE6D8", mate, contraste = 1.25, brillo = 1.05} = o;
  const cw = 1080 / celda, ch = 1920 / celda;
  const [a, ax] = _cv113("st_a", cw, ch); ax.filter = `grayscale(1) contrast(${contraste}) brightness(${brillo})`; _pinta113(ax, src, 0, 0, cw, ch);
  if (!_C113.st_pat || _C113.st_pat.width !== celda) {
    const p = document.createElement("canvas"); p.width = p.height = celda; const px = p.getContext("2d");
    const rg = px.createRadialGradient(celda / 2, celda / 2, 0, celda / 2, celda / 2, celda * 0.7);
    rg.addColorStop(0, "#000"); rg.addColorStop(1, "#fff"); px.fillStyle = rg; px.fillRect(0, 0, celda, celda); _C113.st_pat = p;
  }
  const [b, bx] = _cv113("st_b");
  bx.fillStyle = "#000"; bx.fillRect(0, 0, 1080, 1920);
  bx.imageSmoothingEnabled = false; bx.globalAlpha = 0.5; bx.drawImage(a, 0, 0, 1080, 1920);
  bx.globalCompositeOperation = "lighter"; bx.fillStyle = bx.createPattern(_C113.st_pat, "repeat"); bx.fillRect(0, 0, 1080, 1920);
  const [c, cx] = _cv113("st_c"); cx.filter = "contrast(40)"; cx.drawImage(b, 0, 0);
  g.save(); g.fillStyle = papel; g.fillRect(0, 0, 1080, 1920); g.globalCompositeOperation = "multiply"; g.drawImage(c, 0, 0); g.restore();
  if (mate) _encima113(g, src, mate, "st_m");
}

// ---------- 12 · Pantalla real en un cuarto oscuro: el contenido va en la pantalla con perspectiva y su luz tiñe el cuarto (refs 911838255825195438, 933934041499199837) ----------
// o: {fondo (src: portatil_cuarto_oscuro.jpg), esquinas: {si, sd, id, ii} en px de 1080x1920, contenido (función (g, w, h) o imagen), luz (color), t0, wC, hC}
function pantallaCuarto(g, t, o) {
  const {fondo, esquinas: E, contenido, luz = "#00E5CB", t0 = 0, wC = 1280, hC = 820} = o;
  const u = Math.max(0, t - t0), z = 1 + 0.03 * u, cx = (E.si[0] + E.id[0]) / 2, cy = (E.si[1] + E.id[1]) / 2;
  g.save(); g.translate(cx, cy); g.scale(z, z); g.translate(-cx, -cy);
  _pinta113(g, fondo);
  const [c, x] = _cv113("pc_cont", wC, hC);
  if (typeof contenido === "function") contenido(x, wC, hC); else _pinta113(x, contenido, 0, 0, wC, hC);
  const Hm = _homografia113([[0, 0], [1, 0], [1, 1], [0, 1]], [E.si, E.sd, E.id, E.ii]), N = 10;
  const P = (s, v) => { const d = Hm[6] * s + Hm[7] * v + 1; return [(Hm[0] * s + Hm[1] * v + Hm[2]) / d, (Hm[3] * s + Hm[4] * v + Hm[5]) / d]; };
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const s0 = i / N, s1 = (i + 1) / N, v0 = j / N, v1 = (j + 1) / N;
    _tri113(g, c, [[s0 * wC, v0 * hC], [s1 * wC, v0 * hC], [s1 * wC, v1 * hC]], [P(s0, v0), P(s1, v0), P(s1, v1)]);
    _tri113(g, c, [[s0 * wC, v0 * hC], [s1 * wC, v1 * hC], [s0 * wC, v1 * hC]], [P(s0, v0), P(s1, v1), P(s0, v1)]);
  }
  g.save(); g.globalCompositeOperation = "soft-light"; g.globalAlpha = 0.55;
  const rg = g.createRadialGradient(cx, cy + 120, 60, cx, cy + 120, 900); rg.addColorStop(0, luz); rg.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = rg; g.fillRect(0, 0, 1080, 1920); g.globalCompositeOperation = "color"; g.globalAlpha = 0.28;
  g.fillStyle = rg; g.fillRect(0, E.ii[1], 1080, 1920 - E.ii[1]); g.restore();
  g.restore();
}

function _homografia113(src, dst) {
  const A = [], b = [];
  for (let i = 0; i < 4; i++) {
    const [x, y] = src[i], [X, Y] = dst[i];
    A.push([x, y, 1, 0, 0, 0, -x * X, -y * X]); b.push(X);
    A.push([0, 0, 0, x, y, 1, -x * Y, -y * Y]); b.push(Y);
  }
  for (let i = 0; i < 8; i++) {
    let m = i;
    for (let k = i + 1; k < 8; k++) if (Math.abs(A[k][i]) > Math.abs(A[m][i])) m = k;
    [A[i], A[m]] = [A[m], A[i]]; [b[i], b[m]] = [b[m], b[i]];
    for (let k = i + 1; k < 8; k++) { const f = A[k][i] / A[i][i]; for (let j = i; j < 8; j++) A[k][j] -= f * A[i][j]; b[k] -= f * b[i]; }
  }
  const h = Array(8).fill(0);
  for (let i = 7; i >= 0; i--) { let s = b[i]; for (let j = i + 1; j < 8; j++) s -= A[i][j] * h[j]; h[i] = s / A[i][i]; }
  return h;
}

function _tri113(g, img, s, d) {
  const cx = (d[0][0] + d[1][0] + d[2][0]) / 3, cy = (d[0][1] + d[1][1] + d[2][1]) / 3;
  const D = d.map(([x, y]) => { const dx = x - cx, dy = y - cy, l = Math.hypot(dx, dy) || 1; return [x + dx / l * 0.7, y + dy / l * 0.7]; });
  const [[x0, y0], [x1, y1], [x2, y2]] = s, [[u0, v0], [u1, v1], [u2, v2]] = D;
  const den = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0);
  if (Math.abs(den) < 1e-6) return;
  const a = ((u1 - u0) * (y2 - y0) - (u2 - u0) * (y1 - y0)) / den, c = ((u2 - u0) * (x1 - x0) - (u1 - u0) * (x2 - x0)) / den;
  const b = ((v1 - v0) * (y2 - y0) - (v2 - v0) * (y1 - y0)) / den, d2 = ((v2 - v0) * (x1 - x0) - (v1 - v0) * (x2 - x0)) / den;
  g.save(); g.beginPath(); g.moveTo(u0, v0); g.lineTo(u1, v1); g.lineTo(u2, v2); g.closePath(); g.clip();
  g.transform(a, b, c, d2, u0 - a * x0 - c * y0, v0 - b * x0 - d2 * y0); g.drawImage(img, 0, 0); g.restore();
}

// ===== RECETAS PINTEREST (tanda 2026-11-11: 19 referencias + 27 «puro código») =====
// Catálogo y razones: investigacion/conocimiento/06-efectos-after-effects.md §10. Análisis por video: conocimiento/refs-2026-11-11/.
// Todas dibujan en el contexto `g` (en el motor: fctx) y son función pura del tiempo t (deterministas para render).
// Usan los helpers del motor: cl, lerp, eo, eio, eb, R. Fuentes: SFB (sans bold), SFM (sans medium), ISI (serif cursiva).
// Probar sin video: uv run python ~/EditorVideosPro/herramientas/motion_kit/demo/probar.py  → hojas en cache/demo_recetas/

const PAL_IT = {negro: "#000000", cosmos: "#0A0A1A", neural: "#00E5CB", synapsis: "#7B5EA7", blanco: "#FFFFFF", alerta: "#FF2B3A"};
const rgba = (hex, a) => { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; };

// ---------- 1 · Fondo aurora: manchas de luz que derivan (refs 933934, 1102185…, 1023302) ----------
// Siempre DETRÁS de algo (texto o persona), nunca protagonista: la malla de degradado sola es el cliché «IA» que él castiga.
const AUR = document.createElement("canvas"); AUR.width = 270; AUR.height = 480; const AURg = AUR.getContext("2d");
function aurora(g, t, o = {}) {
  const {base = PAL_IT.cosmos, cols = [PAL_IT.synapsis, PAL_IT.neural, PAL_IT.synapsis], fuerza = 0.5, vel = 0.12, al = 1, W = 1080, H = 1920} = o;
  if (al <= 0) return;
  const a = AURg; a.globalCompositeOperation = "source-over"; a.fillStyle = base; a.fillRect(0, 0, 270, 480);
  a.globalCompositeOperation = "lighter";
  cols.forEach((c, i) => {   // cada mancha recorre una Lissajous lenta distinta
    const x = 135 + 120 * Math.sin(t * vel * 2.0 + i * 2.1), y = 240 + 190 * Math.sin(t * vel * 1.3 + i * 1.7 + 1), r = 140 + 45 * Math.sin(t * vel + i * 0.9);
    const gr = a.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, rgba(c, fuerza)); gr.addColorStop(1, rgba(c, 0));
    a.fillStyle = gr; a.fillRect(0, 0, 270, 480);
  });
  g.save(); g.globalAlpha = al; g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high"; g.drawImage(AUR, 0, 0, W, H); g.restore();   // escalar ×4 = desenfoque gratis
}

// ---------- 2 · Frase en dos voces: entra GRANDE y borrosa, queda chica y nítida (Bleap 1102185…, 968273, «Share this post») ----------
// palabras: [{txt, voz: "sans"|"serif", t0, col?}] · la serif cursiva es la palabra con emoción (va en acento).
// La línea se re-centra mientras cada palabra «ocupa» su espacio. t1 = salida (se va con desenfoque).
function fraseDosVoces(g, t, o) {
  const {palabras, x = 540, y = 960, fs: fs0 = 96, col = PAL_IT.blanco, acento = PAL_IT.neural, dur = 0.34, dolly = 1.7, blur0 = 22, esp = 0.27, t1 = Infinity, anchoMax = 940} = o;
  const sal = eio((t - t1) / 0.22); if (sal >= 1 || t < palabras[0].t0) return;
  g.save(); g.textBaseline = "alphabetic"; g.textAlign = "center";
  const fuente = (v, f) => v === "serif" ? `${Math.round(f * 1.14)}px ISI` : `${f}px SFB`;
  const mide = f => palabras.map(p => { g.font = fuente(p.voz, f); return g.measureText(p.txt).width; });
  let fs = fs0, ws = mide(fs); const total = ws.reduce((a, b) => a + b, 0) + fs * esp * (palabras.length - 1);
  if (total > anchoMax) { fs = Math.floor(fs0 * anchoMax / total); ws = mide(fs); }   // nunca se sale de la pantalla
  const sp = fs * esp, pr = palabras.map(p => eo((t - p.t0) / dur)), res = palabras.map(p => eo((t - p.t0) / (dur * 0.5)));   // res: el hueco se abre al doble de rápido
  const anchoAct = palabras.reduce((a, p, i) => a + (t >= p.t0 ? (ws[i] + (i ? sp : 0)) * res[i] : 0), 0);
  let cx = x - anchoAct / 2;
  palabras.forEach((p, i) => {
    if (t < p.t0) return; const k = pr[i]; if (i) cx += sp * res[i];
    const s = lerp(dolly, 1, k) * lerp(1, 0.92, sal), b = blur0 * (1 - k) + 18 * sal;
    g.save(); g.font = fuente(p.voz, fs); g.fillStyle = p.col || (p.voz === "serif" ? acento : col); g.globalAlpha = cl(k * 1.8) * (1 - sal);
    if (b > 0.4) g.filter = `blur(${b.toFixed(1)}px)`;
    g.translate(cx + ws[i] * res[i] / 2, y); g.scale(s, s); g.fillText(p.txt, 0, 0); g.restore();
    cx += ws[i] * res[i];
  });
  g.restore();
}

// ---------- 3 · Ranking que se revela con desenfoque (270414 + 977281) ----------
// items: [{nombre, tag, tono: "top"|"sirve"|"evita", t?}] · cada ficha entra desenfocada y se ENFOCA en su turno; la etiqueta hace pop.
// Pide comentarios: úsalo con una tarjeta de pregunta al final («¿Cuál usas tú?»). El texto entra sin rebote; el rebote es solo para la etiqueta.
function rankingRevela(g, t, o) {
  const {t0 = 0, items, x = 80, y = 560, w = 920, h = 150, gap = 24, paso = 0.85, tema = "oscuro", acento = PAL_IT.neural} = o;
  const TONO = {top: acento, sirve: PAL_IT.synapsis, evita: PAL_IT.alerta};
  items.forEach((it, i) => {
    const ent = eo((t - t0 - i * 0.07) / 0.45); if (ent <= 0) return;
    const ti = it.t ?? (t0 + 0.6 + i * paso), foco = eio((t - ti) / 0.32), yy = y + i * (h + gap) + (1 - ent) * 70;
    g.save(); g.globalAlpha = ent * lerp(0.55, 1, foco);
    if (foco < 1) g.filter = `blur(${(15 * (1 - foco)).toFixed(1)}px)`;
    g.fillStyle = tema === "oscuro" ? "rgba(255,255,255,0.065)" : "#FFFFFF"; g.beginPath(); g.roundRect(x, yy, w, h, 34); g.fill();
    const borde = g.createLinearGradient(x, yy, x + w, yy + h); borde.addColorStop(0, tema === "oscuro" ? "rgba(255,255,255,.42)" : "rgba(10,10,26,.18)"); borde.addColorStop(1, "rgba(255,255,255,.04)");
    g.strokeStyle = borde; g.lineWidth = 2; g.stroke();
    g.textBaseline = "middle"; g.font = "60px SFB"; g.fillStyle = foco > 0.5 ? (TONO[it.tono] || acento) : (tema === "oscuro" ? "rgba(255,255,255,.35)" : "rgba(10,10,26,.3)");
    g.fillText(String(i + 1).padStart(2, "0"), x + 40, yy + h / 2 + 2);
    g.font = "52px SFB"; g.fillStyle = tema === "oscuro" ? "#fff" : PAL_IT.cosmos; g.fillText(it.nombre, x + 160, yy + h / 2 + 2);
    g.restore();
    const pop = eb((t - ti - 0.18) / 0.32); if (pop <= 0 || !it.tag) return;   // etiqueta: pop con sobreimpulso
    g.save(); g.font = "34px SFB"; const tw = g.measureText(it.tag).width + 56, px = x + w - 34 - tw / 2, py = yy + h / 2;
    g.translate(px, py); g.scale(pop, pop); g.fillStyle = TONO[it.tono] || acento; g.beginPath(); g.roundRect(-tw / 2, -32, tw, 64, 32); g.fill();
    g.fillStyle = it.tono === "top" ? PAL_IT.cosmos : "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(it.tag, 0, 2); g.restore();
  });
}

// ---------- 4 · Péndulo que barre: pregunta | respuesta (1149684611160345748) ----------
// El hilo es la frontera: de un lado la pantalla clara con el DOLOR, del otro la oscura con la SOLUCIÓN. Gancho en bucle.
// preguntas: ["¿Contestas\ntarde?", …] (cambia en cada vaivén) · respuesta: "Lo hace\ntu agente" · img: isotipo que cuelga (opcional).
function penduloBarrido(g, t, o) {
  const {preguntas, respuesta, periodo = 2.4, amp = 0.28, pivote = [540, -700], largo = 1980, img = null, fs = 128,
         colA = "#F2F2EF", tintaA = PAL_IT.cosmos, colB = PAL_IT.cosmos, tintaB = PAL_IT.blanco, acento = PAL_IT.neural, y = 980, al = 1} = o;
  if (al <= 0) return;
  const th = o.th !== undefined ? o.th : amp * Math.sin(2 * Math.PI * t / periodo), dx = Math.sin(th), dy = Math.cos(th), [px, py] = pivote;
  const bx = px + dx * largo, by = py + dy * largo, F = 5000, nx = dy, ny = -dx;
  const bloque = (txt, tinta, serif) => { const L = txt.split("\n"); g.textAlign = "center"; g.textBaseline = "middle";
    L.forEach((l, i) => { g.font = serif && i === L.length - 1 ? `${Math.round(fs * 1.15)}px ISI` : `${fs}px SFB`; g.fillStyle = serif && i === L.length - 1 ? acento : tinta;
      g.fillText(l, 540, y + (i - (L.length - 1) / 2) * fs * 1.05); }); };
  g.save(); g.globalAlpha = al;
  g.fillStyle = colA; g.fillRect(0, 0, 1080, 1920); bloque(preguntas[Math.floor(t / periodo) % preguntas.length], tintaA, false);
  g.save(); g.beginPath(); g.moveTo(px - dx * F, py - dy * F); g.lineTo(px + dx * F, py + dy * F); g.lineTo(px + dx * F + nx * F, py + dy * F + ny * F); g.lineTo(px - dx * F + nx * F, py - dy * F + ny * F); g.closePath(); g.clip();
  g.fillStyle = colB; g.fillRect(0, 0, 1080, 1920); bloque(respuesta, tintaB, true); g.restore();
  g.strokeStyle = acento; g.lineWidth = 5; g.beginPath(); g.moveTo(px - dx * F, py - dy * F); g.lineTo(px + dx * F, py + dy * F); g.stroke();   // el hilo cruza toda la pantalla
  g.save(); g.translate(bx, by); g.rotate(-th);
  if (img && img.complete && img.naturalWidth) { const s = 150 / Math.max(img.naturalWidth, img.naturalHeight); g.drawImage(img, -img.naturalWidth * s / 2, -img.naturalHeight * s / 2, img.naturalWidth * s, img.naturalHeight * s); }
  else { g.fillStyle = acento; g.shadowColor = acento; g.shadowBlur = 40; g.beginPath(); g.arc(0, 0, 46, 0, Math.PI * 2); g.fill(); }
  g.restore(); g.restore();
}

// ---------- 5 · Tecleo grande con cámara que sigue al cursor (72761) ----------
// El cursor, al terminar, se vuelve un destello de 4 puntas. acentos: palabras que van en color.
function tecleoGrande(g, t, o) {
  const {txt, t0 = 0, cps = 14, fs = 150, y = 960, col = PAL_IT.blanco, acento = PAL_IT.neural, acentos = [], margen = 110, W = 1080} = o;
  if (t < t0) return;
  const pos = Math.min(txt.length, (t - t0) * cps), n = Math.floor(pos), fr = pos - n;
  g.save(); g.font = `${fs}px SFB`; g.textBaseline = "middle"; g.textAlign = "left";
  const mw = k => g.measureText(txt.slice(0, k)).width, wTot = mw(txt.length);
  const wS = mw(n) + (n < txt.length ? fr * (mw(n + 1) - mw(n)) : 0);   // ancho continuo: la cámara no salta por letra
  const fin = t0 + txt.length / cps + 0.25, zo = eio((t - fin - 0.45) / 0.55), fit = Math.min(1, (W - 2 * margen) / wTot);
  const x0 = wTot <= W - 2 * margen ? (W - wTot) / 2 : lerp(Math.min(margen, W - margen - wS), (W - wTot) / 2, zo);
  if (zo > 0 && fit < 1) { const z = lerp(1, fit, zo); g.translate(W / 2, y); g.scale(z, z); g.translate(-W / 2, -y); }   // alejamiento final
  const marcas = new Array(txt.length).fill(false);
  acentos.forEach(a => { const i = txt.indexOf(a); if (i >= 0) for (let k = i; k < i + a.length; k++) marcas[k] = true; });
  let x = x0;
  for (let k = 0; k < n; k++) { const ch = txt[k]; g.fillStyle = marcas[k] ? acento : col; g.fillText(ch, x, y); x += g.measureText(ch).width; }
  if (t < fin) { if (Math.floor(t * 2.2) % 2 === 0 || t - t0 < txt.length / cps) { g.fillStyle = acento; g.fillRect(x + fs * 0.06, y - fs * 0.48, fs * 0.08, fs * 0.92); } }
  else { const u = (t - fin) / 0.7; if (u < 1) {   // el cursor se transforma en destello
    const s = eb(cl(u / 0.35)) * fs * 0.42 * (1 - eio(cl((u - 0.5) / 0.5))); g.translate(x + fs * 0.3, y); g.rotate(u * 1.2); g.fillStyle = acento; g.shadowColor = acento; g.shadowBlur = 30;
    g.beginPath(); for (let k = 0; k < 8; k++) { const r = k % 2 ? s * 0.22 : s, a = k * Math.PI / 4; g[k ? "lineTo" : "moveTo"](Math.cos(a) * r, Math.sin(a) * r); } g.closePath(); g.fill(); } }
  g.restore();
}

// ---------- 6 · Marco HUD con capítulos «01/07» (968273) ----------
// Visor técnico FIJO para series tipo «7 cosas que hace tu agente». Late al compás (bpm) de la música.
function marcoHUD(g, t, o = {}) {
  const {seccion = 1, total = 7, titulo = "", marca = "ITERIA · AI", t0 = 0, bpm = 120, acento = PAL_IT.neural, col = "rgba(255,255,255,.78)", W = 1080, H = 1920, m = 56} = o;
  const ent = eo((t - t0) / 0.55); if (ent <= 0) return;
  const beat = (t - t0) * bpm / 60, pulso = 1 - cl((beat % 1) / 0.35), L = 70 * ent;
  g.save(); g.strokeStyle = col; g.lineWidth = 3; g.lineCap = "square";
  [[m, m, 1, 1], [W - m, m, -1, 1], [m, H - m, 1, -1], [W - m, H - m, -1, -1]].forEach(([x, y, sx, sy]) => { g.beginPath(); g.moveTo(x, y + sy * L); g.lineTo(x, y); g.lineTo(x + sx * L, y); g.stroke(); });
  g.globalAlpha = ent; g.font = "26px SFM"; g.fillStyle = col; g.textBaseline = "middle";
  g.textAlign = "left"; g.fillText(marca, m + 18, m + 44);
  g.textAlign = "right"; const pad = n => String(n).padStart(2, "0"); g.fillStyle = "rgba(255,255,255,.45)"; g.fillText(`/${pad(total)}`, W - m - 18, m + 44);
  const wt = g.measureText(`/${pad(total)}`).width; g.font = "40px SFB"; g.fillStyle = acento; g.fillText(pad(seccion), W - m - 22 - wt, m + 42);
  const sw = (W - 2 * m - 36 - (total - 1) * 10) / total;   // barra de capítulos
  for (let k = 0; k < total; k++) { const x = m + 18 + k * (sw + 10), on = k + 1 < seccion ? 1 : k + 1 === seccion ? 1 : 0;
    g.fillStyle = on ? acento : "rgba(255,255,255,.18)"; g.globalAlpha = ent * (k + 1 === seccion ? 0.75 + 0.25 * pulso : 1); g.fillRect(x, H - m - 40, sw, 6); }
  g.globalAlpha = ent; g.font = "24px SFM"; g.fillStyle = col; g.textAlign = "left"; g.fillText(titulo.toUpperCase(), m + 18, H - m - 76);
  const tc = Math.max(0, t - t0); g.textAlign = "right"; g.fillText(`${pad(Math.floor(tc / 60))}:${pad(Math.floor(tc % 60))}:${pad(Math.floor(tc * 30 % 30))}`, W - m - 18, H - m - 76);
  g.fillStyle = "rgba(255,255,255,.35)";   // regla lateral que corre despacio
  for (let k = 0; k < 26; k++) { const yy = 420 + ((k * 44 + t * 30) % (26 * 44)); g.fillRect(m + 4, yy, k % 5 ? 10 : 22, 2); }
  g.restore();
}

// ---------- 7 · Lista de vidrio que llega desde la cámara (937452) ----------
// filas: [{nombre, rol, estado, color}] · CRM, leads del día, clientes que respondió el agente. 3D falso: escala + aplastado + desenfoque.
function listaVidrio3D(g, t, o) {
  const {t0 = 0, filas, x = 80, y = 560, w = 920, h = 136, gap = 22, stagger = 0.3, dur = 0.55, tema = "oscuro", acento = PAL_IT.neural} = o;
  filas.forEach((f, i) => {
    const p = eo((t - t0 - i * stagger) / dur); if (p <= 0) return;
    const yy = y + i * (h + gap), s = lerp(2.3, 1, p);
    g.save(); g.globalAlpha = cl(p * 1.6); g.translate(x + w / 2, yy + h / 2 + (1 - p) * 260); g.scale(s, s * lerp(0.55, 1, p)); g.rotate(lerp(-0.06, 0, p));
    if (p < 1) g.filter = `blur(${(12 * (1 - p)).toFixed(1)}px)`;
    g.fillStyle = tema === "oscuro" ? "rgba(20,22,38,.62)" : "rgba(255,255,255,.78)"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 30); g.fill();
    const rim = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); rim.addColorStop(0, tema === "oscuro" ? "rgba(255,255,255,.55)" : "rgba(255,255,255,1)"); rim.addColorStop(0.5, "rgba(255,255,255,.06)"); rim.addColorStop(1, rgba(acento, 0.45));
    g.strokeStyle = rim; g.lineWidth = 2.2; g.stroke();
    const ini = f.nombre.split(" ").map(s => s[0]).join("").slice(0, 2).toUpperCase();
    g.fillStyle = f.color || PAL_IT.synapsis; g.beginPath(); g.arc(-w / 2 + 78, 0, 42, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#fff"; g.font = "32px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(ini, -w / 2 + 78, 2);
    g.textAlign = "left"; g.fillStyle = tema === "oscuro" ? "#fff" : PAL_IT.cosmos; g.font = "42px SFB"; g.fillText(f.nombre, -w / 2 + 146, -18);
    g.font = "30px SFM"; g.fillStyle = tema === "oscuro" ? "rgba(255,255,255,.55)" : "rgba(10,10,26,.5)"; g.fillText(f.rol, -w / 2 + 146, 26);
    if (f.estado) { g.font = "28px SFB"; const tw = g.measureText(f.estado).width + 44; g.fillStyle = rgba(acento, 0.16); g.beginPath(); g.roundRect(w / 2 - 30 - tw, -26, tw, 52, 26); g.fill();
      g.fillStyle = acento; g.textAlign = "center"; g.fillText(f.estado, w / 2 - 30 - tw / 2, 2); }
    g.restore();
  });
}

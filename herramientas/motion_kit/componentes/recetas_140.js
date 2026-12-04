// ===== RECETAS DEL ESTUDIO TOTAL DE LAS 140 REFS (2026-11-27) =====
// Skill: .claude/skills/motion-creativo (catalogo.md y palabras_grandes.md dicen QUÉ y CUÁNDO; aquí está el CÓMO).
// Estudio: ~/EditorVideosPro/herramientas/motion_kit/biblioteca/estudio_total/ (149 fichas, métricas y sonido).
// Todas son funciones puras de t (deterministas para todo60) y pintan en el contexto g de 1080x1920.
// Usan los helpers del motor (cl, lerp, eo, eio, eb, R) y los de recetas_113.js (_cv113, _pinta113, _encima113).
// Una «fuente de imagen» (fondo, persona, mate) puede ser una Image/canvas (se pinta en modo cubrir) o una función (g) => pinta 1080x1920.
// Colores SOLO de Iteria. Letras: TG = Tusker (concepto), SFB = SF Pro Bold, SFM = SF Pro Medium (conector), ISI = Instrument Serif Italic (matiz).

const I140 = {void: "#000000", cosmos: "#0A0A1A", neural: "#00E5CB", synapsis: "#7B5EA7", clarity: "#FFFFFF", alerta: "#FF2B3A"};
const _c140 = (n) => n / 30;                                   // cuadros a 30 cps → segundos
const _eoExpo = p => p >= 1 ? 1 : 1 - Math.pow(2, -10 * cl(p));
const _eiExpo = p => p <= 0 ? 0 : Math.pow(2, 10 * cl(p) - 10);
function _hex140(h) { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; }
function _mezcla140(a, b, p) { const A = _hex140(a), B = _hex140(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], cl(p)))).join(",")})`; }
function _miles140(n) { const s = String(Math.round(Math.abs(n))); return (n < 0 ? "−" : "") + s.replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
// Ajusta el tamaño de letra para que el texto no pase de anchoMax.
function _ajusta140(g, txt, fam, fs, anchoMax, esp = 0) {
  g.save(); g.font = `${fs}px ${fam}`; g.letterSpacing = `${(fs * esp).toFixed(1)}px`; const w = g.measureText(txt).width; g.restore();
  return w > anchoMax ? Math.floor(fs * anchoMax / w) : fs;
}
// Entrada por foco (ley 12) y salida por desenfoque: devuelve {p, al, blur, k} para t.
function _foco140(t, t0, t1 = Infinity, ent = _c140(6), sal = _c140(5)) {
  const pe = eo(cl((t - t0) / ent)), ps = cl((t - t1) / sal);
  return {p: pe, al: t < t0 ? 0 : lerp(0.3, 1, pe) * (1 - ps), blur: 12 * (1 - pe) + 10 * ps, k: lerp(1.10, 1, pe)};
}

// ---------- 1 · MODO APAGADO (la técnica más repetida de las 140: B/N oscuro + gráfico encima, vuelta SECA a color) ----------
// o: {fondo, persona (por defecto = fondo), mate, t0, t1, rampa (s), brillo (0,15–0,30), tinte (COSMOS 0–1), soloPared (Juan queda a color delante), vineta}
// Devuelve p (0–1) para que lo que se pinte encima pueda entrar con él.
function modoApagado(g, t, o) {
  const {fondo, persona = fondo, mate, t0 = 0, t1 = Infinity, rampa = _c140(8), brillo = 0.2, tinte = 0.35, soloPared = false, vineta = 0.65} = o;
  const on = t >= t0 && t < t1, p = on ? eio(cl((t - t0) / Math.max(rampa, 1e-3))) : 0;   // al salir: corte seco (p = 0 de golpe)
  g.save(); if (p > 0) g.filter = `grayscale(${p.toFixed(3)}) brightness(${lerp(1, brillo, p).toFixed(3)})`; _pinta113(g, fondo); g.restore();
  if (p > 0) {
    g.save(); g.globalAlpha = tinte * p; g.fillStyle = I140.cosmos; g.fillRect(0, 0, 1080, 1920); g.restore();
    const v = g.createRadialGradient(540, 900, 260, 540, 960, 1250); v.addColorStop(0, "rgba(0,0,0,0)"); v.addColorStop(1, `rgba(0,0,0,${(vineta * p).toFixed(3)})`);
    g.save(); g.fillStyle = v; g.fillRect(0, 0, 1080, 1920); g.restore();
    if (soloPared && mate) _encima113(g, persona, mate, "apag");
  }
  return p;
}

// ---------- 2 · PALABRA BICOLOR POR SILUETA (P1: COSMOS sobre la pared, BLANCA sobre él) · ref pinterest_1073123417590337055 @ 8,67 ----------
// o: {txt, t0, t1, mate, y (línea base), fs, fam, anchoMax, colPared, colPersona, esp, x (centro)}
function palabraBicolor(g, t, o) {
  const {txt, t0 = 0, t1 = Infinity, mate, y = 980, fs: fs0 = 300, fam = "TG", anchoMax = 980, colPared = I140.cosmos, colPersona = I140.clarity, esp = -0.02, x = 540} = o;
  const F = _foco140(t, t0, t1); if (F.al <= 0.002) return;
  const [T, tx] = _cv113("bic_t"); const fs = _ajusta140(tx, txt, fam, fs0, anchoMax, esp);
  tx.save(); tx.translate(x, y - fs * 0.35); tx.scale(F.k, F.k); tx.translate(-x, -(y - fs * 0.35));
  tx.font = `${fs}px ${fam}`; tx.letterSpacing = `${(fs * esp).toFixed(1)}px`; tx.textAlign = "center"; tx.textBaseline = "alphabetic";
  if (F.blur > 0.3) tx.filter = `blur(${F.blur.toFixed(1)}px)`; tx.fillStyle = "#fff"; tx.fillText(txt, x, y); tx.restore();
  for (const [k, col, modo] of [["bic_a", colPared, "destination-out"], ["bic_b", colPersona, "destination-in"]]) {
    const [C, cx] = _cv113(k); cx.drawImage(T, 0, 0); cx.globalCompositeOperation = "source-in"; cx.fillStyle = col; cx.fillRect(0, 0, 1080, 1920);
    if (mate) { cx.globalCompositeOperation = modo; _pinta113(cx, mate); } else if (modo === "destination-in") continue;
    g.save(); g.globalAlpha = F.al; g.drawImage(C, 0, 0); g.restore();
  }
}

// ---------- 3 · SÁNDWICH LETRA A LETRA DESDE EL DESENFOQUE (P2: fondo · palabra · Juan · primer plano borroso) · ref pinterest_1102185708841668584 @ 2,5 ----------
// o: {fondo (src o función: lo de atrás, p. ej. el modo apagado), persona, mate, txt, t0, t1, y, fs, fam, col, col2 (degradado), paso (s entre letras), anchoMax, sombra,
//     delante: [{src, x, y, w, h, blur, al, deriva}] (fotos B/N, vidrio… desenfocadas delante de él)}
function palabraSandwich(g, t, o) {
  const {fondo, persona = fondo, mate, txt, t0 = 0, t1 = Infinity, y = 760, fs: fs0 = 330, fam = "TG", col = I140.clarity, col2 = "#D9DEE8", paso = _c140(3.5),
    anchoMax = 1000, esp = -0.01, sombra = 0.35, delante = []} = o;
  if (typeof fondo === "function") fondo(g); else _pinta113(g, fondo);
  const fs = _ajusta140(g, txt, fam, fs0, anchoMax, esp), salida = cl((t - t1) / _c140(5));
  g.save(); g.font = `${fs}px ${fam}`; g.letterSpacing = `${(fs * esp).toFixed(1)}px`; g.textBaseline = "alphabetic";
  const letras = [...txt], anchos = letras.map(l => g.measureText(l).width), total = anchos.reduce((a, b) => a + b, 0);
  let xx = 540 - total / 2;
  const gr = g.createLinearGradient(0, y - fs * 0.8, 0, y); gr.addColorStop(0, col); gr.addColorStop(1, col2);
  letras.forEach((l, i) => {
    const q = eo(cl((t - t0 - i * paso) / _c140(6))), al = q * (1 - salida), b = 12 * (1 - q) + 10 * salida;
    if (al > 0.003) { g.save(); g.globalAlpha = al; if (b > 0.3) g.filter = `blur(${b.toFixed(1)}px)`;
      g.shadowColor = `rgba(0,0,0,${sombra})`; g.shadowBlur = 20; g.shadowOffsetY = 6; g.fillStyle = gr; g.fillText(l, xx, y); g.restore(); }
    xx += anchos[i];
  });
  g.restore();
  if (mate) _encima113(g, persona, mate, "sand");
  for (const d of delante) { const dx = (d.deriva || 0) * (t - t0) * 30; g.save(); g.globalAlpha = d.al ?? 0.85; g.filter = `blur(${d.blur ?? 15}px)`;
    _pinta113(g, d.src, d.x + dx, d.y, d.w, d.h); g.restore(); }
}

// ---------- 4 · PÓSTER DE JERARQUÍAS ALREDEDOR DE LA CABEZA (P3: conector SF · concepto Tusker · matiz Instrument Serif; las líneas se tocan) ----------
// o: {fondo, persona, mate, t1, bloques: [{txt, voz: "fina"|"concepto"|"matiz", x, y, fs, alin: "left"|"right"|"center", desde: -1|1, t0, detras, col}]}
// Cada pieza entra desde el borde más cercano (±20 % W, 9 c, expo) con estela horizontal; salida-fantasma (×1,3, desenfoque, deriva) en 5 c.
function posterPalabras(g, t, o) {
  const {fondo, persona = fondo, mate, t1 = Infinity, bloques = []} = o;
  if (fondo) { if (typeof fondo === "function") fondo(g); else _pinta113(g, fondo); }
  const FAM = {fina: "SFM", concepto: "TG", matiz: "ISI", fuerte: "SFB"};
  const pieza = b => {
    const q = _eoExpo((t - b.t0) / _c140(9)), s = cl((t - t1) / _c140(5)); if (t < b.t0 || s >= 1) return;
    const off = (b.desde ?? (b.x < 540 ? -1 : 1)) * 216 * (1 - q), vel = 216 * (1 - q) * 0.35;   // estela ∝ velocidad
    g.save(); g.font = `${b.fs}px ${FAM[b.voz] || "SFB"}`; g.textAlign = b.alin || "left"; g.textBaseline = "alphabetic";
    g.letterSpacing = b.voz === "concepto" ? `${(-0.01 * b.fs).toFixed(1)}px` : "0px";
    g.translate(b.x - 40 * s, b.y - 60 * s); g.scale(1 + 0.3 * s, 1 + 0.3 * s);
    g.shadowColor = "rgba(0,0,0,.32)"; g.shadowBlur = 18; g.shadowOffsetY = 4; g.fillStyle = b.col || I140.clarity;
    const al = cl(q * 1.6) * (1 - s); if (s > 0) g.filter = `blur(${(6 * s).toFixed(1)}px)`;
    if (vel > 2) { for (let k = 5; k >= 1; k--) { g.globalAlpha = al * 0.12; g.fillText(b.txt, off + Math.sign(off || 1) * vel * k / 5, 0); } }
    g.globalAlpha = al; g.fillText(b.txt, off, 0); g.restore();
  };
  bloques.filter(b => b.detras).forEach(pieza);
  if (mate && bloques.some(b => b.detras)) _encima113(g, persona, mate, "post");
  bloques.filter(b => !b.detras).forEach(pieza);
}

// ---------- 5 · ENCENDIDO DESDE LA SOMBRA (P4: quieta en su sitio, COSMOS → blanco con halo; palabras pesadas) ----------
// o: {txt, x, y, fs, fam, t0, t1, col, halo, dur, cumbre (halo doble), alin}  — usar sobre fondo apagado u oscuro.
function palabraEnciende(g, t, o) {
  const {txt, x = 540, y = 900, fs = 220, fam = "TG", t0 = 0, t1 = Infinity, col = I140.clarity, halo = "rgba(0,229,203,.5)", dur = _c140(10), cumbre = false, alin = "center"} = o;
  if (t < t0 || t >= t1) return;                                                   // sale por corte seco
  const p = eio(cl((t - t0) / dur)), steps = [0, 0.2, 0.7, 1], al = p < 0.33 ? lerp(steps[0], steps[1], p / 0.33) : p < 0.66 ? lerp(steps[1], steps[2], (p - 0.33) / 0.33) : lerp(steps[2], steps[3], (p - 0.66) / 0.34);
  g.save(); g.font = `${fs}px ${fam}`; g.textAlign = alin; g.textBaseline = "alphabetic"; g.globalAlpha = Math.max(al, 0.05);
  if (p < 1) g.filter = `blur(${(8 * (1 - p)).toFixed(1)}px)`;
  g.shadowColor = halo; g.shadowBlur = (cumbre ? 30 : 16) * p; g.fillStyle = _mezcla140(I140.cosmos, col, p); g.fillText(txt, x, y);
  if (cumbre && p > 0.9) { g.shadowBlur = 8; g.shadowColor = "rgba(255,255,255,.5)"; g.globalAlpha = 0.4 * (p - 0.9) * 10; g.fillText(txt, x, y); }
  g.restore();
}

// ---------- 6 · CIFRA QUE ATERRIZA Y SE SOSTIENE (P5: saltos visibles, el último 3×, destello NEURAL, sufijo que recentra) ----------
// o: {de, a, t0, x, y, fs, fam, col, pasos, prefijo, sufijo, famSuf, colSuf, fsSuf, colPrefijo}
function cifraAterriza(g, t, o) {
  const {de = 0, a = 100, t0 = 0, t1 = Infinity, x = 540, y = 1000, fs = 230, fam = "SFB", col = I140.clarity, pasos = 8, prefijo = "", colPrefijo = col, sufijo = "", famSuf = "ISI",
    colSuf = I140.neural, fsSuf = 0, anchoMax = 960} = o;
  if (t < t0 || t >= t1) return;
  { g.save(); g.font = `${fs}px ${fam}`; const wA = g.measureText(prefijo + _miles140(a)).width; g.font = `${fsSuf || Math.round(fs * 0.34)}px ${famSuf}`;
    const wS0 = sufijo ? g.measureText(sufijo).width + fs * 0.1 : 0; g.restore(); if (wA + wS0 > anchoMax) return cifraAterriza(g, t, {...o, fs: Math.floor(fs * anchoMax / (wA + wS0)), fsSuf: Math.floor((fsSuf || fs * 0.34) * anchoMax / (wA + wS0)), anchoMax: 1e9}); }
  const d = _c140(2.5), fin = t0 + (pasos - 2) * d + 3 * d, k = Math.min(pasos - 1, Math.floor((t - t0) / d));
  const v = t >= fin ? a : de + (a - de) * (1 - Math.pow(2, -10 * k / (pasos - 1))) / (1 - Math.pow(2, -10));
  const pr = cl((t - t0) / (fin - t0)), num = prefijo + _miles140(v);
  const fsS = fsSuf || Math.round(fs * 0.34), sufQ = sufijo ? eo(cl((t - fin - _c140(6)) / _c140(7))) : 0;
  g.save(); g.textBaseline = "alphabetic";
  g.font = `${fs}px ${fam}`; const wN = g.measureText(num).width; g.font = `${fsS}px ${famSuf}`; const wS = sufijo ? g.measureText(sufijo).width + fsS * 0.25 : 0;
  const xN = x - (wN + wS * sufQ) / 2;                                              // la línea se recentra mientras entra el sufijo
  g.font = `${fs}px ${fam}`; g.globalAlpha = lerp(0.3, 1, pr); if (pr < 1) g.filter = `blur(${(8 * (1 - pr)).toFixed(1)}px)`;
  const fl = t >= fin ? cl(1 - (t - fin) / _c140(2)) : 0; g.shadowColor = I140.neural; g.shadowBlur = 34 * fl;
  g.fillStyle = col; if (prefijo) { g.fillStyle = colPrefijo; g.fillText(prefijo, xN, y); g.fillStyle = col; g.fillText(_miles140(v), xN + g.measureText(prefijo).width, y); } else g.fillText(num, xN, y);
  g.restore();
  if (sufQ > 0) { g.save(); g.globalAlpha = sufQ; g.font = `${fsS}px ${famSuf}`; g.fillStyle = colSuf; g.textBaseline = "alphabetic";
    g.fillText(sufijo, xN + wN + fsS * 0.25 + 432 * (1 - sufQ), y); g.restore(); }
}

// ---------- 7 · NOTIFICACIÓN QUE SE TRANSFORMA EN EL RESULTADO (pellizco líquido de 10 c + check) · ref pinterest_1086774953833649800 @ 115,67 ----------
// o: {x, y, w, t0 (entra), tc (pellizco), t1, a: {app, titulo, txt, col, ini}, b: {...}}  — vidrio iOS que refracta lo que hay detrás (g.canvas).
function _tarjetaNoti140(cx, fondoC, x, y, w, h, d, blanco) {
  cx.save(); cx.beginPath(); cx.roundRect(0, 0, w, h, 34); cx.clip();
  cx.filter = "blur(22px) saturate(1.4)"; cx.drawImage(fondoC, x, y, w, h, -8, -8, w + 16, h + 16); cx.filter = "none";
  cx.fillStyle = "rgba(24,24,30,.72)"; cx.fillRect(0, 0, w, h);
  const hi = cx.createLinearGradient(0, 0, 0, h * 0.6); hi.addColorStop(0, "rgba(255,255,255,.16)"); hi.addColorStop(1, "rgba(255,255,255,0)"); cx.fillStyle = hi; cx.fillRect(0, 0, w, h);
  cx.fillStyle = d.col || I140.neural; cx.beginPath(); cx.roundRect(30, 34, 78, 78, 20); cx.fill();
  cx.fillStyle = "#fff"; cx.font = "700 44px SFB"; cx.textAlign = "center"; cx.textBaseline = "middle"; cx.fillText(d.ini || (d.app || "I")[0], 69, 75);
  cx.textAlign = "left"; cx.textBaseline = "alphabetic"; cx.fillStyle = "rgba(255,255,255,.55)"; cx.font = "26px SFM"; cx.fillText(`${(d.app || "").toUpperCase()} · ahora`, 130, 58);
  cx.fillStyle = "#fff"; cx.font = "700 38px SFB"; cx.fillText(d.titulo || "", 130, 104); cx.font = "32px SFM"; cx.fillStyle = "rgba(255,255,255,.88)"; cx.fillText(d.txt || "", 130, 146);
  if (blanco > 0) { cx.fillStyle = `rgba(255,255,255,${(0.9 * blanco).toFixed(3)})`; cx.fillRect(0, 0, w, h); }
  cx.restore();
  cx.save(); const rim = cx.createLinearGradient(0, 0, w, h); rim.addColorStop(0, "rgba(255,255,255,.8)"); rim.addColorStop(0.4, "rgba(255,255,255,.12)"); rim.addColorStop(1, "rgba(255,255,255,.55)");
  cx.strokeStyle = rim; cx.lineWidth = 2.4; cx.beginPath(); cx.roundRect(1.2, 1.2, w - 2.4, h - 2.4, 33); cx.stroke(); cx.restore();
}
function notiTransforma(g, t, o) {
  const {x = 86, y = 1180, w = 908, t0 = 0, tc = 1.2, t1 = Infinity, a, b, check = true} = o, h = 180;
  if (t < t0 || t >= t1 + _c140(6)) return;
  const [F] = _cv113("nt_f"); F.getContext("2d").drawImage(g.canvas, 0, 0);          // lo que hay detrás (para la refracción)
  const [C, cx] = _cv113("nt_c", w, h), pp = cl((t - tc) / _c140(10)), pinch = Math.sin(Math.PI * pp), d = pp < 0.5 || t < tc ? a : b;
  _tarjetaNoti140(cx, F, x, y, w, h, d, t >= tc ? pinch : 0);
  const e = eb(cl((t - t0) / _c140(9))), sal = cl((t - t1) / _c140(6)), al = cl((t - t0) / _c140(4)) * (1 - sal);
  g.save(); g.globalAlpha = al; g.translate(x + w / 2, y + h / 2 + 60 * (1 - cl(e))); const k = lerp(0.9, 1, cl(e)); g.scale(k, k);
  if (e < 0.6) g.filter = `blur(${(10 * (1 - e / 0.6)).toFixed(1)}px)`;
  g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 40; g.shadowOffsetY = 16;
  if (pinch > 0.001 && t >= tc) {                                                    // pellizco: 40 tiras con alto h·(1 − 0,85·sin(πu)·p)
    const N = 40, sw = w / N;
    for (let i = 0; i < N; i++) { const u = (i + 0.5) / N, hh = h * (1 - 0.85 * Math.sin(Math.PI * u) * pinch); g.drawImage(C, i * sw, 0, sw + 0.6, h, -w / 2 + i * sw, -hh / 2, sw + 0.6, hh); }
  } else g.drawImage(C, -w / 2, -h / 2);
  g.restore();
  if (check && t >= tc + _c140(10)) {                                                // check: círculo 4 c · trazo 5 c · 8 rayitas 6 c
    const v = t - tc - _c140(10), cxp = x + w - 80, cyp = y + h / 2, r = 34 * eb(cl(v / _c140(4)));
    g.save(); g.globalAlpha = 1 - sal; g.fillStyle = I140.neural; g.beginPath(); g.arc(cxp, cyp, Math.max(r, 0.1), 0, 7); g.fill();
    const q = cl((v - _c140(3)) / _c140(5)); g.strokeStyle = I140.cosmos; g.lineWidth = 7; g.lineCap = "round"; g.lineJoin = "round"; g.beginPath();
    const P = [[-14, 1], [-4, 12], [16, -11]]; g.moveTo(cxp + P[0][0], cyp + P[0][1]);
    if (q < 0.4) g.lineTo(cxp + lerp(P[0][0], P[1][0], q / 0.4), cyp + lerp(P[0][1], P[1][1], q / 0.4)); else { g.lineTo(cxp + P[1][0], cyp + P[1][1]); g.lineTo(cxp + lerp(P[1][0], P[2][0], (q - 0.4) / 0.6), cyp + lerp(P[1][1], P[2][1], (q - 0.4) / 0.6)); }
    if (q > 0) g.stroke();
    const rr = cl((v - _c140(4)) / _c140(6)); if (rr > 0 && rr < 1) { g.strokeStyle = I140.neural; g.lineWidth = 4; g.globalAlpha = (1 - rr) * (1 - sal);
      for (let i = 0; i < 8; i++) { const an = i * Math.PI / 4, r0 = 44 + 26 * rr; g.beginPath(); g.moveTo(cxp + Math.cos(an) * r0, cyp + Math.sin(an) * r0); g.lineTo(cxp + Math.cos(an) * (r0 + 20), cyp + Math.sin(an) * (r0 + 20)); g.stroke(); } }
    g.restore();
  }
}

// ---------- 8 · CAOS → ORDEN (lluvia de mensajes reales detrás y delante de él → pila → vuelan y se ordenan en el sistema) ----------
// o: {fondo, persona, mate, mensajes: [{nom, txt}], t0, tPila, tOrden, n, destino: {x, y, w, h, titulo}}
function _burbuja140(g, m, w, al, oscura = true) {
  const h = 112; g.save(); g.globalAlpha = al; g.fillStyle = oscura ? "rgba(22,24,32,.92)" : "rgba(255,255,255,.96)"; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 24; g.shadowOffsetY = 8;
  g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 28); g.fill(); g.shadowBlur = 0;
  g.fillStyle = "#25D366"; g.beginPath(); g.arc(-w / 2 + 52, 0, 30, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "700 30px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText((m.nom || "C")[0], -w / 2 + 52, 2);
  g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = oscura ? "#fff" : I140.cosmos; g.font = "700 28px SFB"; g.fillText(m.nom || "Cliente", -w / 2 + 100, -8);
  g.font = "28px SFM"; g.fillStyle = oscura ? "rgba(255,255,255,.8)" : "rgba(10,10,26,.75)"; g.fillText(m.txt || "", -w / 2 + 100, 30); g.restore();
}
function caosOrden(g, t, o) {
  const {fondo, persona = fondo, mate, mensajes = [], t0 = 0, tPila = 2.2, tOrden = 3.2, n = 22, cara = [420, 500, 660, 940],
    destino = {x: 140, y: 560, w: 800, h: 760, titulo: "Tu sistema · Iteria"}} = o;
  const orden = t >= tOrden;                                                        // el orden vive en una lámina propia (corte seco): nada de persona fantasma
  if (!orden) { if (typeof fondo === "function") fondo(g); else _pinta113(g, fondo); }
  else { g.save(); g.fillStyle = I140.cosmos; g.fillRect(0, 0, 1080, 1920); const lz = g.createRadialGradient(540, 900, 60, 540, 960, 1000);
    lz.addColorStop(0, "rgba(0,229,203,.10)"); lz.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = lz; g.fillRect(0, 0, 1080, 1920);
    g.globalAlpha = eio(cl((t - tOrden) / _c140(8))); _vidrioPanel140(g, destino.x, destino.y, destino.w, destino.h, destino.titulo); g.restore(); }
  const items = [];
  for (let k = 0; k < n; k++) {
    const s0 = t0 + k * _c140(3); if (t < s0) continue;
    const r1 = R(k + 1), r2 = R(k + 37), r3 = R(k + 91), delante = k % 2 === 1;
    const esc = delante ? lerp(0.45, 0.62, r3) : lerp(0.55, 1.0, r3);            // los de adelante, más chicos y a los lados (nunca sobre la cara)
    const xIni = delante ? (r1 < 0.5 ? lerp(100, 220, r1 * 2) : lerp(860, 980, (r1 - 0.5) * 2)) : lerp(160, 920, r1);
    const vy = lerp(520, 880, esc), rot = lerp(-15, 15, r2) * Math.PI / 180, deriva = (r2 - 0.5) * (delante ? 40 : 120);
    let px = xIni + deriva * (t - s0), py = -120 + vy * (t - s0), ang = rot, sc = esc, al = cl((t - s0) / _c140(3)), bl = delante ? lerp(6, 3, esc) : lerp(3, 1, esc);
    const pilaY = 1780 - (k % 11) * 34, pilaX = lerp(220, 860, R(k + 7));
    if (t >= tPila) { const q = cl((t - tPila - k * _c140(0.5)) / _c140(12)), gq = q * q, rebote = q > 0.85 ? 18 * Math.sin(Math.PI * (q - 0.85) / 0.15) : 0;
      py = lerp(Math.min(py, pilaY), pilaY, gq) - rebote; px = lerp(px, pilaX, gq); ang = lerp(rot, rot * 0.4, gq); }
    if (orden) { const q = eio(cl((t - tOrden - k * _c140(1)) / _c140(14)));
      if (k < 12) { const gx = destino.x + destino.w * (k % 2 ? 0.74 : 0.27), gy = destino.y + 170 + Math.floor(k / 2) * 96; px = lerp(px, gx, q); py = lerp(py, gy, q); sc = lerp(esc, 0.6, q); }
      else { px = lerp(px, destino.x + 56, q); py = lerp(py, destino.y + 70, q); sc = lerp(esc, 0.05, q); al *= 1 - q; }   // el resto se absorbe en el punto del panel
      ang = lerp(ang, 0, q); bl = lerp(bl, 0, q); }
    const w2 = 320 * sc, h2 = 56 * sc, tapaCara = px + w2 > cara[0] && px - w2 < cara[2] && py + h2 > cara[1] && py - h2 < cara[3];
    items.push({k, px, py, ang, sc, al, bl, atras: orden || !delante || tapaCara, m: mensajes[k % Math.max(1, mensajes.length)] || {}});
  }
  const pinta = it => { g.save(); g.translate(it.px, it.py); g.rotate(it.ang); g.scale(it.sc, it.sc); if (it.bl > 0.4) g.filter = `blur(${it.bl.toFixed(1)}px)`; _burbuja140(g, it.m, 640, it.al); g.restore(); };
  items.filter(i => i.atras).forEach(pinta);
  if (!orden && mate) _encima113(g, persona, mate, "caos");
  items.filter(i => !i.atras).forEach(pinta);
}
function _vidrioPanel140(g, x, y, w, h, titulo) {
  g.save(); g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 60; g.shadowOffsetY = 24; g.fillStyle = "rgba(10,10,26,.86)"; g.beginPath(); g.roundRect(x, y, w, h, 44); g.fill(); g.shadowBlur = 0;
  g.strokeStyle = "rgba(0,229,203,.55)"; g.lineWidth = 2.5; g.beginPath(); g.roundRect(x + 1, y + 1, w - 2, h - 2, 43); g.stroke();
  g.fillStyle = I140.neural; g.beginPath(); g.arc(x + 56, y + 70, 10, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "700 40px SFB"; g.textBaseline = "middle"; g.fillText(titulo || "", x + 84, y + 72); g.restore();
}

// ---------- 9 · CORTE ESCONDIDO: su silueta gigante y desenfocada pasa pegada al lente (2–3 c) · ref refs_instagram_nov12__DefhcG6hH5d @ 35,58 ----------
// o: {mate, t0, dur, dir (1 = izq→der)}  — el corte de la toma va en t0 + dur/2 (cuando tapa ≥ 80 %).
function corteLente(g, t, o) {
  const {mate, t0 = 0, dur = _c140(3), dir = 1} = o, p = (t - t0) / dur; if (p < 0 || p > 1 || !mate) return;
  const [M, mx] = _cv113("lente"); _pinta113(mx, mate); mx.globalCompositeOperation = "source-in"; mx.fillStyle = "rgb(6,6,12)"; mx.fillRect(0, 0, 1080, 1920);
  const x = dir * lerp(-1500, 1500, p);
  g.save(); g.filter = "blur(30px)"; g.globalAlpha = 0.96; g.translate(540 + x, 960); g.scale(3.2, 3.2); g.translate(-540, -900); g.drawImage(M, 0, 0); g.restore();
}

// ---------- 10 · PORTAL DESDE UN DETALLE (8–12 c: el punto que ya estás mirando se abre con la escena siguiente dentro) · ref pinterest_1086986060095159746 @ 3,17 ----------
// o: {x, y, t0, escena (función g => pinta B), halo}  — devuelve true cuando B ya cubre todo (el que llama deja de pintar A).
function portalDetalle(g, t, o) {
  const {x = 540, y = 960, t0 = 0, escena, halo = "#ffffff"} = o, v = t - t0; if (v < 0 || !escena) return false;
  const diag = Math.hypot(1080, 1920), a = _c140(5), b = _c140(6);
  const r = v < a ? lerp(0.01, 0.15, eo(v / a)) * diag : lerp(0.15, 1.2, _eiExpo(cl((v - a) / b))) * diag;
  if (v >= a + b) { escena(g); return true; }
  const [B, bx] = _cv113("portal"); bx.save(); const k = lerp(1.1, 1, cl(v / (a + b))); bx.translate(x, y); bx.scale(k, k); bx.translate(-x, -y); escena(bx); bx.restore();
  g.save(); g.beginPath(); g.arc(x, y, r, 0, 7); g.clip(); g.drawImage(B, 0, 0); g.restore();
  const hq = cl(1 - v / _c140(4)); if (hq > 0) { g.save(); g.strokeStyle = halo; g.lineWidth = 3; g.shadowColor = halo; g.shadowBlur = 36; g.globalAlpha = 0.8 * hq; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.restore(); }
  g.save(); g.strokeStyle = "rgba(255,255,255,.5)"; g.lineWidth = 2; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.restore();
  return false;
}

// ---------- 11 · ANILLO TEJIDO (mitad detrás, mitad delante de él) + logos en órbita · ref pinterest_333759022406800725 @ 19,83 ----------
// o: {fondo, persona, mate, cx, cy, rx, ry, t0, dur, ancho, colA, colB, logos: [Image|canvas], vel (vueltas/s)}
function anilloTejido(g, t, o) {
  const {fondo, persona = fondo, mate, cx = 540, cy = 760, rx = 400, ry = 120, t0 = 0, dur = 1.0, ancho = 16, colA = I140.neural, colB = I140.synapsis, logos = [], vel = 0.12} = o;
  if (fondo) { if (typeof fondo === "function") fondo(g); else _pinta113(g, fondo); }
  const q = eo(cl((t - t0) / dur)), N = 120, a0 = -Math.PI / 2;
  const tramo = (atras) => { g.save(); g.lineCap = "round"; g.lineWidth = ancho; g.shadowBlur = 22;
    for (let i = 0; i < N * q; i++) { const a1 = a0 + (i / N) * 2 * Math.PI, a2 = a0 + ((i + 1.2) / N) * 2 * Math.PI, s = Math.sin((a1 + a2) / 2);
      if ((s < 0) !== atras) continue; const c = _mezcla140(colA, colB, 0.5 + 0.5 * Math.cos(a1)); g.strokeStyle = c; g.shadowColor = c; g.globalAlpha = atras ? 0.75 : 1;
      g.beginPath(); g.moveTo(cx + rx * Math.cos(a1), cy + ry * Math.sin(a1)); g.lineTo(cx + rx * Math.cos(a2), cy + ry * Math.sin(a2)); g.stroke(); }
    g.restore(); };
  const orbita = (atras) => logos.forEach((im, i) => { const an = a0 + 2 * Math.PI * (i / logos.length + vel * (t - t0)), s = Math.sin(an); if ((s < 0) !== atras) return;
    const al = cl((t - t0 - 0.2 - i * _c140(3)) / _c140(6)), k = lerp(0.82, 1.08, (s + 1) / 2) * eb(al); if (al <= 0) return;
    g.save(); g.globalAlpha = al * (atras ? 0.7 : 1); if (atras) g.filter = "blur(2px)"; const lx = cx + rx * Math.cos(an), ly = cy + ry * Math.sin(an), L = 112 * k;
    g.fillStyle = "rgba(10,10,26,.75)"; g.strokeStyle = "rgba(255,255,255,.35)"; g.lineWidth = 2; g.beginPath(); g.roundRect(lx - L / 2 - 14, ly - L / 2 - 14, L + 28, L + 28, 30); g.fill(); g.stroke();
    _pinta113(g, im, lx - L / 2, ly - L / 2, L, L); g.restore(); });
  tramo(true); orbita(true);
  if (mate) _encima113(g, persona, mate, "anillo");
  tramo(false); orbita(false);
}

// ---------- 12 · LA LUZ DEL GRÁFICO PINTA A JUAN (pantalla al 20–40 % sobre la silueta, más fuerte del lado del objeto) · ref pinterest_911838255825195438 @ 1,42 ----------
// o: {mate, col, fuerza, lado (−1 izquierda, 1 derecha), al}
function luzTine(g, o) {
  const {mate, col = I140.neural, fuerza = 0.3, lado = 1, al = 1} = o; if (!mate || al <= 0) return;
  const [L, lx] = _cv113("luz"); const gr = lx.createLinearGradient(lado > 0 ? 1080 : 0, 0, lado > 0 ? 300 : 780, 0);
  gr.addColorStop(0, col); gr.addColorStop(1, "rgba(0,0,0,0)"); lx.fillStyle = gr; lx.fillRect(0, 0, 1080, 1920);
  lx.globalCompositeOperation = "destination-in"; _pinta113(lx, mate);
  g.save(); g.globalCompositeOperation = "screen"; g.globalAlpha = fuerza * al; g.drawImage(L, 0, 0); g.restore();
}

// ---------- 13 · VIDRIO iOS TRANSPARENTE + LETRAS GIGANTES DE VIDRIO LÍQUIDO (VIDEO 12 v3, 28-nov) ----------
// Juan: «me gusta mucho más el estilo liquid, los transparentes tipo iPhone, se ve más imponente». Probado en cache/iteria-v19 (gancho BLACK FRIDAY, 3 DÍAS, cápsulas, notis).
// vidrioIOS(g, src, x, y, w, h, r, {tinte, br, blur, al}): src = lo que hay detrás (canvas del video o una copia del lienzo); multiplica la transparencia de quien llama.
// letrasVidrio(g, lineas, cx, cy, fs, t, t0, t1, {src, bn, lh, esp, fam, tBarrido, frost}): src = copia de lo que hay detrás (foto B/N); luego se pinta a la persona encima.
// fotoDetras(g, im, t, t0, t1, {zoom, br}): foto B/N a pantalla completa detrás de la persona, con empuje lento.
function _menosTinte(c, k) { return String(c).replace(/,\s*([\d.]+)\)\s*$/, (m, a) => `,${(parseFloat(a) * k).toFixed(3)})`); }
function vidrioIOS(g, src, x, y, w, h, r, o = {}) { const al = (o.al ?? 1) * g.globalAlpha; if (al <= 0.002 || w <= 2 || h <= 2) return; g.save(); g.globalAlpha = al;   /* v3: respeta la transparencia de quien lo llama */
  g.save(); g.shadowColor = "rgba(10,10,26,.22)"; g.shadowBlur = 40; g.shadowOffsetY = 16; g.fillStyle = "rgba(255,255,255,.01)"; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); g.restore();
  const M = g.getTransform(), br = o.br ?? 1.05, oscuro = /rgba\(\s*[0-6]\d?\s*,/.test(String(o.tinte || ""));
  const fuente = (k, bl, b2) => { if (!src) return; const P = M.transformPoint(new DOMPoint(x + w / 2, y + h / 2)); g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
    g.filter = `blur(${bl}px) saturate(.35) brightness(${b2})`; g.translate(P.x, P.y); g.scale(k, k); g.translate(-P.x, -P.y); g.drawImage(src, 0, 0, 1080, 1920); g.restore(); };
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, r); g.clip(); fuente(1.03, o.blur ?? 9, br);
  g.fillStyle = _menosTinte(o.tinte || "rgba(255,255,255,.14)", oscuro ? 0.85 : 0.75); g.fillRect(x, y, w, h);
  const b = Math.min(16, Math.min(w, h) * 0.12); g.beginPath(); g.roundRect(x, y, w, h, r); g.roundRect(x + b, y + b, w - 2 * b, h - 2 * b, Math.max(2, r - b)); g.clip("evenodd"); fuente(1.16, 2.5, br + 0.12);
  g.restore();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, r); g.clip(); const hi = g.createLinearGradient(0, y, 0, y + h * 0.5); hi.addColorStop(0, "rgba(255,255,255,.24)"); hi.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = hi; g.fillRect(x, y, w, h * 0.5);
  const lo = g.createLinearGradient(0, y + h * 0.6, 0, y + h); lo.addColorStop(0, "rgba(255,255,255,0)"); lo.addColorStop(1, "rgba(255,255,255,.1)"); g.fillStyle = lo; g.fillRect(x, y + h * 0.6, w, h * 0.4); g.restore();
  const rim = g.createLinearGradient(x, y, x + w, y + h); rim.addColorStop(0, "rgba(255,255,255,.95)"); rim.addColorStop(0.3, "rgba(255,255,255,.25)"); rim.addColorStop(0.65, "rgba(255,255,255,.08)"); rim.addColorStop(1, "rgba(255,255,255,.75)");
  g.strokeStyle = rim; g.lineWidth = 2.2; g.beginPath(); g.roundRect(x + 1.1, y + 1.1, w - 2.2, h - 2.2, r - 1); g.stroke();
  g.strokeStyle = "rgba(255,255,255,.18)"; g.lineWidth = 1; g.beginPath(); g.roundRect(x + 4, y + 4, w - 8, h - 8, Math.max(2, r - 4)); g.stroke();
  g.restore(); }
// LETRAS GIGANTES DE VIDRIO LÍQUIDO (el nombre BLACK FRIDAY, 3 DÍAS): transparentes, refractan lo que tienen detrás (o.src), canto con luz arriba y sombra abajo,
// barrido de luz; cada letra se materializa desde el desenfoque con retardo propio (estudio 140 · J «letras que se materializan»). Sin color: blanco y negro por construcción.
function letrasVidrio(g, lineas, cx, cy, fs0, t, t0, t1, o = {}) { const v = t - t0; if (v < 0) return; const sal = cl((t - t1) / 0.17); if (sal >= 1) return;
  const fam = o.fam || "SFB", esp = o.esp ?? -0.035, lh = o.lh ?? 0.86, anchoMax = o.anchoMax ?? 1010;
  const [Mc, mx] = _cv113("lv_m", 1080, 1920), [Oc, ox] = _cv113("lv_o", 1080, 1920); mx.clearRect(0, 0, 1080, 1920); ox.clearRect(0, 0, 1080, 1920); mx.font = `${fs0}px ${fam}`; mx.letterSpacing = `${(fs0 * esp).toFixed(1)}px`;
  const wMax = Math.max(...lineas.map(l => mx.measureText(l).width)), fs = wMax > anchoMax ? Math.floor(fs0 * anchoMax / wMax) : fs0;
  mx.font = `${fs}px ${fam}`; mx.letterSpacing = `${(fs * esp).toFixed(1)}px`; mx.textBaseline = "alphabetic"; mx.fillStyle = "#fff";
  const y0 = cy - (lineas.length - 1) * fs * lh / 2 + fs * 0.36; let k = 0;
  lineas.forEach((l, j) => { const W = mx.measureText(l).width, yy = y0 + j * fs * lh;
    [...l].forEach((ch, i) => { const d = (o.paso ?? 1 / 30) * k + R(k + 3.7) * 0.18, q = eo(cl((v - d) / 0.17)); k++; if (q <= 0) return;
      const xx = cx - W / 2 + mx.measureText(l.slice(0, i)).width; mx.save(); mx.globalAlpha = q; if (q < 1) mx.filter = `blur(${(14 * (1 - q)).toFixed(1)}px)`; mx.fillText(ch, xx, yy); mx.restore();
      ox.save(); ox.globalAlpha = q; ox.font = mx.font; ox.letterSpacing = mx.letterSpacing; ox.textBaseline = "alphabetic"; ox.lineWidth = 2.5; ox.strokeStyle = "rgba(255,255,255,.7)"; ox.lineJoin = "round"; ox.strokeText(ch, xx, yy); ox.restore(); }); });
  const [C, c] = _cv113("lv_c", 1080, 1920); c.clearRect(0, 0, 1080, 1920);
  const capa = (key, fn) => { const [L, lx] = _cv113(key, 1080, 1920); lx.clearRect(0, 0, 1080, 1920); lx.globalCompositeOperation = "source-over"; fn(lx); return L; };
  const recorte = (lx, col, dx = 0, dy = 0) => { lx.drawImage(Mc, 0, 0); if (dx || dy) { lx.globalCompositeOperation = "destination-out"; lx.drawImage(Mc, dx, dy); } lx.globalCompositeOperation = "source-in"; lx.fillStyle = col; lx.fillRect(0, 0, 1080, 1920); };
  c.save(); c.filter = "blur(24px)"; c.globalAlpha = 0.55; c.drawImage(capa("lv_s", lx => recorte(lx, "rgba(0,0,0,.6)")), 0, 18); c.restore();           // sombra: la palabra flota delante del fondo
  if (o.src) c.drawImage(capa("lv_r", lx => { lx.save(); lx.filter = `blur(${o.blurR ?? 1.5}px) brightness(${o.brR ?? 1.12}) contrast(1.05) grayscale(${o.bn ? 1 : 0})`;   // refracción: lo de atrás, aumentado y corrido
    lx.translate(cx, cy); lx.scale(1.06, 1.06); lx.translate(-cx, -cy - 10); lx.drawImage(o.src, 0, 0, 1080, 1920); lx.restore(); lx.globalCompositeOperation = "destination-in"; lx.drawImage(Mc, 0, 0); }), 0, 0);
  c.drawImage(capa("lv_f", lx => recorte(lx, `rgba(255,255,255,${o.frost ?? 0.07})`)), 0, 0);                                                                     // escarcha
  c.drawImage(capa("lv_b", lx => recorte(lx, "rgba(10,10,26,.55)", 0, -7)), 0, 0);                                                                                // sombra interna abajo
  const luz = capa("lv_h", lx => recorte(lx, "rgba(255,255,255,.95)", 0, 5)); c.drawImage(luz, 0, 0); c.save(); c.filter = "blur(3px)"; c.globalAlpha = 0.6; c.drawImage(luz, 0, 0); c.restore();   // canto de luz arriba
  c.drawImage(capa("lv_l", lx => recorte(lx, "rgba(255,255,255,.5)", 4, 0)), 0, 0); c.drawImage(capa("lv_rr", lx => recorte(lx, "rgba(255,255,255,.22)", -4, 0)), 0, 0);   // cantos laterales
  c.drawImage(Oc, 0, 0);
  const sw = (v - (o.tBarrido ?? 0.5)) / 0.7; if (sw > -0.1 && sw < 1.2) c.drawImage(capa("lv_w", lx => { lx.drawImage(Mc, 0, 0); lx.globalCompositeOperation = "source-in";   // barrido de luz
    const sx = lerp(-200, 1280, sw), gb = lx.createLinearGradient(sx - 180, 0, sx + 180, 400); gb.addColorStop(0, "rgba(255,255,255,0)"); gb.addColorStop(0.5, "rgba(255,255,255,.55)"); gb.addColorStop(1, "rgba(255,255,255,0)"); lx.fillStyle = gb; lx.fillRect(0, 0, 1080, 1920); }), 0, 0);
  g.save(); g.globalAlpha = (o.al ?? 1) * (1 - sal); if (sal > 0) g.filter = `blur(${(14 * sal).toFixed(1)}px)`; g.drawImage(C, 0, 0); g.restore(); }
function fotoDetras(g, im, t, t0, t1, o = {}) { if (!(im && im.naturalWidth) || t < t0 || t >= t1) return; const v = t - t0, q = eo(cl(v / 0.2)), z = (o.zoom ?? 1.1) * (1 + 0.03 * cl(v / 3)) * lerp(1.06, 1, q);
  g.save(); g.filter = `grayscale(1) contrast(1.08) brightness(${o.br ?? 0.6})${q < 1 ? ` blur(${(10 * (1 - q)).toFixed(1)}px)` : ""}`; g.globalAlpha = cl(v / 0.1);
  const iw = im.naturalWidth, ih = im.naturalHeight, s = Math.max(1080 / iw, 1920 / ih) * z; g.drawImage(im, 540 - iw * s / 2 + (o.dx ?? 0), 960 - ih * s / 2 + (o.dy ?? 0), iw * s, ih * s); g.restore();
  const vi = g.createRadialGradient(540, 900, 300, 540, 960, 1250); vi.addColorStop(0, "rgba(0,0,0,0)"); vi.addColorStop(1, "rgba(0,0,0,.55)"); g.save(); g.globalAlpha = cl(v / 0.1); g.fillStyle = vi; g.fillRect(0, 0, 1080, 1920); g.restore(); }

// ================= CÁMARA, TRANSICIONES Y ACABADOS PROPIOS (paquete Vivante, 4-dic-2026) =================
// Código PROPIO, escrito desde cero para este paquete. Reemplaza las piezas que antes salían de un paquete comprado (su licencia no deja
// compartir sus scripts). Conserva los NOMBRES de función que usan las recetas (zoomGlow, patadaGlow, parGlow…) para no romperlas;
// el «Glow» del nombre es histórico. Técnicas de edición genéricas: alejamiento al abrir la toma, golpe de zoom, sacudida, destello,
// desenfoque de zoom, par de líneas que vuela, brillo que cruza la letra y cursor que hace clic.

// ---------- utilidades ----------
const _glEo = x => { const q = Math.min(1, Math.max(0, x)); return 1 - (1 - q) * (1 - q) * (1 - q); };   // salida suave (cúbica)
const _camEi = x => { const q = Math.min(1, Math.max(0, x)); return q * q * q; };                         // entrada acelerando (cúbica)
// lienzo temporal reutilizable por clave (no crea uno nuevo cada cuadro)
function _glTmp(k, w, h) {
  const T = window.__camTmp || (window.__camTmp = {}); w = Math.max(1, Math.ceil(w)); h = Math.max(1, Math.ceil(h));
  let c = T[k]; if (!c || c.width !== w || c.height !== h) { c = document.createElement("canvas"); c.width = w; c.height = h; T[k] = c; }
  const x = c.getContext("2d"); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.globalCompositeOperation = "source-over"; x.filter = "none"; x.clearRect(0, 0, w, h);
  return [c, x]; }
// el cuadro tal como se ve ahora (video + persona + lo pintado encima)
function _glFondo() { const [c, x] = _glTmp("camFondo", 1080, 1920); for (const id of ["cv", "pers", "fxc"]) { const e = elm(id); if (e) x.drawImage(e, 0, 0); } return c; }
// dibuja una imagen cubriendo el rectángulo (recorta lo que sobra, centrado)
function _glCubre(g, im, x, y, w, h) { const iw = im.naturalWidth || im.width, ih = im.naturalHeight || im.height; if (!iw || !ih) return;
  const k = Math.max(w / iw, h / ih); g.drawImage(im, x + (w - iw * k) / 2, y + (h - ih * k) / 2, iw * k, ih * k); }

// ---------- CÁMARA (multiplicadores para ZOOM_P) ----------
// ALEJAMIENTO al abrir la toma: en el instante c el cuadro está a «de» y vuelve a 1 en «d» segundos (frena al final)
function zoomGlow(t, c, de = 1.6, d = 0.5) { const q = (t - c) / d; if (q < 0 || q >= 1) return 1; return 1 + (de - 1) * Math.pow(1 - q, 2.6); }
// GOLPE DE ZOOM en una palabra: sube a 1 + amp en 4 cuadros, se queda «queda» s y baja en «baja» s
function patadaGlow(t, tk, amp = 0.07, queda = 0, baja = 0.5) { const d = t - tk, sube = 4 / 30; if (d < 0) return 1;
  if (d < sube) return 1 + amp * Math.sin(Math.PI / 2 * d / sube);
  if (d < sube + queda) return 1 + amp;
  const q = (d - sube - queda) / Math.max(0.05, baja); return q >= 1 ? 1 : 1 + amp * 0.5 * (1 + Math.cos(Math.PI * q)); }
// SACUDIDA que se apaga (mueve TODO el cuadro): lista = [[t, amplitud en px], …]. Escala un poco para que nunca se vean los bordes.
function sacudidaGlow(t, lista) { let dx = 0, dy = 0, rot = 0, esc = 1;
  for (const [ts, amp] of lista) { const d = t - ts; if (d < 0 || d > 0.42) continue; const k = Math.exp(-d * 8) * (1 - d / 0.42);
    dx += amp * k * Math.sin(2 * Math.PI * 10 * d); dy += amp * 0.55 * k * Math.cos(2 * Math.PI * 12 * d + 0.7); rot += 0.5 * k * Math.sin(2 * Math.PI * 8 * d);
    esc = Math.max(esc, 1 + k * (0.01 + 2.2 * Math.abs(amp) / 1080)); }
  const b = document.body.style; b.transformOrigin = "540px 960px";
  b.transform = esc > 1.0001 ? `translate(${dx.toFixed(2)}px,${dy.toFixed(2)}px) rotate(${rot.toFixed(3)}deg) scale(${esc.toFixed(4)})` : ""; }

// ---------- TRANSICIONES ----------
// DESTELLO de su silueta al abrir la toma: dos pulsos blancos (0–0,12 s y 0,2–0,32 s) recortados a la persona
function destelloDoble(g, t, c) { const d = t - c; if (d < 0 || d > 0.34) return; const pulso = (a, b, max) => d >= a && d <= b ? max * Math.sin(Math.PI * (d - a) / (b - a)) : 0;
  const al = Math.max(pulso(0, 0.12, 0.8), pulso(0.2, 0.32, 0.6)); if (al < 0.02) return; const pc = elm("pers"); if (!pc) return;
  const [S, s] = _glTmp("camSil", 1080, 1920); s.drawImage(pc, 0, 0); s.globalCompositeOperation = "source-in"; s.fillStyle = "#FFFFFF"; s.fillRect(0, 0, 1080, 1920);
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = al; g.shadowColor = "rgba(255,255,255,.85)"; g.shadowBlur = 28; g.drawImage(S, 0, 0); g.restore(); }
// DESENFOQUE DE ZOOM mientras la cámara se aleja: 4 copias del cuadro un poco más grandes y transparentes (pasada final)
function zoomBlurGlow(g, t, tA, dur = 0.55) { const d = t - tA, fin = dur * 0.75; if (d < 0 || d >= fin) return; const k = Math.pow(1 - d / fin, 2) * 0.05;
  const F = _glFondo(); g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  for (let i = 1; i <= 4; i++) { const s = 1 + k * i / 4; g.globalAlpha = 0.2; g.drawImage(F, 540 - 540 * s, 900 - 900 * s, 1080 * s, 1920 * s); }
  g.restore(); }

// ---------- ACABADOS ----------
// BRILLO que cruza la palabra: una banda clara diagonal que pasa recortada a las letras. o = {txt, fam, fs, x, y (base), alin, t0, dur, trk}
function brilloTexto(g, t, o) { const dur = o.dur || 0.7, p = (t - o.t0) / dur; if (p <= 0 || p >= 1) return;
  const trk = o.trk ?? (window.TRACK ?? -0.03), fs = o.fs, [M0, m0] = _glTmp("camBrM", 8, 8); m0.font = `${fs}px ${o.fam}`; m0.letterSpacing = `${(trk * fs).toFixed(2)}px`;
  const w = m0.measureText(o.txt).width, pad = Math.ceil(fs * 0.4), [C, x] = _glTmp("camBr", w + 2 * pad, fs * 1.6 + 2 * pad), base = pad + fs * 1.15;
  x.font = `${fs}px ${o.fam}`; x.letterSpacing = `${(trk * fs).toFixed(2)}px`; x.textBaseline = "alphabetic"; x.fillStyle = "#FFFFFF"; x.fillText(o.txt, pad, base);
  x.globalCompositeOperation = "source-in"; const cx = -fs + (w + 2 * fs) * _glEo(p), gr = x.createLinearGradient(cx - fs * 0.5, 0, cx + fs * 0.5, fs * 0.6);
  gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.5, "rgba(255,255,255,.9)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(0, 0, C.width, C.height);
  const x0 = (o.alin === "left" ? o.x : o.alin === "right" ? o.x - w : o.x - w / 2) - pad;
  g.save(); g.globalAlpha *= Math.sin(Math.PI * p); g.globalCompositeOperation = "lighter"; g.drawImage(C, x0, o.y - base); g.restore(); }

// PAR QUE VUELA: una línea fina SENTADA sobre una palabra gruesa; entran juntas desde la derecha con estela de movimiento (0,3 s),
// aterrizan en t0, viven con una deriva mínima y salen hacia la izquierda acelerando (0,24 s). Brillo sobre la gruesa en o.brillo.
// o = {arriba, grande, x (centro), y (base de la gruesa), fsA, fsG, famA, famG, estilo ("vivante" | "blanco"), t0, t1, brillo, anchoMax}
function parGlow(g, t, o) { const t0 = o.t0, tEnt = t0 - 0.3; if (t < tEnt) return; const t1 = o.t1 ?? Infinity; if (t > t1 + 0.24) return;
  const trk = window.TRACK ?? -0.045, famA = o.famA || "SLSI", famG = o.famG || "SLB";
  const mide = (txt, fam, fs) => { const [, m] = _glTmp("camParM", 8, 8); m.font = `${fs}px ${fam}`; m.letterSpacing = `${(trk * fs).toFixed(2)}px`; return m.measureText(txt).width; };
  let fsA = o.fsA || 90, fsG = o.fsG || 240; const am = o.anchoMax || 960, wmax = Math.max(mide(o.arriba || "", famA, fsA), mide(o.grande, famG, fsG));
  if (wmax > am) { const k = am / wmax; fsA *= k; fsG *= k; }
  const wA = mide(o.arriba || "", famA, fsA), wG = mide(o.grande, famG, fsG), W = Math.max(wA, wG), pad = Math.ceil(fsG * 0.35);
  const yG = pad + fsA * 0.95 + fsG * 0.74, yA = yG - fsG * 0.72 + fsA * 0.06;   // la fina se sienta sobre la gruesa (pegadas)
  const [C, x] = _glTmp("camPar", W + 2 * pad, yG + fsG * 0.3 + pad); const cx = C.width / 2;
  const viv = (o.estilo || "vivante") === "vivante", bisel = viv ? "#6C1627" : "#1B1B1B";
  x.textAlign = "center"; x.textBaseline = "alphabetic";
  if (o.arriba) { x.font = `${fsA}px ${famA}`; x.letterSpacing = `${(trk * fsA).toFixed(2)}px`; x.shadowColor = "rgba(40,8,14,.5)"; x.shadowBlur = fsA * 0.25; x.shadowOffsetY = fsA * 0.05; x.fillStyle = "#FFFFFF"; x.fillText(o.arriba, cx, yA); }
  x.font = `${fsG}px ${famG}`; x.letterSpacing = `${(trk * fsG).toFixed(2)}px`;
  x.shadowColor = "rgba(40,8,14,.45)"; x.shadowBlur = fsG * 0.12; x.shadowOffsetY = fsG * 0.04;
  for (let i = 3; i >= 1; i--) { x.fillStyle = bisel; x.globalAlpha = 0.35 + 0.15 * (3 - i); x.fillText(o.grande, cx, yG + fsG * 0.008 * i); }   // canto de color de marca abajo (volumen)
  x.shadowColor = "transparent"; x.globalAlpha = 1; const gr = x.createLinearGradient(0, yG - fsG * 0.75, 0, yG); gr.addColorStop(0, "#FFFFFF"); gr.addColorStop(1, viv ? "#F6EEEA" : "#F2F2F2");
  x.fillStyle = gr; x.fillText(o.grande, cx, yG);
  // movimiento: entra desde la derecha (frena), sale a la izquierda (acelera); la estela es proporcional a la velocidad
  let dx = 0, vel = 0, al = 1;
  if (t < t0) { const q = (t - tEnt) / 0.3; dx = 1080 * 0.45 * (1 - _glEo(q)); vel = 1080 * 0.45 * 3 * Math.pow(1 - Math.min(1, q), 2) / 30; al = Math.min(1, q * 3); }
  else if (t > t1) { const q = (t - t1) / 0.24; dx = -1080 * 0.6 * _camEi(q); vel = 1080 * 0.6 * 3 * q * q / 30; al = 1 - _camEi(q); }
  else dx = -Math.min(18, (t - t0) * 6);   // deriva mínima: nunca quieta
  const X = o.x - C.width / 2 + dx, Y = o.y - yG;
  g.save(); g.globalAlpha *= al;
  if (vel > 2) { const n = Math.min(8, Math.ceil(vel / 6)); for (let i = n; i >= 1; i--) { g.save(); g.globalAlpha *= 0.12; g.drawImage(C, X + Math.sign(dx || 1) * vel * i / n * 1.6, Y); g.restore(); } }
  g.drawImage(C, X, Y); g.restore();
  if (o.brillo && t >= o.brillo && t <= t1) brilloTexto(g, t, {txt: o.grande, fam: famG, fs: fsG, x: o.x + dx, y: o.y, alin: "center", t0: o.brillo, dur: 0.6, trk}); }

// CURSOR / DEDO que llega y toca: viaja desde o.desde (desplazamiento en px) hasta (x, y) en «viaje» s, se hunde al tocar y suelta una onda blanca.
// o = {x, y, click (instante del toque), viaje, queda, desde: [dx, dy], dedo (1 = toque de iPhone en vez de flecha)}
function cursorClic(g, t, o) { const via = o.viaje ?? 0.5, qd = o.queda ?? 0.6, ti = o.click - via; if (t < ti || t > o.click + qd) return;
  const [ddx, ddy] = o.desde || [160, 260], q = _glEo((t - ti) / via), px = o.x + ddx * (1 - q), py = o.y + ddy * (1 - q);
  const dt = t - o.click, hunde = dt >= 0 && dt < 0.15 ? 1 - 0.18 * Math.sin(Math.PI * dt / 0.15) : 1, al = t > o.click + qd - 0.2 ? Math.max(0, (o.click + qd - t) / 0.2) : Math.min(1, (t - ti) / 0.12);
  g.save(); g.globalAlpha *= al;
  if (dt >= 0 && dt < 0.4) { const r = 18 + 70 * _glEo(dt / 0.4); g.strokeStyle = `rgba(255,255,255,${(0.8 * (1 - dt / 0.4)).toFixed(3)})`; g.lineWidth = 4; g.beginPath(); g.arc(o.x, o.y, r, 0, 2 * Math.PI); g.stroke(); }
  g.translate(px, py); g.scale(hunde, hunde);
  if (o.dedo) { g.shadowColor = "rgba(0,0,0,.3)"; g.shadowBlur = 16; g.fillStyle = "rgba(255,255,255,.55)"; g.beginPath(); g.arc(0, 0, 30, 0, 2 * Math.PI); g.fill(); g.shadowColor = "transparent"; g.strokeStyle = "rgba(255,255,255,.9)"; g.lineWidth = 2.5; g.stroke(); }
  else { g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 10; g.fillStyle = "#FFFFFF"; g.strokeStyle = "#111111"; g.lineWidth = 2.2; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 46); g.lineTo(12, 35); g.lineTo(21, 54); g.lineTo(29, 50); g.lineTo(20, 32); g.lineTo(36, 32); g.closePath(); g.fill(); g.stroke(); }
  g.restore(); }

// ÍCONO de chip: usa los íconos propios de vvIcono (recetas_vivante.js); si no lo conoce, un punto de color
function icoDibuja(g, k, cx, cy, tam, col = "#FFFFFF", q = 1, ancho = 2) { if (q <= 0) return;
  if (typeof vvIcono === "function") { vvIcono(g, k, cx, cy, tam * 1.6, col, q); return; }
  g.save(); g.globalAlpha *= q; g.fillStyle = col; g.beginPath(); g.arc(cx, cy, tam * 0.22, 0, 2 * Math.PI); g.fill(); g.restore(); }

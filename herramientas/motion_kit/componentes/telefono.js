// ================= iPHONE PRO 3D + WHATSAPP 100 % MOTION + TECLADO iOS =================
// El teléfono se dibuja en su propio lienzo (#tel) y se gira en 3D real con CSS (perspectiva + grosor de titanio detrás).
const TEL = document.createElement("div"); TEL.className = "capa"; TEL.style.cssText += ";z-index:7;display:none;perspective:2400px";
TEL.innerHTML = '<div id="telCaja" style="position:absolute;left:0;top:0;width:780px;height:1560px;transform-style:preserve-3d;transform-origin:50% 50%">' +
  '<div id="telLado" style="position:absolute;left:12px;top:12px;width:756px;height:1536px;border-radius:132px;background:linear-gradient(135deg,#9da0a6,#3b3d42 30%,#c8cbd0 55%,#4a4c52 80%,#8d9096);transform:translateZ(-34px)"></div>' +
  '<div id="telLado2" style="position:absolute;left:12px;top:12px;width:756px;height:1536px;border-radius:132px;background:#2a2b2f;transform:translateZ(-17px)"></div>' +
  '<canvas id="tel" width="780" height="1560" style="position:absolute;left:0;top:0"></canvas></div>';
document.body.insertBefore(TEL, $("#subs"));
const TCTX = $("#tel").getContext("2d");
const KB = ["qwertyuiop", "asdfghjklñ", "zxcvbnm"];
const SIN_ACENTO = {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u"};
function tecleo(txt, t0, t1, t) { const n = Math.floor(cl((t - t0) / (t1 - t0)) * txt.length);
  return {txt: txt.slice(0, n), ch: n > 0 ? txt[n - 1] : null, p: n > 0 ? (t - (t0 + (n - 1) / txt.length * (t1 - t0))) / Math.max(0.05, (t1 - t0) / txt.length) : 1}; }
function lineasEn(g, txt, w, font) { g.font = font; const out = []; let l = "";
  for (const pa of txt.split(" ")) { const prueba = l ? l + " " + pa : pa; if (g.measureText(prueba).width > w && l) { out.push(l); l = pa; } else l = prueba; } if (l) out.push(l); return out; }
function icoLinea(g, path, x, y, s = 1, col = "#00E5CB", w = 3.5) { g.save(); g.translate(x, y); g.scale(s, s); g.strokeStyle = col; g.lineWidth = w; g.lineCap = g.lineJoin = "round"; g.stroke(new Path2D(path)); g.restore(); }
// teclado iOS reutilizable (WhatsApp y apps propias con st.app): teclas que se hunden + globo de la tecla
function tecladoIOS(g, X, Y, SW, SH, st, AC, kbH = 600) {
  // teclado iOS
  if (st.teclado) { const kY = Y + SH - kbH; g.fillStyle = "#2c2c2e"; g.fillRect(X, kY, SW, kbH);
    // barra QuickType
    const pal = (st.tecleo || "").split(" ").pop() || "hola", sug = [`“${pal}”`, pal.charAt(0).toUpperCase() + pal.slice(1), pal.length > 3 ? pal + "s" : "que"];
    g.font = "29px SFM"; g.fillStyle = "#e5e5ea"; g.textAlign = "center"; sug.forEach((sg, k) => g.fillText(sg.slice(0, 14), X + SW / 6 + k * SW / 3, kY + 40)); g.fillStyle = "#48484a"; g.fillRect(X + SW / 3, kY + 20, 2, 40); g.fillRect(X + 2 * SW / 3, kY + 20, 2, 40); g.textAlign = "left";
    const gap = 12, kw = (SW - 12 - gap * 9) / 10, kh = 88, r0 = kY + 78, pos = {};
    const tecla = (x, y, w, txt, oscura = false, fs = 38) => { g.fillStyle = "rgba(0,0,0,.55)"; g.beginPath(); g.roundRect(x, y + 3, w, kh, 12); g.fill(); g.fillStyle = oscura ? "#474749" : "#6b6b6e"; g.beginPath(); g.roundRect(x, y, w, kh, 12); g.fill();
      if (txt) { g.fillStyle = "#fff"; g.font = `${fs}px SFM`; g.textAlign = "center"; g.fillText(txt, x + w / 2, y + kh / 2 + 2); g.textAlign = "left"; } };
    KB.forEach((fila, r) => { const n = fila.length, off = r === 2 ? (SW - 12 - n * kw - (n - 1) * gap) / 2 : 0; [...fila].forEach((c, j) => { const kx = X + 6 + off + j * (kw + gap), ky = r0 + r * (kh + 22); pos[c] = [kx, ky, kw]; tecla(kx, ky, kw, c); }); });
    const r2 = r0 + 2 * (kh + 22); tecla(X + 6, r2, kw * 1.3, "", true); icoLinea(g, "M14 0 L28 14 H20 V26 H8 V14 H0 Z", X + 6 + kw * 0.65 - 14, r2 + 30, 1, "#fff", 3);
    tecla(X + SW - 6 - kw * 1.3, r2, kw * 1.3, "", true); icoLinea(g, "M10 0 H34 V24 H10 L0 12 Z M17 7 L27 17 M27 7 L17 17", X + SW - 6 - kw * 0.65 - 17, r2 + 32, 1, "#fff", 3);
    const r3 = r0 + 3 * (kh + 22); tecla(X + 6, r3, kw * 1.3, "123", true, 30); tecla(X + 6 + kw * 1.3 + gap, r3, kw * 1.1, "", true);
    icoLinea(g, "M14 0 a14 14 0 1 0 0.01 0 M8 17 q6 6 12 0 M9 9 v1 M19 9 v1", X + 6 + kw * 1.3 + gap + kw * 0.55 - 14, r3 + 30, 1, "#fff", 3);
    const spX = X + 6 + kw * 2.4 + gap * 2, spW = SW - 12 - kw * 2.4 - gap * 3 - kw * 2.2; tecla(spX, r3, spW, "espacio", false, 30); pos[" "] = [spX, r3, spW]; tecla(spX + spW + gap, r3, kw * 2.2, "intro", true, 30);
    icoLinea(g, "M15 0 a15 15 0 1 0 0.01 0 M0 15 H30 M15 0 Q4 15 15 30 M15 0 Q26 15 15 30", X + 40, kY + kbH - 70, 1, "#c7c7cc", 2.6);
    icoLinea(g, "M8 0 a8 8 0 0 1 8 8 v10 a8 8 0 0 1 -16 0 v-10 a8 8 0 0 1 8 -8 z M-5 16 a13 13 0 0 0 26 0 M8 29 v7", X + SW - 66, kY + kbH - 72, 1, "#c7c7cc", 2.6);
    if (st.ch && st.p < 1) { const c = SIN_ACENTO[st.ch.toLowerCase()] || st.ch.toLowerCase(), k = pos[c]; if (k) { const [kx, ky, ww] = k;
        if (c === " ") { g.fillStyle = "rgba(255,255,255,.18)"; g.beginPath(); g.roundRect(kx, ky, ww, kh, 12); g.fill(); }
        else { const pq = eb(cl(st.p * 2.4)), bw = kw * 1.55, bh = 124, bxx = kx + kw / 2 - bw / 2, byy = ky - bh - 6 * pq + 10; g.save(); g.globalAlpha = cl(1.7 - st.p * 1.3);
          g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 26; g.fillStyle = "#7c7c80"; g.beginPath(); g.roundRect(bxx, byy, bw, bh, 18); g.fill();
          g.beginPath(); g.moveTo(bxx + 6, byy + bh - 14); g.quadraticCurveTo(kx, ky + 4, kx, ky + 20); g.lineTo(kx + kw, ky + 20); g.quadraticCurveTo(kx + kw, ky + 4, bxx + bw - 6, byy + bh - 14); g.closePath(); g.fill(); g.fillRect(kx, ky, kw, kh);
          g.shadowColor = "transparent"; g.fillStyle = "#fff"; g.font = `${Math.round(54 + 8 * pq)}px SFM`; g.textAlign = "center"; g.fillText(st.ch.toLowerCase(), kx + kw / 2, byy + bh / 2 + 2); g.textAlign = "left"; g.restore(); } } }
    g.fillStyle = "#fff"; g.beginPath(); g.roundRect(X + SW / 2 - 90, Y + SH - 22, 180, 8, 4); g.fill(); }
}
// dibuja la pantalla completa en #tel (coordenadas locales 780x1560) y gira la caja en 3D
function telefono(cx, cy, s, st, al = 1) {
  const g = TCTX, W = 760, H = 1540, X0 = 10, Y0 = 10, AC = st.acento || "#00E5CB"; g.clearRect(0, 0, 780, 1560);   // acento: Iteria turquesa · abogado dorado
  // marco de titanio + bisel negro
  const mt = g.createLinearGradient(0, 0, 780, 1560); mt.addColorStop(0, "#b9bcc2"); mt.addColorStop(0.25, "#55575d"); mt.addColorStop(0.5, "#d7dade"); mt.addColorStop(0.75, "#5d6066"); mt.addColorStop(1, "#a6a9af");
  g.fillStyle = mt; g.beginPath(); g.roundRect(X0, Y0, W, H, 130); g.fill();
  g.fillStyle = "#050506"; g.beginPath(); g.roundRect(X0 + 9, Y0 + 9, W - 18, H - 18, 122); g.fill();
  // botones laterales (acción, volumen, encendido)
  g.fillStyle = "#8d9096"; [[260, 60], [350, 110], [480, 110]].forEach(([y, h]) => { g.beginPath(); g.roundRect(0, y, 12, h, 5); g.fill(); }); g.beginPath(); g.roundRect(768, 400, 12, 170, 5); g.fill();
  const X = X0 + 26, Y = Y0 + 26, SW = W - 52, SH = H - 52; g.save(); g.beginPath(); g.roundRect(X, Y, SW, SH, 104); g.clip();
  g.fillStyle = "#0b141a"; g.fillRect(X, Y, SW, SH);
  g.fillStyle = "rgba(255,255,255,.028)"; for (let i = 0; i < 34; i++) for (let j = 0; j < 16; j++) if ((i * 7 + j * 3) % 5 === 0) { g.beginPath(); g.arc(X + 22 + j * 44, Y + 220 + i * 40, 4 + (i + j) % 3, 0, Math.PI * 2); g.fill(); }
  // barra de estado + Dynamic Island
  g.fillStyle = "#fff"; g.font = "32px SFB"; g.textBaseline = "middle"; g.fillText("9:41", X + 70, Y + 56);
  g.fillStyle = "#000"; g.beginPath(); g.roundRect(X + SW / 2 - 105, Y + 22, 210, 62, 31); g.fill(); g.fillStyle = "#1a1a24"; g.beginPath(); g.arc(X + SW / 2 + 70, Y + 53, 12, 0, Math.PI * 2); g.fill();
  g.fillStyle = "#fff"; [0, 1, 2, 3].forEach(k => g.fillRect(X + SW - 190 + k * 11, Y + 64 - (k + 1) * 6, 7, (k + 1) * 6));
  icoLinea(g, "M0 8 Q12 -4 24 8 M5 13 Q12 6 19 13 M10 18 L12 20 L14 18", X + SW - 138, Y + 42, 1, "#fff", 3.2);
  g.strokeStyle = "#fff"; g.lineWidth = 2.5; g.beginPath(); g.roundRect(X + SW - 98, Y + 42, 50, 26, 8); g.stroke(); g.fillStyle = "#fff"; g.beginPath(); g.roundRect(X + SW - 94, Y + 46, 36, 18, 5); g.fill(); g.fillRect(X + SW - 45, Y + 50, 4, 10);
  // pantalla propia (app del banco, llamada…): st.app(g, X, Y, SW, SH, st) dibuja todo debajo de la barra de estado
  if (st.app) { st.app(g, X, Y, SW, SH, st); if (st.teclado) tecladoIOS(g, X, Y, SW, SH, st, AC, 600); } else {
  // encabezado de WhatsApp
  g.fillStyle = "#1f2c34"; g.fillRect(X, Y + 96, SW, 120); icoLinea(g, "M14 0 L0 16 L14 32", X + 26, Y + 140, 1, AC, 4.5);
  g.fillStyle = st.color || "#7B5EA7"; g.beginPath(); g.arc(X + 104, Y + 156, 38, 0, Math.PI * 2); g.fill(); g.fillStyle = "#0A0A1A"; g.font = "34px SFB"; g.textAlign = "center"; g.fillText(st.nombre[0], X + 104, Y + 158); g.textAlign = "left";
  g.fillStyle = "#e9edef"; g.font = "34px SFB"; g.fillText(st.nombre, X + 160, Y + 138); g.font = "24px SFM"; g.fillStyle = st.escribiendo ? AC : "#8696a0"; g.fillText(st.escribiendo ? "escribiendo…" : (st.estado || "en línea"), X + 160, Y + 176);
  icoLinea(g, "M0 4 h26 a4 4 0 0 1 4 4 v16 a4 4 0 0 1 -4 4 h-26 a4 4 0 0 1 -4 -4 v-16 a4 4 0 0 1 4 -4 z M30 12 L42 4 V28 L30 20", X + SW - 150, Y + 140, 1, "#e9edef", 3.2);
  icoLinea(g, "M6 0 l8 10 -5 5 a22 22 0 0 0 11 11 l5 -5 10 8 -4 8 C14 38 -4 20 0 4 z", X + SW - 66, Y + 138, 1, "#e9edef", 3.2);
  // teclado iOS (oscuro) + barra de entrada
  const kbH = st.teclado ? 600 : 0, inY = Y + SH - kbH - (st.teclado ? 104 : 140);
  g.fillStyle = "#1f2c34"; g.fillRect(X, inY - 12, SW, 116 + (st.teclado ? 0 : 60)); icoLinea(g, "M12 0 V24 M0 12 H24", X + 30, inY + 30, 1, "#8696a0", 3.5);
  g.fillStyle = "#2a3942"; g.beginPath(); g.roundRect(X + 78, inY + 4, SW - 200, 82, 41); g.fill();
  g.font = "31px SFM"; const ent = st.tecleo || ""; g.fillStyle = ent ? "#e9edef" : "#8696a0"; let vis = ent || "Mensaje"; while (g.measureText(vis).width > SW - 280 && vis.length > 1) vis = vis.slice(1);
  g.fillText(vis, X + 108, inY + 46); if (st.teclado && Math.floor((st.t || 0) * 3) % 2 === 0) { const cw = ent ? g.measureText(vis).width : 0; g.fillStyle = AC; g.fillRect(X + 110 + cw, inY + 24, 3, 42); }
  if (!ent) { icoLinea(g, "M2 6 h20 l3 -4 h6 l3 4 h6 v18 h-38 z M21 15 m-6 0 a6 6 0 1 0 12 0 a6 6 0 1 0 -12 0", X + SW - 164, inY + 34, 1, "#8696a0", 3); }
  g.fillStyle = AC; g.beginPath(); g.arc(X + SW - 58, inY + 45, 42, 0, Math.PI * 2); g.fill();
  if (ent || st.envio > 0) { g.fillStyle = "#0A0A1A"; g.beginPath(); g.moveTo(X + SW - 76, inY + 26); g.lineTo(X + SW - 34, inY + 45); g.lineTo(X + SW - 76, inY + 64); g.lineTo(X + SW - 68, inY + 45); g.fill(); }
  else icoLinea(g, "M8 0 a8 8 0 0 1 8 8 v12 a8 8 0 0 1 -16 0 v-12 a8 8 0 0 1 8 -8 z M-4 18 a12 12 0 0 0 24 0 M8 30 v8", X + SW - 66, inY + 22, 1, "#0A0A1A", 4);
  if (st.envio > 0 && st.envio < 1) { g.strokeStyle = AC; g.lineWidth = 7 * (1 - st.envio); g.beginPath(); g.arc(X + SW - 58, inY + 45, 42 + 60 * st.envio, 0, Math.PI * 2); g.stroke(); }
  // mensajes (de abajo hacia arriba) con colita
  let y = inY - 30; const maxW = SW - 190, F = "31px SFM", lista_ = [...st.msgs]; if (st.escribiendo) lista_.push({lado: "otro", dots: 1, q: 1});
  for (let i = lista_.length - 1; i >= 0; i--) { const m = lista_[i]; if (!(m.q > 0)) continue; const ls = m.dots ? [""] : lineasEn(g, m.txt, maxW, F); g.font = F;
    const w = m.dots ? 130 : Math.max(...ls.map(l => g.measureText(l).width)) + (m.lado === "yo" ? 130 : 100), h = ls.length * 41 + 38, q = eb(m.q);
    const bx = m.lado === "yo" ? X + SW - 30 - w : X + 30, by = y - h; y = by - 16; if (y < Y + 230) break;
    const col = m.robot ? "#3a3f45" : m.lado === "yo" ? "#005c4b" : "#202c33";
    g.save(); g.globalAlpha = cl(m.q * 2); const ox = m.lado === "yo" ? bx + w : bx, oy = by + h; g.translate(ox, oy); g.scale(cl(q, 0, 1.06), cl(q, 0, 1.06)); g.translate(-ox, -oy);
    g.fillStyle = col; g.beginPath(); g.roundRect(bx, by, w, h, 24); g.fill(); g.beginPath();
    if (m.lado === "yo") { g.moveTo(bx + w - 18, by); g.lineTo(bx + w + 14, by); g.lineTo(bx + w, by + 22); } else { g.moveTo(bx + 18, by); g.lineTo(bx - 14, by); g.lineTo(bx, by + 22); } g.fill();
    if (m.dots) { for (let k = 0; k < 3; k++) { g.fillStyle = "#8696a0"; g.beginPath(); g.arc(bx + 38 + k * 28, by + h / 2 - 9 * Math.max(0, Math.sin((st.t || 0) * 9 - k * 0.8)), 9, 0, Math.PI * 2); g.fill(); } }
    else { g.fillStyle = m.robot ? "#c7ccd1" : "#e9edef"; g.font = F; ls.forEach((l, k) => g.fillText(l, bx + 24, by + 36 + k * 41));
      g.font = "21px SFM"; g.fillStyle = "#8696a0"; g.textAlign = "right"; g.fillText("10:3" + (i % 10), bx + w - (m.lado === "yo" ? 56 : 20), by + h - 18);
      if (m.lado === "yo") { g.fillStyle = "#53bdeb"; g.fillText("✓✓", bx + w - 18, by + h - 18); } g.textAlign = "left"; }
    g.restore(); }
  tecladoIOS(g, X, Y, SW, SH, st, AC, kbH);
  }
  // reflejo del vidrio
  const rf = g.createLinearGradient(X, Y, X + SW, Y + SH * 0.6); rf.addColorStop(0, "rgba(255,255,255,.10)"); rf.addColorStop(0.35, "rgba(255,255,255,0)"); rf.addColorStop(0.7, "rgba(255,255,255,0)"); rf.addColorStop(1, "rgba(255,255,255,.05)");
  g.fillStyle = rf; g.fillRect(X, Y, SW, SH); g.restore();
  // giro 3D de la caja + sombra en el piso
  TEL.style.display = al > 0.01 ? "block" : "none"; TEL.style.opacity = al.toFixed(3); const ry = st.ry ?? -14, rx = st.rx ?? 7, rz = st.rot || 0;
  $("#telCaja").style.transform = `translate(${(cx - 390).toFixed(1)}px,${(cy - 780).toFixed(1)}px) rotateY(${ry.toFixed(2)}deg) rotateX(${rx.toFixed(2)}deg) rotateZ(${rz.toFixed(2)}deg) scale(${s.toFixed(4)})`;
  bctx.save(); bctx.globalAlpha = 0.55 * al; const sg = bctx.createRadialGradient(cx, cy + 760 * s, 10, cx, cy + 760 * s, 420 * s); sg.addColorStop(0, "rgba(0,0,0,.9)"); sg.addColorStop(1, "rgba(0,0,0,0)"); bctx.fillStyle = sg;
  bctx.beginPath(); bctx.ellipse(cx, cy + 770 * s, 430 * s, 70 * s, 0, 0, Math.PI * 2); bctx.fill(); bctx.restore(); }
// estado del chat según el guion [{lado, txt, a | tec: [t0, t1] | escribe}]
function chat(guion, t, extra = {}) { const st = {msgs: [], t, teclado: false, tecleo: "", ch: null, p: 1, envio: 0, escribiendo: false, ...extra};
  for (const g of guion) {
    if (g.tec) { const [t0, t1] = g.tec; if (t >= t0 - 0.3 && t < t1 + 0.05) { st.teclado = true; const tk = tecleo(g.txt, t0, t1, t); st.tecleo = tk.txt; st.ch = tk.ch; st.p = tk.p; }
      if (t >= t1) { st.msgs.push({...g, q: (t - t1) / 0.28}); st.envio = cl((t - t1) / 0.35); } }
    else if (g.escribe && t >= g.escribe && t < g.a) st.escribiendo = true;
    else if (g.a !== undefined && t >= g.a) st.msgs.push({...g, q: (t - g.a) / 0.28}); }
  if (!st.teclado) for (const g of guion) if (g.tec && t > g.tec[1] && t < g.tec[1] + 0.5) st.teclado = true;
  return st; }

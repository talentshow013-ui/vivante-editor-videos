// ================= LA FINA LÍNEA v5: la línea ABRE tu cara · izquierda IA (holograma de puntos) · derecha HUMANO (cine) =================
const MALLA = (() => { const p = []; for (let i = 0; i < 46; i++) { const a = R(i * 3.1) * Math.PI * 2, r = Math.sqrt(R(i * 7.7)); p.push([Math.cos(a) * r * 0.62, Math.sin(a) * r * 0.82 - 0.05]); }
  [[0, -0.95], [-0.35, -0.75], [-0.55, -0.3], [-0.6, 0.2], [-0.45, 0.65], [-0.2, 0.9], [0, 1], [-0.25, -0.15], [-0.18, 0.35], [-0.05, 0.6]].forEach(q => p.push(q)); return p; })();
const ENL = MALLA.map((a, i) => MALLA.map((b, j) => [j, Math.hypot(a[0] - b[0], a[1] - b[1])]).filter(([j]) => j !== i).sort((x, y) => x[1] - y[1]).slice(0, 3).map(([j]) => j));
const SPL = {base: document.createElement("canvas"), tmp: document.createElement("canvas"), small: document.createElement("canvas"), dots: document.createElement("canvas"), grano: document.createElement("canvas")};
[SPL.base, SPL.tmp, SPL.dots].forEach(c => { c.width = 1080; c.height = 1920; }); SPL.small.width = 90; SPL.small.height = 160; SPL.grano.width = 540; SPL.grano.height = 960;
{ const g = SPL.dots.getContext("2d"); g.fillStyle = "#fff"; for (let y = 6; y < 1920; y += 12) for (let x = 6; x < 1080; x += 12) { g.beginPath(); g.arc(x, y, 4.4, 0, Math.PI * 2); g.fill(); } }
{ const g = SPL.grano.getContext("2d"); for (let i = 0; i < 30000; i++) { const c = Math.floor(R(i * 1.37) * 255); g.fillStyle = `rgba(${c},${c},${c},${(0.55 * R(i * 2.1)).toFixed(2)})`; g.fillRect(R(i * 3.3) * 540, R(i * 5.7) * 960, 1.6, 1.6); } }
const DECO = "01#%$&<>/ΣΔ¥§";
function splitIA(t, G) {
  const SP = typeof SPLIT !== "undefined" ? SPLIT : {a: 41, ia: 48, hum: 54}, E0 = escena(t), a = T(SP.a) - 0.05, v = t - a; if (v < 0) return; const al = 1 - cl((t - (E0.b - 0.25)) / 0.25); if (al <= 0) return;
  const fx = G.dx + G.f[0] * G.s, fy = G.dy + G.f[1] * G.s, fh = G.f[2] * G.s, X = cl(fx, 380, 700);
  const pa = cl(1 - Math.abs(t - T(SP.ia) - 0.1) / 0.35), pH = cl(1 - Math.abs(t - T(SP.hum) - 0.1) / 0.4);   // pulsos: «agentes» (IA) · «humanos» (humano)
  const open = (16 * eo((v - 0.12) / 0.4) + 5 * Math.sin(t * 6) * eo(v / 0.6)) * al, wIA = X * eo(v / 0.45), wH = (1080 - X) * eo((v - 0.08) / 0.45);
  const b = SPL.base.getContext("2d"); b.clearRect(0, 0, 1080, 1920); b.drawImage(cv, 0, 0); ctx.clearRect(0, 0, 1080, 1920);
  ctx.fillStyle = "#05060c"; ctx.fillRect(X - open - 3, 0, 2 * open + 6, 1920);
  // ---- IZQUIERDA · IA
  ctx.save(); ctx.beginPath(); ctx.rect(0, 0, X - open, 1920); ctx.clip(); ctx.translate(-open, 0); ctx.drawImage(SPL.base, 0, 0);
  ctx.beginPath(); ctx.rect(X - wIA, 0, wIA + 2, 1920); ctx.clip();
  ctx.globalCompositeOperation = "saturation"; ctx.fillStyle = "#000"; ctx.fillRect(0, 0, X, 1920);
  ctx.globalCompositeOperation = "color"; ctx.fillStyle = "rgba(0,229,203,.62)"; ctx.fillRect(0, 0, X, 1920);
  ctx.globalCompositeOperation = "multiply"; ctx.fillStyle = "rgba(10,30,50,.45)"; ctx.fillRect(0, 0, X, 1920);
  const s2 = SPL.small.getContext("2d"); s2.clearRect(0, 0, 90, 160); s2.drawImage(SPL.base, 0, 0, 90, 160);
  const tg = SPL.tmp.getContext("2d"); tg.globalCompositeOperation = "source-over"; tg.clearRect(0, 0, 1080, 1920); tg.imageSmoothingEnabled = false; tg.drawImage(SPL.small, 0, 0, 1080, 1920);
  tg.globalCompositeOperation = "destination-in"; tg.drawImage(SPL.dots, 0, 0); tg.globalCompositeOperation = "source-over";
  ctx.globalCompositeOperation = "screen"; ctx.globalAlpha = 0.7 + 0.3 * pa; ctx.drawImage(SPL.tmp, 0, 0); ctx.globalAlpha = 1;
  ctx.globalCompositeOperation = "color"; ctx.fillStyle = "rgba(0,229,203,.55)"; ctx.fillRect(0, 0, X, 1920);
  ctx.globalCompositeOperation = "screen"; ctx.globalAlpha = 0.28; ctx.filter = "sepia(1) saturate(7) hue-rotate(-45deg)"; ctx.drawImage(SPL.base, -7, 0); ctx.filter = "sepia(1) saturate(7) hue-rotate(170deg)"; ctx.drawImage(SPL.base, 7, 0); ctx.filter = "none"; ctx.globalAlpha = 1;
  ctx.globalCompositeOperation = "source-over"; ctx.fillStyle = "rgba(0,0,0,.2)"; for (let y = 0; y < 1920; y += 6) ctx.fillRect(0, y, X, 2);
  const fr = Math.floor(t * 14); if (v < 0.5 || R(fr) > 0.8 || pa > 0.4) for (let k = 0; k < 4; k++) { const y0 = R(fr * 7 + k) * 1880, h = 18 + 90 * R(fr * 3 + k), dx = (R(fr * 5 + k) - 0.5) * 80; ctx.drawImage(cv, 0, y0, X, h, dx, y0, X, h); ctx.fillStyle = "rgba(0,229,203,.25)"; ctx.fillRect(0, y0, X, 2); }
  ctx.globalCompositeOperation = "screen"; const sy = ((t * 0.85) % 1) * 2100 - 90, gs = ctx.createLinearGradient(0, sy - 140, 0, sy + 6); gs.addColorStop(0, "rgba(0,229,203,0)"); gs.addColorStop(0.92, "rgba(0,229,203,.35)"); gs.addColorStop(1, "rgba(220,255,250,.95)");
  ctx.fillStyle = gs; ctx.fillRect(0, sy - 140, X, 146);
  if (pa > 0) { ctx.fillStyle = `rgba(0,229,203,${(0.35 * pa).toFixed(3)})`; ctx.fillRect(0, 0, X, 1920); }
  const sb = X - wIA; if (v < 0.5) { const gb = ctx.createLinearGradient(sb - 50, 0, sb + 50, 0); gb.addColorStop(0, "rgba(0,229,203,0)"); gb.addColorStop(0.5, "rgba(200,255,250,.95)"); gb.addColorStop(1, "rgba(0,229,203,0)"); ctx.fillStyle = gb; ctx.fillRect(sb - 50, 0, 100, 1920); }
  ctx.restore();
  // ---- DERECHA · HUMANO
  ctx.save(); ctx.beginPath(); ctx.rect(X + open, 0, 1080 - X, 1920); ctx.clip(); ctx.translate(open, 0); ctx.drawImage(SPL.base, 0, 0);
  ctx.beginPath(); ctx.rect(X, 0, wH + 2, 1920); ctx.clip();
  ctx.globalCompositeOperation = "soft-light"; ctx.fillStyle = "rgba(255,145,80,.62)"; ctx.fillRect(X, 0, 1080 - X, 1920);
  ctx.globalCompositeOperation = "screen"; ctx.globalAlpha = 0.24 + 0.3 * pH; ctx.filter = "blur(22px) brightness(1.15)"; ctx.drawImage(SPL.base, 0, 0); ctx.filter = "none"; ctx.globalAlpha = 1;
  const lx = X + (1080 - X) * ((t * 0.35) % 1.4 - 0.2), lk = ctx.createRadialGradient(lx, 300, 10, lx, 300, 700); lk.addColorStop(0, "rgba(255,170,90,.35)"); lk.addColorStop(1, "rgba(255,170,90,0)"); ctx.fillStyle = lk; ctx.fillRect(X, 0, 1080 - X, 1920);
  if (pH > 0) { ctx.fillStyle = `rgba(255,190,140,${(0.3 * pH).toFixed(3)})`; ctx.fillRect(X, 0, 1080 - X, 1920); }
  ctx.globalCompositeOperation = "overlay"; ctx.globalAlpha = 0.45; const go = Math.floor(t * 24) % 3; ctx.drawImage(SPL.grano, -go * 37, -go * 53, 1180, 2100); ctx.globalAlpha = 1;
  ctx.restore();
  // ---- IA: malla facial + HUD + ceros y unos
  fctx.save(); fctx.globalAlpha = al; fctx.beginPath(); fctx.rect(0, 0, X - open - 2, 1920); fctx.clip(); fctx.translate(-open, 0);
  const ap = i => eo((v - 0.15 - i * 0.012) / 0.2), P = MALLA.map(([px, py], i) => [fx + px * fh * 0.95 + 2 * Math.sin(t * 7 + i), fy + py * fh * 0.95 + 2 * Math.cos(t * 6 + i)]);
  fctx.strokeStyle = "rgba(160,255,245,.7)"; fctx.lineWidth = 1.8; P.forEach((p, i) => ENL[i].forEach(j => { const q = Math.min(ap(i), ap(j)); if (q <= 0) return; fctx.globalAlpha = al * q * (0.75 + 0.25 * pa); fctx.beginPath(); fctx.moveTo(p[0], p[1]); fctx.lineTo(P[j][0], P[j][1]); fctx.stroke(); }));
  P.forEach((p, i) => { const q = ap(i); if (q <= 0) return; fctx.globalAlpha = al * q; fctx.fillStyle = i % 5 ? "#00E5CB" : "#fff"; fctx.shadowColor = "#00E5CB"; fctx.shadowBlur = 12; fctx.beginPath(); fctx.arc(p[0], p[1], i % 5 ? 4 : 6.5, 0, Math.PI * 2); fctx.fill(); }); fctx.shadowBlur = 0;
  fctx.globalAlpha = al * eo((v - 0.3) / 0.3); fctx.strokeStyle = "#00E5CB"; fctx.lineWidth = 5; const bx = fx - fh * 0.85, by = fy - fh * 1.05, bw = fh * 1.7, bh = fh * 2.1, k = 46;
  [[bx, by, 1, 1], [bx + bw, by, -1, 1], [bx, by + bh, 1, -1], [bx + bw, by + bh, -1, -1]].forEach(([x, y, sx, sy2]) => { fctx.beginPath(); fctx.moveTo(x, y + sy2 * k); fctx.lineTo(x, y); fctx.lineTo(x + sx * k, y); fctx.stroke(); });
  fctx.fillStyle = "#00E5CB"; fctx.font = "24px SFB"; fctx.fillText(`ANÁLISIS IA · ${(97 + 2.8 * cl((v - 0.3) / 1.2)).toFixed(1)} %`, bx + 8, by - 18);
  fctx.font = "22px SFM"; for (let c = 0; c < 13; c++) { const x = X - 40 - c * 40, vel = 140 + 120 * R(c); for (let r = 0; r < 6; r++) { const y = ((t * vel + R(c * 9 + r) * 1920 + r * 300) % 1980) - 60; fctx.globalAlpha = al * 0.32 * eo(v / 0.5); fctx.fillStyle = "#00E5CB"; fctx.fillText(R(c * 13 + r + Math.floor(t * 8)) > 0.5 ? "1" : "0", x, y); } }
  fctx.restore();
  // ---- HUMANO: latido + corazón + partículas cálidas
  fctx.save(); fctx.globalAlpha = al; fctx.beginPath(); fctx.rect(X + open + 2, 0, 1080, 1920); fctx.clip(); fctx.translate(open, 0); const ey = Math.min(1500, fy + fh * 2.05), ph = (t * 1.4) % 1;
  fctx.strokeStyle = "rgba(255,255,255,.95)"; fctx.lineWidth = 5 + 3 * pH; fctx.lineJoin = "round"; fctx.shadowColor = "#ff8a6a"; fctx.shadowBlur = 18 + 20 * pH; fctx.beginPath();
  const prog = eo((v - 0.2) / 0.5); for (let x = X + 20; x <= X + 20 + (1040 - X) * prog; x += 4) { const u2 = ((x - X - 20) / (1040 - X) - ph + 1) % 1; let yy = ey; if (u2 > 0.4 && u2 < 0.46) yy -= (90 + 60 * pH) * Math.sin((u2 - 0.4) / 0.06 * Math.PI); else if (u2 > 0.46 && u2 < 0.5) yy += 50 * Math.sin((u2 - 0.46) / 0.04 * Math.PI); x === X + 20 ? fctx.moveTo(x, yy) : fctx.lineTo(x, yy); } fctx.stroke(); fctx.shadowBlur = 0;
  const lat = 1 + 0.18 * Math.max(0, Math.sin(t * 9)) * (Math.sin(t * 4.5) > 0 ? 1 : 0.3) + 0.9 * pH, hx = Math.min(990, X + (1080 - X) * 0.72), hy = fy - fh * 1.25, hq = eb((v - 0.35) / 0.35);
  fctx.save(); fctx.translate(hx, hy); fctx.scale(lat * hq, lat * hq); fctx.fillStyle = "#FF2B3A"; fctx.shadowColor = "#FF2B3A"; fctx.shadowBlur = 30; fctx.beginPath(); fctx.moveTo(0, 14); fctx.bezierCurveTo(-34, -10, -26, -40, 0, -24); fctx.bezierCurveTo(26, -40, 34, -10, 0, 14); fctx.fill(); fctx.restore();
  for (let i = 0; i < 22; i++) { const x = X + 20 + R(i * 5) * (1040 - X), y = 1900 - ((t * (40 + 50 * R(i)) + R(i * 11) * 1900) % 1900), r = 3 + 7 * R(i * 3); fctx.globalAlpha = al * (0.45 + 0.4 * pH) * eo(v / 0.6); const gp = fctx.createRadialGradient(x, y, 0, x, y, r * 3); gp.addColorStop(0, "rgba(255,210,160,.9)"); gp.addColorStop(1, "rgba(255,210,160,0)"); fctx.fillStyle = gp; fctx.beginPath(); fctx.arc(x, y, r * 3, 0, Math.PI * 2); fctx.fill(); }
  fctx.restore(); if (pH > 0) anillos(hx + open, hy, t - T(SP.hum) + 0.05, "#FF8A6A", 260);
  // ---- títulos: «IA» se decodifica · «Humano» se escribe con luz
  const qi = eb((v - 0.25) / 0.35), qh = eo((v - 0.35) / 0.6), gl = (v < 0.9 && R(Math.floor(t * 24)) > 0.6) || pa > 0.5 ? 10 : 0;
  if (qi > 0) { const txt = ["I", "A"].map((c, i) => v < 0.55 + i * 0.12 ? DECO[Math.floor(R(Math.floor(t * 30) + i * 7) * DECO.length)] : c).join("");
    fctx.save(); fctx.globalAlpha = al * cl(qi * 2); fctx.font = "170px SFB"; fctx.textAlign = "center"; fctx.translate(X / 2 - open, 210); fctx.scale(cl(qi, 0, 1.08) * (1 + 0.12 * pa), cl(qi, 0, 1.08) * (1 + 0.12 * pa));
    fctx.fillStyle = "rgba(255,43,58,.7)"; fctx.fillText(txt, -gl, 0); fctx.fillStyle = "rgba(123,94,167,.8)"; fctx.fillText(txt, gl, 0); fctx.fillStyle = "#00E5CB"; fctx.shadowColor = "#00E5CB"; fctx.shadowBlur = 34; fctx.fillText(txt, 0, 0);
    fctx.shadowBlur = 0; fctx.font = "28px SFM"; fctx.fillStyle = "#fff"; fctx.fillText("responde en segundos", 0, 56); fctx.restore(); }
  if (qh > 0) { const cxh = X + (1080 - X) / 2 + open; fctx.save(); fctx.globalAlpha = al; fctx.font = "96px MB, SFB"; fctx.textAlign = "center"; const kH = Math.min(1, (1080 - X - 80) / fctx.measureText("HUMANO").width), w = fctx.measureText("HUMANO").width * kH, x0 = cxh - w / 2 - 10;   // sin cursiva grande y siempre dentro de la pantalla (VIDEO 4 v5)
    fctx.beginPath(); fctx.rect(x0, 60, (w + 20) * qh, 260); fctx.clip(); fctx.translate(cxh, 210); fctx.scale(kH * (1 + 0.1 * pH), kH * (1 + 0.1 * pH)); fctx.fillStyle = "#fff"; fctx.shadowColor = "rgba(255,150,90,.95)"; fctx.shadowBlur = 40 + 30 * pH; fctx.fillText("HUMANO", 0, 0);
    fctx.shadowBlur = 0; fctx.font = "28px SFM"; fctx.fillText("siente y conecta", 0, 56); fctx.restore();
    if (qh < 1) { const ex = x0 + (w + 20) * qh; const ge = fctx.createRadialGradient(ex, 180, 0, ex, 180, 70); ge.addColorStop(0, "rgba(255,230,200,.95)"); ge.addColorStop(1, "rgba(255,170,90,0)"); fctx.fillStyle = ge; fctx.beginPath(); fctx.arc(ex, 180, 70, 0, Math.PI * 2); fctx.fill(); } }
  // ---- el láser en el corte + chispas que saltan
  fctx.save(); fctx.globalAlpha = al; const ql = eio(v / 0.35), H = 1920 * ql;
  fctx.shadowColor = "#FF2B3A"; fctx.shadowBlur = 40; fctx.fillStyle = "rgba(255,43,58,.9)"; fctx.fillRect(X - 4, 0, 8, H); fctx.shadowBlur = 0; fctx.fillStyle = "#fff"; fctx.fillRect(X - 1.5, 0, 3, H);
  for (let k2 = 0; k2 < 4; k2++) { const y = ((t * 900 + k2 * 480) % 2100) - 90; if (y > H) continue; const gr = fctx.createRadialGradient(X, y, 0, X, y, 46); gr.addColorStop(0, "rgba(255,255,255,.95)"); gr.addColorStop(0.3, "rgba(255,43,58,.8)"); gr.addColorStop(1, "rgba(255,43,58,0)"); fctx.fillStyle = gr; fctx.beginPath(); fctx.arc(X, y, 46, 0, Math.PI * 2); fctx.fill(); }
  fctx.strokeStyle = "#ffd0c8"; fctx.lineCap = "round"; for (let i = 0; i < 26; i++) { const y = R(i * 4.1 + Math.floor(t * 20)) * H, dir = R(i * 2.3) > 0.5 ? 1 : -1, ln = 14 + 40 * R(i * 6.6), u3 = (t * 20) % 1; fctx.globalAlpha = al * (1 - u3) * 0.9; fctx.lineWidth = 2.5;
    fctx.beginPath(); fctx.moveTo(X + dir * (open + 6 + 60 * u3), y); fctx.lineTo(X + dir * (open + 6 + 60 * u3 + ln), y - 10 * u3); fctx.stroke(); }
  fctx.restore(); chispas(X, H, v, 14, "#FF2B3A", 2, 340);
}

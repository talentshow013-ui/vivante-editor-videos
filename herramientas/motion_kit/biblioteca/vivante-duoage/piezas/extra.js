// ================= EXTRA · VIDEO 3 (componentes propios) =================
// vidrio Apple sobre el lienzo de efectos
function vidrio(x, y, w, h, r = 36, al = 1, tono = "rgba(18,22,38,.72)") { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al;
  fctx.shadowColor = "rgba(0,0,0,.45)"; fctx.shadowBlur = 50; fctx.shadowOffsetY = 18; fctx.fillStyle = tono; fctx.beginPath(); fctx.roundRect(x, y, w, h, r); fctx.fill(); fctx.shadowColor = "transparent";
  const g = fctx.createLinearGradient(x, y, x + w * 0.6, y + h); g.addColorStop(0, "rgba(255,255,255,.16)"); g.addColorStop(1, "rgba(255,255,255,.02)"); fctx.fillStyle = g; fctx.fill();
  fctx.strokeStyle = "rgba(255,255,255,.2)"; fctx.lineWidth = 2; fctx.stroke(); fctx.restore(); }
function texto(x, y, s, font, col = "#fff", al = 1, align = "left", ls = 0) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.font = font; fctx.fillStyle = col; fctx.textAlign = align; fctx.textBaseline = "middle";
  if (ls) fctx.letterSpacing = ls + "px"; fctx.fillText(s, x, y); fctx.restore(); }
const miles = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ".");
// estática de TV (la que le gusta): 4 cuadros de ruido fijos (deterministas) + barras de color
const RUIDO = [0, 1, 2, 3].map(k => { const c = document.createElement("canvas"); c.width = 270; c.height = 480; const g = c.getContext("2d"), d = g.createImageData(270, 480);
  for (let i = 0; i < 270 * 480; i++) { const v = Math.floor(255 * R(i * 0.731 + k * 97.13 + 0.5)); d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 255; } g.putImageData(d, 0, 0); return c; });
function estatica(t, al) { if (al <= 0.003) return; fctx.save(); fctx.imageSmoothingEnabled = false; fctx.globalAlpha = cl(al); fctx.globalCompositeOperation = al > 0.5 ? "source-over" : "screen";
  fctx.drawImage(RUIDO[Math.floor(t * 30) % 4], 0, 0, 1080, 1920); fctx.globalCompositeOperation = "source-over";
  const k = Math.floor(t * 30); for (let i = 0; i < 6; i++) { const y = R(k * 7 + i) * 1920, h = 4 + 30 * R(k * 3 + i); fctx.globalAlpha = cl(al * 1.4) * 0.6; fctx.fillStyle = ["#00E5CB", "#FF2B3A", "#fff"][i % 3]; fctx.fillRect(0, y, 1080, h); }
  fctx.restore(); }
// glitch: desplaza franjas de la persona y del fondo (RGB partido)
function glitch(t, al) { if (al <= 0.02) return; const k = Math.floor(t * 30); fctx.save();
  for (let i = 0; i < 7; i++) { const y = Math.floor(R(k * 11 + i) * 1800), h = 20 + Math.floor(90 * R(k * 5 + i)), dx = (R(k + i * 3) - 0.5) * 120 * al;
    fctx.globalAlpha = 0.9; fctx.drawImage(bg, 0, y, 1080, h, dx, y, 1080, h); fctx.drawImage(cv, 0, y, 1080, h, dx, y, 1080, h);
    fctx.globalCompositeOperation = "screen"; fctx.globalAlpha = 0.35 * al; fctx.fillStyle = i % 2 ? "#00E5CB" : "#FF2B3A"; fctx.fillRect(dx * 0.5, y, 1080, h); fctx.globalCompositeOperation = "source-over"; }
  fctx.restore(); }
// personita (ícono) para rejillas
function personita(x, y, s, col, al = 1) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.fillStyle = col; fctx.beginPath(); fctx.arc(x, y - 6 * s, 4.2 * s, 0, Math.PI * 2); fctx.fill();
  fctx.beginPath(); fctx.arc(x, y + 7 * s, 7 * s, Math.PI, 0); fctx.fill(); fctx.restore(); }
// orbe IA
function orbe(x, y, r, al, t) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; const g = fctx.createRadialGradient(x, y, 0, x, y, r * 2.2); g.addColorStop(0, "#fff"); g.addColorStop(0.22, "#00E5CB"); g.addColorStop(0.5, "rgba(0,229,203,.25)"); g.addColorStop(1, "rgba(0,229,203,0)");
  fctx.fillStyle = g; fctx.beginPath(); fctx.arc(x, y, r * 2.2, 0, Math.PI * 2); fctx.fill(); fctx.strokeStyle = "rgba(255,255,255,.6)"; fctx.lineWidth = 3;
  for (let k = 0; k < 2; k++) { fctx.beginPath(); fctx.ellipse(x, y, r * 1.25, r * 0.42, t * (k ? -1.3 : 0.9) + k, 0, Math.PI * 2); fctx.stroke(); } fctx.restore(); }
// flash de cámara de prensa
function flashCam(x, y, u, s = 1) { if (u < 0 || u > 0.28) return; const q = 1 - u / 0.28; fctx.save(); fctx.globalCompositeOperation = "screen";
  const g = fctx.createRadialGradient(x, y, 0, x, y, 260 * s); g.addColorStop(0, `rgba(255,255,255,${q})`); g.addColorStop(0.15, `rgba(255,255,255,${0.7 * q})`); g.addColorStop(1, "rgba(255,255,255,0)"); fctx.fillStyle = g; fctx.fillRect(x - 300 * s, y - 300 * s, 600 * s, 600 * s);
  fctx.globalAlpha = 0.8 * q; fctx.fillStyle = "#fff"; fctx.fillRect(x - 380 * s, y - 2, 760 * s, 4); fctx.fillRect(x - 2, y - 120 * s, 4, 240 * s); fctx.restore(); }
// corazón (sin emojis: el contenedor no tiene fuente de emojis)
function corazon(x, y, s, col, al = 1) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.translate(x, y); fctx.scale(s, s); fctx.fillStyle = col; fctx.beginPath(); fctx.moveTo(0, 8);
  fctx.bezierCurveTo(-22, -6, -12, -26, 0, -12); fctx.bezierCurveTo(12, -26, 22, -6, 0, 8); fctx.fill(); fctx.restore(); }
function reloj(x, y, r, col, t, al = 1) { fctx.save(); fctx.globalAlpha = al; fctx.strokeStyle = col; fctx.lineWidth = 4; fctx.lineCap = "round"; fctx.beginPath(); fctx.arc(x, y, r, 0, Math.PI * 2); fctx.stroke();
  fctx.beginPath(); fctx.moveTo(x, y); fctx.lineTo(x + r * 0.6 * Math.cos(t * 5), y + r * 0.6 * Math.sin(t * 5)); fctx.moveTo(x, y); fctx.lineTo(x, y - r * 0.45); fctx.stroke(); fctx.restore(); }
function check(x, y, s, col, p = 1, w = 7) { if (p <= 0) return; fctx.save(); fctx.strokeStyle = col; fctx.lineWidth = w; fctx.lineCap = fctx.lineJoin = "round"; fctx.beginPath();
  const pts = [[-10, 0], [-3, 8], [12, -9]].map(([a, b]) => [x + a * s, y + b * s]); fctx.moveTo(...pts[0]); if (p < 0.5) fctx.lineTo(lerp(pts[0][0], pts[1][0], p * 2), lerp(pts[0][1], pts[1][1], p * 2));
  else { fctx.lineTo(...pts[1]); fctx.lineTo(lerp(pts[1][0], pts[2][0], (p - 0.5) * 2), lerp(pts[1][1], pts[2][1], (p - 0.5) * 2)); } fctx.stroke(); fctx.restore(); }
// contorno de Boyacá estilizado (mancha suave) para el mapa
const MANCHA = Array.from({length: 40}, (_, i) => { const a = i / 40 * Math.PI * 2, r = 1 + 0.18 * Math.sin(a * 3 + 1) + 0.1 * Math.sin(a * 5 + 2) + 0.06 * Math.sin(a * 9); return [Math.cos(a) * r * 1.25, Math.sin(a) * r * 0.85]; });
const waB = new Image(); waB.src = "img/wa_blanco.png";

// ================= EXTRA · VIDEO 4 v2 (lenguaje de las 46 referencias) =================
const imTarro = $("#imTarro"), imWa = $("#imWa"), imLogo = $("#imLogo");
const ok = im => im && im.complete && im.naturalWidth > 0;
// fondos planos / con viñeta (en bctx, debajo de la persona)
function plano(col) { bctx.fillStyle = col; bctx.fillRect(0, 0, 1080, 1920); }
function blancoVin() { const g = bctx.createRadialGradient(540, 880, 120, 540, 960, 1250); g.addColorStop(0, "#ffffff"); g.addColorStop(0.55, "#f0efeb"); g.addColorStop(1, "#c4c2bc"); bctx.fillStyle = g; bctx.fillRect(0, 0, 1080, 1920); }
function cosmosVin() { const g = bctx.createRadialGradient(540, 900, 80, 540, 960, 1300); g.addColorStop(0, "#161632"); g.addColorStop(1, "#05050c"); bctx.fillStyle = g; bctx.fillRect(0, 0, 1080, 1920); }
// texto que entra por desenfoque (sin rebote: regla 2 de §10.1) y sale igual
function tx(x, y, s, font, col, t0, t, o = {}) { const p = eo((t - t0) / (o.d || 0.24)); if (p <= 0) return; const sal = o.t1 !== undefined ? cl((t - o.t1) / 0.2) : 0; if (sal >= 1) return;
  fctx.save(); fctx.globalAlpha = p * (1 - sal) * (o.al ?? 1); const bl = 12 * (1 - p) + 14 * sal; if (bl > 0.3) fctx.filter = `blur(${bl.toFixed(1)}px)`;
  fctx.font = font; fctx.fillStyle = col; fctx.textAlign = o.align || "center"; fctx.textBaseline = "middle"; if (o.ls) fctx.letterSpacing = o.ls + "px";
  if (o.glow) { fctx.shadowColor = o.glow; fctx.shadowBlur = o.gb || 40; }
  const sc = lerp(o.s0 ?? 1.06, 1, p) * Math.min(1, (o.maxW ?? 980) / fctx.measureText(s).width); fctx.translate(x, y + (o.dy ?? 12) * (1 - p)); fctx.scale(sc, sc); if (o.skew) fctx.transform(1, 0, o.skew, 1, 0, 0);
  if (o.trazo) { fctx.strokeStyle = col; fctx.lineWidth = o.trazo; fctx.strokeText(s, 0, 0); } else fctx.fillText(s, 0, 0); fctx.restore(); }
// cara en pantalla completa (misma cuenta que dibujarPers del motor)
function cara(t) { const n = Math.min(N - 1, Math.max(0, Math.floor(t * FPS))), f = CARAS[Math.min(n, CARAS.length - 1)]; let z = ZOOM_P(t); if (t < 0.6) z *= lerp(1.35, 1, eo(t / 0.6));
  const s = 0.8 * z; let dx = 540 - f[0] * s, dy = 1920 * 0.42 - f[1] * s; dx = cl(dx, 1080 - 1350 * s, 0); dy = cl(dy, 1920 - 2400 * s, 0); return {x: dx + f[0] * s, y: dy + f[1] * s, h: f[2] * s}; }
// escuadras de enfoque (842 · 18,6 s): se cierran sobre la cara y parpadean
function esquinas(cx, cy, w, h, p, al = 1) { if (p <= 0 || al <= 0) return; const k = lerp(1.45, 1, eo(p)), W = w * k / 2, H = h * k / 2, L = 54; fctx.save(); fctx.globalAlpha = al * cl(p * 3);
  fctx.strokeStyle = "#fff"; fctx.lineWidth = 5; fctx.lineCap = "square"; fctx.shadowColor = "rgba(0,0,0,.35)"; fctx.shadowBlur = 12;
  [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { const x = cx + sx * W, y = cy + sy * H; fctx.beginPath(); fctx.moveTo(x, y - sy * L); fctx.lineTo(x, y); fctx.lineTo(x - sx * L, y); fctx.stroke(); }); fctx.restore(); }
// sticker-mensaje que pega rotado y se mece (1093741)
function sticker(x, y, s, t0, t, col, tinta, rot0, sal = 0, fs = 40) { const v = t - t0; if (v < 0 || sal >= 1) return; const q = eb(v / 0.33);
  const rot = (rot0 - 25 * (1 - cl(q)) + 5 * Math.sin(t * 2 * Math.PI / 2.2 + x * 0.01)) * Math.PI / 180;
  fctx.save(); fctx.translate(x, y); fctx.rotate(rot); const k = cl(q, 0, 1.1) * (1 - 0.7 * sal); fctx.scale(k, k); fctx.globalAlpha = cl(q * 3) * (1 - sal); fctx.font = `${fs}px SFB`; fctx.letterSpacing = "-1px";
  const w = fctx.measureText(s).width + fs * 1.65, h = fs * 2.15; fctx.shadowColor = "rgba(0,0,0,.28)"; fctx.shadowBlur = 26; fctx.shadowOffsetY = 10; fctx.fillStyle = col; fctx.beginPath(); fctx.roundRect(-w / 2, -h / 2, w, h, h / 2); fctx.fill();
  fctx.shadowColor = "transparent"; fctx.fillStyle = tinta; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText(s, 0, 2); fctx.restore(); }
// burbuja de chat (WhatsApp oscuro)
function burbujaWA(x, y, nombre, s, col, al, bl = 0) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; if (bl > 0.3) fctx.filter = `blur(${bl.toFixed(1)}px)`; fctx.font = "50px SFM";
  const w = Math.max(fctx.measureText(s).width, 200) + 76, h = 162; fctx.fillStyle = "#202c33"; fctx.shadowColor = "rgba(0,0,0,.35)"; fctx.shadowBlur = 20; fctx.beginPath(); fctx.roundRect(x, y - h / 2, w, h, [8, 30, 30, 30]); fctx.fill(); fctx.shadowColor = "transparent";
  fctx.font = "32px SFB"; fctx.fillStyle = col; fctx.textBaseline = "middle"; fctx.fillText(nombre, x + 38, y - 38); fctx.font = "50px SFM"; fctx.fillStyle = "#e9edef"; fctx.fillText(s, x + 38, y + 20);
  fctx.font = "22px SFM"; fctx.fillStyle = "#8696a0"; fctx.textAlign = "right"; fctx.fillText("10:" + String(30 + Math.round(R(y) * 20)), x + w - 24, y + 58); fctx.restore(); }
// ícono de vidrio oscuro con borde de luz que gira (704250)
function icoVidrio(x, y, s, tipo, t, al) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.translate(x, y); fctx.scale(s, s);
  fctx.fillStyle = "rgba(255,255,255,.07)"; fctx.beginPath(); fctx.roundRect(-75, -75, 150, 150, 42); fctx.fill();
  const cg = fctx.createConicGradient(t * 2.4, 0, 0); cg.addColorStop(0, "rgba(255,255,255,.9)"); cg.addColorStop(0.25, "rgba(0,229,203,.15)"); cg.addColorStop(0.5, "rgba(123,94,167,.9)"); cg.addColorStop(0.75, "rgba(255,255,255,.1)"); cg.addColorStop(1, "rgba(255,255,255,.9)");
  fctx.strokeStyle = cg; fctx.lineWidth = 3; fctx.stroke(); fctx.strokeStyle = "#fff"; fctx.lineWidth = 7; fctx.lineCap = fctx.lineJoin = "round"; fctx.beginPath();
  if (tipo === "chat") { fctx.roundRect(-38, -32, 76, 54, 16); fctx.moveTo(-18, 22); fctx.lineTo(-26, 40); fctx.lineTo(0, 22); }
  if (tipo === "mail") { fctx.rect(-40, -28, 80, 56); fctx.moveTo(-40, -28); fctx.lineTo(0, 6); fctx.lineTo(40, -28); }
  if (tipo === "tel") { fctx.roundRect(-24, -42, 48, 84, 12); fctx.moveTo(-8, 30); fctx.lineTo(8, 30); }
  if (tipo === "cal") { fctx.roundRect(-38, -32, 76, 70, 12); fctx.moveTo(-38, -10); fctx.lineTo(38, -10); fctx.moveTo(-18, -44); fctx.lineTo(-18, -24); fctx.moveTo(18, -44); fctx.lineTo(18, -24); }
  fctx.stroke(); fctx.restore(); }
// brasas que suben (blancas; el rojo es la alerta)
function brasas(t, al, x0 = 540, y0 = 1250, ancho = 520, n = 70) { if (al <= 0) return; fctx.save(); fctx.globalCompositeOperation = "lighter";
  for (let i = 0; i < n; i++) { const vel = 0.25 + 0.5 * R(i), v = (t * vel + R(i + 11)) % 1, x = x0 + (R(i + 5) - 0.5) * ancho * (1 + v) + 40 * Math.sin(t * 2 + i), y = y0 - 1100 * v;
    fctx.globalAlpha = al * (1 - v) * (0.5 + 0.5 * Math.sin(t * 20 + i)); fctx.fillStyle = i % 4 ? "#ffffff" : "#FF2B3A"; fctx.shadowColor = fctx.fillStyle; fctx.shadowBlur = 14; fctx.beginPath(); fctx.arc(x, y, 2 + 4 * R(i + 2), 0, Math.PI * 2); fctx.fill(); }
  fctx.restore(); }
// tarro B/N fotográfico con sombra suave (842: un objeto, sombra, flotación ±6 px)
function tarroFoto(cx, cy, s, t, al = 1, agua = 0, rot = 0) { if (al <= 0 || !ok(imTarro)) return; const k = s / 1000;
  fctx.save(); fctx.globalAlpha = al * 0.45; fctx.filter = "blur(18px)"; fctx.fillStyle = "#000"; fctx.beginPath(); fctx.ellipse(cx, cy + s * 0.42, s * 0.24, s * 0.035, 0, 0, Math.PI * 2); fctx.fill(); fctx.restore();
  fctx.save(); fctx.globalAlpha = al; fctx.translate(cx, cy); fctx.rotate(rot); fctx.scale(k, k); fctx.translate(-500, -500); fctx.drawImage(imTarro, 0, 0, 1000, 1000);
  if (agua > 0.001) { const yTop = lerp(842, 300, agua); fctx.beginPath(); fctx.roundRect(300, 250, 400, 594, [40, 40, 90, 90]); fctx.clip(); fctx.globalCompositeOperation = "multiply"; fctx.fillStyle = "#00E5CB"; fctx.beginPath(); fctx.moveTo(290, 860);
    for (let x = 290; x <= 710; x += 8) fctx.lineTo(x, yTop + 5 * Math.sin(x * 0.04 + t * 7)); fctx.lineTo(710, 860); fctx.closePath(); fctx.fill(); }
  fctx.restore(); }
// palabra que se reparte en el pecho con desenfoque (líneas cortas centradas)
const W2 = (a, b, p) => lerp(a, b, eio(p));

// ================= v3 · B-roll del banco, objetos, Ads Manager, gente, notificaciones de iPhone =================
const imMeta = $("#imMeta"), imGente = $("#imGente"), obCarrito = $("#obCarrito"), obBolsa = $("#obBolsa"), obMano = $("#obMano"), obLupa = $("#obLupa"), obCerebro = $("#obCerebro");
// B-roll (cuadros en comp/broll/<clip>/NNNNNN.jpg, 30 fps): se pinta en el fondo cuando llega el cuadro (el render espera a «espera»)
function broll(n, t0, t, o = {}) { const k = Math.min(119, Math.max(0, Math.floor((t - t0) * 30 * (o.vel || 1) + (o.desde || 0)))), tk = turno;
  espera = Promise.all([espera, carga1(`broll/${n}/${String(k).padStart(6, "0")}.jpg`).then(im => { if (tk !== turno) return; const z = o.z || 1; bctx.save(); bctx.translate(540, 960); bctx.scale(z, z); bctx.translate(-540, -960);
    bctx.drawImage(im, 0, 0, 1080, 1920); bctx.restore(); if (o.oscuro) { bctx.fillStyle = `rgba(0,0,0,${o.oscuro})`; bctx.fillRect(0, 0, 1080, 1920); } }).catch(e => window.__errores.push("broll " + n + " " + e))]); }
// objeto B/N del banco (recortado), con sombra
function objeto(im, cx, cy, w, rot = 0, al = 1, sombra = 1) { if (!ok(im) || al <= 0) return; const h = w * im.naturalHeight / im.naturalWidth; fctx.save(); fctx.globalAlpha = al; fctx.translate(cx, cy); fctx.rotate(rot);
  if (sombra) { fctx.shadowColor = `rgba(0,0,0,${0.38 * sombra})`; fctx.shadowBlur = 44; fctx.shadowOffsetY = 22; } fctx.drawImage(im, -w / 2, -h / 2, w, h); fctx.restore(); }
// gente con el celular que sube desde abajo; sus pantallas se encienden y les llegan notificaciones
const TELS = [[770, 385], [1125, 455], [1610, 385], [405, 480], [255, 595], [130, 630], [605, 660], [915, 610], [1420, 620], [1680, 610], [1020, 1060], [1610, 1110], [170, 1210], [570, 1215], [1900, 945], [1305, 830]].map(([x, y]) => [x / 2000, y / 1497]);
function gente(t, t0, yTop = 1250, al = 1) { if (!ok(imGente)) return; const q = eo((t - t0) / 0.45); if (q <= 0 || al <= 0) return; const W = 1180, H = W * imGente.naturalHeight / imGente.naturalWidth, x = 540 - W / 2, y = lerp(1920, yTop, q);
  fctx.save(); fctx.globalAlpha = al; if (q < 1) fctx.filter = `blur(${(10 * (1 - q)).toFixed(1)}px)`; fctx.drawImage(imGente, x, y, W, H); fctx.restore();
  TELS.forEach(([px, py], i) => { const v = t - t0 - 0.25 - i * 0.05; if (v < 0) return; const X = x + px * W, Y = y + py * H;
    fctx.save(); fctx.globalCompositeOperation = "lighter"; fctx.globalAlpha = al * 0.75 * cl(v / 0.15); const g = fctx.createRadialGradient(X, Y, 2, X, Y, 50); g.addColorStop(0, "rgba(0,229,203,.95)"); g.addColorStop(1, "rgba(0,229,203,0)"); fctx.fillStyle = g; fctx.fillRect(X - 55, Y - 55, 110, 110); fctx.restore();
    const qb = eb(v / 0.3); if (i % 2 === 0 && qb > 0) { fctx.save(); fctx.globalAlpha = al * cl(qb * 2); fctx.translate(X + 22, Y - 64 - 8 * Math.sin(t * 4 + i)); fctx.scale(cl(qb, 0, 1.12), cl(qb, 0, 1.12)); fctx.fillStyle = "#FF2B3A"; fctx.beginPath(); fctx.arc(0, 0, 24, 0, Math.PI * 2); fctx.fill();
      fctx.fillStyle = "#fff"; fctx.font = "26px SFB"; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText(String(1 + Math.floor(R(i) * 9)), 0, 1); fctx.restore(); } }); }
// Administrador de anuncios de Meta: el cursor da clic en Publicar y los resultados se disparan
function adsManager(t, t0, y0, al) { if (al <= 0) return; const x0 = 40, W = 1000, H = 690, clk = t - t0 - 0.62, pub = clk > 0; fctx.save(); fctx.globalAlpha = al;
  fctx.shadowColor = "rgba(0,0,0,.35)"; fctx.shadowBlur = 50; fctx.shadowOffsetY = 20; fctx.fillStyle = "#fff"; fctx.beginPath(); fctx.roundRect(x0, y0, W, H, 34); fctx.fill(); fctx.shadowColor = "transparent";
  fctx.fillStyle = "#f0f2f5"; fctx.beginPath(); fctx.roundRect(x0, y0, W, 112, [34, 34, 0, 0]); fctx.fill(); if (ok(imMeta)) { const w = 92, h = w * imMeta.naturalHeight / imMeta.naturalWidth; fctx.drawImage(imMeta, x0 + 28, y0 + 56 - h / 2, w, h); }
  fctx.textBaseline = "middle"; fctx.fillStyle = "#1c2b33"; fctx.font = "34px SFB"; fctx.fillText("Administrador de anuncios", x0 + 140, y0 + 56);
  const bq = pub ? eb(clk / 0.25) : 1; fctx.save(); fctx.translate(x0 + W - 150, y0 + 56); fctx.scale(pub ? lerp(0.9, 1, cl(bq, 0, 1)) : 1, pub ? lerp(0.9, 1, cl(bq, 0, 1)) : 1); fctx.fillStyle = pub ? "#42b72a" : "#0866ff"; fctx.beginPath(); fctx.roundRect(-118, -32, 236, 64, 14); fctx.fill();
  fctx.fillStyle = "#fff"; fctx.font = "30px SFB"; fctx.textAlign = "center"; fctx.fillText(pub ? "✓ Publicado" : "Publicar", 0, 2); fctx.restore();
  fctx.font = "28px SFB"; fctx.fillStyle = "#0866ff"; fctx.fillText("Campañas", x0 + 40, y0 + 160); fctx.fillRect(x0 + 40, y0 + 184, 132, 5); fctx.font = "28px SFM"; fctx.fillStyle = "#65676b"; fctx.fillText("Conjuntos de anuncios", x0 + 220, y0 + 160); fctx.fillText("Anuncios", x0 + 560, y0 + 160);
  fctx.fillStyle = "#e4e6eb"; fctx.fillRect(x0, y0 + 205, W, 2); fctx.font = "23px SFM"; fctx.fillStyle = "#65676b"; [["Campaña", 120], ["Entrega", 470], ["Resultados", 640], ["Presupuesto", 830]].forEach(([s, x]) => fctx.fillText(s, x0 + x, y0 + 240));
  [["Ventas WhatsApp", 1248], ["Clientes nuevos", 836], ["Remarketing", 512]].forEach(([n, r], i) => { const y = y0 + 320 + i * 118, v = eio(cl((t - t0 - 0.66 - i * 0.08) / 0.5));
    fctx.fillStyle = "#e4e6eb"; fctx.fillRect(x0, y - 58, W, 2); fctx.fillStyle = "#0866ff"; fctx.beginPath(); fctx.roundRect(x0 + 32, y - 20, 64, 40, 20); fctx.fill(); fctx.fillStyle = "#fff"; fctx.beginPath(); fctx.arc(x0 + 76, y, 15, 0, Math.PI * 2); fctx.fill();
    fctx.fillStyle = "#1c2b33"; fctx.font = "30px SFB"; fctx.fillText(n, x0 + 120, y); fctx.fillStyle = "#42b72a"; fctx.beginPath(); fctx.arc(x0 + 478, y, 9, 0, Math.PI * 2); fctx.fill(); fctx.fillStyle = "#1c2b33"; fctx.font = "26px SFM"; fctx.fillText("Activa", x0 + 496, y);
    odometro(x0 + 640, y - 14, r * v, "32px SFB", "#1c2b33"); fctx.font = "21px SFM"; fctx.fillStyle = "#65676b"; fctx.fillText("mensajes", x0 + 640, y + 20); fctx.fillStyle = "#1c2b33"; fctx.font = "28px SFM"; fctx.fillText("$200.000/día", x0 + 830, y); });
  const cm = eio(cl((t - t0 - 0.1) / 0.45)), cx = lerp(x0 + 560, x0 + W - 170, cm), cy = lerp(y0 + 560, y0 + 70, cm), pr = pub && clk < 0.12 ? 0.85 : 1;
  if (pub && clk < 0.4) { fctx.save(); fctx.strokeStyle = "rgba(8,102,255,.6)"; fctx.lineWidth = 4; fctx.globalAlpha = 1 - clk / 0.4; fctx.beginPath(); fctx.arc(cx, cy, 20 + 90 * clk / 0.4, 0, Math.PI * 2); fctx.stroke(); fctx.restore(); }
  fctx.save(); fctx.translate(cx, cy); fctx.scale(1.5 * pr, 1.5 * pr); fctx.fillStyle = "#fff"; fctx.strokeStyle = "#000"; fctx.lineWidth = 2; fctx.beginPath(); fctx.moveTo(0, 0); fctx.lineTo(0, 34); fctx.lineTo(9, 26); fctx.lineTo(16, 40); fctx.lineTo(22, 37); fctx.lineTo(15, 23); fctx.lineTo(26, 23); fctx.closePath(); fctx.fill(); fctx.stroke(); fctx.restore();
  fctx.restore(); }
// notificación de iPhone (banner de vidrio oscuro) que cae desde arriba
function bannerIOS(y, tit, txt, q, al = 1) { if (q <= 0 || al <= 0) return; fctx.save(); fctx.globalAlpha = cl(q * 2) * al; fctx.translate(0, -180 * (1 - cl(q))); fctx.fillStyle = "rgba(44,44,48,.9)"; fctx.shadowColor = "rgba(0,0,0,.45)"; fctx.shadowBlur = 40;
  fctx.beginPath(); fctx.roundRect(50, y, 980, 172, 46); fctx.fill(); fctx.shadowColor = "transparent"; fctx.fillStyle = "#25D366"; fctx.beginPath(); fctx.roundRect(84, y + 38, 96, 96, 24); fctx.fill(); if (ok(imWa)) fctx.drawImage(imWa, 96, y + 50, 72, 72);
  fctx.textBaseline = "middle"; fctx.fillStyle = "#fff"; fctx.font = "36px SFB"; fctx.fillText(tit, 210, y + 62); fctx.font = "34px SFM"; fctx.fillStyle = "rgba(255,255,255,.88)"; fctx.fillText(txt, 210, y + 114);
  fctx.font = "27px SFM"; fctx.fillStyle = "rgba(255,255,255,.5)"; fctx.textAlign = "right"; fctx.fillText("ahora", 990, y + 62); fctx.restore(); }
// líneas de velocidad desde el centro
function lineasVel(t, al, cy = 860) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.strokeStyle = "rgba(255,255,255,.6)"; fctx.lineCap = "round";
  for (let i = 0; i < 44; i++) { const a = R(i) * Math.PI * 2, v = (t * 2.4 + R(i + 3)) % 1, r0 = 420 + 900 * v, r1 = r0 + 120 + 220 * R(i + 5); fctx.lineWidth = 2 + 4 * R(i + 7);
    fctx.beginPath(); fctx.moveTo(540 + Math.cos(a) * r0, cy + Math.sin(a) * r0); fctx.lineTo(540 + Math.cos(a) * r1, cy + Math.sin(a) * r1); fctx.stroke(); } fctx.restore(); }
// palabra gigante que golpea (escala 1,35 → 1, sacudida corta)
function golpeTxt(x, y, s, font, col, t0, t, o = {}) { const v = t - t0; if (v < 0) return; const q = eo(v / 0.16), sh = v < 0.22 ? (o.sh ?? 10) * Math.sin(v * 90) * (1 - v / 0.22) : 0, sal = o.t1 !== undefined ? cl((t - o.t1) / 0.15) : 0; if (sal >= 1) return;
  fctx.save(); fctx.globalAlpha = cl(q * 2) * (1 - sal) * (o.al ?? 1); fctx.translate(x + sh, y); fctx.font = font; if (o.ls) fctx.letterSpacing = o.ls + "px";
  const fit = Math.min(1, (o.maxW ?? 980) / (fctx.measureText(s).width * (1 + (o.crece || 0))));   // nunca más ancho que la pantalla (lección v3: «NOSOTROS» cortado)
  const k = fit * lerp(o.s0 ?? 1.35, 1, q) * (1 + (o.crece || 0) * cl(v / 2)); fctx.scale(k, k); fctx.fillStyle = col; fctx.textAlign = "center"; fctx.textBaseline = "middle"; if (o.glow) { fctx.shadowColor = o.glow; fctx.shadowBlur = o.gb || 40; } if (o.sombra) { fctx.shadowColor = "rgba(0,0,0,.5)"; fctx.shadowBlur = 30; fctx.shadowOffsetY = 10; } fctx.fillText(s, 0, 0); fctx.restore(); }

// ================= v5 · más código: mosaico de burbujas, hiperespacio, túnel 3D, odómetro =================
// mosaico (receta 6 del catálogo): el número lo forman burbujas de chat que llegan desde la profundidad y se reacomodan
const DIG = {"3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"], "4": ["10010", "10010", "10010", "11111", "00010", "00010", "00010"],
             "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"], "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"]};
const celdas = num => { const o = []; [...num].forEach((d, k) => DIG[d].forEach((fila, r) => [...fila].forEach((c, col) => { if (c === "1") o.push([k * 6 + col, r]); }))); return o; };
function burbujita(x, y, s, col, al, rot = 0) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.translate(x, y); fctx.rotate(rot); fctx.scale(s, s); fctx.fillStyle = col;
  fctx.beginPath(); fctx.roundRect(-34, -26, 68, 50, 16); fctx.fill(); fctx.beginPath(); fctx.moveTo(-18, 22); fctx.lineTo(-26, 38); fctx.lineTo(-4, 22); fctx.fill();
  fctx.fillStyle = col === "#ffffff" ? "rgba(10,10,26,.35)" : "rgba(255,255,255,.55)"; for (let k = 0; k < 3; k++) { fctx.beginPath(); fctx.arc(-14 + k * 14, -1, 4.5, 0, Math.PI * 2); fctx.fill(); } fctx.restore(); }
function mosaico(t, E, cambios, cx = 540, cy = 760, c = 84) {   // cambios: [[t, "30", color], …]
  const est = cambios.map(([t0, num, col]) => ({t0, cel: celdas(num), col})), N_ = Math.max(...est.map(e => e.cel.length)), pos = (e, i) => { const q = e.cel[i % e.cel.length]; return [cx + (q[0] - 5) * c, cy + (q[1] - 3) * c]; };
  for (let i = 0; i < N_; i++) { const ent = eo((t - E.a - 0.04 - (i % 17) * 0.018) / 0.4); if (ent <= 0) continue; let [x, y] = pos(est[0], i), col = est[0].col, extra = i >= est[0].cel.length;
    for (let k = 1; k < est.length; k++) { const m = eio((t - est[k].t0 - (i % 9) * 0.012) / 0.28); if (m <= 0) continue; const [x2, y2] = pos(est[k], i); x = lerp(x, x2, m); y = lerp(y, y2, m) - 60 * Math.sin(Math.PI * m); if (m > 0.5) { col = est[k].col; extra = i >= est[k].cel.length; } }
    const z = lerp(3.2, 1, ent), dx = (x - 540) * z + 540, dy = (y - 960) * z + 960; fctx.save(); if (ent < 0.98) fctx.filter = `blur(${(10 * (1 - ent)).toFixed(1)}px)`;
    burbujita(dx, dy + 4 * Math.sin(t * 5 + i), z * 1.1, col, cl(ent * 2) * (extra ? 0.25 : 1), 0.08 * Math.sin(t * 2 + i)); fctx.restore(); } }
// hiperespacio (receta 8): estelas que aceleran desde su cara; neural y cosmos para que se vean sobre la pared blanca
function hiperespacio(t, u, al, cx = 540, cy = 760) { if (al <= 0) return; fctx.save(); const ac = 1 + 3 * cl(u / 1.1); fctx.lineCap = "round";
  for (let i = 0; i < 90; i++) { const a = R(i) * Math.PI * 2, v = (t * 1.3 * ac + R(i + 3)) % 1, r0 = 260 + 1300 * v * v, L = (60 + 520 * v) * (0.5 + 0.5 * ac);
    fctx.globalAlpha = al * (0.25 + 0.75 * v); fctx.strokeStyle = i % 3 ? "rgba(10,10,26,.55)" : "#00E5CB"; fctx.lineWidth = 1.5 + 5 * v; fctx.beginPath(); fctx.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0 * 1.2); fctx.lineTo(cx + Math.cos(a) * (r0 + L), cy + Math.sin(a) * (r0 + L) * 1.2); fctx.stroke(); }
  fctx.restore(); }
// odómetro (receta 17): la última cifra rueda en vez de saltar
function odometro(x, y, val, font, col, align = "left") { const n = Math.floor(val), fr = val - n, sA = miles(n), sB = miles(n + 1); fctx.save(); fctx.font = font; fctx.fillStyle = col; fctx.textBaseline = "middle"; fctx.textAlign = "left";
  const w = fctx.measureText(sA).width, x0 = align === "left" ? x : x - w, cab = sA.slice(0, -1), wc = fctx.measureText(cab).width, h = parseInt(font) * 1.1; fctx.fillText(cab, x0, y);
  fctx.beginPath(); fctx.rect(x0 + wc - 2, y - h / 2, w - wc + 6, h); fctx.clip(); fctx.fillText(sA.slice(-1), x0 + wc, y - fr * h); fctx.fillText(sB.slice(-1), x0 + wc, y + (1 - fr) * h); fctx.restore(); }
// túnel 3D (receta 1): la cámara vuela por un pasillo de tarjetas con los videos de la semana
function tunelSemana(t, u, D, al) { const SEM = [["sem_1", "LUN", "Seguimiento"], ["sem_2", "MAR", "Edición con IA"], ["sem_3", "MIÉ", "Secretaria IA"], ["sem_4", "JUE", "Fintech 700"], ["sem_2", "VIE", "Mensajes"], ["sem_1", "SÁB", "Agentes"], ["sem_3", "DOM", "Iteria"], ["sem_4", "HOY", "Este video"]];
  const cam = 3150 * (0.65 * eio(cl(u / D)) + 0.35 * cl(u / D)); fctx.save(); fctx.globalAlpha = al;
  fctx.strokeStyle = "rgba(0,229,203,.18)"; fctx.lineWidth = 2; for (let k = 0; k < 14; k++) { const z = ((k * 260 - cam) % 3640 + 3640) % 3640 + 80, s = 700 / z; fctx.globalAlpha = al * cl(1 - z / 3000); fctx.strokeRect(540 - 760 * s, 900 - 1100 * s, 1520 * s, 2200 * s); }
  fctx.globalAlpha = al; SEM.map((c, i) => ({c, i, z: 600 + i * 420 - cam})).filter(o => o.z > 70).sort((a, b) => b.z - a.z).forEach(({c: [im, d, ti], i, z}) => { const s = 700 / z, lado = i % 2 ? 1 : -1, X = 540 + lado * 430 * s, Y = 920 + (R(i) - 0.5) * 220 * s, el = $("#fi_" + im);
    fctx.save(); fctx.globalAlpha = al * cl((3200 - z) / 900) * cl((z - 70) / 160); if (z > 1700) fctx.filter = `blur(${((z - 1700) / 220).toFixed(1)}px)`; fctx.translate(X, Y); fctx.scale(s, s); fctx.transform(1, lado * 0.08, 0, 1, 0, 0);
    const W = 600, H = 800; fctx.shadowColor = "rgba(0,0,0,.5)"; fctx.shadowBlur = 50; fctx.fillStyle = "#fff"; fctx.beginPath(); fctx.roundRect(-W / 2, -H / 2, W, H, 34); fctx.fill(); fctx.shadowColor = "transparent";
    fctx.save(); fctx.beginPath(); fctx.roundRect(-W / 2 + 16, -H / 2 + 16, W - 32, H - 160, 24); fctx.clip(); if (el && el.complete) fctx.drawImage(el, -W / 2 + 16, -H / 2 + 16, W - 32, (W - 32) * 1.3); fctx.restore();
    fctx.fillStyle = "#0A0A1A"; fctx.font = "46px MB"; fctx.textBaseline = "middle"; fctx.fillText(d, -W / 2 + 36, H / 2 - 86); fctx.font = "34px SFB"; fctx.fillStyle = "rgba(10,10,26,.65)"; fctx.fillText(ti.toUpperCase(), -W / 2 + 175, H / 2 - 86);
    fctx.fillStyle = "#00E5CB"; fctx.fillRect(-W / 2 + 36, H / 2 - 42, W - 72, 7); fctx.restore(); });
  fctx.restore(); }

// ================= VIDEO 1 v3 · «seguimiento de clientes» (estándar v5) =================
// sello de goma rojo que golpea (NO CERRÓ)
function sello(x, y, txt, t0, t, col = "#FF2B3A", rot = -0.14, fs = 70) { const v = t - t0; if (v < 0) return; const q = eo(v / 0.13);
  fctx.save(); fctx.translate(x, y); fctx.rotate(rot); const k = lerp(1.9, 1, q); fctx.scale(k, k); fctx.globalAlpha = cl(q * 2) * 0.93;
  fctx.font = `${fs}px MB`; fctx.letterSpacing = "-1px"; const w = fctx.measureText(txt).width + fs * 0.9, h = fs * 1.55;
  fctx.strokeStyle = col; fctx.lineWidth = 10; fctx.beginPath(); fctx.roundRect(-w / 2, -h / 2, w, h, 20); fctx.stroke();
  fctx.fillStyle = col; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText(txt, 0, 5); fctx.restore(); }
// gráfica de ventas que sube y en tc se desploma en rojo
function graficaCae(t, t0, tc, x = 100, y = 640, w = 880, h = 620) {
  const V = [0.12, 0.3, 0.24, 0.46, 0.4, 0.62, 0.56, 0.8], sube = eio(cl((t - t0) / 0.75)), cae = eio(cl((t - tc) / 0.28)), rojo = t >= tc;
  fctx.save(); fctx.strokeStyle = "rgba(255,255,255,.08)"; fctx.lineWidth = 2; for (let k = 0; k <= 4; k++) { fctx.beginPath(); fctx.moveTo(x, y + h * k / 4); fctx.lineTo(x + w, y + h * k / 4); fctx.stroke(); }
  const pts = V.map((v, i) => [x + w * i / V.length, y + h * (1 - v)]); if (cae > 0) pts.push([x + w, lerp(y + h * 0.2, y + h * 1.08, cae)]);
  const n = 1 + sube * (V.length - 1) + (cae > 0 ? 1 : 0), col = rojo ? "#FF2B3A" : "#00E5CB";
  const g = fctx.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, rojo ? "rgba(255,43,58,.35)" : "rgba(0,229,203,.3)"); g.addColorStop(1, "rgba(0,0,0,0)");
  const camino = () => { fctx.beginPath(); const m = Math.min(pts.length, Math.ceil(n)); let ex = x, ey = y + h; for (let i = 0; i < m; i++) { let [px, py] = pts[i]; if (i === m - 1 && n % 1 > 0 && i > 0) { const [ax, ay] = pts[i - 1]; px = lerp(ax, px, n % 1); py = lerp(ay, py, n % 1); } i ? fctx.lineTo(px, py) : fctx.moveTo(px, py); ex = px; ey = py; } return [ex, ey]; };
  fctx.save(); const [ex] = camino(); fctx.lineTo(ex, y + h); fctx.lineTo(x, y + h); fctx.closePath(); fctx.fillStyle = g; fctx.fill(); fctx.restore();
  camino(); fctx.lineWidth = 13; fctx.lineJoin = fctx.lineCap = "round"; fctx.strokeStyle = col; fctx.shadowColor = col; fctx.shadowBlur = 34; fctx.stroke();
  if (cae > 0.05) { const [px, py] = pts[pts.length - 1]; fctx.fillStyle = "#FF2B3A"; fctx.beginPath(); fctx.arc(px, py, 18, 0, Math.PI * 2); fctx.fill(); }
  fctx.restore(); }
// notificación de iPhone con el ícono REAL de la app (Gmail, WhatsApp, Messenger)
function bannerApp(y, ico, fondo, tit, txt, q, al = 1) { if (q <= 0 || al <= 0) return; fctx.save(); fctx.globalAlpha = cl(q * 2) * al; fctx.translate(0, -200 * (1 - cl(q)));
  fctx.fillStyle = "rgba(40,40,46,.92)"; fctx.shadowColor = "rgba(0,0,0,.45)"; fctx.shadowBlur = 40; fctx.beginPath(); fctx.roundRect(50, y, 980, 172, 46); fctx.fill(); fctx.shadowColor = "transparent";
  fctx.fillStyle = fondo; fctx.beginPath(); fctx.roundRect(84, y + 38, 96, 96, 24); fctx.fill(); if (ok(ico)) { const w = 70, h = w * ico.naturalHeight / ico.naturalWidth; fctx.drawImage(ico, 132 - w / 2, y + 86 - h / 2, w, h); }
  fctx.textBaseline = "middle"; fctx.fillStyle = "#fff"; fctx.font = "36px SFB"; fctx.fillText(tit, 210, y + 62); fctx.font = "34px SFM"; fctx.fillStyle = "rgba(255,255,255,.88)"; fctx.fillText(txt, 210, y + 114);
  fctx.font = "27px SFM"; fctx.fillStyle = "rgba(255,255,255,.5)"; fctx.textAlign = "right"; fctx.fillText("ahora", 990, y + 62); fctx.restore(); }
// logo con borde de vidrio (para las filas de canales)
function logoCaja(im, x, y, s, al = 1, fondo = "#fff") { if (!ok(im) || al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.translate(x, y); fctx.shadowColor = "rgba(0,0,0,.4)"; fctx.shadowBlur = 30; fctx.shadowOffsetY = 12;
  fctx.fillStyle = fondo; fctx.beginPath(); fctx.roundRect(-s / 2, -s / 2, s, s, s * 0.24); fctx.fill(); fctx.shadowColor = "transparent"; const w = s * 0.66, h = w * im.naturalHeight / im.naturalWidth; fctx.drawImage(im, -w / 2, -h / 2, w, h); fctx.restore(); }
// tarjeta de canal: Gmail (bandeja con el correo de seguimiento), WhatsApp (chat) o Messenger (Facebook)
function tarjetaCanal(tipo, cx, cy, k, al, t, t0) { if (al <= 0) return; const W = 940, H = 560, v = t - t0; fctx.save(); fctx.globalAlpha = al; fctx.translate(cx, cy); fctx.scale(k, k);
  const osc = tipo === "wa"; fctx.shadowColor = "rgba(0,0,0,.5)"; fctx.shadowBlur = 60; fctx.shadowOffsetY = 24; fctx.fillStyle = osc ? "#0b141a" : "#ffffff"; fctx.beginPath(); fctx.roundRect(-W / 2, -H / 2, W, H, 44); fctx.fill(); fctx.shadowColor = "transparent";
  const L = {gmail: lgGmail, wa: imWa, fb: lgFb}[tipo], tit = {gmail: "Recibidos", wa: "Laura · cliente", fb: "Carlos · Messenger"}[tipo];
  fctx.fillStyle = osc ? "#202c33" : "#f2f4f7"; fctx.beginPath(); fctx.roundRect(-W / 2, -H / 2, W, 130, [44, 44, 0, 0]); fctx.fill();
  if (ok(L)) { const w = tipo === "gmail" ? 92 : 80, h = w * L.naturalHeight / L.naturalWidth; fctx.drawImage(L, -W / 2 + 40, -H / 2 + 65 - h / 2, w, h); }
  fctx.textBaseline = "middle"; fctx.fillStyle = osc ? "#e9edef" : "#1f1f1f"; fctx.font = "40px SFB"; fctx.fillText(tit, -W / 2 + 160, -H / 2 + 65);
  if (tipo === "gmail") {
    const asunto = "Seguimiento: ¿revisaste la propuesta?", n = Math.floor(cl((v - 0.15) / 0.55) * asunto.length);
    fctx.fillStyle = "#c2e7ff"; fctx.beginPath(); fctx.roundRect(-W / 2 + 30, -H / 2 + 160, W - 60, 190, 26); fctx.fill();
    fctx.fillStyle = "#7B5EA7"; fctx.beginPath(); fctx.arc(-W / 2 + 100, -H / 2 + 255, 46, 0, Math.PI * 2); fctx.fill(); fctx.fillStyle = "#fff"; fctx.font = "40px SFB"; fctx.textAlign = "center"; fctx.fillText("IA", -W / 2 + 100, -H / 2 + 257); fctx.textAlign = "left";
    fctx.fillStyle = "#1f1f1f"; fctx.font = "36px SFB"; fctx.fillText("Agente Iteria", -W / 2 + 170, -H / 2 + 215); fctx.font = "34px SFB"; fctx.fillText(asunto.slice(0, n) + (n < asunto.length && (t * 3) % 1 < 0.5 ? "|" : ""), -W / 2 + 170, -H / 2 + 265);
    fctx.font = "30px SFM"; fctx.fillStyle = "#5f6368"; fctx.fillText("Hola Laura, te escribo para saber si…", -W / 2 + 170, -H / 2 + 312);
    [["Andrés Ruiz", "Re: cotización enviada"], ["Marcela P.", "Agenda: llamada martes 10 a. m."]].forEach(([a, b], i) => { const y = -H / 2 + 400 + i * 80; fctx.fillStyle = "#1f1f1f"; fctx.font = "32px SFB"; fctx.fillText(a, -W / 2 + 60, y); fctx.font = "30px SFM"; fctx.fillStyle = "#5f6368"; fctx.fillText(b, -W / 2 + 330, y); });
    const pe = eb((v - 0.75) / 0.3); if (pe > 0) { fctx.save(); fctx.translate(W / 2 - 150, -H / 2 + 65); fctx.scale(cl(pe, 0, 1.12), cl(pe, 0, 1.12)); fctx.fillStyle = "#0b57d0"; fctx.beginPath(); fctx.roundRect(-110, -34, 220, 68, 34); fctx.fill(); fctx.fillStyle = "#fff"; fctx.font = "32px SFB"; fctx.textAlign = "center"; fctx.fillText("Enviado ✓", 0, 2); fctx.restore(); }
  } else {
    const yo = tipo === "wa" ? "Hola Laura, ¿te ayudo con la cotización?" : "Carlos, ¿agendamos la llamada mañana?", resp = tipo === "wa" ? "¡Sí! Justo lo estaba pensando" : "Perfecto, a las 10 a. m.";
    const b1 = eb((v - 0.08) / 0.3), b2 = eb((v - 0.42) / 0.3);
    const burb = (txt, der, y, q, colF, colT) => { if (q <= 0) return; fctx.save(); fctx.font = "38px SFM"; const w = Math.min(760, fctx.measureText(txt).width + 70), h = 96, x = der ? W / 2 - 40 - w : -W / 2 + 40;
      fctx.translate(x + (der ? w : 0), y); fctx.scale(cl(q, 0, 1.08), cl(q, 0, 1.08)); fctx.translate(-(x + (der ? w : 0)), -y); fctx.globalAlpha *= cl(q * 2);
      fctx.fillStyle = colF; fctx.beginPath(); fctx.roundRect(x, y - h / 2, w, h, 34); fctx.fill(); fctx.fillStyle = colT; fctx.textBaseline = "middle"; fctx.fillText(txt, x + 35, y + 2); fctx.restore(); };
    if (osc) burb(yo, true, -H / 2 + 230, b1, "#005c4b", "#e9edef"); else burb(yo, true, -H / 2 + 230, b1, "#0084FF", "#fff");
    if (osc) burb(resp, false, -H / 2 + 360, b2, "#202c33", "#e9edef"); else burb(resp, false, -H / 2 + 360, b2, "#e4e6eb", "#050505");
    if (b1 > 0) { fctx.font = "28px SFM"; fctx.fillStyle = osc ? "#53bdeb" : "#65676b"; fctx.textAlign = "right"; fctx.fillText(osc ? "10:32 ✓✓" : "Visto", W / 2 - 50, -H / 2 + 300); fctx.textAlign = "left"; }
  }
  fctx.restore(); }
// orden 1ª · 2ª · 3ª que pasa como carrusel; a cada una le cae el sello
function ordinal(t, tk, k, txt, y = 1120) { const v = t - tk[k]; if (v < 0) return; const sig = k + 1 < tk.length ? t - tk[k + 1] : -1, sal = eio(cl(sig / 0.2)), ent = eo(v / 0.16);
  if (sal >= 1) return; fctx.save(); fctx.globalAlpha = cl(ent * 2) * (1 - sal); const bl = 16 * (1 - ent) + 22 * sal; if (bl > 0.3) fctx.filter = `blur(${bl.toFixed(1)}px)`;
  fctx.translate(540 - 900 * sal, y); const s = lerp(1.5, 1, ent) * (1 - 0.3 * sal); fctx.scale(s, s); fctx.font = "430px MB"; fctx.letterSpacing = "-20px"; fctx.fillStyle = "#fff"; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText(txt, 0, 0); fctx.restore();
  if (sal <= 0) sello(560, y + 210, "NO CERRÓ", tk[k] + 0.2, t, "#FF2B3A", -0.12 + 0.08 * k, 66); }

// ================= VIDEO 2 · SEO → AEO/GEO =================
// página de resultados de Google (código): los resultados se pelean por el #1 y «Tu negocio» sube al primer puesto
const SERP = [["laBrasa.com.co", "Restaurante La Brasa · Neiva", "Carnes a la brasa y comida típica opita…"], ["guiarestaurantes.co", "Top 10 restaurantes en Neiva 2026", "Los mejores lugares para comer en Neiva, Huila…"],
              ["fogonopita.com", "El Fogón Opita", "Asado huilense, tamales y más desde 1998…"], ["tunegocio.co", "Tu negocio · Restaurante", "Reserva tu mesa hoy · ★★★★★ 4,9"], ["saboresdelhuila.co", "Sabores del Huila", "Cocina regional con sabor de casa…"]];
function googleSERP(t, t0, tPelea, tArriba, al = 1) { if (al <= 0) return; const v = t - t0, q = "mejor restaurante en Neiva", n = Math.floor(cl((v - 0.1) / 0.6) * q.length);
  fctx.save(); fctx.globalAlpha = al; fctx.fillStyle = "#ffffff"; fctx.fillRect(0, 0, 1080, 1920);
  if (ok(lgGoogle)) fctx.drawImage(lgGoogle, 60, 488, 84, 84); fctx.strokeStyle = "#dfe1e5"; fctx.lineWidth = 3; fctx.fillStyle = "#fff"; fctx.shadowColor = "rgba(32,33,36,.18)"; fctx.shadowBlur = 16; fctx.beginPath(); fctx.roundRect(170, 478, 860, 104, 52); fctx.fill(); fctx.shadowColor = "transparent"; fctx.stroke();
  fctx.fillStyle = "#202124"; fctx.font = "40px SFM"; fctx.textBaseline = "middle"; fctx.fillText(q.slice(0, n) + (n < q.length && (t * 3) % 1 < 0.5 ? "|" : ""), 220, 532);
  fctx.font = "30px SFM"; ["Todo", "Imágenes", "Maps", "Noticias", "Videos"].forEach((s, i) => { fctx.fillStyle = i ? "#5f6368" : "#1a73e8"; fctx.fillText(s, 70 + i * 190, 640); }); fctx.fillStyle = "#1a73e8"; fctx.fillRect(66, 668, 76, 5); fctx.fillStyle = "#ebebeb"; fctx.fillRect(0, 674, 1080, 2);
  // orden de los puestos: la pelea (cambios cada 0,42 s) y «Tu negocio» que sube al 1
  const OR = [[0, 1, 2, 3, 4], [1, 0, 2, 3, 4], [1, 2, 0, 3, 4], [2, 1, 0, 3, 4], [2, 1, 3, 0, 4], [3, 2, 1, 0, 4]], kf = [t0 - 9, tPelea, tPelea + 0.42, tPelea + 0.84, tPelea + 1.26, tArriba];
  const slot = r => { let s = OR[0].indexOf(r); for (let k = 1; k < kf.length; k++) { const m = eio(cl((t - kf[k]) / 0.3)); if (m > 0) s = lerp(s, OR[k].indexOf(r), m); } return s; };
  SERP.forEach(([url, tit, sn], r) => { const s = slot(r), y = 720 + s * 205, ap = eo((v - 0.5 - r * 0.07) / 0.3); if (ap <= 0) return; const tuyo = r === 3, top = tuyo && t > tArriba;
    fctx.save(); fctx.globalAlpha = al * ap; fctx.translate(0, 30 * (1 - ap)); if (t > tPelea && t < tArriba + 0.3 && !tuyo) fctx.translate(4 * Math.sin(t * 40 + r), 0);
    if (top) { fctx.fillStyle = "rgba(0,229,203,.12)"; fctx.strokeStyle = "#00E5CB"; fctx.lineWidth = 4; fctx.beginPath(); fctx.roundRect(40, y - 18, 1000, 186, 26); fctx.fill(); fctx.stroke(); }
    fctx.fillStyle = "#f1f3f4"; fctx.beginPath(); fctx.arc(92, y + 22, 26, 0, Math.PI * 2); fctx.fill(); fctx.fillStyle = "#5f6368"; fctx.font = "26px SFB"; fctx.textAlign = "center"; fctx.fillText(tit[0], 92, y + 24); fctx.textAlign = "left";
    fctx.fillStyle = "#202124"; fctx.font = "26px SFM"; fctx.fillText(url, 132, y + 12); fctx.fillStyle = "#4d5156"; fctx.font = "22px SFM"; fctx.fillText("https://" + url, 132, y + 44);
    fctx.fillStyle = "#1a0dab"; fctx.font = "40px SFM"; fctx.fillText(tit, 60, y + 98); fctx.fillStyle = "#4d5156"; fctx.font = "28px SFM"; fctx.fillText(sn, 60, y + 146); fctx.restore(); });
  fctx.restore(); }
// foros: publicaciones que caen en cascada con votos que suben; estrellas en «lo mejor de lo mejor»
function foros(t, t0, tq, al = 1) { if (al <= 0) return; const P = [["r/Neiva", "¿Cuál es el mejor restaurante de la ciudad?", 128], ["Foro Huila", "Recomienden peluquería buena y barata", 87], ["r/Colombia", "Top sitios para comer en el Huila (lista)", 342], ["Foro Opita", "¿Dónde comer el mejor asado?", 61]];
  fctx.save(); fctx.globalAlpha = al; const g = fctx.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, "#f6f7f8"); g.addColorStop(1, "#e4e7eb"); fctx.fillStyle = g; fctx.fillRect(0, 0, 1080, 1920);
  P.forEach(([sub, tit, votos], i) => { const ti = t0 + 0.05 + i * 0.32, q = eb((t - ti) / 0.4); if (q <= 0.001) return; const y = 520 + i * 250, rot = (i % 2 ? 1 : -1) * 0.02 * (1 - cl(q));
    fctx.save(); fctx.translate(540, y); fctx.rotate(rot); fctx.scale(cl(q, 0, 1.06), cl(q, 0, 1.06)); fctx.globalAlpha = al * cl(q * 2); fctx.fillStyle = "#fff"; fctx.shadowColor = "rgba(0,0,0,.12)"; fctx.shadowBlur = 24; fctx.shadowOffsetY = 8;
    fctx.beginPath(); fctx.roundRect(-470, -95, 940, 200, 26); fctx.fill(); fctx.shadowColor = "transparent"; fctx.fillStyle = "#7B5EA7"; fctx.beginPath(); fctx.arc(-410, -45, 26, 0, Math.PI * 2); fctx.fill();
    fctx.fillStyle = "#1c1c1c"; fctx.font = "28px SFB"; fctx.textBaseline = "middle"; fctx.fillText(sub, -370, -45); fctx.fillStyle = "#787c7e"; fctx.font = "24px SFM"; fctx.fillText("· hace " + (2 + i * 3) + " h", -370 + fctx.measureText(sub).width + 14, -45);
    fctx.fillStyle = "#1c1c1c"; fctx.font = "36px SFB"; fctx.fillText(tit, -430, 12); const vv = Math.round(votos * (1 + 2 * eio(cl((tq - ti) / 2))));
    fctx.fillStyle = "#FF2B3A"; fctx.font = "30px SFB"; fctx.fillText("▲ " + miles(vv), -430, 68); fctx.fillStyle = "#787c7e"; fctx.font = "26px SFM"; fctx.fillText("💬".length > 1 ? (12 + i * 9) + " comentarios" : "", -270, 68); fctx.restore(); });
  fctx.restore(); }
// estrellas que golpean (lo mejor de lo mejor)
function estrellas(cx, cy, t0, t, n = 5, s = 70, col = "#FFC83D") { const v = t - t0; if (v < 0) return; for (let i = 0; i < n; i++) { const q = eb((v - i * 0.06) / 0.3); if (q <= 0.001) continue; const x = cx + (i - (n - 1) / 2) * s * 1.15;
    fctx.save(); fctx.translate(x, cy); fctx.rotate((1 - cl(q)) * 0.6); fctx.scale(cl(q, 0, 1.2), cl(q, 0, 1.2)); fctx.fillStyle = col; fctx.shadowColor = "rgba(255,200,61,.6)"; fctx.shadowBlur = 20; fctx.beginPath();
    for (let k = 0; k < 10; k++) { const r = k % 2 ? s * 0.22 : s * 0.5, a = -Math.PI / 2 + k * Math.PI / 5; k ? fctx.lineTo(Math.cos(a) * r, Math.sin(a) * r) : fctx.moveTo(Math.cos(a) * r, Math.sin(a) * r); } fctx.closePath(); fctx.fill(); fctx.restore(); } }
// app de ChatGPT dentro del iPhone 3D (st.app): pregunta tecleada con el teclado iOS (st.teclado) y respuesta que se escribe sola
function appChatGPT(preg, tEnvio, tResp, resp) { return (g, X, Y, SW, SH, st) => { const t = st.t; g.fillStyle = "#212121"; g.fillRect(X, Y, SW, SH); barraIOS(g, X, Y, SW, "#fff");
  g.fillStyle = "#ececec"; g.font = "36px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("ChatGPT", X + SW / 2, Y + 150); g.textAlign = "left"; if (ok(lgOpenAI)) g.drawImage(lgOpenAI, X + SW / 2 - 130, Y + 128, 44, 44);
  g.fillStyle = "#2f2f2f"; g.fillRect(X, Y + 196, SW, 2);
  const kb = st.teclado ? 600 : 0, inY = Y + SH - kb - 130; let y = Y + 260;
  if (t >= tEnvio) { const q = eb((t - tEnvio) / 0.3); g.save(); g.globalAlpha = cl(q * 2); g.font = "33px SFM"; const L = lineasEn(g, preg, SW - 220, "33px SFM"), w = Math.max(...L.map(l => g.measureText(l).width)) + 56, h = L.length * 44 + 40;
    g.fillStyle = "#303030"; g.beginPath(); g.roundRect(X + SW - 30 - w, y, w, h, 34); g.fill(); g.fillStyle = "#ececec"; L.forEach((l, i) => g.fillText(l, X + SW - 30 - w + 28, y + 42 + i * 44)); g.restore(); y += h + 40; }
  if (t >= tResp) { const total = resp.join(" ").length, nc = Math.floor(cl((t - tResp) / 0.4) * total); let usados = 0; g.font = "32px SFM";
    if (ok(lgOpenAI)) g.drawImage(lgOpenAI, X + 30, y - 6, 40, 40);
    resp.forEach((ln, i) => { const resto = nc - usados; usados += ln.length + 1; if (resto <= 0) return; const tx_ = ln.slice(0, resto), dest = ln.startsWith("1.");
      if (dest && resto >= ln.length) { g.fillStyle = "rgba(0,229,203,.14)"; g.beginPath(); g.roundRect(X + 82, y + i * 60 - 30, SW - 120, 56, 14); g.fill(); }
      g.fillStyle = dest ? "#ffffff" : "#d0d0d0"; g.font = dest ? "34px SFB" : "32px SFM"; g.fillText(tx_, X + 96, y + i * 60); }); }
  g.fillStyle = "#2f2f2f"; g.beginPath(); g.roundRect(X + 24, inY, SW - 48, 100, 50); g.fill(); g.font = "31px SFM"; const ent = st.tecleo || ""; let vis_ = ent || "Pregunta lo que quieras"; while (g.measureText(vis_).width > SW - 210 && vis_.length > 1) vis_ = vis_.slice(1);
  g.fillStyle = ent ? "#ececec" : "#8e8e8e"; g.fillText(vis_, X + 64, inY + 52); if (st.teclado && (t * 3) % 1 < 0.5) { g.fillStyle = "#ececec"; g.fillRect(X + 66 + (ent ? g.measureText(vis_).width : 0), inY + 30, 3, 44); }
  g.fillStyle = ent ? "#ececec" : "#676767"; g.beginPath(); g.arc(X + SW - 80, inY + 50, 34, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#212121"; g.lineWidth = 6; g.lineCap = "round"; g.beginPath(); g.moveTo(X + SW - 80, inY + 66); g.lineTo(X + SW - 80, inY + 34); g.moveTo(X + SW - 94, inY + 48); g.lineTo(X + SW - 80, inY + 34); g.lineTo(X + SW - 66, inY + 48); g.stroke(); }; }
// mapa de Colombia (contorno aproximado lon/lat) con pines que caen y saltan
const COL = [[-77.9, 7.2], [-77.3, 8.4], [-76.7, 8.6], [-75.6, 9.4], [-75.5, 10.5], [-74.8, 11.0], [-74.2, 11.2], [-73.1, 11.3], [-72.2, 11.9], [-71.6, 12.4], [-71.2, 12.1], [-71.3, 11.6], [-72.3, 11.0], [-72.8, 9.6], [-72.5, 8.4], [-72.2, 7.4], [-71.1, 7.0],
  [-70.1, 6.9], [-69.3, 6.1], [-67.9, 6.2], [-67.5, 5.6], [-67.8, 4.6], [-67.4, 3.6], [-67.8, 2.8], [-67.2, 1.8], [-67.1, 1.1], [-69.0, 1.0], [-69.8, 1.1], [-69.4, 0.2], [-70.1, -0.1], [-69.6, -1.3], [-69.9, -4.2], [-70.4, -3.8], [-70.7, -3.3], [-70.0, -2.6], [-70.9, -2.2],
  [-72.4, -2.4], [-73.6, -1.2], [-74.8, -0.3], [-75.3, -0.1], [-76.3, 0.4], [-77.4, 0.8], [-78.4, 1.4], [-78.9, 1.8], [-78.6, 2.6], [-77.9, 2.8], [-77.4, 3.9], [-77.3, 4.7], [-77.5, 5.6], [-77.3, 6.3], [-77.9, 7.2]];
const CIUD = {neiva: [-75.28, 2.93, "NEIVA · HUILA"], bogota: [-74.07, 4.71, "BOGOTÁ"]};
function mapaCol(t, cam, al = 1) { if (al <= 0) return; const K = 74, cx0 = 540, cy0 = 900, pr = (lo, la) => [cx0 + (lo + 73.0) * K, cy0 - (la - 4.0) * K];
  fctx.save(); fctx.globalAlpha = al; fctx.translate(540, 900); fctx.scale(cam.z, cam.z); fctx.translate(-cam.x, -cam.y);
  fctx.beginPath(); COL.forEach(([lo, la], i) => { const [x, y] = pr(lo, la); i ? fctx.lineTo(x, y) : fctx.moveTo(x, y); }); fctx.closePath();
  fctx.save(); fctx.fillStyle = "rgba(0,229,203,.06)"; fctx.fill(); fctx.clip(); fctx.fillStyle = "rgba(255,255,255,.32)"; for (let y = 200; y < 1700; y += 22) for (let x = 120; x < 1000; x += 22) { fctx.beginPath(); fctx.arc(x + (y % 44 ? 11 : 0), y, 3, 0, Math.PI * 2); fctx.fill(); } fctx.restore();
  fctx.shadowColor = "#00E5CB"; fctx.shadowBlur = 24 / cam.z; fctx.strokeStyle = "#00E5CB"; fctx.lineWidth = 4 / cam.z; fctx.stroke(); fctx.restore(); return pr; }
function pinMapa(x, y, t0, t, col = "#00E5CB", s = 1, al = 1) { const v = t - t0; if (v < 0 || al <= 0) return; const yb = lerp(y - 420, y, eb(cl(v / 0.45)));
  fctx.save(); fctx.globalAlpha = al; fctx.translate(x, yb); fctx.scale(s, s); fctx.fillStyle = col; fctx.shadowColor = col; fctx.shadowBlur = 30; fctx.beginPath(); fctx.arc(0, -64, 46, Math.PI * 0.82, Math.PI * 2.18); fctx.lineTo(0, 0); fctx.closePath(); fctx.fill();
  fctx.shadowColor = "transparent"; fctx.fillStyle = "#0A0A1A"; fctx.beginPath(); fctx.arc(0, -66, 18, 0, Math.PI * 2); fctx.fill(); fctx.restore(); if (v > 0.45) anillos(x, y, v - 0.45, col, 200 * s); }
// burbujas de preguntas que flotan alrededor y un «ta» por palabra
function lluviaPreguntas(t, t0, tas, al = 1) { if (al <= 0) return; const Q = ["¿El mejor restaurante de…?", "¿Dónde queda la mejor…?", "Recomiéndame un sitio en…", "¿Cuál es el mejor…?", "¿Qué tal es…?", "¿Dónde comer en…?"];
  Q.forEach((s, i) => { const v = t - t0 - i * 0.22; if (v < 0) return; const lado = i % 2 ? 1 : -1, x = lado < 0 ? 215 : 865, y = 1750 - 300 * v - 60 * R(i + 3); if (y < 260 || (y > 960 && y < 1300)) return;   // por los bordes y nunca sobre el subtítulo
    sticker(x, y, s, t0 + i * 0.22, t, i % 3 ? "#ffffff" : "#00E5CB", "#0A0A1A", lado * (6 + 4 * R(i)), 0, 28); });
  tas.forEach((ta, k) => { const q = eb((t - ta + 0.02) / 0.25); if (q <= 0.001) return; const x = 220 + (k % 4) * 210 + 30 * R(k), y = 560 + Math.floor(k / 4) * 170 + 30 * R(k + 9);
    fctx.save(); fctx.globalAlpha = al * cl(q * 2); fctx.translate(x, y); fctx.rotate((R(k) - 0.5) * 0.4); fctx.scale(cl(q, 0, 1.15), cl(q, 0, 1.15)); fctx.fillStyle = "#7B5EA7"; fctx.beginPath(); fctx.roundRect(-80, -48, 160, 96, 48); fctx.fill();
    fctx.fillStyle = "#fff"; fctx.font = "52px MB"; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText("ta", 0, 3); fctx.restore(); }); }
// modo voz de ChatGPT: orbe que respira y ondas
function vozGPT(t, u, al = 1) { if (al <= 0) return; fctx.save(); fctx.globalAlpha = al; fctx.fillStyle = "#000"; fctx.fillRect(0, 0, 1080, 1920); const r = 230 * (1 + 0.06 * Math.sin(t * 5) + 0.04 * Math.sin(t * 13)), cx = 540, cy = 860;
  const g = fctx.createRadialGradient(cx - r * 0.3, cy - r * 0.35, r * 0.1, cx, cy, r); g.addColorStop(0, "#ffffff"); g.addColorStop(0.45, "#9fd3ff"); g.addColorStop(1, "#1e6bff"); fctx.shadowColor = "rgba(80,160,255,.8)"; fctx.shadowBlur = 90; fctx.fillStyle = g; fctx.beginPath(); fctx.arc(cx, cy, r, 0, Math.PI * 2); fctx.fill(); fctx.shadowColor = "transparent";
  fctx.save(); fctx.beginPath(); fctx.arc(cx, cy, r, 0, Math.PI * 2); fctx.clip(); fctx.globalCompositeOperation = "lighter"; for (let i = 0; i < 6; i++) { const a = t * (0.6 + i * 0.13) + i, x = cx + Math.cos(a) * r * 0.45, y = cy + Math.sin(a * 1.3) * r * 0.4, rr = r * (0.35 + 0.1 * Math.sin(t * 2 + i));
    const h = fctx.createRadialGradient(x, y, 0, x, y, rr); h.addColorStop(0, "rgba(255,255,255,.35)"); h.addColorStop(1, "rgba(255,255,255,0)"); fctx.fillStyle = h; fctx.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); } fctx.restore();
  for (let i = 0; i < 4; i++) { const h = 30 + 60 * Math.abs(Math.sin(t * 9 + i * 1.3)); fctx.fillStyle = "#fff"; fctx.beginPath(); fctx.roundRect(462 + i * 44, 1240 - h / 2, 26, h, 13); fctx.fill(); }
  [[300, "✕"], [780, "●"]].forEach(([x, s]) => { fctx.fillStyle = "#1f1f1f"; fctx.beginPath(); fctx.arc(x, 1560, 62, 0, Math.PI * 2); fctx.fill(); fctx.fillStyle = "#fff"; fctx.font = "40px SFB"; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText(s, x, 1562); }); fctx.restore(); }
// auditoría de tu página: ventana del navegador + checklist con spinner → ✓
function auditoria(t, t0, al = 1) { if (al <= 0) return; const I = ["Respuestas claras para la IA", "Datos de tu negocio verificados", "Citada por ChatGPT y Gemini"]; fctx.save(); fctx.globalAlpha = al;
  vidrio(80, 520, 920, 860, 44, 1); fctx.fillStyle = "rgba(255,255,255,.08)"; fctx.beginPath(); fctx.roundRect(80, 520, 920, 110, [44, 44, 0, 0]); fctx.fill(); ["#FF5F57", "#FEBC2E", "#28C840"].forEach((c, i) => { fctx.fillStyle = c; fctx.beginPath(); fctx.arc(140 + i * 46, 575, 14, 0, Math.PI * 2); fctx.fill(); });
  fctx.fillStyle = "rgba(255,255,255,.12)"; fctx.beginPath(); fctx.roundRect(300, 545, 640, 60, 30); fctx.fill(); fctx.fillStyle = "#fff"; fctx.font = "30px SFM"; fctx.textBaseline = "middle"; fctx.fillText("🔒".length ? "tupagina.com" : "", 340, 576);
  fctx.font = "38px SFB"; fctx.fillText("Revisión AEO · GEO", 140, 700);
  I.forEach((s, i) => { const ti = t0 + 0.2 + i * 0.32, y = 820 + i * 170, done = t > ti + 0.25; fctx.globalAlpha = al * eo((t - ti + 0.2) / 0.2); fctx.fillStyle = "rgba(255,255,255,.06)"; fctx.beginPath(); fctx.roundRect(120, y - 64, 840, 128, 30); fctx.fill();
    if (done) { fctx.fillStyle = "#00E5CB"; fctx.beginPath(); fctx.arc(190, y, 34, 0, Math.PI * 2); fctx.fill(); check(190, y, 1, "#0A0A1A", eo((t - ti - 0.25) / 0.2), 7); }
    else { fctx.strokeStyle = "rgba(255,255,255,.6)"; fctx.lineWidth = 6; fctx.beginPath(); fctx.arc(190, y, 30, t * 9, t * 9 + 4.2); fctx.stroke(); }
    fctx.fillStyle = "#fff"; fctx.font = "36px SFB"; fctx.fillText(s, 250, y + 2); }); fctx.restore(); }
function barraIOS(g, X, Y, SW, col) { g.fillStyle = col; g.font = "32px SFB"; g.textBaseline = "middle"; g.textAlign = "left"; g.fillText("9:41", X + 70, Y + 56);
  g.fillStyle = "#000"; g.beginPath(); g.roundRect(X + SW / 2 - 105, Y + 22, 210, 62, 31); g.fill(); g.fillStyle = col; [0, 1, 2, 3].forEach(k => g.fillRect(X + SW - 190 + k * 11, Y + 64 - (k + 1) * 6, 7, (k + 1) * 6));
  g.strokeStyle = col; g.lineWidth = 2.5; g.beginPath(); g.roundRect(X + SW - 98, Y + 42, 50, 26, 8); g.stroke(); g.fillStyle = col; g.beginPath(); g.roundRect(X + SW - 94, Y + 46, 36, 18, 5); g.fill(); }
// rayos de luz suaves desde arriba (podio)
function rayos2(t, al) { if (al <= 0) return; fctx.save(); fctx.globalCompositeOperation = "screen"; for (let i = 0; i < 7; i++) { const a = -0.5 + i * 0.17 + 0.03 * Math.sin(t * 0.7 + i), w = 0.05 + 0.04 * R(i * 2.3);
  fctx.save(); fctx.translate(540, -160); fctx.rotate(a); const g = fctx.createLinearGradient(0, 0, 0, 2200); g.addColorStop(0, `rgba(0,229,203,${(0.22 * al).toFixed(3)})`); g.addColorStop(1, "rgba(0,229,203,0)"); fctx.fillStyle = g; fctx.beginPath(); fctx.moveTo(0, 0); fctx.lineTo(-2200 * w, 2200); fctx.lineTo(2200 * w, 2200); fctx.closePath(); fctx.fill(); fctx.restore(); } fctx.restore(); }

// ================= v2 (16-nov) · «páginas web» = webs REALES hechas por Iteria (capturas Playwright de su portafolio público) =================
const fi = k => document.getElementById("fi_" + k);
const WEBS = [["constructora", "constructorasantalucia.com"], ["loop", "loopclubtunja.com"], ["golden-jap", "goldenjap.com"], ["comin", "comercializadorainmobiliaria.com"], ["vivante", "vivantemedicinaestetica.com"]];
// ventana de navegador (Safari claro) con la portada real; la imagen respira por dentro (Ken Burns)
function ventanaWeb(im, dom, cx, cy, w, rot, s, al, t) { if (!ok(im) || al <= 0.001 || s <= 0.001) return; const bar = 52, hc = w * im.naturalHeight / im.naturalWidth, h = hc + bar, r = 22;
  fctx.save(); fctx.globalAlpha = al; fctx.translate(cx, cy); fctx.rotate(rot); fctx.scale(s, s);
  fctx.shadowColor = "rgba(10,10,26,.45)"; fctx.shadowBlur = 60; fctx.shadowOffsetY = 26; fctx.fillStyle = "#ececef"; fctx.beginPath(); fctx.roundRect(-w / 2, -h / 2, w, h, r); fctx.fill(); fctx.shadowColor = "transparent";
  ["#FF5F57", "#FEBC2E", "#28C840"].forEach((c, i) => { fctx.fillStyle = c; fctx.beginPath(); fctx.arc(-w / 2 + 30 + i * 24, -h / 2 + bar / 2, 7.5, 0, Math.PI * 2); fctx.fill(); });
  const uw = Math.min(w - 230, 30 + dom.length * 11.5); fctx.fillStyle = "#fff"; fctx.beginPath(); fctx.roundRect(-uw / 2 + 30, -h / 2 + 11, uw, bar - 22, 9); fctx.fill();
  fctx.fillStyle = "#0A0A1A"; fctx.font = "20px SFM"; fctx.textAlign = "center"; fctx.textBaseline = "middle"; const tw = fctx.measureText(dom).width, ly = -h / 2 + bar / 2; fctx.fillText(dom, 40, ly + 1);
  fctx.fillStyle = "#6b6b75"; fctx.fillRect(40 - tw / 2 - 22, ly - 2, 13, 10); fctx.strokeStyle = "#6b6b75"; fctx.lineWidth = 2; fctx.beginPath(); fctx.arc(40 - tw / 2 - 15.5, ly - 3, 4.2, Math.PI, 0); fctx.stroke();   // candado dibujado (el emoji no existe en la fuente)
  fctx.beginPath(); fctx.roundRect(-w / 2, -h / 2 + bar, w, hc, [0, 0, r, r]); fctx.clip(); const z = 1.02 + 0.05 * cl((t % 9) / 3);
  fctx.drawImage(im, -w * z / 2, -h / 2 + bar - hc * (z - 1) * 0.3, w * z, hc * z); fctx.restore(); }
// abanico de 5 webs que entran una por golpe de voz frente a él («por las páginas web, ¿verdad?»)
function abanicoWebs(t, tiempos, al = 1) { if (al <= 0) return;
  WEBS.forEach(([k, dom], i) => { const v = t - tiempos[i]; if (v < 0) return; const q = eb(v / 0.38), d = i - 2;
    const x = 540 + d * 128, y = 1565 + Math.abs(d) * 26 + 560 * (1 - cl(q)), rot = (d * 6.5 + (1 - cl(q)) * (d >= 0 ? 14 : -14)) * Math.PI / 180;
    ventanaWeb(fi("web_" + k), dom, x, y, 690, rot, cl(q, 0, 1.06), al * cl(v / 0.08), t); }); }


// ================= VIDEO 8 v2 · piezas nuevas (20-nov) — se pasan al kit al entregar =================
const IG_GRAD = ["#FEDA75", "#FA7E1E", "#D62976", "#962FBF", "#4F5BD5"];
const cuadroBroll = (clip, t0, t, vel = 1, desde = 0) => `broll/${clip}/${String(Math.min(119, Math.max(0, Math.floor((t - t0) * 30 * vel + desde)))).padStart(6, "0")}.jpg`;

// fondo claro tecnológico: blanco + cuadrícula fina + luz neural/synapsis (Iteria = empresa de tecnología, nunca materia «estilo de vida»)
function fondoClaro(g, t = 0) { g.save(); g.fillStyle = "#F4F5F8"; g.fillRect(0, 0, 1080, 1920); g.strokeStyle = "rgba(10,10,26,.06)"; g.lineWidth = 2; const o = (t * 16) % 60;
  for (let x = -60 + o; x < 1140; x += 60) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 1920); g.stroke(); }
  for (let y = -60 + o; y < 1980; y += 60) { g.beginPath(); g.moveTo(0, y); g.lineTo(1080, y); g.stroke(); }
  const l1 = g.createRadialGradient(200 + 60 * Math.sin(t * 0.7), 420, 20, 200, 420, 780); l1.addColorStop(0, "rgba(0,229,203,.22)"); l1.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = l1; g.fillRect(0, 0, 1080, 1920);
  const l2 = g.createRadialGradient(900, 1500 + 50 * Math.cos(t * 0.6), 20, 900, 1500, 840); l2.addColorStop(0, "rgba(123,94,167,.2)"); l2.addColorStop(1, "rgba(123,94,167,0)"); g.fillStyle = l2; g.fillRect(0, 0, 1080, 1920); g.restore(); }

// LISTÓN de descuentos (cinta tipo Black Friday): entra de lado, cruza la pantalla y su texto corre. partes: [[texto, color] | ["*", color] = rombo]
function liston(g, t, o) { const {y, rot = 0, t0 = 0, dir = 1, fondo = "#0A0A1A", col = "#fff", acento = "#00E5CB", alto = 136, fs = 106, vel = 260, partes, al = 1} = o;
  const v = t - t0; if (v < 0 || al <= 0) return; const q = eo(cl(v / 0.3)), sx = dir * 1500 * (1 - q);
  g.save(); g.globalAlpha = al; g.translate(540 + sx, y); g.rotate(rot * Math.PI / 180);
  g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 44; g.shadowOffsetY = 16; g.fillStyle = fondo; g.fillRect(-1300, -alto / 2, 2600, alto); g.shadowColor = "transparent";
  g.fillStyle = acento; g.fillRect(-1300, -alto / 2 + 9, 2600, 5); g.fillRect(-1300, alto / 2 - 14, 2600, 5);
  g.beginPath(); g.rect(-1300, -alto / 2 + 15, 2600, alto - 30); g.clip();
  g.font = `${fs}px TG`; g.textBaseline = "middle"; g.letterSpacing = "1px";
  const ws = partes.map(([s]) => (s === "*" ? fs * 0.34 : g.measureText(s).width) + fs * 0.36), W = ws.reduce((a, b) => a + b, 0);
  let x = -1300 - (((dir * v * vel) % W) + W) % W;
  while (x < 1300) partes.forEach(([s, c], i) => { if (s === "*") { const r = fs * 0.15, cx = x + ws[i] / 2 - fs * 0.18; g.fillStyle = c || acento; g.beginPath(); g.moveTo(cx, -r); g.lineTo(cx + r * 0.7, 0); g.lineTo(cx, r); g.lineTo(cx - r * 0.7, 0); g.closePath(); g.fill(); }
    else { g.fillStyle = c || col; g.fillText(s, x, fs * 0.04); } x += ws[i]; });
  g.restore(); }

// ícono de app REAL (logos de MATERIAL/4_LOGOS; Instagram, web y CRM dibujados en vector) + etiqueta
function icoApp(g, k, x, y, s, al = 1, etiqueta, colEt = "#fff") { if (al <= 0.01) return; g.save(); g.globalAlpha = al; g.translate(x, y);
  g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 34; g.shadowOffsetY = 12; const r = s * 0.235;
  const caja = f => { g.beginPath(); g.roundRect(-s / 2, -s / 2, s, s, r); g.fillStyle = f; g.fill(); g.shadowColor = "transparent"; };
  const img = (im, k2) => { if (!ok(im)) return; const w = s * k2, h = w * im.naturalHeight / im.naturalWidth; g.drawImage(im, -w / 2, -h / 2, w, h); };
  if (k === "wa") { caja("#25D366"); img(imWaB, 0.6); }
  else if (k === "ig") { const gr = g.createLinearGradient(-s / 2, s / 2, s / 2, -s / 2); IG_GRAD.forEach((c, i) => gr.addColorStop(i / 4, c)); caja(gr);
    g.strokeStyle = "#fff"; g.lineWidth = s * 0.075; g.beginPath(); g.roundRect(-s * 0.28, -s * 0.28, s * 0.56, s * 0.56, s * 0.16); g.stroke();
    g.beginPath(); g.arc(0, 0, s * 0.125, 0, 7); g.stroke(); g.fillStyle = "#fff"; g.beginPath(); g.arc(s * 0.165, -s * 0.165, s * 0.036, 0, 7); g.fill(); }
  else if (k === "ms") { caja("#ffffff"); img(lgMessenger, 0.66); }
  else if (k === "gm") { caja("#ffffff"); img(lgGmail, 0.66); }
  else if (k === "fb") { caja("#ffffff"); img(lgFacebook, 0.7); }
  else if (k === "web") { caja("#0A0A1A"); g.strokeStyle = "#00E5CB"; g.lineWidth = s * 0.05; g.beginPath(); g.arc(0, 0, s * 0.27, 0, 7); g.stroke();
    g.beginPath(); g.ellipse(0, 0, s * 0.12, s * 0.27, 0, 0, 7); g.stroke(); g.beginPath(); g.moveTo(-s * 0.27, 0); g.lineTo(s * 0.27, 0); g.moveTo(-s * 0.23, -s * 0.13); g.lineTo(s * 0.23, -s * 0.13); g.moveTo(-s * 0.23, s * 0.13); g.lineTo(s * 0.23, s * 0.13); g.stroke(); }
  else if (k === "crm") { const gr = g.createLinearGradient(-s / 2, -s / 2, s / 2, s / 2); gr.addColorStop(0, "#00E5CB"); gr.addColorStop(1, "#7B5EA7"); caja(gr);
    g.fillStyle = "#fff"; [[-0.2, 0.12], [-0.03, 0.22], [0.14, 0.32]].forEach(([dx, h]) => { g.beginPath(); g.roundRect(s * dx - s * 0.06, s * 0.2 - s * h, s * 0.12, s * h, s * 0.03); g.fill(); }); }
  else if (k === "cal") { caja("#ffffff"); g.fillStyle = "#FF3B30"; g.font = `${s * 0.17}px SFB`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("SÁB", 0, -s * 0.24); g.fillStyle = "#1c1c1e"; g.font = `${s * 0.42}px SFM`; g.fillText("29", 0, s * 0.1); }
  else if (k === "ia") { caja("#0A0A1A"); const c = g.createRadialGradient(-s * 0.06, -s * 0.06, 2, 0, 0, s * 0.26); c.addColorStop(0, "#E9FFFC"); c.addColorStop(0.4, "#00E5CB"); c.addColorStop(1, "#5b46a0"); g.fillStyle = c; g.beginPath(); g.arc(0, 0, s * 0.24, 0, 7); g.fill(); }
  if (etiqueta) { g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 12; g.fillStyle = colEt; g.font = `${Math.round(s * 0.2)}px SFM`; g.textAlign = "center"; g.textBaseline = "top"; g.letterSpacing = "0px"; g.fillText(etiqueta, 0, s * 0.6); }
  g.restore(); }

// orbe del agente (Iteria: núcleo neural + anillos synapsis)
function orbeIA(g, x, y, r, t, al = 1) { if (al <= 0.01) return; g.save(); g.globalAlpha = al; g.globalCompositeOperation = "lighter";
  const h = g.createRadialGradient(x, y, 0, x, y, r * 3.2); h.addColorStop(0, "rgba(0,229,203,.55)"); h.addColorStop(0.45, "rgba(123,94,167,.22)"); h.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = h; g.fillRect(x - 3.2 * r, y - 3.2 * r, 6.4 * r, 6.4 * r);
  g.globalCompositeOperation = "source-over"; const c = g.createRadialGradient(x - r * 0.3, y - r * 0.3, r * 0.08, x, y, r); c.addColorStop(0, "#F2FFFD"); c.addColorStop(0.35, "#00E5CB"); c.addColorStop(1, "#4b3a8a"); g.fillStyle = c; g.beginPath(); g.arc(x, y, r * (1 + 0.04 * Math.sin(t * 6)), 0, 7); g.fill();
  g.strokeStyle = "rgba(255,255,255,.75)"; g.lineWidth = 3; for (let k = 0; k < 2; k++) { g.beginPath(); g.ellipse(x, y, r * 1.5, r * 0.46, t * (k ? -1.3 : 0.9) + k * 1.2, 0, 7); g.stroke(); } g.restore(); }

// red del ecosistema: cada app se conecta al agente con una curva que se dibuja; por ella viajan pulsos de datos; nodos semánticos en el camino
function redEco(g, t, o) { const {nodos, orb: [ox, oy], t0, al = 1} = o; const v = t - t0; if (v < 0 || al <= 0) return;
  g.save(); g.globalAlpha = al; g.lineCap = "round"; g.lineJoin = "round";
  nodos.forEach(([x, y], i) => { const p = eio(cl((v - i * 0.07) / 0.45)); if (p <= 0) return;
    const mx = (x + ox) / 2 + (x < ox ? -110 : 110), my = (y + oy) / 2 + 40, B = s => { const a = 1 - s; return [a * a * x + 2 * a * s * mx + s * s * ox, a * a * y + 2 * a * s * my + s * s * oy]; };
    const traza = () => { g.beginPath(); for (let k = 0; k <= 30; k++) { const [px, py] = B(p * k / 30); k ? g.lineTo(px, py) : g.moveTo(px, py); } g.stroke(); };
    g.strokeStyle = "rgba(0,229,203,.22)"; g.lineWidth = 14; traza(); g.strokeStyle = "rgba(160,255,244,.95)"; g.lineWidth = 3.5; traza();
    [0.33, 0.66].forEach((s, k) => { if (p < s) return; const [px, py] = B(s); g.fillStyle = k ? "#7B5EA7" : "#00E5CB"; g.beginPath(); g.arc(px, py, 7, 0, 7); g.fill(); g.strokeStyle = "rgba(255,255,255,.8)"; g.lineWidth = 2; g.stroke(); });
    if (p >= 1) for (let k = 0; k < 3; k++) { const s = (t * 0.85 + k / 3 + R(i * 3 + 1)) % 1, [px, py] = B(s), gl = g.createRadialGradient(px, py, 0, px, py, 22);
      gl.addColorStop(0, "rgba(255,255,255,1)"); gl.addColorStop(0.3, "rgba(0,229,203,.9)"); gl.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = gl; g.fillRect(px - 22, py - 22, 44, 44); } });
  g.restore(); }

// él recortado (silueta MODNet) encima de lo que ya se pintó en g: misma transformación que dibujarPers del motor
function persRecorte(g, t, n, mate, filtro) { if (!mate) return; const f = CARAS[Math.min(n, CARAS.length - 1)]; let z = ZOOM_P(t); if (t < 0.6) z *= lerp(1.35, 1, eo(t / 0.6));
  const s = 0.8 * z; let dx = 540 - f[0] * s, dy = 1920 * 0.42 - f[1] * s; dx = cl(dx, 1080 - 1350 * s, 0); dy = cl(dy, 1920 - 2400 * s, 0);
  const [c, x] = _cv113("v8_recorte", 1080, 1920); x.globalCompositeOperation = "source-over"; x.clearRect(0, 0, 1080, 1920); x.drawImage(mate, dx, dy, 1350 * s, 2400 * s);
  x.globalCompositeOperation = "source-in"; x.drawImage(cv, 0, 0);
  // la silueta a veces toma pedazos de cortina junto a la cabeza: arriba de la cara solo queda lo que cae dentro de la elipse de la cabeza
  const fx = dx + f[0] * s, fy = dy + f[1] * s, h = f[2] * s; x.globalCompositeOperation = "destination-in"; x.beginPath(); x.ellipse(fx, fy - 0.06 * h, 0.46 * h, 0.58 * h, 0, 0, Math.PI * 2); x.rect(0, fy + 0.05 * h, 1080, 1920); x.fill();
  x.globalCompositeOperation = "source-over"; g.save(); if (filtro) g.filter = filtro; g.drawImage(c, 0, 0); g.restore(); }

// PANTALLA DE BLOQUEO iOS dentro del iPhone 3D (st.app): reloj gigante que cambia de hora + notificaciones Apple que se apilan
function appBloqueo(g, X, Y, SW, SH, st) { const t = st.t;
  const w = g.createLinearGradient(X, Y, X + SW * 0.4, Y + SH); w.addColorStop(0, "#0A0A1A"); w.addColorStop(0.45, "#2a1d52"); w.addColorStop(1, "#06404a"); g.fillStyle = w; g.fillRect(X, Y, SW, SH);
  [[X + SW * 0.15, Y + SH * 0.3, "rgba(123,94,167,.55)"], [X + SW * 0.9, Y + SH * 0.75, "rgba(0,229,203,.4)"]].forEach(([cx, cy, c], i) => { const r = g.createRadialGradient(cx + 30 * Math.sin(t + i), cy, 10, cx, cy, SW * 0.9); r.addColorStop(0, c); r.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = r; g.fillRect(X, Y, SW, SH); });
  // barra de estado sin hora (en la pantalla de bloqueo la hora es el reloj) + Dynamic Island
  g.fillStyle = "#fff"; g.font = "29px SFB"; g.textBaseline = "middle"; g.textAlign = "left"; g.fillText("Claro", X + 66, Y + 56);
  g.fillStyle = "#000"; g.beginPath(); g.roundRect(X + SW / 2 - 105, Y + 22, 210, 62, 31); g.fill();
  g.strokeStyle = "#fff"; g.lineWidth = 2.5; g.beginPath(); g.roundRect(X + SW - 98, Y + 42, 50, 26, 8); g.stroke(); g.fillStyle = "#fff"; g.beginPath(); g.roundRect(X + SW - 94, Y + 46, 30, 18, 5); g.fill();
  // candado
  g.strokeStyle = "rgba(255,255,255,.9)"; g.lineWidth = 4; g.beginPath(); g.arc(X + SW / 2, Y + 142, 13, Math.PI, 0); g.stroke(); g.fillStyle = "rgba(255,255,255,.9)"; g.beginPath(); g.roundRect(X + SW / 2 - 19, Y + 142, 38, 28, 6); g.fill();
  g.textAlign = "center"; g.font = "36px SFM"; g.fillStyle = "rgba(255,255,255,.88)"; g.fillText("sábado, 29 de noviembre", X + SW / 2, Y + 232);
  // reloj: la hora sale hacia arriba y entra la nueva desde abajo
  let k = -1; st.horas.forEach(([h0], i) => { if (t >= h0) k = i; }); const ahora = k < 0 ? st.hora0 : st.horas[k][1], antes = k < 1 ? st.hora0 : st.horas[k - 1][1], q = k < 0 ? 1 : eo(cl((t - st.horas[k][0]) / 0.22));
  g.save(); g.beginPath(); g.rect(X, Y + 250, SW, 230); g.clip(); g.font = "212px SFB"; g.letterSpacing = "-7px"; g.fillStyle = "#fff"; g.textBaseline = "alphabetic";
  if (q < 1) { g.globalAlpha = 1 - q; g.fillText(antes, X + SW / 2, Y + 452 - 120 * q); } g.globalAlpha = q; g.fillText(ahora, X + SW / 2, Y + 452 + 120 * (1 - q)); g.restore();
  g.font = "28px SFM"; g.fillStyle = "rgba(255,255,255,.7)"; g.textAlign = "center"; g.fillText("a. m.", X + SW / 2, Y + 500);
  // notificaciones: la más nueva arriba; empuja a las demás
  const llegadas = st.notis.filter(nn => t >= nn.t0); let yy = Y + 560;
  for (let i = llegadas.length - 1; i >= 0; i--) { const nn = llegadas[i], qn = eb(cl((t - nn.t0) / 0.38)), H = 150, x0 = X + 22, wN = SW - 44;
    const desp = i < llegadas.length - 1 ? 0 : (1 - eo(cl((t - nn.t0) / 0.3))) * -60;
    g.save(); g.globalAlpha = cl(qn * 2.5); g.translate(X + SW / 2, yy + H / 2 + desp); g.scale(lerp(0.9, 1, cl(qn, 0, 1.04)), lerp(0.9, 1, cl(qn, 0, 1.04))); g.translate(-(X + SW / 2), -(yy + H / 2));
    g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 30; g.shadowOffsetY = 10; g.fillStyle = "rgba(242,242,247,.9)"; g.beginPath(); g.roundRect(x0, yy, wN, H, 40); g.fill(); g.shadowColor = "transparent";
    icoApp(g, nn.app, x0 + 66, yy + H / 2, 84, 1);
    g.textAlign = "left"; g.textBaseline = "middle"; g.letterSpacing = "-0.5px"; g.fillStyle = "#111114"; g.font = "31px SFB"; g.fillText(nn.titulo, x0 + 130, yy + 50);
    g.fillStyle = "#3a3a40"; g.font = "28px SFM"; g.fillText(nn.txt, x0 + 130, yy + 98); g.textAlign = "right"; g.fillStyle = "#77777d"; g.font = "24px SFM"; g.fillText("ahora", x0 + wN - 26, yy + 50); g.restore();
    yy += 166; if (yy > Y + SH - 200) break; }
  // linterna y cámara abajo, barra de inicio
  [[X + 110, Y + SH - 120], [X + SW - 110, Y + SH - 120]].forEach(([cx, cy]) => { g.fillStyle = "rgba(255,255,255,.16)"; g.beginPath(); g.arc(cx, cy, 50, 0, 7); g.fill(); });
  g.fillStyle = "#fff"; g.beginPath(); g.roundRect(X + SW / 2 - 130, Y + SH - 30, 260, 10, 5); g.fill(); }

// CEREBRO de nodos en 3D que gira + conexiones semánticas (lo que el agente «entiende») con pulsos que viajan
function cerebroRed(g, t, o) { const {t0, cx = 540, cy = 780, s = 360, etiquetas = [], al = 1} = o; const v = t - t0; if (v < 0 || al <= 0) return;
  if (!window.__cer) { const P = []; let sem = 7; const rnd = () => (sem = (sem * 16807) % 2147483647) / 2147483647;
    while (P.length < 330) { const u = rnd() * 2 - 1, th = rnd() * Math.PI * 2, rr = Math.sqrt(1 - u * u); let x = rr * Math.cos(th), y = u, z = rr * Math.sin(th);
      const sur = 1 + 0.09 * Math.sin(7 * x + 3 * y) * Math.cos(6 * z + 2 * y); x *= 1.28 * sur; y *= 0.92 * sur; z *= 1.02 * sur; if (y < -0.45) y = -0.45 + (y + 0.45) * 0.35; z += Math.sign(z) * 0.07; P.push([x, y, z]); }
    const A = []; P.forEach((p, i) => { const d = P.map((q, j) => [j, (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2]).sort((a, b) => a[1] - b[1]); for (let k = 1; k <= 3; k++) if (d[k][0] > i) A.push([i, d[k][0]]); });
    window.__cer = {P, A}; }
  const {P, A} = window.__cer, ang = -0.7 + 0.4 * v, ca = Math.cos(ang), sa = Math.sin(ang), ent = eo(cl(v / 0.55));
  const pr = P.map(([x, y, z]) => { const X = x * ca + z * sa, Z = -x * sa + z * ca, k = 1 / (1 + Z * 0.22); return [cx + X * s * k * ent, cy - y * s * k * ent, Z]; });
  g.save(); g.globalAlpha = al; g.globalCompositeOperation = "lighter"; const h = g.createRadialGradient(cx, cy, 20, cx, cy, s * 1.9); h.addColorStop(0, "rgba(0,229,203,.22)"); h.addColorStop(0.5, "rgba(123,94,167,.12)"); h.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = h; g.fillRect(cx - 2 * s, cy - 2 * s, 4 * s, 4 * s);
  g.lineWidth = 1.6; A.forEach(([i, j]) => { const a = pr[i], b = pr[j], d = 0.5 - (a[2] + b[2]) / 4; g.strokeStyle = `rgba(0,229,203,${(0.08 + 0.32 * cl(d)).toFixed(3)})`; g.beginPath(); g.moveTo(a[0], a[1]); g.lineTo(b[0], b[1]); g.stroke(); });
  for (let k = 0; k < 26; k++) { const e = A[Math.floor(R(k * 13 + Math.floor(t * 2.2)) * A.length)], f = (t * 2.2 + R(k)) % 1, a = pr[e[0]], b = pr[e[1]], x = lerp(a[0], b[0], f), y = lerp(a[1], b[1], f), gl = g.createRadialGradient(x, y, 0, x, y, 16);
    gl.addColorStop(0, "rgba(255,255,255,.95)"); gl.addColorStop(0.35, "rgba(0,229,203,.8)"); gl.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = gl; g.fillRect(x - 16, y - 16, 32, 32); }
  pr.forEach(([x, y, z], i) => { const d = cl(0.5 - z / 2), r = 2 + 3.2 * d; g.fillStyle = i % 5 ? `rgba(0,229,203,${(0.35 + 0.6 * d).toFixed(3)})` : `rgba(160,130,220,${(0.4 + 0.6 * d).toFixed(3)})`; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); });
  g.globalCompositeOperation = "source-over";
  etiquetas.forEach(([txt, idx0, te], i) => { const q = eb(cl((t - te) / 0.35)); if (q <= 0) return;
    let idx = idx0; if (idx == null) { const th = i / etiquetas.length * Math.PI * 2 - Math.PI / 2; let bv = -1e9; P.forEach(([x, y, z], j) => { const val = x * Math.cos(th) / 1.28 - y * Math.sin(th) / 0.92 - 0.5 * Math.abs(z); if (val > bv) { bv = val; idx = j; } }); }
    const [ax, ay] = pr[idx], dx = ax - cx, dy = ay - cy, l = Math.hypot(dx, dy) || 1, wp = _mide113(g, txt, F113.fina, 32, 0.02) + 52, px = cl(ax + dx / l * 190, wp / 2 + 24, 1056 - wp / 2), py = ay + dy / l * 150;
    g.strokeStyle = "rgba(0,229,203,.85)"; g.lineWidth = 2.5; g.setLineDash([6, 8]); g.beginPath(); g.moveTo(ax, ay); g.lineTo(lerp(ax, px, cl(q)), lerp(ay, py, cl(q))); g.stroke(); g.setLineDash([]);
    g.fillStyle = "#fff"; g.beginPath(); g.arc(ax, ay, 7, 0, 7); g.fill();
    _pildora113(g, txt, px, py, {fs: 32, fondo: "rgba(14,16,32,.9)", col: "#ffffff", fuente: F113.fina, esc: q, al: cl(q * 2)});
    const w = (_mide113(g, txt, F113.fina, 32, 0.02) + 52) * cl(q, 0, 1.1), hh = 56 * cl(q, 0, 1.1); g.save(); g.strokeStyle = "rgba(0,229,203,.95)"; g.lineWidth = 2.5; g.globalAlpha = cl(q * 2); g.beginPath(); g.roundRect(px - w / 2, py - hh / 2, w, hh, hh / 2); g.stroke(); g.restore(); });
  g.restore(); }

// búsqueda en Google con la consulta y resultados que se dan; «tuyo» sube al #1
function buscaGoogle(g, t, o) { const {t0, q, res, tuyo, tPelea, tArriba} = o; const v = t - t0, n = Math.floor(cl((v - 0.08) / 0.6) * q.length);
  g.save(); g.fillStyle = "#ffffff"; g.fillRect(0, 0, 1080, 1920);
  if (ok(lgGoogle)) g.drawImage(lgGoogle, 56, 516, 88, 88); g.strokeStyle = "#dfe1e5"; g.lineWidth = 3; g.fillStyle = "#fff"; g.shadowColor = "rgba(32,33,36,.2)"; g.shadowBlur = 18; g.beginPath(); g.roundRect(170, 508, 860, 104, 52); g.fill(); g.shadowColor = "transparent"; g.stroke();
  g.fillStyle = "#202124"; g.font = "38px SFM"; g.textBaseline = "middle"; g.textAlign = "left"; g.letterSpacing = "0px"; g.fillText(q.slice(0, n) + (n < q.length && (t * 3) % 1 < 0.5 ? "|" : ""), 214, 562);
  g.font = "30px SFM"; ["Todo", "Imágenes", "Maps", "Noticias", "Videos"].forEach((s, i) => { g.fillStyle = i ? "#5f6368" : "#1a73e8"; g.fillText(s, 70 + i * 190, 676); }); g.fillStyle = "#1a73e8"; g.fillRect(66, 704, 76, 5); g.fillStyle = "#ebebeb"; g.fillRect(0, 710, 1080, 2);
  const N = res.length, orden0 = res.map((_, i) => i), sube = eio(cl((t - tArriba) / 0.35));
  res.forEach(([url, tit, sn], r) => { let s = orden0.indexOf(r); if (t > tPelea && t < tArriba && r !== tuyo) s += 0.25 * Math.sin((t - tPelea) * 14 + r);
    if (r === tuyo) s = lerp(N - 1, 0, sube); else if (r < N) s = s + (s < N - 1 ? sube : 0) * (r < tuyo ? 1 : 0);
    const y = 760 + s * 222, ap = eo(cl((v - 0.45 - r * 0.07) / 0.3)); if (ap <= 0) return; const top = r === tuyo && sube > 0.6;
    g.save(); g.globalAlpha = ap; g.translate(0, 30 * (1 - ap));
    if (top) { g.fillStyle = "rgba(0,229,203,.12)"; g.strokeStyle = "#00E5CB"; g.lineWidth = 5; g.beginPath(); g.roundRect(36, y - 22, 1008, 200, 28); g.fill(); g.stroke(); }
    g.fillStyle = r === tuyo ? "#0A0A1A" : "#f1f3f4"; g.beginPath(); g.arc(92, y + 22, 27, 0, 7); g.fill(); g.fillStyle = r === tuyo ? "#00E5CB" : "#5f6368"; g.font = "27px SFB"; g.textAlign = "center"; g.fillText(r === tuyo ? "i" : tit[0], 92, y + 24); g.textAlign = "left";
    g.fillStyle = "#202124"; g.font = "27px SFM"; g.fillText(url, 134, y + 10); g.fillStyle = "#4d5156"; g.font = "23px SFM"; g.fillText(r === tuyo ? "https://" + url : "Resultado", 134, y + 42);
    g.fillStyle = "#1a0dab"; g.font = "40px SFM"; g.fillText(tit, 60, y + 98); g.fillStyle = "#4d5156"; g.font = "28px SFM"; g.fillText(sn, 60, y + 148); g.restore(); });
  g.restore(); }

// APP «Tu ecosistema IA»: filas con interruptor iOS que el cursor prende; cada fila muestra su métrica viva; anillo de progreso
function appEcosistema(g, t, tq, o) { const {x = 70, y = 880, w = 940, t0, filas, al = 1} = o; const v = t - t0; if (v < 0 || al <= 0) return; const q = eb(cl(v / 0.45)), Hf = 196, H = 170 + filas.length * Hf;
  g.save(); g.globalAlpha = al * cl(q * 2); g.translate(540, y + H / 2); g.scale(lerp(0.92, 1, cl(q, 0, 1.03)), lerp(0.92, 1, cl(q, 0, 1.03))); g.translate(-540, -(y + H / 2) - 40 * (1 - cl(q)));
  g.shadowColor = "rgba(10,10,26,.22)"; g.shadowBlur = 60; g.shadowOffsetY = 24; g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(x, y, w, H, 50); g.fill(); g.shadowColor = "transparent";
  const on = filas.filter(f => t >= f.tOn).length, pAn = eio(cl((t - Math.max(...filas.filter(f => t >= f.tOn).map(f => f.tOn), -9)) / 0.4)), frac = (on - 1 + (on ? pAn : 1)) / filas.length;
  icoApp(g, "ia", x + 78, y + 86, 84, 1); g.textAlign = "left"; g.textBaseline = "middle"; g.letterSpacing = "-1px"; g.fillStyle = "#0A0A1A"; g.font = "42px SFB"; g.fillText("Tu ecosistema IA", x + 142, y + 70);
  g.letterSpacing = "0px"; g.font = "28px SFM"; g.fillStyle = on === filas.length ? "#0A0A1A" : "#8a8a93"; g.fillText(on === filas.length ? "Activo · trabajando 24/7" : `${on} de ${filas.length} activos`, x + 142, y + 112);
  const rx = x + w - 90, ry = y + 88; g.lineWidth = 12; g.strokeStyle = "#ececf1"; g.beginPath(); g.arc(rx, ry, 44, 0, 7); g.stroke(); g.strokeStyle = "#00E5CB"; g.lineCap = "round"; g.beginPath(); g.arc(rx, ry, 44, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.max(0.001, frac)); g.stroke();
  g.fillStyle = "#0A0A1A"; g.font = "30px SFB"; g.textAlign = "center"; g.fillText(Math.round(100 * frac) + "%", rx, ry + 2); g.textAlign = "left";
  filas.forEach((f, i) => { const yf = y + 170 + i * Hf, ap = eo(cl((t - t0 - 0.15 - i * 0.12) / 0.35)); if (ap <= 0) return; const enc = eio(cl((t - f.tOn) / 0.28));
    g.save(); g.globalAlpha = ap; g.translate(40 * (1 - ap), 0);
    g.fillStyle = "#f0f0f4"; g.fillRect(x + 40, yf, w - 80, 2);
    if (enc > 0) { g.fillStyle = `rgba(0,229,203,${(0.09 * enc).toFixed(3)})`; g.beginPath(); g.roundRect(x + 22, yf + 14, w - 44, Hf - 22, 30); g.fill(); }
    // ícono de la fila
    const ix = x + 92, iy = yf + Hf / 2 + 4; g.fillStyle = f.col; g.beginPath(); g.roundRect(ix - 48, iy - 48, 96, 96, 26); g.fill(); g.strokeStyle = "#fff"; g.fillStyle = "#fff"; g.lineWidth = 6; g.lineCap = "round"; g.lineJoin = "round";
    if (f.ico === "chat") { g.beginPath(); g.roundRect(ix - 26, iy - 22, 52, 38, 12); g.stroke(); g.beginPath(); g.moveTo(ix - 12, iy + 16); g.lineTo(ix - 20, iy + 28); g.lineTo(ix, iy + 16); g.stroke(); }
    else if (f.ico === "meta") { [26, 14].forEach(r => { g.beginPath(); g.arc(ix, iy, r, 0, 7); g.stroke(); }); g.beginPath(); g.arc(ix, iy, 4, 0, 7); g.fill(); }
    else { g.beginPath(); g.moveTo(ix - 24, iy - 8); g.lineTo(ix + 10, iy - 22); g.lineTo(ix + 10, iy + 22); g.lineTo(ix - 24, iy + 8); g.closePath(); g.stroke(); g.beginPath(); g.moveTo(ix + 18, iy - 10); g.lineTo(ix + 28, iy - 16); g.moveTo(ix + 18, iy + 10); g.lineTo(ix + 28, iy + 16); g.stroke(); }
    if (enc > 0) { const k = eb(cl((t - f.tOn - 0.1) / 0.3)); g.save(); g.translate(ix + 36, iy - 36); g.scale(cl(k, 0, 1.1), cl(k, 0, 1.1)); g.fillStyle = "#00E5CB"; g.beginPath(); g.arc(0, 0, 18, 0, 7); g.fill(); g.strokeStyle = "#0A0A1A"; g.lineWidth = 4.5; g.beginPath(); g.moveTo(-8, 0); g.lineTo(-2, 6); g.lineTo(9, -6); g.stroke(); g.restore(); }
    g.textAlign = "left"; g.fillStyle = "#0A0A1A"; g.font = "40px SFB"; g.letterSpacing = "-1px"; g.fillText(f.tit, x + 170, yf + 70); g.letterSpacing = "0px";
    const val = f.val ? Math.round(f.val * eo(cl((tq - f.tOn - 0.15) / 1.2))) : 0; g.font = "29px SFM"; g.fillStyle = enc > 0.5 ? "#0A0A1A" : "#8a8a93";
    g.fillText(enc > 0.5 ? f.vivo.replace("#", miles(val)) : f.sub, x + 170, yf + 122);
    if (enc > 0.5 && f.barra) { g.fillStyle = "#ececf1"; g.beginPath(); g.roundRect(x + 170, yf + 150, 420, 10, 5); g.fill(); g.fillStyle = "#00E5CB"; g.beginPath(); g.roundRect(x + 170, yf + 150, 420 * f.barra * eo(cl((tq - f.tOn - 0.15) / 1.2)), 10, 5); g.fill(); }
    // interruptor iOS
    const sx = x + w - 150, sy = yf + Hf / 2 - 4; g.fillStyle = enc > 0 ? `rgb(${Math.round(lerp(229, 0, enc))},${Math.round(lerp(229, 229, enc))},${Math.round(lerp(234, 203, enc))})` : "#e5e5ea"; g.beginPath(); g.roundRect(sx - 56, sy - 34, 112, 68, 34); g.fill();
    g.shadowColor = "rgba(0,0,0,.25)"; g.shadowBlur = 8; g.shadowOffsetY = 3; g.fillStyle = "#fff"; g.beginPath(); g.arc(sx + lerp(-22, 22, enc), sy, 29, 0, 7); g.fill(); g.shadowColor = "transparent";
    g.restore(); });
  g.restore(); }

// ================= VIDEO 8 v3 · acabado de editor (After Effects / Premiere) =================
// desenfoque de movimiento HORIZONTAL para los barridos (filtro SVG en el body; el estándar de CSS solo trae blur redondo)
{ const sv = document.createElementNS("http://www.w3.org/2000/svg", "svg"); sv.setAttribute("width", "0"); sv.setAttribute("height", "0"); sv.style.cssText = "position:absolute;left:0;top:0";
  sv.innerHTML = '<filter id="mbH" x="-5%" y="0" width="110%" height="100%" color-interpolation-filters="sRGB"><feGaussianBlur id="mbHb" stdDeviation="0 0"/></filter>'; document.body.appendChild(sv); }

// capa 3D real (como en After Effects): rota en X/Y/Z y se aleja en Z con perspectiva; malla de homografía (sin pixelado de sesgo)
function carta3D(g, src, o) { const {cx = 540, cy = 960, w, h, rx = 0, ry = 0, rz = 0, z = 0, f = 1700, al = 1, sombra = 0.45, N = 9, sw = src.width || src.naturalWidth, sh = src.height || src.naturalHeight} = o; if (al <= 0.01) return;
  const a = rx * Math.PI / 180, b = ry * Math.PI / 180, c = rz * Math.PI / 180;
  const P = (x, y) => { const X = x * Math.cos(c) - y * Math.sin(c), Y = x * Math.sin(c) + y * Math.cos(c), Y2 = Y * Math.cos(a), Z2 = Y * Math.sin(a), X3 = X * Math.cos(b) + Z2 * Math.sin(b), Z3 = -X * Math.sin(b) + Z2 * Math.cos(b), k = f / (f + Z3 + z); return [cx + X3 * k, cy + Y2 * k]; };
  const q = [P(-w / 2, -h / 2), P(w / 2, -h / 2), P(w / 2, h / 2), P(-w / 2, h / 2)], Hm = _homografia113([[0, 0], [1, 0], [1, 1], [0, 1]], q);
  const M = (s, v) => { const d = Hm[6] * s + Hm[7] * v + 1; return [(Hm[0] * s + Hm[1] * v + Hm[2]) / d, (Hm[3] * s + Hm[4] * v + Hm[5]) / d]; };
  g.save(); g.globalAlpha = al;
  if (sombra > 0) { g.save(); g.filter = "blur(34px)"; g.fillStyle = `rgba(0,0,0,${sombra})`; g.translate(0, 34); g.beginPath(); q.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); g.fill(); g.restore(); }
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) { const s0 = i / N, s1 = (i + 1) / N, v0 = j / N, v1 = (j + 1) / N;
    _tri113(g, src, [[s0 * sw, v0 * sh], [s1 * sw, v0 * sh], [s1 * sw, v1 * sh]], [M(s0, v0), M(s1, v0), M(s1, v1)]);
    _tri113(g, src, [[s0 * sw, v0 * sh], [s1 * sw, v1 * sh], [s0 * sw, v1 * sh]], [M(s0, v0), M(s1, v1), M(s0, v1)]); }
  g.restore(); return q; }

// ventana de navegador (macOS) pintada en su propio lienzo para volar en 3D
function ventanaLienzo(k, im, dom, w) { if (!ok(im)) return null; const bar = 56, hc = Math.round(w * im.naturalHeight / im.naturalWidth), [c, x] = _cv113("vn_" + k, w, hc + bar); x.clearRect(0, 0, w, hc + bar);
  x.save(); x.beginPath(); x.roundRect(0, 0, w, hc + bar, 22); x.clip(); x.fillStyle = "#ececef"; x.fillRect(0, 0, w, bar); x.drawImage(im, 0, bar, w, hc);
  ["#FF5F57", "#FEBC2E", "#28C840"].forEach((cc, i) => { x.fillStyle = cc; x.beginPath(); x.arc(30 + i * 25, bar / 2, 8, 0, 7); x.fill(); });
  x.font = "26px SFM"; const uw = Math.min(w - 220, x.measureText(dom).width + 70); x.fillStyle = "#fff"; x.beginPath(); x.roundRect(w / 2 - uw / 2, 11, uw, bar - 22, 9); x.fill();
  x.fillStyle = "#3a3a40"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(dom, w / 2 + 10, bar / 2 + 1); x.restore(); return c; }

// título por letras (máscara de After Effects): cada letra sube desde su línea base, escalonada, y después un brillo la barre
function letrasGolpe(g, t, o) { const {txt, x = 540, y, fs, fuente = "TG", col = "#fff", t0, paso = 0.035, glow, maxW = 980, brillo = 0.45, colBrillo = "rgba(255,255,255,.9)", al = 1, ls = 0, e0 = 1.25} = o; if (t < t0 || al <= 0) return;
  g.save(); g.font = `${fs}px ${fuente}`; g.letterSpacing = ls + "px"; const k = Math.min(1, maxW / g.measureText(txt).width), F = fs * k; g.font = `${F}px ${fuente}`; const W = g.measureText(txt).width, base = Math.round(F * 0.95) + 40;
  const [c, x2] = _cv113("lg_" + txt + fs, Math.ceil(W) + 160, base + Math.round(F * 0.45)); x2.clearRect(0, 0, c.width, c.height); x2.font = `${F}px ${fuente}`; x2.letterSpacing = ls + "px"; x2.textBaseline = "alphabetic"; x2.textAlign = "center";
  // v2b (Juan: «se ve como cortado»): sin máscara que parta las letras → cada letra cae suave desde arriba con fundido y escala
  let px = 80; [...txt].forEach((ch, i) => { const cw = x2.measureText(ch).width, p = eo(cl((t - t0 - i * paso) / 0.28)); if (p > 0) { x2.save(); x2.globalAlpha = cl(p * 1.6);
      x2.translate(px + cw / 2, base - (1 - p) * F * 0.22); x2.scale(lerp(e0, 1, p), lerp(e0, 1, p)); x2.fillStyle = col; x2.fillText(ch, 0, 0); x2.restore(); } px += cw; });
  const vb = (t - t0 - txt.length * paso - 0.12) / brillo; if (vb > 0 && vb < 1) { x2.save(); x2.globalCompositeOperation = "source-atop"; const sx = lerp(-150, c.width + 150, eio(vb)), gr = x2.createLinearGradient(sx - 140, 0, sx + 140, c.height * 0.4);
    gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.5, colBrillo); gr.addColorStop(1, "rgba(255,255,255,0)"); x2.fillStyle = gr; x2.fillRect(0, 0, c.width, c.height); x2.restore(); }
  if (glow) { g.shadowColor = glow; g.shadowBlur = 42; } g.globalAlpha = al; g.drawImage(c, x - c.width / 2, y - base); g.restore(); }

// polvo con profundidad (bokeh que flota, cerca = grande y rápido) — da aire y volumen a los insertos
function polvo(g, t, o = {}) { const {n = 60, al = 0.5, col = "255,255,255", vel = 1} = o; g.save(); g.globalCompositeOperation = "lighter";
  for (let i = 0; i < n; i++) { const d = 0.25 + 0.75 * R(i * 5 + 1), x = ((R(i * 5 + 2) * 1200 + t * 14 * d * vel + 26 * Math.sin(t * 0.6 + i)) % 1200 + 1200) % 1200 - 60, y = ((R(i * 5 + 3) * 2040 - t * 46 * d * vel) % 2040 + 2040) % 2040 - 60, r = 1.2 + 5.5 * d * d;
    const a = al * (0.3 + 0.7 * R(i * 5 + 4)) * (0.65 + 0.35 * Math.sin(t * 2.1 + i)), gr = g.createRadialGradient(x, y, 0, x, y, r * 3); gr.addColorStop(0, `rgba(${col},${a.toFixed(3)})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr; g.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); }
  g.restore(); }

// rayos de luz volumétricos desde una lámpara (respiran despacio)
function rayosLuz(g, t, x, y, o = {}) { const {al = 0.3, ancho = 0.55, n = 7, largo = 1700, col = "190,255,248"} = o; g.save(); g.globalCompositeOperation = "lighter";
  for (let i = 0; i < n; i++) { const a = Math.PI / 2 + (i / (n - 1) - 0.5) * ancho + 0.03 * Math.sin(t * 0.8 + i), w = 0.018 + 0.03 * R(i + 9), aa = al * (0.4 + 0.6 * R(i + 3)) * (0.75 + 0.25 * Math.sin(t * 1.3 + i * 2));
    const gr = g.createLinearGradient(x, y, x + Math.cos(a) * largo, y + Math.sin(a) * largo); gr.addColorStop(0, `rgba(${col},${aa.toFixed(3)})`); gr.addColorStop(1, `rgba(${col},0)`); g.fillStyle = gr;
    g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a - w) * largo, y + Math.sin(a - w) * largo); g.lineTo(x + Math.cos(a + w) * largo, y + Math.sin(a + w) * largo); g.closePath(); g.fill(); }
  g.restore(); }

// viñeta de cine (bordes que caen suave a oscuro)
function vineta(g, al = 0.35) { if (al <= 0) return; const v = g.createRadialGradient(540, 900, 420, 540, 960, 1180); v.addColorStop(0, "rgba(0,0,0,0)"); v.addColorStop(1, `rgba(0,0,0,${al})`); g.save(); g.fillStyle = v; g.fillRect(0, 0, 1080, 1920); g.restore(); }

// B-roll con rampa de velocidad (arranca rápido y frena: el golpe de After Effects)
function brollRampa(n, t0, t, D = 1.2, o = {}) { const k = Math.round(119 * (1 - Math.pow(1 - cl((t - t0) / D), 2.4))); broll(n, t, t, {...o, desde: Math.min(119, (o.desde0 || 0) + k)}); }

// ================= VIDEO 9 · recetas de las 16 refs de Samuel Eusse (22-nov) =================
function elm(id) { return document.getElementById(id); }
// él en B/N oscurecido (gramática base de las 16 refs): corte SECO, sin fundido
function bnOsc(el, k = 1, br = 0.3) { el.style.filter = k > 0 ? `grayscale(${k.toFixed(2)}) brightness(${lerp(1, br, k).toFixed(3)}) contrast(1.06)` : ""; }
// Da0cxGvRvw7 0:02–0:06: página BLANCA con texto y un resaltador que pinta la frase palabra por palabra (en neutral de Iteria)
function paginaResaltada(g, t, t0, filas, marcas, o = {}) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.35)), x = 90, w = 900, y = (o.y ?? 360) + 70 * (1 - q), lh = 74, h = 190 + filas.length * lh;
  g.save(); g.globalAlpha = cl(v / 0.12); g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 60; g.shadowOffsetY = 24; g.fillStyle = "#FBFAF7"; g.beginPath(); g.roundRect(x, y, w, h, 18); g.fill(); g.shadowColor = "transparent";
  g.fillStyle = "#9a9a9a"; g.font = "700 24px SFB"; g.letterSpacing = "5px"; g.textBaseline = "alphabetic"; g.fillText((o.cabeza || "TENDENCIAS · IA").toUpperCase(), x + 60, y + 78); g.letterSpacing = "0px";
  g.fillStyle = "#e4e4e4"; g.fillRect(x + 60, y + 100, w - 120, 2);
  g.font = "46px ISI"; let k = 0; filas.forEach((ln, r) => { let xx = x + 60; const yy = y + 175 + r * lh; ln.split(" ").forEach(p => { const pw = g.measureText(p + " ").width, m = marcas[k];
      if (m !== undefined && t > m) { const pr = eo(cl((t - m) / 0.2)); g.fillStyle = "rgba(0,229,203,.55)"; g.fillRect(xx - 4, yy - 40, (pw - 4) * pr + 6, 52); }
      g.fillStyle = "#151515"; g.fillText(p, xx, yy); xx += pw; k++; }); });
  g.restore(); }
// Da0cxGvRvw7 0:17 (UNDER blanco→gris + DOG rojo con brillo + línea chica debajo): entra de borroso a nítido en 0,33 s mientras la imagen se oscurece
function tituloBicolor(g, t, t0, a, b, chico, y = 900) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.33)); g.save(); g.globalAlpha = q; if (q < 1) g.filter = `blur(${(14 * (1 - q)).toFixed(1)}px)`;
  g.textAlign = "center"; g.textBaseline = "alphabetic"; g.font = "200px MB"; g.letterSpacing = "-9px"; const wa = g.measureText(a + " ").width, wb = g.measureText(b).width, sc = Math.min(1, 1000 / (wa + wb)), x0 = 540 - (wa + wb) * sc / 2;
  g.translate(x0, y); g.scale(sc, sc); g.textAlign = "left";
  const gr = g.createLinearGradient(0, -170, 0, 10); gr.addColorStop(0, "#FFFFFF"); gr.addColorStop(1, "#8C8C8C"); g.fillStyle = gr; g.fillText(a, 0, 0);
  g.shadowColor = "rgba(255,43,58,.9)"; g.shadowBlur = 50; g.fillStyle = "#FF2B3A"; g.fillText(b, wa, 0); g.restore();
  if (chico) tx(540, y + 90, chico, "italic 46px SFM", "#ffffff", t0 + 0.18, t, {glow: "rgba(0,0,0,.6)", gb: 14}); }
// Da0cxGvRvw7 0:18–0:23 + DbmNyUsxv8z 0:31: entrada de DICCIONARIO: palabra serif con superíndice, línea roja, categoría, sinónimo rojo y definición que se escribe letra a letra
function diccionario(g, t, t0, pal, cat, sinon, defi, y = 640) { const v = t - t0; if (v < 0) return; g.save(); g.textBaseline = "alphabetic"; g.textAlign = "left";
  const q = eo(cl(v / 0.3)); g.globalAlpha = q; g.font = "150px ISI"; g.fillStyle = "#ffffff"; g.shadowColor = "rgba(255,255,255,.35)"; g.shadowBlur = 24; g.fillText(pal, 110, y);
  const w = g.measureText(pal).width; g.font = "60px ISI"; g.fillText("1", 120 + w, y - 86); g.shadowBlur = 0;
  const lp = eo(cl((v - 0.2) / 0.35)); g.fillStyle = "#FF2B3A"; g.fillRect(110, y + 40, 860 * lp, 5);
  if (v > 0.35) { g.font = "italic 36px SFM"; g.fillStyle = "rgba(255,255,255,.65)"; g.fillText(cat, 110, y + 110); g.font = "600 38px SFM"; g.fillStyle = "#FF2B3A"; g.fillText(sinon, 110 + g.measureText(cat + "   ").width, y + 110); }
  const n = Math.floor(cl((v - 0.55) / 1.6) * defi.length); if (n > 0) { g.font = "52px SFM"; g.fillStyle = "#ffffff"; let ln = "", yy = y + 200; for (const p of defi.slice(0, n).split(" ")) { if (g.measureText(ln + p).width > 860) { g.fillText(ln, 110, yy); yy += 66; ln = ""; } ln += p + " "; } g.fillText(ln + ((t * 3) % 1 < 0.5 && n < defi.length ? "|" : ""), 110, yy); }
  g.restore(); }
// Dax4M2AR2nB 0:00–0:16: ícono de la app SOBRE la cabeza (cuadrado redondeado, 30 % del ancho) que cambia por app, con su nombre, y contador «total:» que se teclea dígito a dígito
function iconoSobreCabeza(g, t, apps, x, y, s = 300) { let k = -1; apps.forEach((a, i) => { if (t >= a.t) k = i; }); if (k < 0) return; const a = apps[k], v = t - a.t, q = eb(cl(v / 0.25));
  g.save(); g.translate(x, y + 6 * Math.sin(t * 2.4)); g.scale(cl(q, 0, 1.08), cl(q, 0, 1.08)); g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 40; g.shadowOffsetY = 16;
  g.fillStyle = a.fondo || "#ffffff"; g.beginPath(); g.roundRect(-s / 2, -s / 2, s, s, s * 0.23); g.fill(); g.shadowColor = "transparent";
  const im = elm(a.im); if (ok(im)) { const w = s * 0.62, h = w * im.naturalHeight / im.naturalWidth; g.drawImage(im, -w / 2, -h / 2, w, h); }
  g.fillStyle = "#ffffff"; g.font = "600 40px SFB"; g.textAlign = "center"; g.textBaseline = "top"; g.shadowColor = "rgba(0,0,0,.7)"; g.shadowBlur = 14; g.fillText(a.nombre, 0, s / 2 + 22); g.restore(); }
function contadorTecleado(g, t, tq, apps, x, y) { let tot = 0, last = -9; apps.forEach(a => { if (t >= a.t) { tot += a.precio; last = a.t; } }); if (last < 0) return;
  const s = "$" + tot, n = Math.min(s.length, 1 + Math.floor((tq - last) * 15)), vis = s.slice(0, n);
  g.save(); g.textAlign = "left"; g.textBaseline = "alphabetic"; g.font = "700 42px SFB"; g.fillStyle = "#ffffff"; g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 14; g.fillText("total:", x, y - 120);
  g.font = "130px MB"; g.letterSpacing = "0px"; const w1 = g.measureText("$").width + 6, w2 = g.measureText(vis.slice(1)).width;
  g.shadowColor = "rgba(0,229,203,.85)"; g.shadowBlur = 40; g.fillStyle = "#00E5CB"; g.fillText(vis.slice(0, 1), x, y);
  g.fillStyle = "#ffffff"; g.shadowColor = "rgba(255,255,255,.55)"; g.shadowBlur = 26; g.fillText(vis.slice(1), x + w1, y);
  if (n >= s.length) { g.font = "600 40px SFM"; g.shadowBlur = 10; g.fillText("/mes", x + w1 + w2 + 12, y); } g.restore(); }
// DbZU-dORSz0 0:14 (+densa c02): canvas tipo n8n gris oscuro, nodos con ícono, aristas curvas, el nodo activo se enciende, pulsos que viajan; él en círculo arriba
function canvasAgentes(g, t, t0, nodos, aristas, o = {}) { const v = t - t0; if (v < 0) return; const pan = 6 * Math.sin(v * 0.6), z = 1 + 0.006 * v;
  g.save(); g.fillStyle = "#232327"; g.fillRect(0, 0, 1080, 1920); g.translate(540, 1000); g.scale(z, z); g.translate(-540 + pan, -1000);
  g.fillStyle = "rgba(255,255,255,.08)"; for (let x = 0; x < 1200; x += 40) for (let y = 560; y < 1600; y += 40) { g.beginPath(); g.arc(x, y, 2, 0, 7); g.fill(); }
  const P = Object.fromEntries(nodos.map(n => [n.id, n]));
  aristas.forEach(([a, b, ta, col]) => { const A = P[a], B = P[b], p = eio(cl((t - ta) / 0.35)); if (p <= 0) return; const mx = (A.x + B.x) / 2;
    const curva = s => { const u = 1 - s; return [u * u * u * A.x + 3 * u * u * s * mx + 3 * u * s * s * mx + s * s * s * B.x, u * u * u * A.y + 3 * u * u * s * A.y + 3 * u * s * s * B.y + s * s * s * B.y]; };
    g.strokeStyle = col || "rgba(255,255,255,.45)"; g.lineWidth = 4; g.beginPath(); for (let k = 0; k <= 40 * p; k++) { const [x, y] = curva(k / 40); k ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
    if (p >= 1) for (let k = 0; k < 2; k++) { const s = ((t - ta) * 0.9 + k / 2) % 1, [x, y] = curva(s), gl = g.createRadialGradient(x, y, 0, x, y, 20); gl.addColorStop(0, "rgba(255,255,255,1)"); gl.addColorStop(0.35, "rgba(0,229,203,.9)"); gl.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = gl; g.fillRect(x - 20, y - 20, 40, 40); } });
  nodos.forEach(n => { const q = eb(cl((t - n.t) / 0.3)); if (q <= 0.001) return; const act = n.on !== undefined && t > n.on, w = n.w || 300, h = 120;
    g.save(); g.translate(n.x, n.y); g.scale(cl(q, 0, 1.06), cl(q, 0, 1.06)); g.shadowColor = act ? (n.col || "#00E5CB") : "rgba(0,0,0,.5)"; g.shadowBlur = act ? 44 : 20;
    g.fillStyle = "#33333a"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 22); g.fill(); g.shadowColor = "transparent"; g.lineWidth = act ? 4 : 2; g.strokeStyle = act ? (n.col || "#00E5CB") : "rgba(255,255,255,.18)"; g.stroke();
    g.fillStyle = n.col || "#00E5CB"; g.beginPath(); g.roundRect(-w / 2 + 18, -32, 64, 64, 16); g.fill(); g.fillStyle = "#0A0A1A"; g.font = "34px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(n.ico || "✦", -w / 2 + 50, 2);
    g.textAlign = "left"; g.fillStyle = "#ffffff"; g.font = "600 32px SFB"; g.fillText(n.txt, -w / 2 + 100, n.sub ? -14 : 2); if (n.sub) { g.fillStyle = "rgba(255,255,255,.55)"; g.font = "24px SFM"; g.fillText(n.sub, -w / 2 + 100, 22); }
    if (n.ver) { const vk = n.ver.filter(([tv]) => t >= tv).pop(); if (vk) { g.fillStyle = "#7B5EA7"; g.beginPath(); g.roundRect(w / 2 - 70, -h / 2 - 22, 84, 44, 22); g.fill(); g.fillStyle = "#fff"; g.font = "700 24px SFB"; g.textAlign = "center"; g.fillText(vk[1], w / 2 - 28, -h / 2 + 1); } }
    g.restore(); });
  (o.burbujas || []).forEach(([txt, x, y, ta, d]) => { const q = eb(cl((t - ta) / 0.25)), s = 1 - cl((t - ta - d) / 0.2); if (q <= 0.001 || s <= 0) return; g.save(); g.globalAlpha = s; g.translate(x, y); g.scale(cl(q, 0, 1.08), cl(q, 0, 1.08));
    g.font = "30px SFM"; const w = g.measureText(txt).width + 44; g.fillStyle = "#2C2C2E"; g.beginPath(); g.roundRect(-w / 2, -30, w, 60, 30); g.fill(); g.fillStyle = "#ffffff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, 2); g.restore(); });
  g.restore(); }
// DbrWgk0x71T 0:43 / DbmNyUsxv8z 0:45: tarjetas que entran una por una («uno acá, otro allá, y así sucesivamente»)
function tarjetaApp(g, t, ta, x, y, rot, im, titulo, sub) { const q = eb(cl((t - ta) / 0.28)); if (q <= 0.001) return; g.save(); g.translate(x, y); g.rotate(rot * Math.PI / 180 * (1 + 0.6 * (1 - cl(q)))); g.scale(cl(q, 0, 1.1), cl(q, 0, 1.1));
  g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 40; g.shadowOffsetY = 16; g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(-170, -110, 340, 220, 26); g.fill(); g.shadowColor = "transparent";
  const I = elm(im); if (ok(I)) { const w = 86, h = w * I.naturalHeight / I.naturalWidth; g.drawImage(I, -140, -84, w, h); }
  g.fillStyle = "#111"; g.font = "700 32px SFB"; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillText(titulo, -140, 50); g.fillStyle = "#8a8a8f"; g.font = "26px SFM"; g.fillText(sub, -140, 88); g.restore(); }
// DalzJobx0cf 0:21–0:31: fórmula en serif itálica con brillo que se arma por partes, con rótulos chicos debajo de cada término
function formula(g, t, partes, y = 880) { g.save(); g.textBaseline = "alphabetic"; g.font = "150px ISI"; const ws = partes.map(p => g.measureText(p.s).width + 40), W = ws.reduce((a, b) => a + b, 0), sc = Math.min(1, 980 / W); let x = 540 - W * sc / 2;
  partes.forEach((p, i) => { const q = eo(cl((t - p.t) / 0.25)); if (q > 0) { g.save(); g.translate(x + ws[i] * sc / 2, y + 30 * (1 - q)); g.scale(sc, sc); g.globalAlpha = q; if (q < 1) g.filter = `blur(${(10 * (1 - q)).toFixed(1)}px)`;
      g.textAlign = "center"; g.shadowColor = p.col; g.shadowBlur = 40; g.fillStyle = p.col; g.font = "150px ISI"; g.fillText(p.s, 0, 0); g.shadowBlur = 0;
      if (p.rot) { g.fillStyle = "rgba(255,255,255,.75)"; g.font = "34px SFM"; g.fillText(p.rot, 0, 70); } g.restore(); } x += ws[i] * sc; });
  g.restore(); }
// DbZU-dORSz0 0:27–0:56: tabla de dos columnas en B/N oscuro: títulos, divisoria que crece hacia abajo, cada ítem entra gris, sube un renglón y se pone blanco
function tablaDos(g, t, t0, izq, der, cabI, cabD) { const v = t - t0; if (v < 0) return; g.save(); g.textBaseline = "alphabetic";
  g.font = "700 50px SFB"; g.textAlign = "center"; g.fillStyle = "#FF2B3A"; g.shadowColor = "rgba(255,43,58,.6)"; g.shadowBlur = 20; g.globalAlpha = eo(cl(v / 0.2)); g.fillText(cabI, 290, 470);
  g.fillStyle = "#00E5CB"; g.shadowColor = "rgba(0,229,203,.6)"; g.fillText(cabD, 790, 470); g.shadowBlur = 0; g.globalAlpha = 1;
  const lp = eio(cl((v - 0.1) / 0.6)); g.fillStyle = "rgba(255,255,255,.75)"; g.fillRect(538, 420, 4, 760 * lp);
  const col = (items, cx) => items.forEach((it, i) => { const q = cl((t - it.t) / 0.25); if (q <= 0) return; const y = 600 + i * 120 + 40 * (1 - eo(q)); const c = Math.round(lerp(120, 255, eo(q)));
    g.globalAlpha = cl(q * 3); g.fillStyle = `rgb(${c},${c},${c})`; g.font = "600 46px SFM"; g.fillText(it.s, cx, y); });
  col(izq, 290); col(der, 790); g.restore(); }
// título metálico (plata) que sube desde una ranura con destello (de abogado-0716 tituloMetal, versión Iteria)
function tituloMetalI(g, txt, x, y, fs, t0, t) { const v = t - t0; if (v < 0) return; const p = eo(cl(v / 0.3)); g.save(); g.beginPath(); g.rect(0, y - fs * 1.05, 1080, fs * 1.3); g.clip();
  g.font = `${fs}px MB`; g.letterSpacing = `${-fs * 0.04}px`; const w = g.measureText(txt).width, sc = Math.min(1, 980 / w); g.translate(x, y + fs * 1.1 * (1 - p)); g.scale(sc, sc); g.textAlign = "center"; g.textBaseline = "alphabetic";
  const gr = g.createLinearGradient(0, -fs * 0.8, 0, fs * 0.05); gr.addColorStop(0, "#FFFFFF"); gr.addColorStop(0.45, "#DDE3EA"); gr.addColorStop(0.65, "#8F9BAA"); gr.addColorStop(1, "#F2F5F8");
  g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 24; g.fillStyle = gr; g.fillText(txt, 0, 0); g.restore(); }
// subtítulo como las refs: la palabra aparece seca (sin subir, sin desenfoque) y la frase se va seca
function subsSimples(t) { for (const f of frases) { if (f.el.style.display === "none") continue; f.el.style.filter = "none"; f.el.style.transform = "translate(-50%,-50%)"; f.el.style.opacity = t < f.b ? "1" : "0";
  for (const w of f.palabras) { w.inn.style.transform = "none"; w.inn.style.filter = "none"; w.inn.style.opacity = t >= w.t - 0.03 ? "1" : "0"; } } }
if (!window.__subsSimples) { window.__subsSimples = 1; const _ps = pintarSubs; pintarSubs = function (t) { _ps(t); subsSimples(t); }; }
// DbmNyUsxv8z 0:19 / DbejvL8xi4H 0:03: TARJETA DE VIDEO 9:16 sobre él oscurecido (reel genérico: título, barra de progreso, botón de play, íconos)
function tarjetaVideo(g, t, t0, titulo, x = 540, y = 760, w = 560) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.3)), h = w * 16 / 9, s = lerp(0.6, 1, q);
  g.save(); g.translate(x, y + 60 * (1 - q)); g.scale(s, s); g.globalAlpha = cl(q * 2); g.shadowColor = "rgba(0,0,0,.7)"; g.shadowBlur = 60; g.shadowOffsetY = 24;
  const gr = g.createLinearGradient(0, -h / 2, 0, h / 2); gr.addColorStop(0, "#1a1530"); gr.addColorStop(0.55, "#0A0A1A"); gr.addColorStop(1, "#02020a"); g.fillStyle = gr; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 34); g.fill(); g.shadowColor = "transparent";
  g.save(); g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 34); g.clip(); const lz = g.createRadialGradient(0, -h * 0.1, 10, 0, -h * 0.1, w); lz.addColorStop(0, "rgba(0,229,203,.35)"); lz.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = lz; g.fillRect(-w / 2, -h / 2, w, h);
  g.textAlign = "center"; g.textBaseline = "alphabetic"; g.font = "86px MB"; g.letterSpacing = "-3px"; g.fillStyle = "#ffffff"; titulo.forEach((ln, i) => g.fillText(ln, 0, -h * 0.12 + i * 84)); g.restore();
  g.fillStyle = "rgba(255,255,255,.9)"; g.beginPath(); g.arc(0, h * 0.18, 52, 0, 7); g.fill(); g.fillStyle = "#0A0A1A"; g.beginPath(); g.moveTo(-14, h * 0.18 - 24); g.lineTo(26, h * 0.18); g.lineTo(-14, h * 0.18 + 24); g.closePath(); g.fill();
  g.fillStyle = "rgba(255,255,255,.25)"; g.fillRect(-w / 2 + 30, h / 2 - 50, w - 60, 6); g.fillStyle = "#00E5CB"; g.fillRect(-w / 2 + 30, h / 2 - 50, (w - 60) * cl(v / 2.2), 6);
  g.fillStyle = "#ffffff"; g.font = "600 30px SFB"; g.letterSpacing = "0px"; g.textAlign = "left"; g.fillText("@tendencias.ia", -w / 2 + 30, h / 2 - 80); g.textAlign = "right"; g.font = "28px SFM"; g.fillText("♥ 128 mil", w / 2 - 30, h / 2 - 80);
  g.strokeStyle = "rgba(255,255,255,.18)"; g.lineWidth = 2; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 34); g.stroke(); g.restore(); }
// DbZU-dORSz0 1:47: INTERRUPTOR grande arriba al centro (rojo/apagado), etiqueta encima
function interruptor(g, t, tOff, x, y, etiqueta) { const k = eio(cl((t - tOff) / 0.22)), on = 1 - k, W = 300, H = 160;
  g.save(); g.translate(x, y); g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 40; g.shadowOffsetY = 14;
  g.fillStyle = `rgb(${Math.round(lerp(255, 70, k))},${Math.round(lerp(43, 70, k))},${Math.round(lerp(58, 78, k))})`; g.beginPath(); g.roundRect(-W / 2, -H / 2, W, H, H / 2); g.fill(); g.shadowColor = "transparent";
  if (on > 0.5) { g.shadowColor = "rgba(255,43,58,.9)"; g.shadowBlur = 40; g.strokeStyle = "rgba(255,120,130,.8)"; g.lineWidth = 4; g.stroke(); g.shadowColor = "transparent"; }
  g.fillStyle = "#ffffff"; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 12; g.beginPath(); g.arc(lerp(W / 2 - H / 2, -W / 2 + H / 2, k), 0, H / 2 - 12, 0, 7); g.fill(); g.shadowColor = "transparent";
  g.fillStyle = "#ffffff"; g.font = "700 40px SFB"; g.textAlign = "center"; g.textBaseline = "alphabetic"; g.letterSpacing = "3px"; g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 12; g.fillText(etiqueta, 0, -H / 2 - 30);
  g.font = "800 46px SFB"; g.fillStyle = k > 0.5 ? "#9a9aa2" : "#FF2B3A"; g.fillText(k > 0.5 ? "OFF" : "ON", 0, H / 2 + 62); g.restore(); }
// baldosa de app grande (logo real en cuadrado redondeado + nombre + precio) — para «uno acá, otro allá» sobre B/N
function baldosa(g, t, ta, x, y, im, nombre, s = 200, precio = true) { const q = eb(cl((t - ta) / 0.26)); if (q <= 0.001) return; g.save(); g.translate(x, y); g.scale(cl(q, 0, 1.1), cl(q, 0, 1.1));
  g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 40; g.shadowOffsetY = 14; g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(-s / 2, -s / 2, s, s, s * 0.23); g.fill(); g.shadowColor = "transparent";
  const I = elm(im); if (ok(I)) { const w = s * 0.62, h = w * I.naturalHeight / I.naturalWidth; g.drawImage(I, -w / 2, -h / 2, w, h); }
  g.fillStyle = "#ffffff"; g.font = "700 38px SFB"; g.textAlign = "center"; g.textBaseline = "top"; g.shadowColor = "rgba(0,0,0,.7)"; g.shadowBlur = 12; g.fillText(nombre, 0, s / 2 + 16);
  if (precio) { g.font = "30px SFM"; g.fillStyle = "rgba(255,255,255,.7)"; g.fillText("$20/mes", 0, s / 2 + 60); } g.restore(); }

// ================= VIDEO 9 v2 · lo mejor del arsenal (Apple, UIs reales, 3D, órbitas) + la gramática de las refs nuevas =================
// tarjeta de VIDRIO estilo Apple sobre fondo oscuro (relleno translúcido, reflejo arriba, borde fino, sombra)
function vidrioApple(g, x, y, w, h, r = 36, o = {}) { g.save(); g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 50; g.shadowOffsetY = 20; g.fillStyle = o.tono || "rgba(28,30,46,.78)"; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); g.shadowColor = "transparent";
  const gr = g.createLinearGradient(x, y, x, y + h); gr.addColorStop(0, "rgba(255,255,255,.16)"); gr.addColorStop(0.35, "rgba(255,255,255,.04)"); gr.addColorStop(1, "rgba(255,255,255,.02)"); g.fillStyle = gr; g.fill();
  g.strokeStyle = o.borde || "rgba(255,255,255,.22)"; g.lineWidth = o.grosor || 2; g.stroke(); g.restore(); }
// baldosa de logo en lienzo propio (para orbitar / girar en 3D)
const _TIL = {};
function tileLogo(id, s = 220) { if (_TIL[id]) return _TIL[id]; const im = elm(id); if (!ok(im)) return null; const c = document.createElement("canvas"); c.width = c.height = s + 40; const g = c.getContext("2d");
  g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 24; g.shadowOffsetY = 8; g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(20, 16, s, s, s * 0.23); g.fill(); g.shadowColor = "transparent";
  const w = s * 0.62, h = w * im.naturalHeight / im.naturalWidth; g.drawImage(im, 20 + (s - w) / 2, 16 + (s - h) / 2, w, h); _TIL[id] = c; return c; }
// ChatGPT (UI real, modo oscuro) dentro del iPhone 3D: él teclea la pregunta y la respuesta sale PALABRA POR PALABRA al ritmo de su voz; lo último en negrita turquesa
function appChatGPTSync(preg, tEnvio, pals, desde) { return (g, X, Y, SW, SH, st) => { const t = st.t; g.fillStyle = "#212121"; g.fillRect(X, Y, SW, SH); barraIOS(g, X, Y, SW, "#fff");
  g.fillStyle = "#ececec"; g.font = "36px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("ChatGPT", X + SW / 2 + 20, Y + 150); g.textAlign = "left"; if (ok(lgOpenAI)) { g.save(); g.drawImage(lgOpenAI, X + SW / 2 - 130, Y + 128, 44, 44); g.restore(); }
  g.fillStyle = "#2f2f2f"; g.fillRect(X, Y + 196, SW, 2); let y = Y + 260;
  if (t >= tEnvio) { const q = eb((t - tEnvio) / 0.3); g.save(); g.globalAlpha = cl(q * 2); g.font = "36px SFM"; const L = lineasEn(g, preg, SW - 220, "36px SFM"), w = Math.max(...L.map(l => g.measureText(l).width)) + 56, h = L.length * 48 + 40;
    g.fillStyle = "#303030"; g.beginPath(); g.roundRect(X + SW - 30 - w, y, w, h, 34); g.fill(); g.fillStyle = "#ececec"; L.forEach((l, i) => g.fillText(l, X + SW - 30 - w + 28, y + 44 + i * 48)); g.restore(); y += h + 50; }
  const vis = pals.filter(p => t >= p.t); if (vis.length) { if (ok(lgOpenAI)) { g.save(); g.drawImage(lgOpenAI, X + 30, y - 10, 44, 44); g.restore(); }
    let xx = X + 96, yy = y + 12; const maxX = X + SW - 40; vis.forEach((p, i) => { const fuerte = i >= desde; g.font = fuerte ? "52px SFB" : "46px SFM"; const w = g.measureText(p.s + " ").width; if (xx + w > maxX) { xx = X + 96; yy += 66; }
      g.fillStyle = fuerte ? "#00E5CB" : "#ececec"; if (fuerte) { g.shadowColor = "rgba(0,229,203,.7)"; g.shadowBlur = 18; } g.fillText(p.s, xx, yy); g.shadowBlur = 0; xx += w; });
    if (vis.length < pals.length && (t * 3) % 1 < 0.5) { g.fillStyle = "#ececec"; g.beginPath(); g.arc(xx + 10, yy, 9, 0, 7); g.fill(); } }
  const inY = Y + SH - (st.teclado ? 600 : 0) - 130; g.fillStyle = "#2f2f2f"; g.beginPath(); g.roundRect(X + 24, inY, SW - 48, 100, 50); g.fill(); g.font = "31px SFM"; const ent = st.tecleo || ""; let v_ = ent || "Pregunta lo que quieras"; while (g.measureText(v_).width > SW - 210 && v_.length > 1) v_ = v_.slice(1);
  g.fillStyle = ent ? "#ececec" : "#8e8e8e"; g.fillText(v_, X + 64, inY + 52); g.fillStyle = ent ? "#ececec" : "#676767"; g.beginPath(); g.arc(X + SW - 80, inY + 50, 34, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#212121"; g.lineWidth = 6; g.lineCap = g.lineJoin = "round"; g.beginPath(); g.moveTo(X + SW - 80, inY + 66); g.lineTo(X + SW - 80, inY + 34); g.moveTo(X + SW - 93, inY + 46); g.lineTo(X + SW - 80, inY + 33); g.lineTo(X + SW - 67, inY + 46); g.stroke();
  if (st.teclado) tecladoIOS(g, X, Y, SW, SH, st, "#00E5CB", 600); }; }
// SISTEMA DE AGENTES CORRIENDO (cada uno solo, sin conexión): tarjetas de vidrio con orbe que gira, tarea que se escribe, barra que avanza, contador
function agentesCorriendo(g, t, t0, items) { items.forEach((it, i) => { const v = t - t0 - i * 0.12, q = eb(cl(v / 0.35)); if (q <= 0.001) return; const {x, y} = it, w = 440, h = 250;
  g.save(); g.translate(x + w / 2, y + h / 2 + 8 * Math.sin(t * 1.8 + i)); g.scale(cl(q, 0, 1.06), cl(q, 0, 1.06)); g.translate(-(x + w / 2), -(y + h / 2)); g.globalAlpha = cl(q * 2.5);
  vidrioApple(g, x, y, w, h, 34); if (it.ico) icoApp(g, it.ico, x + 62, y + 62, 60); else orbeIA(g, x + 62, y + 62, 24, t + i, 1);
  g.fillStyle = "#fff"; g.font = "700 34px SFB"; g.textBaseline = "middle"; g.textAlign = "left"; g.fillText(it.nombre, x + 106, y + 52); g.fillStyle = "rgba(255,255,255,.55)"; g.font = "24px SFM"; g.fillText(it.empresa, x + 106, y + 86);
  const tareas = it.tareas, k = Math.floor((t * 0.9 + i * 0.37)) % tareas.length, tk = tareas[k], ph = (t * 0.9 + i * 0.37) % 1, n = Math.floor(cl(ph / 0.5) * tk.length);
  g.fillStyle = "#e9eaf2"; g.font = "28px SFM"; g.fillText(tk.slice(0, n) + (ph < 0.5 && (t * 4) % 1 < 0.5 ? "▍" : ""), x + 30, y + 148);
  g.fillStyle = "rgba(255,255,255,.12)"; g.beginPath(); g.roundRect(x + 30, y + 190, w - 60, 12, 6); g.fill(); g.fillStyle = it.col; g.beginPath(); g.roundRect(x + 30, y + 190, (w - 60) * (0.15 + 0.85 * ph), 12, 6); g.fill();
  g.save(); g.translate(x + w - 52, y + 52); g.rotate(t * 5 + i); g.strokeStyle = it.col; g.lineWidth = 5; g.lineCap = "round"; g.beginPath(); g.arc(0, 0, 16, 0, 4.4); g.stroke(); g.restore(); g.restore(); }); }
// ÓRBITA 3D de logos alrededor de él (como la del abogado que le gustó): los de atrás pasan DETRÁS de su silueta
function orbitaLogos(g, t, t0, cx, cy, ids, mate, n, o = {}) { const v = t - t0; if (v < 0) return; const N = ids.length, rx = o.rx || 470, ry = o.ry || 140, w0 = o.w || 230, ent = eo(cl(v / 0.5)), giro = (o.vel || 1.6) * v, R = lerp(1.8, 1, ent);
  const inc = o.incl || 0, P = ids.map((id, i) => { const a = giro + i * Math.PI * 2 / N, z = Math.cos(a), ex = rx * R * Math.sin(a), ey = ry * R * z; return {c: tileLogo(id), i, x: cx + ex * Math.cos(inc) - ey * Math.sin(inc), y: cy + ex * Math.sin(inc) + ey * Math.cos(inc), z}; }).sort((p, q) => p.z - q.z);
  const pinta = p => { if (!p.c) return; const s = lerp(0.55, 1.15, (p.z + 1) / 2), w = w0 * s; g.save(); g.globalAlpha = cl(v / 0.25); if (p.z < 0.1) g.filter = `blur(${(3 * (0.1 - p.z) / 1.1).toFixed(1)}px) brightness(${lerp(0.6, 1, (p.z + 1) / 2).toFixed(2)})`;
    g.translate(p.x, p.y); g.rotate(0.12 * Math.sin(t * 1.3 + p.i)); g.drawImage(p.c, -w / 2, -w / 2, w, w); g.restore(); };
  P.filter(p => p.z < 0).forEach(pinta); if (mate) persRecorte(g, t, n, mate);
  g.save(); g.strokeStyle = "rgba(0,229,203,.6)"; g.lineWidth = 3; g.shadowColor = "rgba(0,229,203,.9)"; g.shadowBlur = 16; g.globalAlpha = ent; g.beginPath(); g.ellipse(cx, cy, rx * R, ry * R, inc, 0, Math.PI); g.stroke(); g.restore();
  P.filter(p => p.z >= 0).forEach(pinta); }
// ECOSISTEMA: anillo 3D de apps que gira alrededor del núcleo (logo de Iteria en un orbe); al conectarse salen haces de luz con partículas que viajan al centro
function ecoAnillo(g, t, t0, ids, tConn, o = {}) { const v = t - t0; if (v < 0) return; const cx = o.cx || 540, cy = o.cy || 1080, rx = o.rx || 400, ry = o.ry || 150, N = ids.length, giro = 0.55 * v, ent = eo(cl(v / 0.6));
  const P = ids.map((id, i) => { const a = giro + i * Math.PI * 2 / N, z = Math.cos(a), tl = t0 + 0.25 + i * 0.22; return {id, i, a, x: cx + rx * Math.sin(a) * lerp(1.6, 1, ent), y: cy + ry * z - 40 * Math.sin(a), z, q: eb(cl((t - tl) / 0.35))}; });
  const nucleo = () => { const s = 1 + 0.04 * Math.sin(t * 4); orbeIA(g, cx, cy - 10, 92 * s, t, ent); };
  const logoN = () => { if (!ok(imLogo)) return; g.save(); g.globalAlpha = ent; g.globalCompositeOperation = "screen"; g.drawImage(imLogo, cx - 150, cy - 160, 300, 300); g.restore(); };
  const haz = p => { const pc = eio(cl((t - tConn - p.i * 0.12) / 0.4)); if (pc <= 0) return; g.save(); g.globalCompositeOperation = "lighter"; const gr = g.createLinearGradient(p.x, p.y, cx, cy); gr.addColorStop(0, "rgba(0,229,203,.0)"); gr.addColorStop(0.3, "rgba(0,229,203,.75)"); gr.addColorStop(1, "rgba(160,130,255,.9)");
    g.strokeStyle = gr; g.lineWidth = 6; g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(lerp(p.x, cx, pc), lerp(p.y, cy, pc)); g.stroke();
    if (pc >= 1) for (let k = 0; k < 3; k++) { const s = ((t - tConn) * 1.2 + k / 3 + p.i * 0.17) % 1, x = lerp(p.x, cx, s), y = lerp(p.y, cy, s), gl = g.createRadialGradient(x, y, 0, x, y, 22); gl.addColorStop(0, "rgba(255,255,255,1)"); gl.addColorStop(0.35, "rgba(0,229,203,.9)"); gl.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = gl; g.fillRect(x - 22, y - 22, 44, 44); }
    g.restore(); };
  const tile = p => { const c = tileLogo(p.id); if (!c || p.q <= 0.001) return; const s = lerp(0.62, 1.12, (p.z + 1) / 2) * cl(p.q, 0, 1.1), w = 210 * s; g.save(); if (p.z < 0) g.filter = `brightness(${lerp(0.55, 1, (p.z + 1) / 2).toFixed(2)})`; g.drawImage(c, p.x - w / 2, p.y - w / 2, w, w); g.restore(); };
  const atras = P.filter(p => p.z < 0), frente = P.filter(p => p.z >= 0);
  atras.forEach(haz); atras.forEach(tile); nucleo(); frente.forEach(haz); logoN(); frente.forEach(tile);
  g.save(); g.strokeStyle = "rgba(255,255,255,.18)"; g.lineWidth = 2; g.beginPath(); g.ellipse(cx, cy, rx, ry, 0, 0, 7); g.stroke(); g.restore(); }
// ventana tipo macOS de una «app de IA de otra empresa» (para «uno acá, otro allá»): en su propio lienzo para volar en 3D
function ventanaAgente(k, titulo, tipo, col) { const key = "va_" + k; if (_C113[key]) return _C113[key]; const [c, g] = _cv113(key, 520, 380); g.clearRect(0, 0, 520, 380);
  g.fillStyle = "#1c1d24"; g.beginPath(); g.roundRect(0, 0, 520, 380, 26); g.fill(); g.fillStyle = "#2a2b33"; g.beginPath(); g.roundRect(0, 0, 520, 62, [26, 26, 0, 0]); g.fill();
  ["#FF5F57", "#FEBC2E", "#28C840"].forEach((cc, i) => { g.fillStyle = cc; g.beginPath(); g.arc(28 + i * 26, 31, 8, 0, 7); g.fill(); });
  g.fillStyle = "#e8e8ee"; g.font = "600 26px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(titulo, 290, 32); g.textAlign = "left";
  if (tipo === 0) { [[30, 100, 300, "#33343d"], [190, 170, 300, col], [30, 240, 260, "#33343d"]].forEach(([x, y, w, f]) => { g.fillStyle = f; g.beginPath(); g.roundRect(x, y, w, 52, 26); g.fill(); }); }
  else if (tipo === 1) { for (let i = 0; i < 8; i++) { const h = 40 + 140 * R(i + k * 3); g.fillStyle = i % 3 ? "#3a3b46" : col; g.fillRect(40 + i * 56, 330 - h, 36, h); } }
  else { [110, 175, 240].forEach((y, i) => { g.fillStyle = "#2c2d36"; g.beginPath(); g.roundRect(40, y, 440, 46, 12); g.fill(); g.fillStyle = "#77778a"; g.font = "22px SFM"; g.fillText(["Correo", "Contraseña", "Plan: $20/mes"][i], 60, y + 24); }); g.fillStyle = col; g.beginPath(); g.roundRect(40, 305, 440, 50, 14); g.fill(); g.fillStyle = "#0A0A1A"; g.font = "700 24px SFB"; g.textAlign = "center"; g.fillText("Iniciar sesión", 260, 331); }
  g.strokeStyle = "rgba(255,255,255,.14)"; g.lineWidth = 2; g.beginPath(); g.roundRect(1, 1, 518, 378, 26); g.stroke(); return c; }
// LÍMITE: barra de neón que se llena hasta el tope y se ROMPE (grietas + esquirlas + destello)
function barraLimite(g, t, t0, tRompe, y = 1560) { const v = t - t0; if (v < 0) return; const x0 = 150, w = 780, p = eio(cl(v / Math.max(0.3, tRompe - t0))), rp = t - tRompe;
  g.save(); g.fillStyle = "#ffffff"; g.font = "700 32px SFB"; g.letterSpacing = "6px"; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillText("TU LÍMITE", x0, y - 40); g.textAlign = "right"; g.fillText(Math.round(100 * p) + "%", x0 + w, y - 40); g.letterSpacing = "0px";
  if (rp < 0) { g.fillStyle = "rgba(255,255,255,.14)"; g.beginPath(); g.roundRect(x0, y, w, 36, 18); g.fill(); g.shadowColor = "rgba(255,43,58,.9)"; g.shadowBlur = 30; g.fillStyle = "#FF2B3A"; g.beginPath(); g.roundRect(x0, y, w * p, 36, 18); g.fill(); }
  else { for (let i = 0; i < 26; i++) { const a = R(i) * 6.28, d = 60 + 700 * eo(cl(rp / 0.8)) * (0.4 + R(i + 5)), px = x0 + w * R(i + 9) + Math.cos(a) * d * 0.5, py = y + 18 + Math.sin(a) * d * 0.4 + 300 * rp * rp;
      g.save(); g.globalAlpha = 1 - cl(rp / 1.0); g.translate(px, py); g.rotate(a + rp * 6); g.fillStyle = i % 3 ? "#FF2B3A" : "#ffffff"; g.fillRect(-14, -9, 28 + 20 * R(i + 2), 18); g.restore(); }
    if (rp < 0.25) { g.globalAlpha = 1 - rp / 0.25; g.fillStyle = "#ffffff"; g.fillRect(0, 0, 1080, 1920); } }
  g.restore(); }

// ================= VIDEO 10 · Black Friday con IA (22-nov) =================
const _rr = i => { const s = Math.sin(i * 12.9898 + 78.233) * 43758.5453; return s - Math.floor(s); };
// tarjeta tipo GOOGLE TRENDS (UI real en blanco sobre él en B/N): «antes» la línea va plana; «hoy» se dispara hasta 100
const _TRD = (() => { const P = []; for (let i = 0; i <= 90; i++) { const x = i / 90; const v = x < 0.64 ? 5 + 4 * _rr(i) + 2 * Math.sin(i * 0.9) : 7 + 93 * Math.pow((x - 0.64) / 0.36, 2.4); P.push([x, Math.min(100, v)]); } return P; })();
function tarjetaTrends(g, t, t0, pPlano, pSube, o = {}) { const v = t - t0; if (v < 0) return; const q = eb(cl(v / 0.35)), x = 80, y = o.y ?? 430, w = 920, h = 640;
  const zz = 1 + 0.18 * (o.zoom || 0); g.save(); g.globalAlpha = cl(q * 2.5); g.translate(540, y + h / 2); g.scale(cl(q, 0, 1.05), cl(q, 0, 1.05)); g.translate(-540, -(y + h / 2)); g.translate(400, y + h - 120); g.scale(zz, zz); g.translate(-400, -(y + h - 120));
  g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 60; g.shadowOffsetY = 24; g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(x, y, w, h, 36); g.fill(); g.shadowColor = "transparent";
  const lg = elm("lgGoogle"); if (ok(lg)) g.drawImage(lg, x + 40, y + 36, 50, 50 * lg.naturalHeight / lg.naturalWidth);
  g.fillStyle = "#5f6368"; g.font = "34px SFM"; g.textBaseline = "middle"; g.textAlign = "left"; g.fillText("Trends", x + 104, y + 62);
  g.fillStyle = "#4285F4"; g.beginPath(); g.arc(x + 54, y + 140, 11, 0, 7); g.fill(); g.fillStyle = "#202124"; g.font = "700 40px SFB"; g.fillText("inteligencia artificial", x + 80, y + 140);
  g.fillStyle = "#5f6368"; g.font = "26px SFM"; g.fillText("Interés a lo largo del tiempo · Colombia", x + 40, y + 196);
  const cx0 = x + 90, cx1 = x + w - 50, cy0 = y + 250, cy1 = y + h - 90, X = p => lerp(cx0, cx1, p), Y = val => lerp(cy1, cy0, val / 100);
  g.strokeStyle = "#e8eaed"; g.lineWidth = 2; [0, 50, 100].forEach(val => { g.beginPath(); g.moveTo(cx0, Y(val)); g.lineTo(cx1, Y(val)); g.stroke(); g.fillStyle = "#80868b"; g.font = "22px SFM"; g.textAlign = "right"; g.fillText(String(val), cx0 - 14, Y(val)); });
  g.textAlign = "center"; g.fillStyle = "#80868b"; g.font = "24px SFM"; [["2019", 0.02], ["2021", 0.3], ["2023", 0.58], ["2025", 0.84]].forEach(([s, p]) => g.fillText(s, X(p), cy1 + 40));
  const fin = 0.64 * cl(pPlano) + 0.36 * cl(pSube), pts = _TRD.filter(p => p[0] <= fin + 1e-6); if (pts.length > 1) {
    const gr = g.createLinearGradient(0, cy0, 0, cy1); gr.addColorStop(0, "rgba(66,133,244,.28)"); gr.addColorStop(1, "rgba(66,133,244,0)"); g.fillStyle = gr; g.beginPath(); g.moveTo(X(pts[0][0]), cy1); pts.forEach(p => g.lineTo(X(p[0]), Y(p[1]))); g.lineTo(X(pts[pts.length - 1][0]), cy1); g.closePath(); g.fill();
    g.strokeStyle = "#4285F4"; g.lineWidth = 6; g.lineJoin = g.lineCap = "round"; if (pSube > 0) { g.shadowColor = "rgba(66,133,244,.6)"; g.shadowBlur = 18; } g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(X(p[0]), Y(p[1])) : g.moveTo(X(p[0]), Y(p[1]))); g.stroke(); g.shadowBlur = 0;
    const L = pts[pts.length - 1], lx = X(L[0]), ly = Y(L[1]); let px_ = lx, py_ = ly; if (pSube >= 1 && o.tRompe !== undefined) { const pr = eo(cl((t - o.tRompe) / 0.22)); if (pr > 0) { px_ = lx + 30 * pr; py_ = lerp(ly, 150, pr); g.save(); g.strokeStyle = "#00E5CB"; g.lineWidth = 9; g.lineCap = "round"; g.shadowColor = "rgba(0,229,203,.95)"; g.shadowBlur = 30; g.beginPath(); g.moveTo(lx, ly); g.lineTo(px_, py_); g.stroke(); g.restore(); } }
    g.fillStyle = pSube >= 1 ? "#00E5CB" : "#4285F4"; g.beginPath(); g.arc(px_, py_, 13, 0, 7); g.fill();
    if (pSube >= 1) { const qq = eb(cl((t - o.tTope) / 0.3)); if (qq > 0.001) _pildora113(g, "100 · HOY", Math.min(790, px_ - 190), py_ + 85, {fondo: "#00E5CB", col: "#0A0A1A", fs: 44, esc: cl(qq, 0, 1.1)}); } }
  if (o.etiqueta && pSube <= 0) { const qq = eb(cl((t - o.tEt) / 0.3)); if (qq > 0.001) _pildora113(g, o.etiqueta, X(0.32), Y(38), {fondo: "#202124", col: "#ffffff", fs: 28, esc: cl(qq, 0, 1.1)}); }
  g.restore(); }
// reloj GIGANTE de madrugada sobre su B-roll nocturno: corre de 11:47 p. m. a 3:12 a. m. (un valor por cuadro final: tq)
function relojGigante(g, tq, t0, t1, y, rojo = 0) { const m = Math.round(lerp(23 * 60 + 47, 27 * 60 + 12, eio(cl((tq - t0) / (t1 - t0))))), hh = Math.floor(m / 60) % 24, mm = m % 60, h12 = hh % 12 || 12, am = hh < 12;
  const s = `${h12}:${String(mm).padStart(2, "0")}`; g.save(); g.textAlign = "center"; g.textBaseline = "alphabetic"; g.font = "330px TG"; g.letterSpacing = "4px";
  g.shadowColor = rojo > 0 ? `rgba(255,43,58,${(0.9 * rojo).toFixed(2)})` : "rgba(0,229,203,.55)"; g.shadowBlur = 60; g.fillStyle = "#ffffff"; g.fillText(s, 540, y); g.shadowBlur = 0;
  g.font = "700 70px SFB"; g.letterSpacing = "2px"; g.fillStyle = "#ffffff"; g.shadowColor = "rgba(0,0,0,.8)"; g.shadowBlur = 20; g.fillText(am ? "a. m." : "p. m.", 540, y + 100); g.shadowBlur = 0;
  g.font = "40px SFM"; g.letterSpacing = "0px"; g.fillStyle = "rgba(255,255,255,.85)"; g.fillText(am ? "sábado, 29 de noviembre" : "viernes, 28 de noviembre", 540, y - 372); g.restore(); }
// notificación de iOS (vidrio claro, ícono REAL de la app, hora a la derecha; «hace 9 h» en rojo)
function notiApple(g, cx, y, w, app, titulo, txt, hora, q, o = {}) { if (q <= 0.001) return; g.save(); g.globalAlpha = cl(q * 2) * (o.al ?? 1); g.translate(cx, y - 70 * (1 - cl(q))); const k = cl(q, 0, 1.04); g.scale(k, k);
  const h = 142; g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 44; g.shadowOffsetY = 16; g.fillStyle = "rgba(242,242,247,.92)"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 40); g.fill(); g.shadowColor = "transparent";
  icoApp(g, app, -w / 2 + 64, 0, 86); g.textAlign = "left"; g.textBaseline = "middle"; g.fillStyle = "#111114"; g.font = "700 31px SFB"; g.fillText(titulo, -w / 2 + 128, -22);
  g.font = "29px SFM"; g.fillStyle = "#3c3c43"; g.fillText(txt, -w / 2 + 128, 22); g.textAlign = "right"; g.font = (o.horaRoja ? "700 25px SFB" : "24px SFM"); g.fillStyle = o.horaRoja ? "#FF2B3A" : "#8a8a8e"; g.fillText(hora, w / 2 - 30, -22); g.restore(); }
// ANILLOS de actividad de Apple que se cierran en 100 % (widget que le gustó en el VIDEO 9)
function anillosApple(g, tq, t0, t1, cx, cy, r) { const p = eio(cl((tq - t0) / (t1 - t0))); g.save(); g.lineCap = "round";
  [[r, 64, "#00E5CB", "#7BFFEA", 1], [r - 78, 52, "#7B5EA7", "#B49BE0", 1.12], [r - 144, 42, "#FF2B3A", "#FF8A94", 1.25]].forEach(([rr, lw, c1, c2, vel]) => { const pp = cl(p * vel);
    g.lineWidth = lw; g.strokeStyle = c1 + "33"; g.beginPath(); g.arc(cx, cy, rr, 0, 7); g.stroke(); if (pp <= 0) return;
    const gr = g.createLinearGradient(cx - rr, cy - rr, cx + rr, cy + rr); gr.addColorStop(0, c1); gr.addColorStop(1, c2); g.strokeStyle = gr; g.shadowColor = c1; g.shadowBlur = pp >= 1 ? 34 : 14;
    g.beginPath(); g.arc(cx, cy, rr, -Math.PI / 2, -Math.PI / 2 + 6.2832 * pp); g.stroke(); g.shadowBlur = 0; });
  g.fillStyle = "#ffffff"; g.font = `${Math.round(r * 0.55)}px TG`; g.letterSpacing = "2px"; g.textAlign = "center"; g.textBaseline = "middle"; if (p >= 1) { g.shadowColor = "rgba(0,229,203,.9)"; g.shadowBlur = 40; }
  g.fillText(Math.round(100 * p) + "%", cx, cy + 8); g.restore(); }
// sticker que cae y GOLPEA sobre la letra gigante (como SIN sobre LÍMITES, VIDEO 9)
function stickerGolpe(g, t, ts, txt, x, y, o = {}) { const v = t - ts; if (v < 0) return; const q = eo(cl(v / 0.12)), k = lerp(1.8, 1, q), fs = o.fs || 96;
  g.save(); g.translate(x, y - 160 * (1 - q)); g.rotate(o.rot ?? -0.1); g.scale(k, k); g.globalAlpha = cl(q * 3) * (o.al ?? 1); g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 24; g.shadowOffsetY = 8;
  g.font = `${fs}px TG`; g.letterSpacing = `${fs * 0.01}px`; const w = g.measureText(txt).width + fs * 0.55, h = fs * 1.15; g.fillStyle = o.fondo || "#00E5CB"; g.fillRect(-w / 2, -h / 2, w, h); g.shadowColor = "transparent";
  g.strokeStyle = "#0A0A1A"; g.lineWidth = 7; g.strokeRect(-w / 2, -h / 2, w, h); g.fillStyle = o.col || "#0A0A1A"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 0, fs * 0.05); g.restore(); }
// los AÑOS PASADOS caen uno tras otro (Tusker gigante en B/N) y el último se tacha en rojo
function anosCaen(g, t, items, tTacha, y = 960) { let k = -1; items.forEach((a, i) => { if (t >= a[1]) k = i; }); if (k < 0) return;
  items.forEach(([s, ta], i) => { if (i > k) return; const q = eo(cl((t - ta) / 0.16)), sube = items.slice(i + 1).reduce((acc, b) => acc + eo(cl((t - b[1]) / 0.16)), 0); if (sube > 1.6) return;
    g.save(); g.globalAlpha = cl(q * 3) * (1 - sube * 0.55); g.textAlign = "center"; g.textBaseline = "alphabetic"; g.font = "360px TG"; g.letterSpacing = "6px"; const yy = y - 300 * sube + 90 * (1 - q);
    if (i === k) { g.shadowColor = "rgba(255,255,255,.4)"; g.shadowBlur = 40; } g.fillStyle = i === k ? "#ffffff" : "rgba(255,255,255,.45)"; g.translate(540, yy); g.scale(lerp(1.3, 1, q), lerp(1.3, 1, q)); g.fillText(s, 0, 0); g.restore(); });
  const p = eio(cl((t - tTacha) / 0.22)); if (p > 0) { g.save(); g.strokeStyle = "#FF2B3A"; g.lineWidth = 34; g.lineCap = "round"; g.shadowColor = "rgba(255,43,58,.9)"; g.shadowBlur = 30; g.beginPath(); g.moveTo(170, y - 110); g.lineTo(lerp(170, 910, p), y - 110 - 70 * p); g.stroke(); g.restore(); } }
// ---- tarjetas UI REALES que entran en 3D, una por palabra («por comentario, por pauta, por un clic, hacerle seguimiento») ----
const _W10 = 640, _H10 = 600;
function tarjetaIG(t, ta, tResp) { const [c, g] = _cv113("v10_ig", _W10, _H10); g.clearRect(0, 0, _W10, _H10); g.save(); g.beginPath(); g.roundRect(0, 0, _W10, _H10, 34); g.clip(); g.fillStyle = "#000000"; g.fillRect(0, 0, _W10, _H10);
  icoApp(g, "ig", 52, 50, 52); g.fillStyle = "#fff"; g.font = "700 30px SFB"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("Comentarios", 92, 50); g.fillStyle = "rgba(255,255,255,.14)"; g.fillRect(0, 96, _W10, 2);
  g.fillStyle = "#111"; g.fillRect(30, 120, 160, 160); g.fillStyle = "#fff"; g.font = "54px TG"; g.textAlign = "center"; g.fillText("BLACK", 110, 175); g.fillStyle = "#00E5CB"; g.fillText("FRIDAY", 110, 228); g.fillStyle = "#FF2B3A"; g.font = "700 26px SFB"; g.fillText("-40 %", 110, 262);
  g.textAlign = "left"; g.fillStyle = "#fff"; g.font = "700 28px SFB"; g.fillText("tutienda", 214, 150); g.fillStyle = "rgba(255,255,255,.7)"; g.font = "26px SFM"; g.fillText("Solo este viernes", 214, 190); g.fillText("1.284 me gusta", 214, 232);
  const av = (x, y, col, l) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, 26, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "700 26px SFB"; g.textAlign = "center"; g.fillText(l, x, y + 1); g.textAlign = "left"; };
  av(56, 350, "#7B5EA7", "L"); g.fillStyle = "#fff"; g.font = "700 28px SFB"; g.fillText("laura.m", 96, 336); g.font = "30px SFM"; g.fillText("¿Precio? ¿Hay envío?", 96, 374); g.fillStyle = "rgba(255,255,255,.5)"; g.font = "22px SFM"; g.fillText("2 s · Responder", 96, 408);
  if (t >= tResp) { const tk = tecleo("¡Hola Laura! Te escribí al DM", tResp, tResp + 0.55, t); g.fillStyle = "#00E5CB"; g.beginPath(); g.arc(126, 474, 24, 0, 7); g.fill(); const lo = elm("imLogo"); if (ok(lo)) g.drawImage(lo, 104, 452, 44, 44);
    g.fillStyle = "#fff"; g.font = "700 26px SFB"; g.fillText("tutienda", 164, 462); g.font = "28px SFM"; g.fillText(tk.txt + ((t * 4) % 1 < 0.5 && tk.txt.length < 29 ? "▍" : ""), 164, 498);
    const qq = eb(cl((t - tResp - 0.6) / 0.3)); if (qq > 0.001) _pildora113(g, "Respondido por tu agente IA · 2 s", 320, 560, {fondo: "#00E5CB", col: "#0A0A1A", fs: 24, esc: cl(qq, 0, 1.08)}); }
  g.restore(); return c; }
function tarjetaAds(t, ta, tq) { const [c, g] = _cv113("v10_ads", _W10, _H10); g.clearRect(0, 0, _W10, _H10); g.save(); g.beginPath(); g.roundRect(0, 0, _W10, _H10, 34); g.clip(); g.fillStyle = "#ffffff"; g.fillRect(0, 0, _W10, _H10);
  const lm = elm("lgMeta"); if (ok(lm)) g.drawImage(lm, 32, 30, 56, 56 * lm.naturalHeight / lm.naturalWidth); g.fillStyle = "#1c2b33"; g.font = "700 30px SFB"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("Administrador de anuncios", 100, 52);
  g.fillStyle = "#e4e6eb"; g.fillRect(0, 100, _W10, 2); g.fillStyle = "#1877F2"; g.beginPath(); g.roundRect(32, 132, 72, 40, 20); g.fill(); g.fillStyle = "#fff"; g.beginPath(); g.arc(84, 152, 15, 0, 7); g.fill();
  g.fillStyle = "#1c2b33"; g.font = "700 32px SFB"; g.fillText("Campaña · Black Friday", 124, 152); g.fillStyle = "#31A24C"; g.beginPath(); g.arc(134, 200, 8, 0, 7); g.fill(); g.fillStyle = "#606770"; g.font = "24px SFM"; g.fillText("Activa · Clientes potenciales", 152, 200);
  const p = eo(cl((tq - ta - 0.15) / 1.2)), met = [["Alcance", Math.round(48210 * p)], ["Clics", Math.round(1932 * p)], ["Leads", Math.round(214 * p)]];
  met.forEach(([k, v], i) => { const x = 32 + i * 196; g.fillStyle = i === 2 ? "#E7F3FF" : "#f5f6f7"; g.beginPath(); g.roundRect(x, 250, 180, 130, 18); g.fill(); g.fillStyle = "#606770"; g.font = "24px SFM"; g.fillText(k, x + 20, 284);
    g.fillStyle = i === 2 ? "#1877F2" : "#1c2b33"; g.font = "700 40px SFB"; g.fillText(miles(v), x + 20, 336); });
  for (let i = 0; i < 9; i++) { const hh = (40 + 120 * Math.pow((i + 1) / 9, 1.6)) * eo(cl((tq - ta - 0.1 - i * 0.06) / 0.3)); g.fillStyle = i === 8 ? "#1877F2" : "#c9dcf7"; g.beginPath(); g.roundRect(40 + i * 64, 560 - hh, 44, hh, 8); g.fill(); }
  g.restore(); return c; }
function tarjetaCompra(t, ta, tClic) { const [c, g] = _cv113("v10_compra", _W10, _H10); g.clearRect(0, 0, _W10, _H10); g.save(); g.beginPath(); g.roundRect(0, 0, _W10, _H10, 34); g.clip(); g.fillStyle = "#ffffff"; g.fillRect(0, 0, _W10, _H10);
  g.fillStyle = "#f2f2f4"; g.fillRect(0, 0, _W10, 300); const b = elm("imCelular"); if (ok(b)) g.drawImage(b, 190, 20, 260, 260);
  _pildora113(g, "-25 %", 90, 60, {fondo: "#FF2B3A", col: "#fff", fs: 28}); g.textAlign = "left"; g.textBaseline = "middle"; g.fillStyle = "#111"; g.font = "700 34px SFB"; g.fillText("Celular Pro 256 GB", 36, 346);
  g.fillStyle = "#8a8a8e"; g.font = "28px SFM"; g.fillText("$389.900", 36, 392); g.fillStyle = "#8a8a8e"; g.fillRect(36, 392, g.measureText("$389.900").width, 3); g.fillStyle = "#111"; g.font = "700 40px SFB"; g.fillText("$289.900", 200, 392);
  const cl_ = t >= tClic, pr = cl_ ? 1 - 0.06 * Math.sin(Math.PI * cl((t - tClic) / 0.18)) : 1; g.save(); g.translate(320, 480); g.scale(pr, pr); g.fillStyle = cl_ ? "#0A0A1A" : "#111"; g.beginPath(); g.roundRect(-284, -50, 568, 100, 50); g.fill();
  g.fillStyle = "#fff"; g.font = "700 36px SFB"; g.textAlign = "center"; g.fillText(cl_ ? "¡Listo! ✓" : "Comprar", 0, 2); g.restore();
  if (cl_) { const v = t - tClic; if (v < 0.5) { g.strokeStyle = `rgba(0,229,203,${(1 - v / 0.5).toFixed(2)})`; g.lineWidth = 6; g.beginPath(); g.arc(380, 492, 20 + 160 * v, 0, 7); g.stroke(); } }
  const ax = lerp(560, 380, eio(cl((t - ta - 0.05) / Math.max(0.1, tClic - ta - 0.05)))), ay = lerp(590, 492, eio(cl((t - ta - 0.05) / Math.max(0.1, tClic - ta - 0.05)))); _cursor113(g, ax, ay, 1.3);
  g.restore(); return c; }
function tarjetaSeguimiento(t, tiempos) { const [c, g] = _cv113("v10_seg", _W10, _H10); g.clearRect(0, 0, _W10, _H10); vidrioApple(g, 0, 0, _W10, _H10, 34, {tono: "rgba(22,24,38,.92)", borde: "rgba(0,229,203,.55)", grosor: 3});
  orbeIA(g, 62, 62, 26, t, 1); g.fillStyle = "#fff"; g.font = "700 32px SFB"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText("Seguimiento automático", 108, 52); g.fillStyle = "rgba(255,255,255,.55)"; g.font = "24px SFM"; g.fillText("Tu agente IA · laura.m", 108, 88);
  [["Día 1", "Mensaje de bienvenida"], ["Día 3", "Recordatorio del carrito"], ["Día 5", "Compró $289.900"]].forEach(([d, s], i) => { const y = 190 + i * 132, ti = tiempos[i], on = t >= ti; g.fillStyle = "rgba(255,255,255,.06)"; g.beginPath(); g.roundRect(28, y - 52, _W10 - 56, 104, 22); g.fill();
    g.fillStyle = "rgba(255,255,255,.55)"; g.font = "700 24px SFB"; g.fillText(d.toUpperCase(), 56, y - 18); g.fillStyle = i === 2 && on ? "#00E5CB" : "#fff"; g.font = (i === 2 ? "700 " : "") + "30px SFM"; g.fillText(s, 56, y + 20);
    const cx = _W10 - 80; if (t > ti - 0.35 && !on) { g.save(); g.translate(cx, y); g.rotate(t * 9); g.strokeStyle = "#00E5CB"; g.lineWidth = 6; g.lineCap = "round"; g.beginPath(); g.arc(0, 0, 22, 0, 4.4); g.stroke(); g.restore(); }
    if (on) { const qq = eb(cl((t - ti) / 0.25)); g.save(); g.translate(cx, y); g.scale(cl(qq, 0, 1.1), cl(qq, 0, 1.1)); g.fillStyle = "#00E5CB"; g.beginPath(); g.arc(0, 0, 28, 0, 7); g.fill(); g.strokeStyle = "#0A0A1A"; g.lineWidth = 7; g.lineCap = g.lineJoin = "round"; g.beginPath(); g.moveTo(-11, 1); g.lineTo(-3, 9); g.lineTo(12, -8); g.stroke(); g.restore(); } });
  return c; }
// PILA 3D: la tarjeta nueva entra desde la derecha girando; las anteriores se van hacia atrás (como capas de After Effects)
function pilaUI(g, t, cartas) { const vis = cartas.filter(k => t >= k.ta); vis.forEach((k, i) => { const atras = vis.slice(i + 1).reduce((a, b) => a + eio(cl((t - b.ta) / 0.4)), 0); if (atras > 2.2) return; const q = eo(cl((t - k.ta) / 0.42));
    carta3D(g, k.c(), {cx: lerp(1300, 540, q) - 150 * atras, cy: 760 - 40 * atras, w: _W10 * 1.25, h: _H10 * 1.25, ry: lerp(-55, -6, q) + 16 * atras, rx: 4, rz: lerp(8, 0, q), z: lerp(500, 0, q) + 420 * atras, al: cl(q * 3) * (1 - 0.32 * atras), sombra: 0.6}); }); }
// cuenta regresiva tipo reloj de aeropuerto (vidrio oscuro); los segundos bajan con tq
function cuentaRegresiva(g, tq, t0, y, k = 1, al = 1) { const v = tq - t0; if (v < 0 || al <= 0) return; const q = eb(cl(v / 0.35)), tot = 4 * 86400 + 23 * 3600 + 59 * 60 + 58 - Math.floor(v * 3), d = Math.floor(tot / 86400), h = Math.floor(tot / 3600) % 24, m = Math.floor(tot / 60) % 60, s = tot % 60;
  g.save(); g.globalAlpha = cl(q * 2) * al; g.translate(540, y); g.scale(k * cl(q, 0, 1.06), k * cl(q, 0, 1.06)); g.textAlign = "center"; g.textBaseline = "middle";
  g.fillStyle = "#ffffff"; g.font = "700 40px SFB"; g.letterSpacing = "14px"; g.fillText("FALTAN", 0, -190); g.letterSpacing = "0px";
  [[d, "DÍAS"], [h, "HORAS"], [m, "MIN"], [s, "SEG"]].forEach(([n, l], i) => { const x = -345 + i * 230; vidrioApple(g, x - 100, -130, 200, 220, 30, {tono: "rgba(18,20,30,.9)", borde: i === 3 ? "rgba(255,43,58,.8)" : "rgba(255,255,255,.2)", grosor: i === 3 ? 3 : 2});
    g.fillStyle = "rgba(0,0,0,.35)"; g.fillRect(x - 100, -22, 200, 3); g.fillStyle = i === 3 ? "#FF2B3A" : "#ffffff"; g.font = "170px TG"; g.fillText(String(n).padStart(2, "0"), x, -12); g.fillStyle = "rgba(255,255,255,.6)"; g.font = "700 24px SFB"; g.letterSpacing = "4px"; g.fillText(l, x, 132); g.letterSpacing = "0px"; });
  g.restore(); }

// ÓRBITA 3D de OBJETOS del banco alrededor de él (como la del abogado que le gustó): los de atrás pasan DETRÁS de su silueta
function orbitaObjs(g, t, t0, cx, cy, ids, mate, n, o = {}) { const v = t - t0; if (v < 0) return; const N = ids.length, rx = o.rx || 430, ry = o.ry || 130, w0 = o.w || 300, ent = eo(cl(v / 0.5)), giro = (o.vel || 1.3) * v + (o.fase || 0), R = lerp(1.7, 1, ent), inc = o.incl || 0;
  const P = ids.map((id, i) => { const a = giro + i * Math.PI * 2 / N, z = Math.cos(a), ex = rx * R * Math.sin(a), ey = ry * R * z; return {im: elm(id), i, x: cx + ex * Math.cos(inc) - ey * Math.sin(inc), y: cy + ex * Math.sin(inc) + ey * Math.cos(inc), z}; }).sort((p, q) => p.z - q.z);
  const pinta = p => { if (!ok(p.im)) return; const s = lerp(0.6, 1.15, (p.z + 1) / 2), w = w0 * s, h = w * p.im.naturalHeight / p.im.naturalWidth; g.save(); g.globalAlpha = cl(v / 0.25); if (p.z < 0.1) g.filter = `blur(${(3 * (0.1 - p.z) / 1.1).toFixed(1)}px) brightness(${lerp(0.55, 1, (p.z + 1) / 2).toFixed(2)})`;
    g.translate(p.x, p.y); g.rotate(0.15 * Math.sin(t * 1.3 + p.i)); g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 34; g.shadowOffsetY = 16; g.drawImage(p.im, -w / 2, -h / 2, w, h); g.restore(); };
  P.filter(p => p.z < 0).forEach(pinta); persRecorte(g, t, n, mate, o.filtro); P.filter(p => p.z >= 0).forEach(pinta); }
// rayas de velocidad (hiperespacio de verdad: 70 rayas gruesas con estela, desde el centro hacia afuera)
function rayasVel(g, t, u, cx = 540, cy = 900, al = 1) { if (al <= 0) return; g.save(); g.lineCap = "round"; g.globalCompositeOperation = "lighter"; const ac = 1 + 2.5 * cl(u / 0.8);
  for (let i = 0; i < 72; i++) { const a = _rr(i) * Math.PI * 2, v = (t * 0.9 * ac + _rr(i + 40)) % 1, r0 = 120 + 1500 * v * v, L = (80 + 700 * v) * (0.6 + 0.4 * ac), w = 3 + 6 * v;
    const gr = g.createLinearGradient(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0, cx + Math.cos(a) * (r0 + L), cy + Math.sin(a) * (r0 + L)); const c = i % 3 ? "255,255,255" : "0,229,203";
    gr.addColorStop(0, `rgba(${c},0)`); gr.addColorStop(1, `rgba(${c},${(al * (0.25 + 0.6 * v)).toFixed(2)})`); g.strokeStyle = gr; g.lineWidth = w; g.beginPath(); g.moveTo(cx + Math.cos(a) * r0, cy + Math.sin(a) * r0); g.lineTo(cx + Math.cos(a) * (r0 + L), cy + Math.sin(a) * (r0 + L)); g.stroke(); }
  g.restore(); }
// envío MASIVO: burbujas de WhatsApp disparadas desde el celular hacia la cámara (crecen, se abren y se desvanecen)
function burbujasMasivas(g, t, t0, cx, cy, n = 28) { const v = t - t0; if (v < 0) return; const TX = ["20 % OFF", "Solo hoy", "Black Friday", "Tu carrito te espera", "-40 %", "¡Últimas unidades!"];
  const CAR = [[270, 520], [810, 600], [250, 780], [830, 860], [300, 1010], [790, 480], [560, 1040], [230, 640]]; for (let i = 0; i < n; i++) { const ti = i * 0.17, p = (v - ti) / 1.0; if (p <= 0 || p >= 1) continue; const [tx_, ty_] = CAR[i % CAR.length], x = lerp(cx, tx_, eo(p)), y = lerp(cy, ty_, eo(p)), k = lerp(0.3, 1.15, eo(p)), al = cl(p * 5) * (1 - cl((p - 0.72) / 0.28));
    g.save(); g.globalAlpha = al; g.translate(x, y); g.scale(k, k); g.font = "600 30px SFB"; const s = TX[i % TX.length], w = g.measureText(s).width + 56; g.shadowColor = "rgba(0,0,0,.4)"; g.shadowBlur = 20;
    g.fillStyle = i % 4 ? "#DCF8C6" : "#25D366"; g.beginPath(); g.roundRect(-w / 2, -32, w, 64, 26); g.fill(); g.shadowColor = "transparent"; g.fillStyle = "#0A0A1A"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(s, 0, 2); g.restore(); } }

// ================= VIDEO 11 · «Ya no vendemos agentes: vendemos ECOSISTEMAS» (25-nov) =================
// Lo que dice, literal y en UIs reales/vidrio Apple: enviados de Gmail, tarjetas de agente por empresa, API KEY con candado, MCP desconectado,
// chats «No entregado», choque con chispas, rejilla de empresas y el interruptor «Pasarse a la IA» que el cursor no se atreve a activar.
const _EMP11 = ["Clínica Santa Ana", "Constructora del Huila", "Ferretería El Tornillo", "Hotel Plaza Neiva", "Distribuidora Andina", "Colegio San José", "Inmobiliaria Prado",
  "Restaurante La 14", "Óptica Visión", "Laboratorio Bioanalítica", "Transportes del Sur", "Agencia Viajes Opita", "Gimnasio Pulse", "Moda Urbana", "Concesionario Motor",
  "Dental Sonríe", "Café Origen", "Notaría Segunda", "Seguros Alianza", "Panadería Trigal", "Droguería Salud+", "Taller Autofix", "Spa Bambú", "Veterinaria Huellitas"];
const _COL11 = ["#00E5CB", "#7B5EA7", "#0A0A1A", "#3b7ddd", "#FF2B3A", "#1c1c1e"];
function gmailEnviados(g, t, t0, o = {}) { const v = t - t0; if (v < 0) return; const al = o.al ?? 1, tq = Math.floor(t * 30 + 0.5 + 1e-6) / 30, vq = tq - t0;
  g.save(); g.globalAlpha = al; g.fillStyle = "#ffffff"; g.fillRect(0, 0, 1080, 1920);
  const RH = 168, top = 420, s = 160 * vq + 900 * Math.pow(Math.max(0, vq - 0.35), 1.8);   // baja despacio y se acelera
  g.save(); g.beginPath(); g.rect(0, top, 1080, 1920 - top); g.clip();
  for (let k = Math.floor(s / RH) - 1; k < Math.floor(s / RH) + 11; k++) { if (k < 0) continue; const y = top + k * RH - s, emp = _EMP11[k % _EMP11.length], col = _COL11[k % _COL11.length];
    g.fillStyle = col; g.beginPath(); g.arc(96, y + RH / 2, 42, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "600 38px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(emp[0], 96, y + RH / 2 + 2);
    g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "#1f1f1f"; g.font = "600 36px SFB"; g.fillText("Para: " + emp, 170, y + 56);
    g.fillStyle = "#5f6368"; g.font = "30px SFM"; g.textAlign = "right"; g.fillText("9:" + String(41 - (k % 30)).padStart(2, "0"), 1040, y + 56); g.textAlign = "left";
    g.fillStyle = "#1f1f1f"; g.font = "600 32px SFB"; g.fillText("Propuesta Iteria · Sistemas de IA", 170, y + 100);
    g.fillStyle = "#5f6368"; g.font = "30px SFM"; g.fillText("Hola, te ofrecemos todo un ecosistema de IA…", 170, y + 140);
    g.strokeStyle = "#ececec"; g.lineWidth = 2; g.beginPath(); g.moveTo(170, y + RH); g.lineTo(1080, y + RH); g.stroke(); }
  g.restore();
  // barra superior real: hora, buscador, «Enviados»
  g.fillStyle = "#ffffff"; g.fillRect(0, 0, 1080, top); g.fillStyle = "#1f1f1f"; g.font = "600 34px SFB"; g.fillText("9:41", 70, 70);
  g.fillStyle = "#eaf1fb"; g.beginPath(); g.roundRect(40, 120, 1000, 110, 55); g.fill(); g.fillStyle = "#444746"; g.font = "36px SFM"; g.fillText("Buscar en el correo", 190, 188);
  if (ok(lgGmail)) { const w = 70, h = w * lgGmail.naturalHeight / lgGmail.naturalWidth; g.drawImage(lgGmail, 90, 175 - h / 2, w, h); }
  g.fillStyle = "#00E5CB"; g.beginPath(); g.arc(970, 175, 38, 0, 7); g.fill(); g.fillStyle = "#0A0A1A"; g.font = "700 34px SFB"; g.textAlign = "center"; g.fillText("I", 970, 188); g.textAlign = "left";
  g.fillStyle = "#444746"; g.font = "600 30px SFB"; g.fillText("ENVIADOS", 70, 320);
  // contador de enviados (cuantizado por cuadro: todo60 no lo duplica)
  const n = Math.min(1627, Math.round(1627 * eio(cl(vq / (o.dur || 1.9))))); const q = eb(cl(v / 0.3));
  g.save(); g.translate(800, 312); g.scale(cl(q, 0, 1.08), cl(q, 0, 1.08)); g.fillStyle = "#0A0A1A"; g.beginPath(); g.roundRect(-210, -46, 420, 92, 46); g.fill();
  g.fillStyle = "#00E5CB"; g.font = "800 46px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(miles(n) + " enviados", 0, 3); g.restore(); g.restore(); }
// tarjeta de AGENTE (vidrio Apple): orbe + tipo de agente + la empresa que lo vende + estado
function tarjetaAgente(g, x, y, o) { const {w = 470, h = 330, tipo, empresa, letra, estado, colEst = "#00E5CB", qEst = 0, al = 1, ok11 = true} = o; if (al <= 0.01) return;
  g.save(); g.globalAlpha = al; vidrioApple(g, x, y, w, h, 40); orbeIA(g, x + 80, y + 80, 34, o.t || 0, 1);
  g.fillStyle = "rgba(255,255,255,.6)"; g.font = "600 26px SFB"; g.letterSpacing = "4px"; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillText("AGENTE DE IA", x + 140, y + 70);
  g.letterSpacing = "0px"; g.fillStyle = "#fff"; g.font = "800 44px SFB"; g.fillText(tipo, x + 140, y + 122);
  g.fillStyle = "#ffffff"; g.beginPath(); g.roundRect(x + 40, y + 160, 84, 84, 22); g.fill(); g.fillStyle = "#0A0A1A"; g.font = "800 56px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(letra, x + 82, y + 205);
  g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "rgba(255,255,255,.85)"; g.font = "600 36px SFB"; g.fillText("vendido por", x + 145, y + 192); g.fillStyle = "#fff"; g.font = "800 40px SFB"; g.fillText(empresa, x + 145, y + 238);
  if (qEst > 0.001) { g.save(); g.translate(x + w / 2, y + h - 36); const k = cl(qEst, 0, 1.08); g.scale(k, k); g.fillStyle = colEst; g.beginPath(); g.roundRect(-150, -30, 300, 60, 30); g.fill();
    g.fillStyle = colEst === "#FF2B3A" ? "#fff" : "#0A0A1A"; g.font = "800 32px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(estado, 0, 2); g.restore(); }
  g.restore(); }
// candado dibujado (cuerpo + arco que baja al cerrarse)
function candado11(g, x, y, s, cierre, col = "#ffffff") { g.save(); g.translate(x, y); g.strokeStyle = col; g.lineWidth = s * 0.13; g.lineCap = "round";
  const off = s * 0.3 * (1 - cierre); g.beginPath(); g.moveTo(-s * 0.3, -s * 0.06 - off); g.lineTo(-s * 0.3, -s * 0.2 - off); g.arc(0, -s * 0.2 - off, s * 0.3, Math.PI, 0); g.lineTo(s * 0.3, cierre > 0.5 ? -s * 0.06 : -s * 0.2); g.stroke();
  g.fillStyle = col; g.beginPath(); g.roundRect(-s * 0.46, -s * 0.08, s * 0.92, s * 0.7, s * 0.12); g.fill(); g.fillStyle = "#0A0A1A"; g.beginPath(); g.arc(0, s * 0.22, s * 0.09, 0, 7); g.fill(); g.restore(); }
// API KEY / MCP bloqueados (vidrio): la llave enmascarada + candado que se cierra · el enchufe MCP partido con chispa
function bloqueo11(g, t, x, y, o) { const {tipo, tA, tLock, w = 900, h = 270} = o; const q = eb(cl((t - tA) / 0.3)); if (q <= 0.001) return; const lk = eio(cl((t - tLock) / 0.25));
  g.save(); g.translate(x + w / 2, y + h / 2); const k = cl(q, 0, 1.06); g.scale(k, k); g.translate(-w / 2, -h / 2); g.globalAlpha = cl(q * 2);
  vidrioApple(g, 0, 0, w, h, 40, {borde: lk > 0.5 ? "rgba(255,43,58,.85)" : "rgba(255,255,255,.22)", grosor: lk > 0.5 ? 4 : 2});
  g.fillStyle = "rgba(255,255,255,.6)"; g.font = "600 28px SFB"; g.letterSpacing = "6px"; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillText(tipo === "api" ? "API KEY" : "MCP · MODEL CONTEXT PROTOCOL", 50, 70); g.letterSpacing = "0px";
  if (tipo === "api") { g.fillStyle = "#fff"; g.font = "600 52px SFM"; g.fillText("sk-live-••••••••••••••", 50, 150); candado11(g, w - 120, 120, 110, lk, lk > 0.5 ? "#FF2B3A" : "#ffffff"); }
  else { const sep = 30 + 60 * lk, intento = lk < 0.05 ? 18 * Math.max(0, Math.sin((t - tA) * 9)) : 0;
    g.strokeStyle = "rgba(255,255,255,.55)"; g.lineWidth = 10; g.beginPath(); g.moveTo(0, 145); g.lineTo(w / 2 - 260 - sep, 145); g.moveTo(w / 2 + 260 + sep, 145); g.lineTo(w, 145); g.stroke();
    g.fillStyle = "#fff"; g.beginPath(); g.roundRect(w / 2 - 260 - sep + intento, 110, 200, 70, 18); g.fill(); g.fillRect(w / 2 - 60 - sep + intento, 128, 34, 12); g.fillRect(w / 2 - 60 - sep + intento, 160, 34, 12);
    g.beginPath(); g.roundRect(w / 2 + 60 + sep - intento, 110, 200, 70, 18); g.fill(); g.fillStyle = "#1c1c1e"; g.beginPath(); g.roundRect(w / 2 + 60 + sep - intento, 126, 22, 16, 4); g.roundRect(w / 2 + 60 + sep - intento, 154, 22, 16, 4); g.fill();
    g.fillStyle = "#0A0A1A"; g.font = "800 30px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("Agente X", w / 2 - 160 - sep + intento, 146); g.fillText("Agente Y", w / 2 + 170 + sep - intento, 146); g.textAlign = "left"; g.textBaseline = "alphabetic";
    if (lk > 0.05) { g.strokeStyle = "#FF2B3A"; g.lineWidth = 12; g.lineCap = "round"; const c = 35 * cl(lk); g.beginPath(); g.moveTo(w / 2 - c, 145 - c); g.lineTo(w / 2 + c, 145 + c); g.moveTo(w / 2 + c, 145 - c); g.lineTo(w / 2 - c, 145 + c); g.stroke(); } }
  if (lk > 0.5) { g.fillStyle = "#FF2B3A"; g.font = "800 34px SFB"; g.fillText(tipo === "api" ? "🔒 No la comparten" : "Sin conexión", 50, h - 40); }
  g.restore(); }
// chat de agente a agente: el mensaje sale (burbuja azul) y queda «No entregado» en rojo
function chatNoEntregado(g, t, x, y, o) { const {de, para, txt, tEnv, tFail, w = 900} = o; const q = eb(cl((t - tEnv + 0.25) / 0.3)); if (q <= 0.001) return;
  g.save(); g.globalAlpha = cl(q * 2); vidrioApple(g, x, y, w, 330, 40, {tono: "rgba(12,13,20,.86)"});
  orbeIA(g, x + 70, y + 70, 30, t, 1);
  g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "#fff"; g.font = "700 34px SFB"; g.fillText("Para: " + para, x + 120, y + 62); g.fillStyle = "rgba(255,255,255,.5)"; g.font = "26px SFM"; g.fillText("De: " + de, x + 120, y + 96);
  const bq = eb(cl((t - tEnv) / 0.25)); if (bq > 0.001) { g.save(); g.font = "34px SFM"; const tw = Math.min(w - 160, g.measureText(txt).width + 64), bx = x + w - 40 - tw, by = y + 140; g.translate(bx + tw, by + 40); g.scale(cl(bq, 0, 1.06), cl(bq, 0, 1.06)); g.translate(-(bx + tw), -(by + 40));
    g.fillStyle = "#0A84FF"; g.beginPath(); g.roundRect(bx, by, tw, 80, 40); g.fill(); g.fillStyle = "#fff"; g.textBaseline = "middle"; g.fillText(txt, bx + 32, by + 42); g.restore(); }
  const fq = eo(cl((t - tFail) / 0.2)); if (fq > 0.001) { g.globalAlpha = cl(q * 2) * fq; g.fillStyle = "#FF2B3A"; g.beginPath(); g.arc(x + w - 300, y + 268, 18, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "800 26px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("!", x + w - 300, y + 269);
    g.fillStyle = "#FF2B3A"; g.font = "700 30px SFB"; g.textAlign = "left"; g.fillText("No entregado", x + w - 270, y + 270); }
  g.restore(); }
// chispas del choque (deterministas)
function chispas11(g, t, t0, x, y, n = 40) { const v = t - t0; if (v < 0 || v > 0.7) return; g.save(); g.globalCompositeOperation = "lighter";
  for (let i = 0; i < n; i++) { const a = R(i * 7 + 3) * 6.283, sp = 500 + 900 * R(i * 5 + 1), d = sp * v, px = x + Math.cos(a) * d, py = y + Math.sin(a) * d + 600 * v * v, q = 1 - v / 0.7;
    g.strokeStyle = i % 3 ? `rgba(255,200,120,${q.toFixed(2)})` : `rgba(255,255,255,${q.toFixed(2)})`; g.lineWidth = 3 + 3 * R(i); g.beginPath(); g.moveTo(px, py); g.lineTo(px - Math.cos(a) * 30, py - Math.sin(a) * 30); g.stroke(); }
  g.restore(); }
// rejilla de empresas (las 1.600 que contactaron): fichas de vidrio con un edificio; en «la mayoría» casi todas quedan en rojo «con miedo»
function rejillaEmpresas(g, t, t0, tMay, o = {}) { const v = t - t0; if (v < 0) return; const C = 6, F = o.F || 7, S = 150, gx = (1080 - C * S) / 2 + S / 2, gy = o.y || 520;
  for (let i = 0; i < C * F; i++) { const c = i % C, f = Math.floor(i / C), q = eb(cl((v - 0.012 * i) / 0.25)); if (q <= 0.001) continue; const x = gx + c * S, y = gy + f * S, roja = R(i * 13 + 5) < 0.78, m = roja ? eio(cl((t - tMay - 0.015 * i) / 0.2)) : 0;
    g.save(); g.translate(x, y); g.scale(cl(q, 0, 1.08), cl(q, 0, 1.08)); g.fillStyle = m > 0 ? `rgba(${Math.round(lerp(28, 120, m))},${Math.round(lerp(30, 16, m))},${Math.round(lerp(46, 26, m))},.85)` : "rgba(28,30,46,.8)";
    g.strokeStyle = m > 0.5 ? "rgba(255,43,58,.9)" : "rgba(255,255,255,.2)"; g.lineWidth = 2; g.beginPath(); g.roundRect(-62, -62, 124, 124, 24); g.fill(); g.stroke();
    g.fillStyle = m > 0.5 ? "#FF6B76" : "#00E5CB"; g.fillRect(-26, -34, 52, 66); g.fillStyle = "rgba(10,10,26,.9)"; for (let r = 0; r < 3; r++) for (let k = 0; k < 2; k++) g.fillRect(-18 + k * 22, -26 + r * 20, 14, 12); g.restore(); } }
// interruptor iOS «Pasarse a la IA» APAGADO + cursor que se acerca, tiembla y se devuelve (nunca hace clic)
function toggleDuda(g, t, t0, x, y, etiqueta) { const v = t - t0; if (v < 0) return; const q = eb(cl(v / 0.3)), W = 300, H = 160;
  g.save(); g.translate(x, y); g.scale(1.4 * cl(q, 0, 1.06), 1.4 * cl(q, 0, 1.06)); g.shadowColor = "rgba(0,0,0,.55)"; g.shadowBlur = 40; g.fillStyle = "#3a3a42"; g.beginPath(); g.roundRect(-W / 2, -H / 2, W, H, H / 2); g.fill(); g.shadowColor = "transparent";
  g.fillStyle = "#fff"; g.beginPath(); g.arc(-W / 2 + H / 2, 0, H / 2 - 12, 0, 7); g.fill();
  g.font = "700 42px SFB"; g.textAlign = "center"; g.letterSpacing = "2px"; g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 12; g.fillText(etiqueta, 0, -H / 2 - 34); g.letterSpacing = "0px"; g.restore();
  // el cursor: se acerca, duda (tiembla) y se aleja; vuelve a intentarlo
  const ciclo = (v % 1.4) / 1.4, acerca = ciclo < 0.45 ? eio(ciclo / 0.45) : ciclo < 0.7 ? 1 : 1 - eio((ciclo - 0.7) / 0.3), tiembla = ciclo > 0.45 && ciclo < 0.7 ? 6 * Math.sin(v * 70) : 0;
  const cx = lerp(x + 420, x + 100, acerca) + tiembla, cy = lerp(y + 400, y + 120, acerca);
  g.save(); g.translate(cx, cy); g.scale(2.2, 2.2); g.fillStyle = "#fff"; g.strokeStyle = "#000"; g.lineWidth = 2; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 34); g.lineTo(9, 26); g.lineTo(16, 40); g.lineTo(22, 37); g.lineTo(15, 23); g.lineTo(26, 23); g.closePath(); g.fill(); g.stroke(); g.restore(); }
// fichas de servicios (la «gama»): vidrio con ícono real + nombre, entran una por golpe en rejilla 2×3
function gamaServicios(g, t, t0, o = {}) { const IT = [["wa", "Agente WhatsApp"], ["crm", "CRM con IA"], ["ig", "Agente Instagram"], ["gm", "Correo automático"], ["web", "Web + SEO"], ["tel", "Llamadas con IA"]];
  IT.forEach(([k, n], i) => { const v = t - t0 - i * 0.16, q = eo(cl(v / 0.32)); if (q <= 0.001) return; const c = i % 2, f = Math.floor(i / 2), x = 80 + c * 480, y = (o.y || 420) + f * 330, sal = o.tSal ? eio(cl((t - o.tSal - i * 0.03) / 0.35)) : 0;
    const k3 = lerp(2.4, 1, q) * lerp(1, 0.12, sal), rz = (1 - q) * (i % 2 ? 0.25 : -0.25), cx = lerp(x + 220, 540, sal), cy = lerp(y + 140, o.ySal || 900, sal);
    g.save(); g.translate(cx, cy); g.rotate(rz); g.scale(k3, k3); g.translate(-(x + 220), -(y + 140)); g.globalAlpha = cl(q * 1.6) * (1 - 0.6 * sal); if (q < 0.95) g.filter = `blur(${(10 * (1 - q)).toFixed(1)}px)`;
    vidrioApple(g, x, y, 440, 280, 40); if (k === "tel") { g.save(); g.translate(x + 110, y + 140); g.fillStyle = "#34C759"; g.beginPath(); g.roundRect(-60, -60, 120, 120, 28); g.fill(); g.strokeStyle = "#fff"; g.lineWidth = 15; g.lineCap = "round"; g.beginPath(); g.arc(0, 0, 30, 0.75 * Math.PI, 1.75 * Math.PI); g.stroke(); g.fillStyle = "#fff"; g.beginPath(); g.ellipse(-26, 22, 13, 9, 0.8, 0, 7); g.ellipse(22, -26, 13, 9, 0.8, 0, 7); g.fill(); g.restore(); } else icoApp(g, k, x + 110, y + 140, 120, 1);
    g.fillStyle = "#fff"; g.font = "700 38px SFB"; g.textAlign = "left"; g.textBaseline = "middle";
    const pal = n.split(" "); g.fillText(pal[0], x + 195, y + 118); g.fillStyle = "rgba(255,255,255,.75)"; g.font = "34px SFM"; g.fillText(pal.slice(1).join(" "), x + 195, y + 166); g.restore(); }); }

// ---- VIDEO 11 v1b (crítico independiente: «el centro es una diapositiva de tarjetas», «ya viste la órbita y el núcleo 3 veces») ----
// letra gigante (Tusker) con brillo: la X / la Y de las empresas
function letraG(g, ch, x, y, fs, col, glow, k = 1, al = 1, rot = 0) { if (al <= 0.01) return; g.save(); g.globalAlpha = al; g.translate(x, y); g.rotate(rot); g.scale(k, k); g.font = `${fs}px TG`; g.textAlign = "center"; g.textBaseline = "alphabetic";
  g.shadowColor = glow; g.shadowBlur = 60; g.fillStyle = col; g.fillText(ch, 0, 0); g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 24; g.fillText(ch, 0, 0); g.restore(); }
// ecosistema que se ARMA (no órbita): las apps llegan desde los bordes, se acomodan alrededor del núcleo y se unen entre sí con luz
function ecoArma(g, t, t0, tLink, cx, cy, o = {}) { const IT = ["wa", "ig", "gm", "crm", "web", "ia"], N = IT.length, rx = o.rx || 330, ry = o.ry || 150, s0 = o.s || 120;
  const P = IT.map((k, i) => { const a = -Math.PI / 2 + i * Math.PI * 2 / N, tx_ = cx + rx * Math.cos(a), ty_ = cy + ry * Math.sin(a), fx = cx + 760 * Math.cos(a + 0.6), fy = 2150 + 120 * Math.sin(a), q = eo(cl((t - t0 - i * 0.07) / 0.4));
    return {k, x: lerp(fx, tx_, q), y: lerp(fy, ty_, q), q}; });
  const pl = eio(cl((t - tLink) / 0.4)); if (pl > 0) { g.save(); g.globalCompositeOperation = "lighter"; g.lineCap = "round";
    P.forEach((p, i) => { const nx = P[(i + 1) % N]; g.strokeStyle = `rgba(123,94,167,${(0.8 * pl).toFixed(2)})`; g.lineWidth = 5; g.shadowColor = "#7B5EA7"; g.shadowBlur = 18; g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(lerp(p.x, nx.x, pl), lerp(p.y, nx.y, pl)); g.stroke();
      g.strokeStyle = `rgba(0,229,203,${(0.9 * pl).toFixed(2)})`; g.lineWidth = 6; g.shadowColor = "#00E5CB"; g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(lerp(p.x, cx, pl), lerp(p.y, cy, pl)); g.stroke();
      if (pl >= 1) { const s = ((t - tLink) * 1.3 + i / N) % 1; g.fillStyle = "#E9FFFC"; g.beginPath(); g.arc(lerp(p.x, cx, s), lerp(p.y, cy, s), 8, 0, 7); g.fill(); } }); g.restore(); }
  const qo = eb(cl((t - t0 - 0.3) / 0.35)); orbeIA(g, cx, cy, 70 * cl(qo, 0, 1.1), t, cl(qo * 2));
  if (ok(imLogoA) && qo > 0.01) { g.save(); g.globalAlpha = cl(qo * 2); g.fillStyle = "rgba(5,6,12,.85)"; g.beginPath(); g.arc(cx, cy, 72, 0, 7); g.fill(); g.drawImage(imLogoA, cx - 80, cy - 80, 160, 160); g.restore(); }
  P.forEach(p => { if (p.q > 0.001) { g.save(); if (p.q < 0.9) g.filter = `blur(${(8 * (1 - p.q)).toFixed(1)}px)`; icoApp(g, p.k, p.x, p.y, s0, cl(p.q * 2)); g.restore(); } }); }
// mira que apunta (literal «apuntar»): anillos punteados que giran y se cierran sobre el objetivo
function mira(g, t, t0, x, y, r = 210) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.35)), k = lerp(1.7, 1, q); g.save(); g.translate(x, y); g.scale(k, k); g.globalAlpha = cl(q * 2);
  g.strokeStyle = "#00E5CB"; g.shadowColor = "#00E5CB"; g.shadowBlur = 22; g.lineWidth = 6; g.setLineDash([46, 26]); g.rotate(v * 0.9); g.beginPath(); g.arc(0, 0, r, 0, 7); g.stroke(); g.rotate(-v * 1.8); g.setLineDash([]); g.lineWidth = 4;
  g.beginPath(); g.arc(0, 0, r * 0.55, 0, 7); g.stroke(); g.rotate(v * 0.9); [[0, -1], [0, 1], [-1, 0], [1, 0]].forEach(([a, b]) => { g.beginPath(); g.moveTo(a * r * 0.7, b * r * 0.7); g.lineTo(a * r * 1.25, b * r * 1.25); g.stroke(); });
  g.fillStyle = "#00E5CB"; g.beginPath(); g.arc(0, 0, 12, 0, 7); g.fill(); g.restore(); }

// ================= VIDEO 11 v2 · ARRANQUE (25-nov, Juan: «el principio, siento que lo podemos mejorar mucho más») =================
// «Le hemos estado ESCRIBIENDO a +1600 empresas» literal: una tormenta de notificaciones reales de Gmail «Enviado» que salen de detrás de su
// cabeza hacia la cámara (las lejanas pasan por DETRÁS de su silueta, las cercanas por DELANTE: 3D real) y se aceleran hasta el golpe del +1.600.
const _NOT11 = {};
function notiEnviado(i) { if (_NOT11[i]) return _NOT11[i]; if (!ok(lgGmail)) return null; const emp = _EMP11[(i * 7) % _EMP11.length], c = document.createElement("canvas"); c.width = 720; c.height = 250; const g = c.getContext("2d");
  g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 34; g.shadowOffsetY = 14; g.fillStyle = "rgba(246,247,250,.94)"; g.beginPath(); g.roundRect(40, 40, 640, 160, 40); g.fill(); g.shadowColor = "transparent";
  g.strokeStyle = "rgba(255,255,255,.9)"; g.lineWidth = 2; g.stroke();
  g.fillStyle = "#fff"; g.beginPath(); g.roundRect(70, 78, 84, 84, 22); g.fill(); g.strokeStyle = "rgba(0,0,0,.08)"; g.stroke(); const w = 58, h = w * lgGmail.naturalHeight / lgGmail.naturalWidth; g.drawImage(lgGmail, 112 - w / 2, 120 - h / 2, w, h);
  g.textBaseline = "alphabetic"; g.textAlign = "left"; g.fillStyle = "rgba(60,60,67,.6)"; g.font = "600 24px SFB"; g.letterSpacing = "3px"; g.fillText("GMAIL", 178, 94); g.letterSpacing = "0px"; g.textAlign = "right"; g.fillText("ahora", 650, 94); g.textAlign = "left";
  let fs = 34; const tx = "Enviado a " + emp; do { g.font = `700 ${fs}px SFB`; fs -= 1; } while (g.measureText(tx).width > 470 && fs > 22); g.fillStyle = "#0A0A1A"; g.fillText(tx, 178, 136);
  g.fillStyle = "rgba(60,60,67,.75)"; g.font = "27px SFM"; g.fillText("Propuesta Iteria · Sistemas de IA", 178, 172);
  return (_NOT11[i] = c); }
// crítico v2: MENOS y más GRANDES (≥ 700 px al acercarse), salen por los LADOS a la altura de la cara (y ≈ 600–1100), nunca por arriba (título) ni por el pecho
const _TS11 = (() => { const out = []; return (t0, t1) => { if (out.length) return out; let ts = t0; while (ts < t1 && out.length < 40) { out.push(ts); ts += 1 / 7.5; } return out; }; })();
function tormentaEnviados(g, t, t0, t1, mate, n, o = {}) { const c = cara(t), vx = c.x, vy = c.y, L = 1.0, Q = [];
  _TS11(t0 - L, t1 - 0.1).forEach((ts, i) => { if (ts > t) return; const p = (t - ts + 5 * Math.max(0, t - t1 + 0.05)) / L; if (p >= 1) return; const z = lerp(7, 0.62, p);
    const lado = i % 2 ? 1 : -1, a = (lado > 0 ? 0 : Math.PI) + lado * (R(i * 3.7 + 1) - 0.55) * 0.7, rw = 300 + 140 * R(i * 1.9 + 4), x = vx + Math.cos(a) * rw / z, y = vy + Math.sin(a) * rw * 0.55 / z, k = 1.05 / z;
    const al = cl(p * 6) * (1 - cl((0.95 - z) / 0.33)); if (al <= 0.01) return; Q.push({i, x, y, k, z, al, rot: 0.1 * lado / z}); });
  const pinta = q => { const im = notiEnviado(q.i); if (!im) return; g.save(); g.globalAlpha = q.al; if (q.z > 2.4) g.filter = `blur(${(0.5 * (q.z - 2.4)).toFixed(1)}px)`;
    g.translate(q.x, q.y); g.rotate(q.rot); g.scale(q.k, q.k); g.drawImage(im, -360, -125); g.restore(); };
  Q.sort((a, b) => b.z - a.z).forEach(pinta); if (mate) persRecorte(g, t, n, mate, o.filtro); }
// «ofreciéndole todos los sistemas de IA»: Gmail REAL dentro del iPhone 3D (st.app del kit): bandeja de ENVIADOS que se acelera + contador grande
function gmailApp11(t0, dur) { return (g, X, Y, SW, SH, st) => { const tq = Math.floor(st.t * 30 + 0.5 + 1e-6) / 30, vq = Math.max(0, tq - t0);
  g.fillStyle = "#ffffff"; g.fillRect(X, Y, SW, SH);
  const RH = 136, top = Y + 330, s = 150 * vq + 950 * Math.pow(Math.max(0, vq - 0.35), 1.8);
  g.save(); g.beginPath(); g.rect(X, top, SW, SH - (top - Y)); g.clip(); g.textBaseline = "alphabetic";
  for (let k = Math.floor(s / RH) - 1; k < Math.floor(s / RH) + 12; k++) { if (k < 0) continue; const y = top + k * RH - s, emp = _EMP11[k % _EMP11.length], col = _COL11[k % _COL11.length];
    g.fillStyle = col; g.beginPath(); g.arc(X + 64, y + RH / 2, 36, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "600 32px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(emp[0], X + 64, y + RH / 2 + 2);
    g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = "#1f1f1f"; g.font = "700 30px SFB"; g.fillText("Para: " + emp, X + 120, y + 46);
    g.fillStyle = "#5f6368"; g.font = "24px SFM"; g.textAlign = "right"; g.fillText("9:" + String(41 - (k % 30)).padStart(2, "0"), X + SW - 30, y + 46); g.textAlign = "left";
    g.fillStyle = "#1f1f1f"; g.font = "600 27px SFB"; g.fillText("Propuesta Iteria · Sistemas de IA", X + 120, y + 84);
    g.fillStyle = "#5f6368"; g.font = "25px SFM"; g.fillText("Hola, te ofrecemos todo un ecosistema…", X + 120, y + 118);
    g.strokeStyle = "#ececec"; g.lineWidth = 2; g.beginPath(); g.moveTo(X + 120, y + RH); g.lineTo(X + SW, y + RH); g.stroke(); }
  g.restore();
  // barra de estado oscura + isla, buscador real, ENVIADOS + contador
  g.fillStyle = "#fff"; g.fillRect(X, Y, SW, top - Y); g.fillStyle = "#1f1f1f"; g.font = "600 30px SFB"; g.textBaseline = "middle"; g.textAlign = "left"; g.fillText("9:41", X + 70, Y + 56);
  g.fillStyle = "#000"; g.beginPath(); g.roundRect(X + SW / 2 - 105, Y + 22, 210, 62, 31); g.fill();
  g.fillStyle = "#eaf1fb"; g.beginPath(); g.roundRect(X + 26, Y + 112, SW - 52, 92, 46); g.fill(); g.fillStyle = "#444746"; g.font = "30px SFM"; g.fillText("Buscar en el correo", X + 140, Y + 160);
  if (ok(lgGmail)) { const w = 56, h = w * lgGmail.naturalHeight / lgGmail.naturalWidth; g.drawImage(lgGmail, X + 64, Y + 158 - h / 2, w, h); }
  g.fillStyle = "#00E5CB"; g.beginPath(); g.arc(X + SW - 76, Y + 158, 32, 0, 7); g.fill(); g.fillStyle = "#0A0A1A"; g.font = "700 30px SFB"; g.textAlign = "center"; g.fillText("I", X + SW - 76, Y + 160); g.textAlign = "left";
  g.fillStyle = "#444746"; g.font = "600 26px SFB"; g.fillText("ENVIADOS", X + 36, Y + 272);
  const nE = Math.min(1627, 1480 + Math.round(147 * eio(cl(vq / dur)))), q = eb(cl(vq / 0.3)); g.save(); g.translate(X + SW - 222, Y + 268); g.scale(cl(q, 0, 1.08), cl(q, 0, 1.08));
  g.fillStyle = "#0A0A1A"; g.beginPath(); g.roundRect(-200, -50, 400, 100, 50); g.fill(); g.fillStyle = "#00E5CB"; g.font = "800 46px SFB"; g.textAlign = "center"; g.fillText(miles(nE) + " enviados", 0, 3); g.restore();
  g.fillStyle = "rgba(0,0,0,.85)"; g.beginPath(); g.roundRect(X + SW / 2 - 130, Y + SH - 30, 260, 10, 5); g.fill(); }; }


// ================= del C1060 (abogado): lienzos, «luego», perspectiva en tiras =================
const _C51 = {};
/* OJO (28-nov): lienzo() BORRA el lienzo en cada llamada → nunca guardes un caché encima de él (las tarjetas salían vacías desde el 2.º cuadro); usa un objeto propio */
function lienzo(nom, w, h) { let c = _C51[nom]; if (!c || c.width !== w || c.height !== h) { c = document.createElement("canvas"); c.width = w; c.height = h; _C51[nom] = c; } const x = c.getContext("2d", {willReadFrequently: nom.startsWith("px")}); x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = "source-over"; x.globalAlpha = 1; x.filter = "none"; x.clearRect(0, 0, w, h); return [c, x]; }
function luego(fn) { const tk = turno; espera = Promise.resolve(espera).then(() => { if (tk === turno) fn(); }).catch(e => { if (tk === turno) window.__errores.push("escena " + (e && e.stack ? e.stack.split("\n").slice(0, 2).join(" | ") : e)); }); }   /* 28-nov (la joyería): un error en una escena ya no se traga callado las escenas siguientes */
const aPant = (px, py) => { const G = window.__G; return G ? [G.dx + px * G.s, G.dy + py * G.s, G.s] : [540, 960, 0.8]; };
function quadV(g, im, sx, sy, sw, sh, xL, yLt, yLb, xR, yRt, yRb, zL = 1, zR = 1, n = 140) {
  for (let i = 0; i < n; i++) { const s0 = i / n, s1 = (i + 1) / n, tx = s => (s / zR) / ((1 - s) / zL + s / zR), u0 = tx(s0), u1 = tx(s1);
    const x0 = lerp(xL, xR, s0), x1 = lerp(xL, xR, s1), yt = lerp(yLt, yRt, (s0 + s1) / 2), yb = lerp(yLb, yRb, (s0 + s1) / 2);
    g.drawImage(im, sx + sw * u0, sy, Math.max(0.5, sw * (u1 - u0)), sh, x0, yt, x1 - x0 + 0.6, yb - yt); } }
// lo mismo con franjas horizontales (giro sobre el eje X: cuadros que se abaten)
function quadH(g, im, sx, sy, sw, sh, yT, xTl, xTr, yB, xBl, xBr, zT = 1, zB = 1, n = 120) {
  for (let i = 0; i < n; i++) { const s0 = i / n, s1 = (i + 1) / n, tx = s => (s / zB) / ((1 - s) / zT + s / zB), v0 = tx(s0), v1 = tx(s1);
    const y0 = lerp(yT, yB, s0), y1 = lerp(yT, yB, s1), xl = lerp(xTl, xBl, (s0 + s1) / 2), xr = lerp(xTr, xBr, (s0 + s1) / 2);
    g.drawImage(im, sx, sy + sh * v0, sw, Math.max(0.5, sh * (v1 - v0)), xl, y0, xr - xl, y1 - y0 + 0.6); } }

// ======================================================================================================
// ================= VIDEO 12 · «No culpes a la IA» · piezas NUEVAS (estudio denso 27-nov) =================
// ======================================================================================================
const NEU = "#00E5CB", SYN = "#7B5EA7", ROJ = "#FF2B3A", COS = "#0A0A1A";
// tabla de escala por cuadro de la palabra inflada (ref dental CUIDAR, medida): 0,30 / 0,78 / 1,12 / 1,17 / 1,07 / 0,97 / 0,995 / 1,0
const _INF = [0.3, 0.78, 1.12, 1.17, 1.07, 0.97, 0.995, 1.0];
function escInflada(v) { if (v <= 0) return 0; const f = v * 30; if (f >= 7) return 1; const i = Math.floor(f); return lerp(_INF[i], _INF[Math.min(7, i + 1)], f - i); }
// PALABRA INFLADA (sticker 3D «puffy»): un solo globo grueso alrededor de las letras, degradado del acento, brillo arriba, línea fina interior,
// cara blanca con bisel y sombra cosmos. Se arma en un lienzo propio (caché por texto) y se pinta con la escala/rotación de entrada.
function _infladaLienzo(lineas, capH, col) { const key = "inf2_" + lineas.join("|") + capH + col.join(",");
  if (_C51[key]) return _C51[key]; const fs = capH / 0.74, pad = Math.round(capH * 0.55), lh = capH * 1.42, ls = Math.round(capH * 0.07);
  const m = document.createElement("canvas").getContext("2d"); m.font = `${fs}px TG`; m.letterSpacing = `${ls}px`;
  const W = Math.ceil(Math.max(...lineas.map(l => m.measureText(l).width)) + pad * 2), H = Math.ceil(lh * (lineas.length - 1) + capH + pad * 2);
  const c = document.createElement("canvas"); c.width = W; c.height = H; const x = c.getContext("2d"); x.font = m.font; x.letterSpacing = m.letterSpacing; x.textAlign = "center"; x.textBaseline = "alphabetic"; x.lineJoin = x.lineCap = "round";
  const ys = lineas.map((_, i) => pad + capH + i * lh), cx = W / 2, glo = capH * 0.36;
  /* globo: UNA forma inflada por palabra (CUIDAR de la ref dental): volumen propio por línea, borde de luz suave arriba, sin franjas */
  lineas.forEach((l, i) => { const y = ys[i], top = y - capH - glo / 2, bot = y + glo / 2;
    x.save(); x.shadowColor = "rgba(10,10,26,.5)"; x.shadowBlur = capH * 0.16; x.shadowOffsetY = capH * 0.09; x.strokeStyle = col[2]; x.lineWidth = glo; x.strokeText(l, cx, y); x.restore();
    const gg = x.createLinearGradient(0, top, 0, bot); gg.addColorStop(0, col[0]); gg.addColorStop(0.5, col[1]); gg.addColorStop(1, col[2]);
    x.strokeStyle = gg; x.lineWidth = glo; x.strokeText(l, cx, y); x.fillStyle = gg; x.fillText(l, cx, y); });
  x.save(); x.globalCompositeOperation = "source-atop"; x.filter = `blur(${Math.round(capH * 0.035)}px)`; x.strokeStyle = "rgba(255,255,255,.42)"; x.lineWidth = glo * 0.45;
  lineas.forEach((l, i) => x.strokeText(l, cx, ys[i] - capH * 0.1)); x.restore();
  x.strokeStyle = col[3] || "rgba(255,255,255,.65)"; x.lineWidth = capH * 0.045; lineas.forEach((l, i) => x.strokeText(l, cx, ys[i]));
  lineas.forEach((l, i) => { const y = ys[i]; x.fillStyle = col[4] || "#B7A6D9"; x.fillText(l, cx, y + capH * 0.04);
    const gf = x.createLinearGradient(0, y - capH, 0, y); gf.addColorStop(0, "#FFFFFF"); gf.addColorStop(1, col[5] || "#EEE8FA"); x.fillStyle = gf; x.fillText(l, cx, y); });
  _C51[key] = c; return c; }
function palabraInflada(g, lineas, cx, cy, capH, t, t0, t1, o = {}) { const v = t - t0; if (v < 0) return; const sal = cl((t - t1) / 0.14); if (sal >= 1) return;
  const col = o.col || ["#A58AD6", SYN, "#3E2A66", "rgba(0,229,203,.9)", "#B7A6D9", "#EEE8FA"], c = _infladaLienzo(lineas, capH, col);
  const k = escInflada(v) * (1 - 0.8 * eio(sal)) * (1 + 0.012 * Math.sin(t * 2.1)), rot = (-8 * (1 - cl(v / 0.2)) + 0.8 * Math.sin(t * 1.3)) * Math.PI / 180 + (o.rot || 0);
  g.save(); g.globalAlpha = cl(v / 0.06) * (1 - sal); g.translate(cx, cy + 6 * Math.sin(t * 1.7)); g.rotate(rot); g.scale(k, k); g.drawImage(c, -c.width / 2, -c.height / 2); g.restore(); }
// la persona encima de lo que se pintó detrás (sándwich: fctx → silueta). Requiere mate en ese cuadro.
function personaEncima(g, al = 1) { const pc = elm("pers"); if (!pc) return; g.save(); g.globalAlpha = al; g.drawImage(pc, 0, 0); g.restore(); }

// ---- SELECCIÓN DE TEXTO que se reescribe (finqube 0–3,25 s): bloque a la izquierda, caja turquesa con sus dos manijas ----
function seleccionPalabra(g, t, o) { const {x, y, fs, palabras, tSel, tCambio, antes, despues, tDesp, al = 1} = o; g.save(); g.globalAlpha = al; g.font = `${fs}px SFB`; g.letterSpacing = `${(-0.055 * fs).toFixed(1)}px`; g.textBaseline = "alphabetic";
  let xx = x; const col = o.col || COS;
  palabras.forEach(([w, tw]) => { const q = eo(cl((t - tw + 0.03) / 0.17)); if (q <= 0) { xx += g.measureText(w + " ").width; return; }
    g.save(); g.globalAlpha = al * q; g.filter = q < 0.97 ? `blur(${(12 * (1 - q)).toFixed(1)}px)` : "none"; g.fillStyle = col; g.fillText(w, xx, y + 10 * (1 - q)); g.restore(); xx += g.measureText(w + " ").width; });
  // línea 2: lo que «se espera» (antes) → seleccionado → reescrito con lo que dice (despues)
  const y2 = y + fs * 0.98, enCambio = t >= tCambio;
  let txt = antes, nCar = antes.length; if (enCambio) { txt = despues; nCar = 0; tDesp.forEach(([i0, ti]) => { if (t >= ti) nCar = i0; }); const sig = tDesp.find(([, ti]) => ti > t); if (sig) { const prev = tDesp.filter(([, ti]) => ti <= t).pop(); const ini = prev ? prev[1] : tCambio, fin = sig[1], n0 = prev ? prev[0] : 0; nCar = Math.round(lerp(n0, sig[0], cl((t - ini) / Math.max(0.05, fin - ini)))); } }
  else { const qa = cl((t - o.tAntes) / 0.45); nCar = Math.round(antes.length * qa); }
  const vis = txt.slice(0, nCar), w = g.measureText(vis).width;
  // caja de selección (ancho que se ajusta en 0,15 s)
  const sel = cl((t - tSel) / 0.12) * (enCambio ? 1 - 0.65 * cl((t - tCambio - 0.05) / 0.25) : 1);
  const bw = Math.max(w, enCambio && nCar === 0 ? fs * 0.5 : 0);
  if (sel > 0.01 && (nCar > 0 || enCambio)) { g.save(); g.globalAlpha = al * sel; g.fillStyle = "#00E5CB"; g.beginPath(); g.roundRect(x - 8, y2 - fs * 0.86, bw + 16, fs * 1.08, 10); g.fill();
    g.fillStyle = COS; g.strokeStyle = COS; g.lineWidth = 4; [[x - 8, y2 - fs * 0.86, -1], [x + bw + 8, y2 + fs * 0.22, 1]].forEach(([hx, hy, d]) => { g.beginPath(); g.moveTo(hx, hy); g.lineTo(hx, hy - d * fs * 1.08 * -1 * 0 + (d < 0 ? fs * 1.08 : -fs * 1.08)); g.stroke(); g.beginPath(); g.arc(hx, d < 0 ? hy - 4 : hy + 4, 9, 0, 7); g.fill(); }); g.restore(); }
  g.fillStyle = enCambio ? (o.colDesp || "#0A0A1A") : (o.colAntes || "rgba(10,10,26,.55)"); g.fillText(vis, x, y2);
  // cursor de texto que parpadea
  if ((Math.floor(t * 3.2) % 2 === 0 || (enCambio && nCar < txt.length)) && t < (o.tFin || 1e9)) { g.fillStyle = NEU; g.fillRect(x + w + 4, y2 - fs * 0.78, 5, fs * 0.92); }
  g.restore(); }

// ---- MONEDA 3D DE DOS CARAS (objeto al lado de la cabeza, ref dental): + turquesa / − roja, canto con grosor, sombra de contacto ----
function monedaDosCaras(g, cx, cy, R, ang, al = 1) { if (al <= 0) return; const c = Math.cos(ang), s = Math.sin(ang), ex = Math.abs(c), th = R * 0.16, pit = 0.42, ry = R * Math.cos(pit), dyR = R * 0.3 * Math.sin(pit);
  const frente = c >= 0, colF = frente ? ["#7DFFF0", NEU, "#008C7C"] : ["#FF8A93", ROJ, "#A0101C"]; const th2 = R * 0.22;
  g.save(); g.globalAlpha = al;
  const sh = g.createRadialGradient(cx, cy + R * 1.35, 4, cx, cy + R * 1.35, R * 1.1); sh.addColorStop(0, "rgba(10,10,26,.35)"); sh.addColorStop(1, "rgba(10,10,26,0)"); g.fillStyle = sh; g.save(); g.translate(cx, cy + R * 1.35); g.scale(1, 0.18); g.beginPath(); g.arc(0, 0, R * 1.1, 0, 7); g.fill(); g.restore();
  // canto: banda entre las dos caras (se ve cuando la moneda está de lado)
  const dx = th2 * s;
  for (let k = 0; k <= 16; k++) { const xx = cx - dx / 2 + dx * k / 16, yy = cy + dyR * (1 - k / 16); g.fillStyle = frente ? (k % 2 ? "#0A5E55" : "#118C7E") : (k % 2 ? "#760C16" : "#A51E29"); g.beginPath(); g.ellipse(xx, yy, Math.max(0.5, R * ex), ry, 0, 0, 7); g.fill(); }
  const fx = cx + dx / 2, gf = g.createLinearGradient(fx - R, cy - R, fx + R, cy + R); gf.addColorStop(0, colF[0]); gf.addColorStop(0.5, colF[1]); gf.addColorStop(1, colF[2]);
  g.fillStyle = gf; g.beginPath(); g.ellipse(fx, cy, Math.max(0.5, R * ex), ry, 0, 0, 7); g.fill();
  g.strokeStyle = "rgba(255,255,255,.55)"; g.lineWidth = R * 0.05; g.beginPath(); g.ellipse(fx, cy, Math.max(0.5, R * ex * 0.84), ry * 0.84, 0, 0, 7); g.stroke();
  // símbolo en relieve (+ o −), aplastado con el giro
  g.save(); g.translate(fx, cy); g.scale(Math.max(0.02, ex), Math.cos(pit)); g.fillStyle = "rgba(0,0,0,.22)"; const bw = R * 0.62, bh = R * 0.16;
  g.beginPath(); g.roundRect(-bw / 2 + 4, -bh / 2 + 6, bw, bh, bh / 2); g.fill(); if (frente) { g.beginPath(); g.roundRect(-bh / 2 + 4, -bw / 2 + 6, bh, bw, bh / 2); g.fill(); }
  g.fillStyle = "#fff"; g.beginPath(); g.roundRect(-bw / 2, -bh / 2, bw, bh, bh / 2); g.fill(); if (frente) { g.beginPath(); g.roundRect(-bh / 2, -bw / 2, bh, bw, bh / 2); g.fill(); } g.restore();
  // brillo especular que barre con el giro
  g.save(); g.beginPath(); g.ellipse(fx, cy, Math.max(0.5, R * ex), ry, 0, 0, 7); g.clip(); g.globalCompositeOperation = "lighter"; const bx = fx + R * ex * Math.sin(ang * 2) * 0.9, gl = g.createLinearGradient(bx - R * 0.5, cy - R, bx + R * 0.5, cy + R);
  gl.addColorStop(0, "rgba(255,255,255,0)"); gl.addColorStop(0.5, "rgba(255,255,255,.35)"); gl.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = gl; g.fillRect(fx - R, cy - R, R * 2, R * 2); g.restore();
  g.restore(); }

// ---- TARJETA QUE SE IMPRIME DESDE UNA BARRA DE LUZ (579, 35,75 s) · reseña tipo Google: avatar, estrellas, texto; se juzga en rojo o verde ----
function resenaLuz(g, x, y, w, h, t, t0, d, o = {}) { const v = t - t0; if (v < 0) return; const al = o.al ?? 1; if (al <= 0) return;
  const barra = cl(v / 0.08), abre = eo(cl((v - 0.06) / 0.22)), juz = o.tJuicio ? eo(cl((t - o.tJuicio) / 0.25)) : 0, colJ = o.bien ? NEU : ROJ;
  g.save(); g.globalAlpha = al;
  if (abre < 1) { g.save(); g.globalCompositeOperation = "lighter"; g.shadowColor = "#fff"; g.shadowBlur = 40; g.fillStyle = `rgba(255,255,255,${(0.95 * (1 - abre)).toFixed(3)})`; g.fillRect(x + w / 2 - w / 2 * barra, y + h / 2 - 3, w * barra, 6); g.restore(); }
  if (abre > 0) { const hh = h * abre; g.save(); g.beginPath(); g.roundRect(x, y + h / 2 - hh / 2, w, hh, 26); g.clip();
    g.fillStyle = "#11131E"; g.fillRect(x, y, w, h); g.fillStyle = `rgba(255,255,255,${(0.55 * (1 - abre)).toFixed(3)})`; g.fillRect(x, y, w, h);
    g.fillStyle = d.av || "#3A3F55"; g.beginPath(); g.arc(x + 62, y + 62, 34, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "700 34px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(d.ini, x + 62, y + 63);
    g.textAlign = "left"; g.font = "600 32px SFB"; g.fillStyle = "#fff"; g.fillText(d.nom, x + 116, y + 48); g.font = "24px SFM"; g.fillStyle = "rgba(255,255,255,.5)"; g.fillText(d.cuando || "hace 2 h", x + 116, y + 82);
    for (let i = 0; i < 5; i++) { const on = i < d.est; g.fillStyle = on ? (d.est <= 2 ? "#FFB020" : "#FFC531") : "rgba(255,255,255,.18)"; estrellita(g, x + w - 200 + i * 38, y + 50, 15); }
    const nC = Math.round(d.txt.length * cl((v - 0.2) / 0.5)); g.font = "34px SFM"; g.fillStyle = "rgba(255,255,255,.92)"; g.fillText(d.txt.slice(0, nC), x + 40, y + h - 46);
    if (juz > 0) { g.globalAlpha = al * juz; g.strokeStyle = colJ; g.lineWidth = 5; g.shadowColor = colJ; g.shadowBlur = 30; g.beginPath(); g.roundRect(x + 2.5, y + 2.5, w - 5, h - 5, 24); g.stroke(); g.shadowBlur = 0;
      g.fillStyle = colJ; g.beginPath(); g.roundRect(x + w - 190, y + h - 78, 156, 50, 25); g.fill(); g.fillStyle = o.bien ? COS : "#fff"; g.font = "700 26px SFB"; g.textAlign = "center"; g.fillText(o.bien ? "VENDIÓ ✓" : "QUEJA", x + w - 112, y + h - 52); }
    g.restore();
    g.strokeStyle = "rgba(255,255,255,.14)"; g.lineWidth = 1.5; g.beginPath(); g.roundRect(x, y + h / 2 - hh / 2, w, hh, 26); g.stroke(); }
  g.restore(); }
function estrellita(g, x, y, r) { g.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + rr * Math.cos(a), y + rr * Math.sin(a)); } g.closePath(); g.fill(); }

// ---- IMAGEN B/N QUE ENTRA EN FOCO (c_8817 9,03 s): muy desenfocada y chica → nítida en 3 cuadros, luego empuje lento ----
function imagenFoco(g, im, t, t0, o = {}) { if (!ok(im)) return; const v = t - t0, q = eo(cl(v / 0.12)), z = lerp(o.z0 ?? 0.9, 1, q) * (o.zoom ?? 1) * (1 + (o.empuje ?? 0.05) * cl(v / (o.dur ?? 2.5)));
  g.save(); g.fillStyle = "#000"; g.fillRect(0, 0, 1080, 1920); g.translate(540 + (o.dx ?? 0) * cl(v / (o.dur ?? 2.5)), o.cy ?? 960); g.scale(z, z);
  g.filter = `${q < 0.99 ? `blur(${(20 * (1 - q)).toFixed(1)}px) ` : ""}grayscale(1) contrast(1.08) brightness(${o.br ?? 0.92})`; g.drawImage(im, -540, -(o.cy ?? 960), 1080, 1920); g.restore(); }

// ---- EL AGENTE ABIERTO EN CAPAS 3D (ref2_3d 10,5 s): acetatos rotulados que se separan (rotateY), uno se pone rojo ----
function capasAgente(g, t, o) { const {capas, sep, yaw, esc, cx = 540, cy = 980, foco = -1, kFoco = 0} = o, F = 2200, D = 260 * sep;
  // orden: atrás → adelante (la 0 es la de adelante)
  for (let i = capas.length - 1; i >= 0; i--) { const L = capas[i], Z = i * D - (foco >= 0 ? foco * D * kFoco : 0), c = Math.cos(yaw), s = Math.sin(yaw), W2 = 540 * esc, H2 = 960 * esc;
    const fx = 150 * i * sep * (1 - kFoco), fy = -175 * i * sep * (1 - kFoco);   /* abanico: cada acetato corrido arriba-derecha (ref2_3d 10,75 s) */
    const pr = (X, Zr) => { const Xr = (X + fx) * c + Zr * s, Zz = -(X + fx) * s + Zr * c + 400 * (1 - kFoco); return [cx + F * Xr / (F + Zz), F / (F + Zz), F + Zz]; };
    const [xl, kl, zl] = pr(-W2, Z), [xr, kr, zr] = pr(W2, Z); if (zl < 300 || zr < 300) continue;
    const yL = cy + fy * kl, yR = cy + fy * kr;
    const alL = (L.al ?? 1) * (foco >= 0 && i !== foco ? cl(1 - kFoco * 1.6) : 1); if (alL <= 0.01) continue; const c2 = L.lienzo; g.save(); g.globalAlpha = alL; quadV(g, c2, 0, 0, 1080, 1920, xl, yL - H2 * kl, yL + H2 * kl, xr, yR - H2 * kr, yR + H2 * kr, zl, zr, 110); g.restore();
    // borde con brillo y rótulo mono en el borde superior
    const col = L.col || NEU; g.save(); g.globalAlpha = alL * (L.borde ?? 1); g.strokeStyle = col; g.lineWidth = 2.5; g.shadowColor = col; g.shadowBlur = 24;
    g.beginPath(); g.moveTo(xl, yL - H2 * kl); g.lineTo(xr, yR - H2 * kr); g.lineTo(xr, yR + H2 * kr); g.lineTo(xl, yL + H2 * kl); g.closePath(); g.stroke(); g.shadowBlur = 0;
    if (L.rotulo && (L.borde ?? 1) > 0.05) { g.save(); g.translate(xl + 14 * kl, yL - H2 * kl - 16); g.rotate(Math.atan2((yR - H2 * kr) - (yL - H2 * kl), xr - xl)); g.font = "600 21px SFM"; g.letterSpacing = "3px"; g.fillStyle = col; g.fillText(L.rotulo, 0, 0); g.restore(); }
    g.restore(); } }

// ---- PANEL DE VENTAS para el vuelo rasante (c_1668 19,8 s): UI oscura con KPI y gráfica de área que se dibuja ----
function panelVentas(x, W, H, p) { x.fillStyle = "#07080F"; x.fillRect(0, 0, W, H);
  x.strokeStyle = "rgba(0,229,203,.10)"; x.lineWidth = 2; for (let yy = 0; yy < H; yy += 90) { x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy); x.stroke(); } for (let xx = 0; xx <= W; xx += 90) { x.beginPath(); x.moveTo(xx, 0); x.lineTo(xx, H); x.stroke(); }
  x.fillStyle = "rgba(255,255,255,.55)"; x.font = "26px SFM"; x.letterSpacing = "4px"; x.fillText("VENTAS · BLACK FRIDAY", 70, 120); x.letterSpacing = "0px";
  
  x.fillStyle = NEU; x.font = "700 44px SFB"; x.fillText("▲ +248 %", 74, 330);
  // gráfica de área (se dibuja con p)
  const gx0 = 60, gx1 = W - 60, gy0 = 1400, gy1 = 520, N = 60, pts = []; for (let i = 0; i <= N; i++) { const u = i / N; pts.push([lerp(gx0, gx1, u), lerp(gy0, gy1, Math.pow(u, 1.5)) - 50 * Math.sin(u * 11) * u * (1 - u) * 2]); }
  const n = Math.max(2, Math.round(N * cl(p))); const ga = x.createLinearGradient(0, gy1, 0, gy0); ga.addColorStop(0, "rgba(0,229,203,.55)"); ga.addColorStop(1, "rgba(0,229,203,0)");
  x.fillStyle = ga; x.beginPath(); x.moveTo(pts[0][0], gy0); for (let i = 0; i < n; i++) x.lineTo(pts[i][0], pts[i][1]); x.lineTo(pts[n - 1][0], gy0); x.closePath(); x.fill();
  x.strokeStyle = NEU; x.lineWidth = 10; x.lineJoin = x.lineCap = "round"; x.shadowColor = NEU; x.shadowBlur = 30; x.beginPath(); for (let i = 0; i < n; i++) i ? x.lineTo(pts[i][0], pts[i][1]) : x.moveTo(pts[i][0], pts[i][1]); x.stroke(); x.shadowBlur = 0;
  const [ex, ey] = pts[n - 1]; x.fillStyle = "#fff"; x.beginPath(); x.arc(ex, ey, 16, 0, 7); x.fill();
  // filas de pedidos
  const filas = [["Pedido #4821", "$ 389.900", "Pagado"], ["Pedido #4822", "$ 129.000", "Pagado"], ["Pedido #4823", "$ 1.250.000", "Pagado"], ["Pedido #4824", "$ 74.500", "Pagado"], ["Pedido #4825", "$ 560.000", "Pagado"], ["Pedido #4826", "$ 212.300", "Pagado"]];
  filas.forEach(([a, b, c], i) => { const yy = 1560 + i * 130; x.fillStyle = "rgba(255,255,255,.05)"; x.beginPath(); x.roundRect(60, yy, W - 120, 104, 22); x.fill();
    x.fillStyle = "#fff"; x.font = "600 36px SFB"; x.fillText(a, 100, yy + 64); x.fillStyle = "rgba(255,255,255,.75)"; x.font = "36px SFM"; x.fillText(b, W * 0.5, yy + 64);
    x.fillStyle = "rgba(0,229,203,.18)"; x.beginPath(); x.roundRect(W - 300, yy + 26, 200, 52, 26); x.fill(); x.fillStyle = NEU; x.font = "600 28px SFB"; x.fillText("✓ " + c, W - 278, yy + 62); }); }
function vueloRasante(g, t, t0, dur, al = 1) { const v = t - t0; if (v < 0 || al <= 0) return; const W = 1080, H = 2400, K = 2, [c, x] = lienzo("panelVentas", W * K, H * K); x.scale(K, K); panelVentas(x, W, H, cl(v / (dur * 0.85)));
  g.save(); g.globalAlpha = al; g.fillStyle = "#05060B"; g.fillRect(0, 0, 1080, 1920);
  // plano acostado: lejos arriba angosto, cerca abajo ancho; la cámara avanza (sy) a velocidad constante
  const avance = lerp(380, 880, eo(cl(v / dur))), yT = 380, yB = 2050, kT = 0.42, kB = 1.65, sy = Math.max(0, avance), sh = 1500;
  const dib = () => { g.imageSmoothingEnabled = true; g.imageSmoothingQuality = "high"; quadH(g, c, 0, sy * K, W * K, Math.min(sh, H - sy) * K, yT, 540 - 540 * kT, 540 + 540 * kT, yB, 540 - 540 * kB, 540 + 540 * kB, 1 / kT, 1 / kB, 240); };
  g.save(); g.filter = "blur(9px)"; dib(); g.restore();   // lejos y cerca desenfocados (profundidad de campo)
  g.save(); g.beginPath(); g.rect(0, 760, 1080, 760); g.clip(); dib(); g.restore();
  const fog = g.createLinearGradient(0, yT - 40, 0, yT + 360); fog.addColorStop(0, "rgba(5,6,11,1)"); fog.addColorStop(1, "rgba(5,6,11,0)"); g.fillStyle = fog; g.fillRect(0, 0, 1080, yT + 360);
  const lz = g.createRadialGradient(540, 300, 20, 540, 300, 900); lz.addColorStop(0, "rgba(0,229,203,.16)"); lz.addColorStop(1, "rgba(0,229,203,0)"); g.fillStyle = lz; g.fillRect(0, 0, 1080, 1100);
  g.restore(); }

// ---- CAMINO PUNTEADO (ref 5): la cámara sigue la ruta de tarjeta en tarjeta; número gigante grabado detrás; al final se aleja y se ve todo ----
function tarjetaPaso(g, x, y, n, tit, sub, on, al = 1) { if (al <= 0) return; g.save(); g.globalAlpha = al; g.translate(x, y);
  if (!tarjetaPaso.sinFantasma) { g.font = "330px TG"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = `rgba(255,255,255,${(0.05 + 0.05 * on).toFixed(3)})`; g.fillText(n, 0, -40); }
  if (tarjetaPaso.vidrio) { vidrioLiquido(g, tarjetaPaso.vidrio, -300, -150, 600, 300, 34, {tinte: "rgba(10,10,26,.55)", br: 0.7}); } else { g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 50; g.shadowOffsetY = 24; g.fillStyle = "rgba(20,22,34,.94)"; g.beginPath(); g.roundRect(-300, -150, 600, 300, 34); g.fill(); g.shadowColor = "transparent"; }
  g.strokeStyle = on > 0.05 ? `rgba(0,229,203,${(0.25 + 0.6 * on).toFixed(3)})` : "rgba(255,255,255,.12)"; g.lineWidth = 2.5; g.beginPath(); g.roundRect(-300, -150, 600, 300, 34); g.stroke();
  g.textAlign = "left"; g.textBaseline = "alphabetic"; g.fillStyle = on > 0.05 ? NEU : "rgba(255,255,255,.45)"; g.font = "600 26px SFM"; g.letterSpacing = "5px"; g.fillText("PASO " + n, -250, -70); g.letterSpacing = "0px";
  g.fillStyle = "#fff"; g.font = "700 76px SFB"; g.letterSpacing = "-3px"; g.fillText(tit, -252, 20); g.letterSpacing = "0px"; g.fillStyle = "rgba(255,255,255,.6)"; g.font = "32px SFM"; g.fillText(sub, -250, 86);
  if (on > 0.05) { g.fillStyle = NEU; g.beginPath(); g.arc(235, -88, 26 * eb(on), 0, 7); g.fill(); g.fillStyle = COS; g.font = "700 30px SFB"; g.textAlign = "center"; g.fillText("✓", 235, -78); }
  g.restore(); }
function caminoPunteado(g, t, nodos, o = {}) { const P = nodos.map(n => n.p), cr = (a, b, c, d, u) => { const u2 = u * u, u3 = u2 * u; return 0.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u2 + (-a + 3 * b - 3 * c + d) * u3); };
  const pt = s => { const n = P.length - 1, k = Math.min(n - 1, Math.floor(s * n)), u = s * n - k, A = P[Math.max(0, k - 1)], B = P[k], C = P[k + 1], D = P[Math.min(n, k + 2)]; return [cr(A[0], B[0], C[0], D[0], u), cr(A[1], B[1], C[1], D[1], u)]; };
  // cámara: va de nodo en nodo (0,5 s ease in-out) y al final se aleja para mostrar todo
  let ci = 0; nodos.forEach((n, i) => { if (t >= n.t) ci = i; }); const nA = nodos[Math.max(0, ci - 1)], nB = nodos[ci], q = eio(cl((t - nB.t) / 0.5)), cam = [lerp(nA.p[0], nB.p[0], ci ? q : 1), lerp(nA.p[1], nB.p[1], ci ? q : 1)];
  const ab = o.tAbre ? eio(cl((t - o.tAbre) / 0.6)) : 0, zoom = lerp(1 + 0.035 * cl((t - nB.t) / 2.5), o.zAbre || 0.36, ab), centro = [lerp(cam[0], o.centro[0], ab), lerp(cam[1], o.centro[1], ab)];
  g.save(); g.fillStyle = `rgba(5,6,11,${o.fondoAl ?? 1})`; g.fillRect(0, 0, 1080, 1920); const lz = g.createRadialGradient(540, -200, 40, 540, -200, 1500); lz.addColorStop(0, "rgba(255,255,255,.12)"); lz.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = lz; g.fillRect(0, 0, 1080, 1920);
  g.translate(540, o.anclaY ?? 960); g.scale(zoom, zoom); g.translate(-centro[0], -centro[1]);
  // la ruta se dibuja 220 px por delante de la cámara
  const prog = ab > 0 ? 1 : Math.min(1, (Math.max(0, ci - 1) + (ci ? q : 0)) / (P.length - 1) + 0.09);
  g.save(); g.strokeStyle = "rgba(0,229,203,.85)"; g.lineWidth = 6 / Math.max(0.5, zoom * 0.9); g.setLineDash([18, 16]); g.lineDashOffset = -t * 60; g.shadowColor = NEU; g.shadowBlur = 18; g.beginPath();
  for (let i = 0; i <= 240 * prog; i++) { const [x, y] = pt(i / 240); i ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke(); g.restore();
  nodos.forEach((n, i) => { const on = eo(cl((t - n.t) / 0.3)), d = Math.hypot(n.p[0] - centro[0], n.p[1] - centro[1]), bl = ab > 0.5 ? 0 : cl((d - 500) / 600) * 8;
    g.save(); if (bl > 0.5) g.filter = `blur(${bl.toFixed(1)}px)`; (n.dibuja || tarjetaPaso)(g, n.p[0], n.p[1], n.n, n.tit, n.sub, on, cl(0.35 + on)); g.restore(); });
  g.restore(); }

// ---- EL PUNTO MORADO DEL LOGO (formaPuente + puntoLineaPlano): cae, se estira, se aplasta, se vuelve línea → onda → banda de luz → anillo ----
function puntoPuente(g, t, t0, o = {}) { const v = t - t0; if (v < 0) return null; const x = o.x ?? 540, y = o.y ?? 1000, r = o.r ?? 34;
  g.save(); const cae = cl(v / 0.25), yy = lerp(-80, y, cae * cae), est = cae < 1 ? 1 + 0.8 * cae : 1, apl = cae >= 1 ? 1 - 0.35 * Math.max(0, 1 - (v - 0.25) / 0.12) : 1;
  const lin = o.tLinea !== undefined ? cl((t - o.tLinea) / 0.07) : 0, onda = o.tLinea !== undefined ? cl((t - o.tLinea - 0.07) / 0.25) : 0;
  g.shadowColor = SYN; g.shadowBlur = 40; g.fillStyle = SYN;
  if (lin <= 0) { g.save(); g.translate(x, yy); g.scale(1 / Math.sqrt(est) * (2 - apl), est * apl); g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.restore(); }
  else { const L = lerp(r * 2, 980, eo(lin)), A = 46 * Math.sin(onda * Math.PI) * (1 - cl((t - o.tLinea - 0.32) / 0.2)); g.strokeStyle = SYN; g.lineCap = "round"; g.lineWidth = lerp(r * 2, 10, eo(lin));
    g.beginPath(); for (let i = 0; i <= 80; i++) { const u = i / 80, xx = x - L / 2 + L * u; g.lineTo(xx, y + A * Math.sin(u * Math.PI * 4 + v * 18)); } g.stroke();
    const banda = o.tLinea !== undefined ? cl((t - o.tLinea - 0.32) / 0.17) : 0; if (banda > 0) { g.globalCompositeOperation = "lighter"; const gb = g.createLinearGradient(0, y - 260 * banda, 0, y + 260 * banda);
      gb.addColorStop(0, "rgba(123,94,167,0)"); gb.addColorStop(0.5, `rgba(180,160,230,${(0.9 * (1 - cl((t - o.tLinea - 0.49) / 0.4))).toFixed(3)})`); gb.addColorStop(1, "rgba(123,94,167,0)"); g.fillStyle = gb; g.fillRect(0, y - 260 * banda, 1080, 520 * banda); } }
  g.restore(); return {x, y: yy}; }
function anilloPortal(g, x, y, R, al = 1, col = SYN) { if (al <= 0 || R <= 0) return; g.save(); g.globalAlpha = al; g.strokeStyle = col; g.lineWidth = 12; g.shadowColor = col; g.shadowBlur = 50; g.beginPath(); g.arc(x, y, R, 0, 7); g.stroke();
  g.lineWidth = 2; g.strokeStyle = "rgba(255,255,255,.6)"; g.beginPath(); g.arc(x, y, R - 10, 0, 7); g.stroke(); g.restore(); }
function pildora(g, x, y, txt, o = {}) { const al = o.al ?? 1; if (al <= 0) return; g.save(); g.globalAlpha = al; g.font = `${o.peso || 600} ${o.fs || 40}px SFB`; const w = g.measureText(txt).width + (o.fs || 40) * 1.3 + (o.ico ? 56 : 0), h = (o.fs || 40) * 1.9;
  g.translate(x, y); g.scale(o.k ?? 1, o.k ?? 1); g.shadowColor = o.glow || "rgba(0,0,0,.5)"; g.shadowBlur = o.glow ? 40 : 30; g.fillStyle = o.fondo || "rgba(20,22,34,.95)"; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, h / 2); g.fill(); g.shadowBlur = 0;
  g.strokeStyle = o.borde || "rgba(255,255,255,.16)"; g.lineWidth = 2; g.stroke(); if (o.ico) { g.fillStyle = o.icoCol || NEU; g.beginPath(); g.arc(-w / 2 + h / 2 + 6, 0, h * 0.24, 0, 7); g.fill(); }
  g.fillStyle = o.col || "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, o.ico ? 28 : 0, 2); g.restore(); }

// ---- BOLITA GUÍA (ref1_3d 7,25 s): una esfera blanca con sombra de contacto viaja en arco entre agentes, se aplasta al tocar ----
function esfera(g, x, y, r, apl = 1, al = 1) { if (al <= 0) return; g.save(); g.globalAlpha = al; const sh = g.createRadialGradient(x, y + r * 1.4, 2, x, y + r * 1.4, r * 1.3); sh.addColorStop(0, "rgba(0,0,0,.55)"); sh.addColorStop(1, "rgba(0,0,0,0)");
  g.fillStyle = sh; g.save(); g.translate(x, y + r * 1.4); g.scale(1, 0.25); g.beginPath(); g.arc(0, 0, r * 1.3, 0, 7); g.fill(); g.restore();
  g.translate(x, y); g.scale(1 / apl, apl); const gs = g.createRadialGradient(-r * 0.35, -r * 0.4, r * 0.1, 0, 0, r); gs.addColorStop(0, "#FFFFFF"); gs.addColorStop(0.45, NEU); gs.addColorStop(1, "#0A0A1A");
  g.fillStyle = gs; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.restore(); }
function tarjetaAgente12(g, x, y, nom, ico, estado, al = 1, k = 1) { if (al <= 0) return; g.save(); g.globalAlpha = al; g.translate(x, y); g.scale(k, k);
  const col = estado === "ok" ? NEU : estado === "no" ? ROJ : "rgba(255,255,255,.16)";
  g.shadowColor = estado === "ok" ? "rgba(0,229,203,.45)" : estado === "no" ? "rgba(255,43,58,.45)" : "rgba(0,0,0,.6)"; g.shadowBlur = 50; g.fillStyle = "rgba(20,22,34,.95)"; g.beginPath(); g.roundRect(-190, -120, 380, 240, 32); g.fill(); g.shadowBlur = 0;
  g.strokeStyle = col; g.lineWidth = 3; g.beginPath(); g.roundRect(-190, -120, 380, 240, 32); g.stroke();
  g.fillStyle = "rgba(255,255,255,.08)"; g.beginPath(); g.arc(-110, -40, 46, 0, 7); g.fill(); g.font = "52px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillStyle = "#fff"; g.fillText(ico, -110, -38);
  g.textAlign = "left"; g.font = "600 22px SFM"; g.letterSpacing = "3px"; g.fillStyle = "rgba(255,255,255,.5)"; g.fillText("AGENTE IA", -150, 40); g.letterSpacing = "0px"; g.font = "700 44px SFB"; g.fillStyle = "#fff"; g.fillText(nom, -150, 86);
  if (estado === "ok" || estado === "no") { g.fillStyle = col; g.beginPath(); g.arc(140, -78, 22, 0, 7); g.fill(); g.fillStyle = estado === "ok" ? COS : "#fff"; g.font = "700 26px SFB"; g.textAlign = "center"; g.fillText(estado === "ok" ? "✓" : "✕", 140, -76); }
  g.restore(); }

// ---- CHAT DE INSTAGRAM (personaAAvatar, 579 7,75 s): todo el cuadro se encoge al avatar del chat; burbujas que nacen de un punto ----
const IG_AZ = ["#7B3FF2", "#4F5BFF"];
function chatIG(g, t, o) { const {al = 1, empuje = 0, msgs} = o; if (al <= 0) return; g.save(); g.globalAlpha = al;
  g.fillStyle = "#0A0A12"; g.fillRect(0, 0, 1080, 1920); g.translate(557, 600); g.scale(1.0 + empuje, 1.0 + empuje); g.translate(-557, -600); g.translate(0, 80);   /* el chat más grande: se lee como pantalla de celular en primer plano */
  // cabecera
  g.fillStyle = "rgba(255,255,255,.08)"; g.fillRect(0, 330, 1080, 1); g.fillStyle = "#fff"; g.font = "600 40px SFB"; g.textBaseline = "middle"; g.fillText("‹", 96, 250);
  g.font = "700 40px SFB"; g.fillText("iteria.ai", 290, 232); g.fillStyle = "#4F8BFF"; g.beginPath(); g.arc(470, 232, 15, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "700 18px SFB"; g.textAlign = "center"; g.fillText("✓", 470, 233); g.textAlign = "left";
  g.fillStyle = "rgba(255,255,255,.55)"; g.font = "28px SFM"; g.fillText("Activo ahora", 290, 276);
  // icono de llamada/video a la derecha
  g.strokeStyle = "#fff"; g.lineWidth = 4; g.beginPath(); g.roundRect(880, 228, 56, 40, 10); g.stroke(); g.beginPath(); g.moveTo(940, 248); g.lineTo(966, 232); g.lineTo(966, 264); g.closePath(); g.stroke();
  // mensajes
  let y = 520; msgs.forEach(m => { const v = t - m.t; if (v < 0) return; const q = eo(cl(v / 0.25)), nC = m.tec ? Math.round(m.txt.length * cl(v / m.tec)) : m.txt.length, txt = m.txt.slice(0, nC);
    g.font = "46px SFM"; const lineas = []; let cur = ""; txt.split(" ").forEach(w => { const pr = cur ? cur + " " + w : w; if (g.measureText(pr).width > 600) { lineas.push(cur); cur = w; } else cur = pr; }); if (cur) lineas.push(cur);
    const ww = Math.max(...lineas.map(l => g.measureText(l).width), 60) + 64, hh = lineas.length * 58 + 44, yo = m.yo, xb = yo ? 975 - ww : 170;
    g.save(); g.globalAlpha = al * q; const ox = yo ? xb + ww : xb, oy = y + hh / 2; g.translate(ox, oy); g.scale(lerp(0.3, 1, eb(cl(v / 0.3))), lerp(0.3, 1, eb(cl(v / 0.3)))); g.translate(-ox, -oy);
    if (yo) { const gr = g.createLinearGradient(xb, y, xb + ww, y + hh); gr.addColorStop(0, IG_AZ[0]); gr.addColorStop(1, IG_AZ[1]); g.fillStyle = gr; } else g.fillStyle = "#262626";
    g.beginPath(); g.roundRect(xb, y, ww, hh, 40); g.fill(); g.fillStyle = "#fff"; lineas.forEach((l, i) => g.fillText(l, xb + 32, y + 51 + i * 58));
    if (!yo) { g.fillStyle = m.av || "#3A3F55"; g.beginPath(); g.arc(124, y + hh - 26, 26, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "700 24px SFB"; g.textAlign = "center"; g.fillText(m.ini || "C", 124, y + hh - 25); g.textAlign = "left"; }
    g.restore(); y += hh + 26; });
  // barra para escribir
  g.fillStyle = "rgba(255,255,255,.1)"; g.beginPath(); g.roundRect(90, 1560, 900, 100, 50); g.fill(); g.fillStyle = "rgba(255,255,255,.45)"; g.font = "36px SFM"; g.fillText(o.barra || "Enviar mensaje…", 180, 1611);
  g.fillStyle = IG_AZ[1]; g.beginPath(); g.arc(140, 1610, 34, 0, 7); g.fill();
  g.restore(); }

// ---- CAJA DE MENSAJE DM que se escribe y se envía (cierre) ----
function cajaDM(g, x, y, w, t, t0, txt, tEnv, al = 1) { const v = t - t0; if (v < 0 || al <= 0) return; const q = eo(cl(v / 0.3)), env = cl((t - tEnv) / 0.35);
  g.save(); g.globalAlpha = al * q * (1 - eio(cl((t - tEnv - 0.6) / 0.3))); g.translate(0, 40 * (1 - q));
  g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 40; g.fillStyle = "rgba(18,18,22,.96)"; g.beginPath(); g.roundRect(x, y, w, 108, 54); g.fill(); g.shadowBlur = 0;
  const nC = Math.round(txt.length * cl((v - 0.25) / Math.max(0.3, tEnv - t0 - 0.45))); g.font = "38px SFM"; g.fillStyle = "#fff"; g.textBaseline = "middle"; g.fillText(env > 0 ? "" : txt.slice(0, nC), x + 44, y + 56);
  const bx = x + w - 62, by = y + 54, pr = env > 0 ? 1 - 0.18 * Math.sin(Math.PI * cl(env * 2)) : 1; g.fillStyle = nC >= txt.length ? IG_AZ[1] : "rgba(255,255,255,.2)"; g.beginPath(); g.arc(bx, by, 38 * pr, 0, 7); g.fill();
  g.fillStyle = "#fff"; g.beginPath(); g.moveTo(bx - 14, by + 14); g.lineTo(bx + 16, by); g.lineTo(bx - 14, by - 14); g.lineTo(bx - 8, by); g.closePath(); g.fill();
  if (env > 0) { const yb = y - 40 - 140 * eo(env); g.globalAlpha = al * cl(1 - (t - tEnv - 0.5) / 0.3); g.font = "38px SFM"; const ww = g.measureText(txt).width + 64, gr = g.createLinearGradient(x + w - ww, yb, x + w, yb + 90); gr.addColorStop(0, IG_AZ[0]); gr.addColorStop(1, IG_AZ[1]);
    g.fillStyle = gr; g.beginPath(); g.roundRect(x + w - ww, yb, ww, 90, 45); g.fill(); g.fillStyle = "#fff"; g.fillText(txt, x + w - ww + 32, yb + 46); }
  g.restore(); }

// ======================================================================================================
// ================= VIDEO 12 v2 · VIDRIO LÍQUIDO (iOS) + 3D (Juan 27-nov: «tipo cápsulas de Facebook, más pro, tipo liquid… formatos tipo iPhone») =================
// ======================================================================================================
// vidrio líquido: refracta lo que hay detrás (desenfocado, un poco ampliado y más saturado), tinte claro, borde especular, brillo interior, sombra suave
function vidrioLiquido(g, src, x, y, w, h, r, o = {}) { const al = o.al ?? 1; if (al <= 0 || w <= 2 || h <= 2) return; g.save(); g.globalAlpha = al;
  g.save(); g.shadowColor = "rgba(10,10,26,.28)"; g.shadowBlur = 46; g.shadowOffsetY = 18; g.fillStyle = "rgba(255,255,255,.01)"; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, r); g.clip();
  if (src) { const m = 1.08, M = g.getTransform(), P = M.transformPoint(new DOMPoint(x + w / 2, y + h / 2)); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = `blur(${o.blur ?? 22}px) saturate(1.5) brightness(${o.br ?? 1.08})`;
    g.translate(P.x, P.y); g.scale(m, m); g.translate(-P.x, -P.y); g.drawImage(src, 0, 0, 1080, 1920); g.restore(); }
  g.fillStyle = o.tinte || "rgba(255,255,255,.16)"; g.fillRect(x, y, w, h);
  const hi = g.createLinearGradient(0, y, 0, y + h * 0.55); hi.addColorStop(0, "rgba(255,255,255,.34)"); hi.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = hi; g.fillRect(x, y, w, h * 0.55);
  g.restore();
  const rim = g.createLinearGradient(x, y, x + w, y + h); rim.addColorStop(0, "rgba(255,255,255,.95)"); rim.addColorStop(0.35, "rgba(255,255,255,.18)"); rim.addColorStop(0.7, "rgba(255,255,255,.12)"); rim.addColorStop(1, "rgba(255,255,255,.7)");
  g.strokeStyle = rim; g.lineWidth = 2.6; g.beginPath(); g.roundRect(x + 1.3, y + 1.3, w - 2.6, h - 2.6, r - 1); g.stroke();
  g.strokeStyle = "rgba(255,255,255,.22)"; g.lineWidth = 1; g.beginPath(); g.roundRect(x + 5, y + 5, w - 10, h - 10, Math.max(2, r - 5)); g.stroke();
  g.restore(); }
// avatar con inicial (sin emoji: Chromium de Debian no los tiene)
function avatarIni(g, x, y, r, ini, col) { g.save(); const gr = g.createLinearGradient(x - r, y - r, x + r, y + r); gr.addColorStop(0, col); gr.addColorStop(1, "#0A0A1A"); g.fillStyle = gr; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill();
  g.fillStyle = "#fff"; g.font = `700 ${Math.round(r * 0.95)}px SFB`; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(ini, x, y + 2); g.restore(); }
// cápsula de comentario tipo Facebook en vidrio líquido · entra subiendo y enfocándose; «Me gusta · Responder»; insignia roja de 1★
function capsulaComentario(g, src, x, y, w, t, t0, d, o = {}) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.3)), al = (o.al ?? 1) * cl(v / 0.12);
  g.save(); g.translate(0, 40 * (1 - q)); const k = lerp(0.92, 1, q); g.translate(x + w / 2, y + 80); g.scale(k, k); g.translate(-(x + w / 2), -(y + 80));
  if (q < 0.98) g.filter = `blur(${(10 * (1 - q)).toFixed(1)}px)`;
  g.font = "34px SFM"; const lineas = []; let cur = ""; d.txt.split(" ").forEach(p => { const pr = cur ? cur + " " + p : p; if (g.measureText(pr).width > w - 190) { lineas.push(cur); cur = p; } else cur = pr; }); if (cur) lineas.push(cur);
  const h = 96 + lineas.length * 42; avatarIni(g, x + 46, y + 50, 38, d.ini, d.av);
  vidrioLiquido(g, src, x + 100, y, w - 100, h, 36, {al, tinte: o.oscuro ? "rgba(20,22,34,.42)" : "rgba(255,255,255,.22)", br: o.oscuro ? 0.85 : 1.08});
  const ct = o.oscuro ? "#fff" : "#0A0A1A"; g.globalAlpha = al; g.fillStyle = ct; g.font = "700 32px SFB"; g.textBaseline = "alphabetic"; g.fillText(d.nom, x + 130, y + 48);
  g.font = "34px SFM"; lineas.forEach((l, i) => g.fillText(l, x + 130, y + 92 + i * 42));
  if (!o.sinMeta) { g.font = "600 24px SFB"; g.fillStyle = o.oscuro ? "rgba(255,255,255,.6)" : "rgba(10,10,26,.55)"; g.fillText(`${d.cuando || "1 h"}   Me gusta   Responder`, x + 130, y + h + 34); }
  const jz = o.tJuicio ? eb(cl((t - o.tJuicio) / 0.3)) : 0; if (jz > 0) { const bx = x + w - 26, by = y + h - 6; g.save(); g.translate(bx, by); g.scale(jz, jz); g.fillStyle = o.bien ? "#00E5CB" : "#FF2B3A"; g.shadowColor = "rgba(0,0,0,.3)"; g.shadowBlur = 14;
    g.beginPath(); g.roundRect(-74, -24, 148, 48, 24); g.fill(); g.shadowBlur = 0; g.fillStyle = o.bien ? "#0A0A1A" : "#fff"; g.font = "700 26px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(o.bien ? "★★★★★" : "1 ★", 0, 2); g.restore(); }
  g.restore(); }
// notificación iOS en vidrio líquido (ícono de app, «ahora», título y texto)
function notiLiquida(g, src, x, y, w, t, t0, d, o = {}) { const v = t - t0; if (v < 0) return; const q = eb(cl(v / 0.32)), al = (o.al ?? 1) * cl(v / 0.1), h = 150;
  g.save(); g.translate(x + w / 2, y + h / 2); g.scale(lerp(0.85, 1, cl(q, 0, 1.04)), lerp(0.85, 1, cl(q, 0, 1.04))); g.translate(-(x + w / 2), -(y + h / 2)); g.translate(0, -60 * (1 - cl(q)));
  vidrioLiquido(g, src, x, y, w, h, 40, {al, tinte: o.oscuro ? "rgba(30,32,44,.38)" : "rgba(255,255,255,.3)", br: o.oscuro ? 0.9 : 1.1});
  g.globalAlpha = al; const ic = g.createLinearGradient(x + 30, y + 30, x + 120, y + 120); ic.addColorStop(0, d.c0 || "#00E5CB"); ic.addColorStop(1, d.c1 || "#7B5EA7"); g.fillStyle = ic; g.beginPath(); g.roundRect(x + 30, y + 33, 84, 84, 20); g.fill();
  g.fillStyle = "#fff"; g.font = "700 44px SFB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(d.ico || "+", x + 72, y + 77); g.textAlign = "left"; g.textBaseline = "alphabetic";
  const ct = o.oscuro ? "#fff" : "#0A0A1A"; g.fillStyle = ct; g.font = "700 32px SFB"; g.fillText(d.tit, x + 140, y + 66); g.font = "32px SFM"; g.fillText(d.txt, x + 140, y + 110);
  g.fillStyle = o.oscuro ? "rgba(255,255,255,.6)" : "rgba(10,10,26,.5)"; g.font = "26px SFM"; g.textAlign = "right"; g.fillText(d.cuando || "ahora", x + w - 30, y + 66); g.restore(); }
// tarjeta de vidrio líquido con gráfica (sube/baja), girada en 3D (rotateY simulado con tiras)
function tarjetaGrafica(g, src, cx, cy, w, h, t, t0, o) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.4)), [c, x] = lienzo("tg_" + (o.id || 0), w, h);
  vidrioLiquido(x, null, 0, 0, w, h, 40, {tinte: o.oscuro ? "rgba(20,22,34,.55)" : "rgba(255,255,255,.55)"});
  const col = o.sube ? "#00E5CB" : "#FF2B3A", tc = o.oscuro ? "#fff" : "#0A0A1A";
  x.fillStyle = tc; x.font = "600 30px SFM"; x.fillText(o.tit, 40, 70); x.font = "700 92px SFB"; x.letterSpacing = "-4px"; x.fillStyle = o.sube ? tc : "#FF2B3A"; x.fillText(o.cifra, 36, 170); x.letterSpacing = "0px";
  const p = eio(cl((v - 0.15) / 0.9)), N = 40, pts = []; for (let i = 0; i <= N; i++) { const u = i / N; const yy = o.sube ? lerp(h - 60, 230, Math.pow(u, 1.4)) - 18 * Math.sin(u * 14) * (1 - u) : lerp(250, h - 60, Math.pow(u, 1.3)) + 18 * Math.sin(u * 14) * (1 - u); pts.push([40 + (w - 80) * u, yy]); }
  const n = Math.max(2, Math.round(N * p)); const ga = x.createLinearGradient(0, 220, 0, h); ga.addColorStop(0, o.sube ? "rgba(0,229,203,.45)" : "rgba(255,43,58,.4)"); ga.addColorStop(1, "rgba(255,255,255,0)");
  x.fillStyle = ga; x.beginPath(); x.moveTo(pts[0][0], h - 30); for (let i = 0; i < n; i++) x.lineTo(pts[i][0], pts[i][1]); x.lineTo(pts[n - 1][0], h - 30); x.closePath(); x.fill();
  x.strokeStyle = col; x.lineWidth = 9; x.lineCap = x.lineJoin = "round"; x.beginPath(); for (let i = 0; i < n; i++) i ? x.lineTo(pts[i][0], pts[i][1]) : x.moveTo(pts[i][0], pts[i][1]); x.stroke();
  x.fillStyle = col; x.beginPath(); x.arc(pts[n - 1][0], pts[n - 1][1], 13, 0, 7); x.fill();
  const ang = (o.ang ?? 0.35) * (1 - 0.6 * q) + 0.04 * Math.sin(t * 1.3), F = 1600, cs = Math.cos(ang), sn = Math.sin(ang), W2 = w / 2 * lerp(0.6, 1, q);
  const pr = X => { const Z = X * sn; return [cx + F * X * cs / (F + Z), F / (F + Z), F + Z]; }; const [xl, kl, zl] = pr(-W2), [xr, kr, zr] = pr(W2);
  g.save(); g.globalAlpha = cl(v / 0.12) * (o.al ?? 1); quadV(g, c, 0, 0, w, h, xl, cy - h / 2 * kl, cy + h / 2 * kl, xr, cy - h / 2 * kr, cy + h / 2 * kr, zl, zr, 90); g.restore(); }
// BLACK FRIDAY 3D: letras negras cromadas con extrusión profunda, borde de luz turquesa, barrido; giran desde el fondo (yaw) y llegan de frente
function letras3DCromo(g, lineas, cx, cy, capH, t, t0, o = {}) { const v = t - t0; if (v < 0) return; const key = "cromo_" + lineas.join("|") + capH;
  let c = _C51[key]; if (!c) { const fs = capH / 0.74, lh = capH * 1.12, D = Math.round(capH * 0.22), FT = `${fs}px TG`, LS = `${Math.round(capH * 0.04)}px`; c = document.createElement("canvas"); const m = document.createElement("canvas").getContext("2d"); m.font = FT; m.letterSpacing = LS;
      const W = Math.ceil(Math.max(...lineas.map(l => m.measureText(l).width)) + capH * 0.8 + D), H = Math.ceil(lh * (lineas.length - 1) + capH * 1.6 + D); c.width = W; c.height = H; const x = c.getContext("2d"); x.font = FT; x.letterSpacing = LS; x.textAlign = "center";
      const ys = lineas.map((_, i) => capH * 1.15 + i * lh);
      for (let i = D; i >= 1; i--) { const k = i / D; x.fillStyle = `rgb(${Math.round(lerp(40, 6, k))},${Math.round(lerp(44, 8, k))},${Math.round(lerp(58, 14, k))})`; lineas.forEach((l, j) => x.fillText(l, W / 2 - D / 2 + i * 0.55, ys[j] + i)); }
      const fg = x.createLinearGradient(0, 0, 0, H); fg.addColorStop(0, "#5B6172"); fg.addColorStop(0.42, "#14161F"); fg.addColorStop(0.5, "#0A0A1A"); fg.addColorStop(0.62, "#2D3140"); fg.addColorStop(1, "#0A0A1A");
      x.fillStyle = fg; lineas.forEach((l, j) => x.fillText(l, W / 2 - D / 2, ys[j]));
      x.strokeStyle = "rgba(0,229,203,.95)"; x.lineWidth = Math.max(2, capH * 0.018); lineas.forEach((l, j) => x.strokeText(l, W / 2 - D / 2, ys[j]));
      _C51[key] = c; }
  const sal = cl(o.sal ?? 0); if (sal >= 1) return; const q = eo(cl(v / 0.55)), ang = lerp(o.ang0 ?? -0.9, 0, q) + 0.035 * Math.sin(t * 1.2), s = lerp(1.9, 1, eo(cl(v / 0.45))) * (1 + 0.7 * eio(sal)), F = 1500, w = c.width, h = c.height;
  const [c2, x2] = lienzo("cromoSweep", w, h); x2.drawImage(c, 0, 0); const sw = (v - 0.35) / 0.7;
  if (sw > -0.2 && sw < 1.3) { x2.globalCompositeOperation = "source-atop"; const sx = lerp(-0.3, 1.3, sw) * w, gb = x2.createLinearGradient(sx - w * 0.15, 0, sx + w * 0.15, h); gb.addColorStop(0, "rgba(0,229,203,0)"); gb.addColorStop(0.5, "rgba(190,255,248,.85)"); gb.addColorStop(1, "rgba(0,229,203,0)"); x2.fillStyle = gb; x2.fillRect(0, 0, w, h); x2.globalCompositeOperation = "source-over"; }
  const W2 = w / 2 * s, H2 = h / 2 * s, cs = Math.cos(ang), sn = Math.sin(ang), pr = X => { const Z = X * sn; return [cx + F * X * cs / (F + Z), F / (F + Z), F + Z]; }, [xl, kl, zl] = pr(-W2), [xr, kr, zr] = pr(W2);
  g.save(); g.globalAlpha = cl(v / 0.08) * (o.al ?? 1) * (1 - sal); if (v < 0.25 || sal > 0) g.filter = `blur(${(14 * cl(1 - v / 0.25) + 18 * sal).toFixed(1)}px)`; g.shadowColor = "rgba(10,10,26,.45)"; g.shadowBlur = 50; g.shadowOffsetY = 26;
  quadV(g, c2, 0, 0, w, h, xl, cy - H2 * kl, cy + H2 * kl, xr, cy - H2 * kr, cy + H2 * kr, zl, zr, 120); g.restore(); }
// objeto 3D del banco que vuela en profundidad (parallax + desenfoque según distancia)
function objetoVuela(g, im, t, t0, de, a, dur, s0, s1, rot0, rot1, o = {}) { const v = t - t0; if (v < 0 || !ok(im)) return; const q = (o.ease || eo)(cl(v / dur)), x = lerp(de[0], a[0], q), y = lerp(de[1], a[1], q), s = lerp(s0, s1, q), r = lerp(rot0, rot1, q) + 0.04 * Math.sin(t * 2 + (o.fase || 0));
  g.save(); g.globalAlpha = cl(v / 0.1) * (o.al ?? 1); const bl = o.blur ?? 0; if (bl > 0.3) g.filter = `blur(${bl.toFixed(1)}px) ${o.filtro || ""}`; else if (o.filtro) g.filter = o.filtro; g.translate(x, y); g.rotate(r); if (o.espejo) g.scale(-1, 1);
  g.shadowColor = "rgba(10,10,26,.4)"; g.shadowBlur = 40; g.shadowOffsetY = 24; g.drawImage(im, -s / 2, -s / 2, s, s); g.restore(); }

// ================= §v3 (28-nov) · Juan: «me gusta mucho más el estilo liquid, los transparentes tipo iPhone, se ve más imponente» =================
// Estas definiciones van AL FINAL a propósito: reemplazan las de la v2 (en JS gana la última declaración).
// Vidrio iOS TRANSPARENTE: lo de atrás casi nítido (9 px), lente en el canto (la banda del borde aumenta ×1,16), brillo arriba y especular en el canto.
function _menosTinte(c, k) { return String(c).replace(/,\s*([\d.]+)\)\s*$/, (m, a) => `,${(parseFloat(a) * k).toFixed(3)})`); }
function vidrioLiquido(g, src, x, y, w, h, r, o = {}) { const al = (o.al ?? 1) * g.globalAlpha; if (al <= 0.002 || w <= 2 || h <= 2) return; g.save(); g.globalAlpha = al;   /* v3: respeta la transparencia de quien lo llama */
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
// tarjeta con gráfica en vidrio TRANSPARENTE: refracta lo que tiene detrás (su video por defecto, o el lienzo que se le pase en o.fondo)
function tarjetaGrafica(g, src, cx, cy, w, h, t, t0, o) { const v = t - t0; if (v < 0) return; const q = eo(cl(v / 0.4)), [c, x] = lienzo("tg_" + (o.id || 0), w, h);
  const F0 = o.fondo || elm("cv"); x.save(); x.beginPath(); x.roundRect(0, 0, w, h, 40); x.clip(); if (F0) { x.filter = "blur(9px) saturate(.35) brightness(1.05)"; x.drawImage(F0, cx - w / 2, cy - h / 2, w, h, -6, -6, w + 12, h + 12); x.filter = "none"; } x.restore();
  vidrioLiquido(x, null, 0, 0, w, h, 40, {tinte: o.oscuro ? "rgba(10,10,26,.45)" : "rgba(255,255,255,.34)"});
  const col = o.sube ? "#00E5CB" : "#FF2B3A", tc = o.oscuro ? "#fff" : "#0A0A1A";
  x.fillStyle = tc; x.font = "600 30px SFM"; x.fillText(o.tit, 40, 70); x.font = "700 92px SFB"; x.letterSpacing = "-4px"; x.fillStyle = o.sube ? tc : "#FF2B3A"; x.fillText(o.cifra, 36, 170); x.letterSpacing = "0px";
  const p = eio(cl((v - 0.15) / 0.9)), N = 40, pts = []; for (let i = 0; i <= N; i++) { const u = i / N; const yy = o.sube ? lerp(h - 60, 230, Math.pow(u, 1.4)) - 18 * Math.sin(u * 14) * (1 - u) : lerp(250, h - 60, Math.pow(u, 1.3)) + 18 * Math.sin(u * 14) * (1 - u); pts.push([40 + (w - 80) * u, yy]); }
  const n = Math.max(2, Math.round(N * p)); const ga = x.createLinearGradient(0, 220, 0, h); ga.addColorStop(0, o.sube ? "rgba(0,229,203,.45)" : "rgba(255,43,58,.4)"); ga.addColorStop(1, "rgba(255,255,255,0)");
  x.fillStyle = ga; x.beginPath(); x.moveTo(pts[0][0], h - 30); for (let i = 0; i < n; i++) x.lineTo(pts[i][0], pts[i][1]); x.lineTo(pts[n - 1][0], h - 30); x.closePath(); x.fill();
  x.strokeStyle = col; x.lineWidth = 9; x.lineCap = x.lineJoin = "round"; x.beginPath(); for (let i = 0; i < n; i++) i ? x.lineTo(pts[i][0], pts[i][1]) : x.moveTo(pts[i][0], pts[i][1]); x.stroke();
  x.fillStyle = col; x.beginPath(); x.arc(pts[n - 1][0], pts[n - 1][1], 13, 0, 7); x.fill();
  const ang = (o.ang ?? 0.35) * (1 - 0.6 * q) + 0.04 * Math.sin(t * 1.3), F = 1600, cs = Math.cos(ang), sn = Math.sin(ang), W2 = w / 2 * lerp(0.6, 1, q);
  const pr = X => { const Z = X * sn; return [cx + F * X * cs / (F + Z), F / (F + Z), F + Z]; }; const [xl, kl, zl] = pr(-W2), [xr, kr, zr] = pr(W2);
  g.save(); g.globalAlpha = cl(v / 0.12) * (o.al ?? 1); quadV(g, c, 0, 0, w, h, xl, cy - h / 2 * kl, cy + h / 2 * kl, xr, cy - h / 2 * kr, cy + h / 2 * kr, zl, zr, 90); g.restore(); }
// LETRAS GIGANTES DE VIDRIO LÍQUIDO (el nombre BLACK FRIDAY, 3 DÍAS): transparentes, refractan lo que tienen detrás (o.src), canto con luz arriba y sombra abajo,
// barrido de luz; cada letra se materializa desde el desenfoque con retardo propio (estudio 140 · J «letras que se materializan»). Sin color: blanco y negro por construcción.
function letrasVidrio(g, lineas, cx, cy, fs0, t, t0, t1, o = {}) { const v = t - t0; if (v < 0) return; const sal = cl((t - t1) / 0.17); if (sal >= 1) return;
  const fam = o.fam || "SFB", esp = o.esp ?? -0.035, lh = o.lh ?? 0.86, anchoMax = o.anchoMax ?? 1010;
  const [Mc, mx] = lienzo("lv_m", 1080, 1920), [Oc, ox] = lienzo("lv_o", 1080, 1920); mx.clearRect(0, 0, 1080, 1920); ox.clearRect(0, 0, 1080, 1920); mx.font = `${fs0}px ${fam}`; mx.letterSpacing = `${(fs0 * esp).toFixed(1)}px`;
  const wMax = Math.max(...lineas.map(l => mx.measureText(l).width)), fs = wMax > anchoMax ? Math.floor(fs0 * anchoMax / wMax) : fs0;
  mx.font = `${fs}px ${fam}`; mx.letterSpacing = `${(fs * esp).toFixed(1)}px`; mx.textBaseline = "alphabetic"; mx.fillStyle = "#fff";
  const y0 = cy - (lineas.length - 1) * fs * lh / 2 + fs * 0.36; let k = 0;
  lineas.forEach((l, j) => { const W = mx.measureText(l).width, yy = y0 + j * fs * lh;
    [...l].forEach((ch, i) => { const d = (o.paso ?? 1 / 30) * k + R(k + 3.7) * 0.18, q = eo(cl((v - d) / 0.17)); k++; if (q <= 0) return;
      const xx = cx - W / 2 + mx.measureText(l.slice(0, i)).width; mx.save(); mx.globalAlpha = q; if (q < 1) mx.filter = `blur(${(14 * (1 - q)).toFixed(1)}px)`; mx.fillText(ch, xx, yy); mx.restore();
      ox.save(); ox.globalAlpha = q; ox.font = mx.font; ox.letterSpacing = mx.letterSpacing; ox.textBaseline = "alphabetic"; ox.lineWidth = 2.5; ox.strokeStyle = "rgba(255,255,255,.7)"; ox.lineJoin = "round"; ox.strokeText(ch, xx, yy); ox.restore(); }); });
  const [C, c] = lienzo("lv_c", 1080, 1920); c.clearRect(0, 0, 1080, 1920);
  const capa = (key, fn) => { const [L, lx] = lienzo(key, 1080, 1920); lx.clearRect(0, 0, 1080, 1920); lx.globalCompositeOperation = "source-over"; fn(lx); return L; };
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
// foto B/N del banco DETRÁS de Juan a pantalla completa (tapa el cuarto), con empuje lento; entra por foco en 6 cuadros
function fotoDetras(g, im, t, t0, t1, o = {}) { if (!ok(im) || t < t0 || t >= t1) return; const v = t - t0, q = eo(cl(v / 0.2)), z = (o.zoom ?? 1.1) * (1 + 0.03 * cl(v / 3)) * lerp(1.06, 1, q);
  g.save(); g.filter = `grayscale(1) contrast(1.08) brightness(${o.br ?? 0.6})${q < 1 ? ` blur(${(10 * (1 - q)).toFixed(1)}px)` : ""}`; g.globalAlpha = cl(v / 0.1);
  const iw = im.naturalWidth, ih = im.naturalHeight, s = Math.max(1080 / iw, 1920 / ih) * z; g.drawImage(im, 540 - iw * s / 2 + (o.dx ?? 0), 960 - ih * s / 2 + (o.dy ?? 0), iw * s, ih * s); g.restore();
  const vi = g.createRadialGradient(540, 900, 300, 540, 960, 1250); vi.addColorStop(0, "rgba(0,0,0,0)"); vi.addColorStop(1, "rgba(0,0,0,.55)"); g.save(); g.globalAlpha = cl(v / 0.1); g.fillStyle = vi; g.fillRect(0, 0, 1080, 1920); g.restore(); }

// ================= LA CONSTRUCTORA · TORRE 3 (29-nov) · componentes propios =================
const SLc = {rojo: "#F70C43", marino: "#121C2E"};
const _cvSL = () => $("#cv");
// SUBTÍTULO SL (letra.md: Medium blanco, 1–3 palabras, −1 entre letras, cambia SECO; 1 palabra roja por bloque) · ch: [{a, b, palabras:[{txt, rojo}], oculto}]
function subsSL(g, t, ch, y) { const c = ch.find(c => t >= c.a && t < c.b); if (!c || c.oculto) return; const q = eo(cl((t - c.a) / 0.1));
  g.save(); g.font = "64px SLM"; g.letterSpacing = "-0.64px"; g.wordSpacing = "0.64px"; g.textBaseline = "alphabetic"; g.textAlign = "left";
  const ws = c.palabras.map(p => g.measureText(p.txt).width), esp = g.measureText(" ").width, W = ws.reduce((a, b) => a + b, 0) + esp * (ws.length - 1);
  g.globalAlpha = q; if (q < 0.98) g.filter = `blur(${(7 * (1 - q)).toFixed(1)}px)`; g.shadowColor = "rgba(0,0,0,.5)"; g.shadowBlur = 16; g.shadowOffsetY = 2;
  let x = 540 - W / 2; c.palabras.forEach((p, i) => { g.fillStyle = p.rojo ? SLc.rojo : "#fff"; g.fillText(p.txt, x, y + 10 * (1 - q)); x += ws[i] + esp; }); g.restore(); }
// COMENTARIO de vidrio (IG): avatar con inicial + nombre + pregunta · «muchas personas nos han preguntado» dicho literal
function comentarioSL(g, x, y, w, nombre, txt, ini, colAv, t, t0, t1) { const v = t - t0; if (v < 0) return; const sal = cl((t - t1) / 0.22); if (sal >= 1) return;
  const q = eb(cl(v / 0.32)), h = 124, cx = x + w / 2, cy = y + h / 2;
  g.save(); g.globalAlpha = cl(v / 0.08) * (1 - sal); g.translate(cx, cy - 70 * eio(sal)); const s = lerp(0.55, 1, q); g.scale(s, s); g.translate(-cx, -cy); if (sal > 0.02) g.filter = `blur(${(12 * sal).toFixed(1)}px)`;
  vidrioIOS(g, _cvSL(), x, y, w, h, 36, {tinte: "rgba(18,28,46,.34)", blur: 12});
  g.fillStyle = colAv; g.beginPath(); g.arc(x + 62, cy, 36, 0, 7); g.fill(); g.fillStyle = "#fff"; g.font = "36px SLB"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(ini, x + 62, cy + 1);
  g.textAlign = "left"; g.textBaseline = "alphabetic"; g.font = "28px SLB"; g.letterSpacing = "-0.3px"; g.fillStyle = "rgba(255,255,255,.75)"; g.fillText(nombre, x + 116, y + 50);
  g.font = "36px SLM"; g.letterSpacing = "-0.36px"; g.fillStyle = "#fff"; g.fillText(txt, x + 116, y + 94); g.restore(); }
// PÍLDORA de vidrio con check rojo (catálogo §13: punto → píldora con rebote del 4 %)
function pildoraSL(g, txt, cx, cy, t, t0, t1, o = {}) { const v = t - t0; if (v < 0) return; const sal = cl((t - t1) / 0.2); if (sal >= 1) return;
  g.save(); g.font = `${o.fs || 42}px SLM`; g.letterSpacing = `${-(o.fs || 42) * 0.01}px`; const tw = g.measureText(txt).width, H = (o.fs || 42) * 2.1, Wf = tw + H * 1.55;
  const q = cl(v / 0.33), ew = q < 0.45 ? eo(q / 0.45) * 1.04 : lerp(1.04, 1, eio((q - 0.45) / 0.55)), w = Math.max(H, Wf * ew), x = cx - w / 2, y = cy - H / 2;
  g.globalAlpha = cl(v / 0.06) * (1 - sal); g.translate(0, 30 * eio(sal)); if (sal > 0.02) g.filter = `blur(${(10 * sal).toFixed(1)}px)`;
  vidrioIOS(g, _cvSL(), x, y, w, H, H / 2, {tinte: "rgba(18,28,46,.38)", blur: 14});
  const cr = H * 0.32, ccx = x + H * 0.52; const qc = eb(cl((v - 0.12) / 0.22)); g.save(); g.translate(ccx, cy); g.scale(qc, qc); g.fillStyle = SLc.rojo; g.beginPath(); g.arc(0, 0, cr, 0, 7); g.fill();
  g.strokeStyle = "#fff"; g.lineWidth = cr * 0.22; g.lineCap = "round"; g.lineJoin = "round"; g.beginPath(); g.moveTo(-cr * 0.42, 0); g.lineTo(-cr * 0.1, cr * 0.32); g.lineTo(cr * 0.45, -cr * 0.3); g.stroke(); g.restore();
  if (q > 0.5) { g.globalAlpha *= cl((q - 0.5) / 0.4); g.fillStyle = "#fff"; g.textAlign = "left"; g.textBaseline = "middle"; g.fillText(txt, x + H * 0.98, cy + 2); } g.restore(); }
// imagen a cubrir un rectángulo con empuje (Ken Burns)
function _cubreSL(g, im, x, y, w, h, z, ox = 0, oy = 0) { const iw = im.naturalWidth, ih = im.naturalHeight, k = Math.max(w / iw, h / ih) * z; g.drawImage(im, x + w / 2 - iw * k / 2 + ox, y + h / 2 - ih * k / 2 + oy, iw * k, ih * k); }
function etiquetaIlustrativa(g, al = 1) { if (al <= 0.01) return; g.save(); g.globalAlpha = al * 0.8; g.font = "24px SLLI"; g.letterSpacing = "0.5px"; g.fillStyle = "#fff"; g.textAlign = "right"; g.shadowColor = "rgba(0,0,0,.6)"; g.shadowBlur = 8; g.fillText("imagen ilustrativa · Torre 3", 1040, 1860); g.restore(); }
// PORTAL (catálogo §26): marco con borde blanco que se abre detrás de ella (alto 0 → 100 % en 6 c) y en tFull crece a pantalla completa
function portalSL(g, im, t, t0, tFull, t1, R, o = {}) { if (!ok(im) || t < t0 || t >= t1) return 0; const v = t - t0, qa = eo(cl(v / 0.2)), qf = tFull ? eio(cl((t - tFull) / 0.36)) : 0;
  const [x0, y0, w0, h0] = R, hh = h0 * qa, x = lerp(x0, 0, qf), w = lerp(w0, 1080, qf), y = lerp(y0 + (h0 - hh) / 2, 0, qf), h = lerp(hh, 1920, qf), r = lerp(30, 0, qf);
  g.save(); if (qf < 0.99) { g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 50; g.shadowOffsetY = 22; g.fillStyle = "#fff"; g.beginPath(); g.roundRect(x - 5, y - 5, w + 10, h + 10, r + 4); g.fill(); g.shadowColor = "transparent"; }
  g.beginPath(); g.roundRect(x, y, w, h, r); g.clip(); _cubreSL(g, im, x, y, w, h, lerp(1.12, 1, eo(cl(v / 0.5))) * (1 + 0.025 * v), o.ox || 0, o.oy || 0); g.restore();
  etiquetaIlustrativa(g, qf); return qf; }
// FOTO A PANTALLA COMPLETA con empuje y LATIGAZO (estela horizontal de 3 cuadros al entrar y al salir)
function fotoFullSL(g, im, t, t0, t1, o = {}) { if (!ok(im) || t < t0 || t >= t1) return; const v = t - t0, d = t1 - t; const z = (o.z0 ?? 1.06) + (o.vz ?? 0.035) * v;
  let sx = 0, est = 0; if (o.entra !== false && v < 0.1) { const k = 1 - v / 0.1; sx = (o.dir ?? 1) * 140 * k * k; est = k; } if (o.sale && d < 0.1) { const k = 1 - d / 0.1; sx = -(o.dir ?? 1) * 140 * k * k; est = Math.max(est, k); }
  g.save(); const n = est > 0.05 ? 7 : 1; for (let i = 0; i < n; i++) { g.globalAlpha = n > 1 ? 1.6 / n : 1; _cubreSL(g, im, 0, 0, 1080, 1920, z, sx + (n > 1 ? (i / (n - 1) - 0.5) * 120 * est : 0), 0); } g.restore();
  if (o.ilustrativa !== false) etiquetaIlustrativa(g, 1); }
// TARJETAS QUE BROTAN detrás de ella (catálogo §30 · brote 3D): escala 0,2 → 1 con rebote, giros ±14°, abanico
function broteSL(g, ims, t, t0, t1, cx, cy) { const v = t - t0; if (v < 0) return; const sal = cl((t - t1) / 0.2); if (sal >= 1) return;
  ims.forEach((id, i) => { const im = elm(id); if (!ok(im)) return; const d = i * 0.07, q = eb(cl((v - d) / 0.3)); if (v < d) return; const ang = [-15, 0, 15][i], dx = [-330, 0, 330][i], dy = [40, -30, 40][i];
    const w = 300, h = 400; g.save(); g.globalAlpha = cl((v - d) / 0.06) * (1 - sal); g.translate(cx + dx * q, cy + dy * q - 120 * eio(sal)); g.rotate(ang * q * Math.PI / 180); g.scale(lerp(0.2, 1, q), lerp(0.2, 1, q));
    if (sal > 0.02) g.filter = `blur(${(12 * sal).toFixed(1)}px)`; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 36; g.shadowOffsetY = 16; g.fillStyle = "#fff"; g.beginPath(); g.roundRect(-w / 2 - 8, -h / 2 - 8, w + 16, h + 16, 30); g.fill(); g.shadowColor = "transparent";
    g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, 24); g.clip(); _cubreSL(g, im, -w / 2, -h / 2, w, h, 1.05); g.restore(); }); }
// LA PELOTA de tenis (Higgsfield sin fondo) vuela en arco, gira y aterriza como el PUNTO DE LA «i» de «tenis»
function pelotaSL(g, t, t0, tl, x0, y0, x1, y1, r) { const im = elm("t3_pelota"); if (!ok(im) || t < t0) return; const q = cl((t - t0) / (tl - t0)), e = eio(q);
  const x = lerp(x0, x1, e), y = lerp(y0, y1, e) - Math.sin(Math.PI * q) * 260, sq = t > tl ? 1 + 0.25 * Math.exp(-(t - tl) / 0.06) * Math.sin((t - tl) * 40) : 1, rr = r * lerp(1.8, 1, e);
  g.save(); g.translate(x, y); g.rotate(q * 9); g.scale(sq, 2 - sq); if (q < 1) { g.filter = `blur(${(3 * (1 - q)).toFixed(1)}px)`; } g.shadowColor = "rgba(0,0,0,.3)"; g.shadowBlur = 12; g.shadowOffsetY = 6; g.drawImage(im, -rr, -rr, 2 * rr, 2 * rr); g.restore(); }
// RAYO de luz anamórfico blanco-cálido que cruza (el golpe de lujo de las refs)
function rayoSL(g, t, t0, y, o = {}) { const d = o.d || 0.4, v = t - t0; if (v < 0 || v > d) return; const p = eio(v / d), x = (o.dir || 1) > 0 ? lerp(-300, 1380, p) : lerp(1380, -300, p), a = Math.sin(Math.PI * v / d);
  g.save(); g.globalCompositeOperation = "lighter"; g.save(); g.translate(x, y); g.scale(8, 1); let r = g.createRadialGradient(0, 0, 0, 0, 0, 80); r.addColorStop(0, `rgba(255,236,210,${(0.45 * a).toFixed(3)})`); r.addColorStop(1, "rgba(255,236,210,0)"); g.fillStyle = r; g.beginPath(); g.arc(0, 0, 80, 0, 7); g.fill(); g.restore();
  g.save(); g.translate(x, y); g.scale(14, 0.07); r = g.createRadialGradient(0, 0, 0, 0, 0, 70); r.addColorStop(0, `rgba(255,255,255,${(0.95 * a).toFixed(3)})`); r.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = r; g.beginPath(); g.arc(0, 0, 70, 0, 7); g.fill(); g.restore(); g.restore(); }
function flashSL(g, t, t0, a = 0.55, d = 0.16) { const v = t - t0; if (v < 0 || v > d) return; g.save(); g.globalAlpha = a * (1 - v / d); g.fillStyle = "#fff"; g.fillRect(0, 0, 1080, 1920); g.restore(); }
// ancho de un texto en SL (para colocar la pelota sobre la «i»)
function anchoTxtSL(txt, fs, fam = "SLB", esp = -0.035) { const [, m] = lienzo("sl_med", 8, 8); m.font = `${fs}px ${fam}`; m.letterSpacing = `${(fs * esp).toFixed(1)}px`; return m.measureText(txt).width; }

// ================= v2 (29-nov noche) =================
// B-roll REAL pintado EN fctx (encima de ella), en orden con las demás capas: espera = (anterior + carga) → dibuja.
// o = {max (último cuadro), z (zoom), vz (zoom/s), dy (px, para el latigazo), by (desenfoque vertical px), al}
function brollF(n, t0, t, o = {}) { const k = Math.min(o.max ?? 89, Math.max(0, Math.floor((t - t0) * 30 * (o.vel || 1) + (o.desde || 0)))), tk = turno;
  const pr = carga1(`broll/${n}/${String(k).padStart(6, "0")}.jpg`);
  espera = Promise.all([espera, pr]).then(([, im]) => { if (tk !== turno) return; const z = (o.z || 1) + (o.vz || 0) * (t - t0);
    fctx.save(); fctx.globalAlpha = o.al ?? 1; if ((o.by || 0) > 0.5) fctx.filter = `blur(${(o.by / 3).toFixed(1)}px)`;
    fctx.translate(540, 960 + (o.dy || 0)); fctx.scale(z, z); fctx.translate(-540, -960); fctx.drawImage(im, 0, 0, 1080, 1920);
    if ((o.by || 0) > 0.5) { fctx.globalAlpha = (o.al ?? 1) * 0.35; fctx.drawImage(im, 0, -o.by, 1080, 1920); fctx.drawImage(im, 0, o.by, 1080, 1920); }
    fctx.restore(); }).catch(e => window.__errores.push("brollF " + n + " " + e)); }
// latigazo vertical (Dc_Eq @11,87): la toma nueva baja desde arriba en 5 c con desenfoque vertical 40 → 0
function latigazoV(n, tW, t, o = {}) { const k = (t - tW) * 30; if (k < 0) return; const q = Math.min(4, k);
  brollF(n, tW, t, {...o, dy: -1920 * _kf([0.85, 0.40, 0.12, 0.03, 0], q), by: _kf([40, 26, 12, 4, 0], q)}); }
// cierre v2b (crítico: «logo y rótulos sobre la toma viva desde 31,40; el lavado borra solo el fondo en 13 c»): logo BLANCO sobre el video → pasa a logo de COLOR mientras el fondo se lava a blanco
function finCierre(g, t, o = {}) { const dT = (o.tL ?? 31.40) - 31.40, tL = 31.40 + dT, tW0 = (o.soloColor ? 31.40 : 31.83) + dT;   // v2: soloColor = sin el logo blanco (sobre la pared blanca no se leía) ni fundido doble   // segundo video: tiempo y rótulo propios if (t < tL) return;   // v2b-2 (crítico 30-nov): un solo logo, rótulos sobre blanco, tarjeta viva
  const q = cl((t - tW0) * 30 / 13), a = eo(cl((t - tL) * 30 / 5)), b = 10 * (1 - a), z = 1 + 0.04 * cl((t - tW0) / 2.2);
  g.save(); g.fillStyle = `rgba(255,255,255,${q.toFixed(3)})`; g.fillRect(0, 0, 1080, 1920); g.restore();
  const LB = elm("logoSL"), LC = elm("logoSLc"), w = 600 * z, y0 = 800;
  g.save(); if (b > 0.3) g.filter = `blur(${b.toFixed(1)}px)`;
  const cambio = cl((q - 0.9) / 0.1);   // el logo de color trae fondo blanco propio: solo aparece con el fondo YA blanco (si no, se ve un recuadro)
  if (ok(LB) && cambio < 1 && !o.soloColor) { const h = w * LB.naturalHeight / LB.naturalWidth; g.globalAlpha = a * (1 - cambio); g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 24; g.drawImage(LB, 540 - w / 2, y0 - h / 2, w, h); g.shadowBlur = 0; }
  if (ok(LC) && cambio > 0) { const wc = w * 0.93, h = wc * LC.naturalHeight / LC.naturalWidth; g.globalAlpha = o.soloColor ? cambio : a * cambio; g.drawImage(LC, 540 - wc / 2, y0 - 20 - h / 2, wc, h); }
  g.restore();
  const aT = eo(cl((t - 32.05 - dT) * 30 / 6)); if (aT <= 0) return;   // rótulos SOLO con el fondo ya blanco (antes caían sobre su cuerpo)
  g.save(); g.globalAlpha = aT; g.textAlign = "center";
  g.font = "50px SLB"; g.letterSpacing = "-0.5px"; g.fillStyle = "#272758"; g.fillText(o.rotulo || "torre 3 · altos de la colina", 540, 1110 + 14 * (1 - aT));
  const lw = 340 * eo(cl((t - 32.15 - dT) * 30 / 8)); g.fillStyle = "#E84D68"; g.fillRect(540 - lw / 2, 1138, lw, 3);   // línea roja que crece
  const tr = lerp(1.6, 0.6, eo(cl((t - 32.2 - dT) * 30 / 18)));   // el rótulo espaciado se va cerrando (cierra · 8718 @6,47)
  g.font = "30px SLR"; g.letterSpacing = `${tr.toFixed(2)}px`; g.fillStyle = "#E84D68"; g.globalAlpha = aT * eo(cl((t - 32.2 - dT) * 30 / 6)); g.fillText("C O N F I A N Z A   Q U E   C O N S T R U Y E", 540, 1192);
  g.restore(); }

// ================= DUOAGE (4-dic) · Juan sobre la prueba 1: «mucha letra y letra… se ve muy aburrido… crea algunas cosas con código · fondo beige y que se vea la piel» =================
// util: estrella de 4 puntas (destello de luz sobre la piel)
function _daEstrella(g, x, y, r, a) { if (a <= 0) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.fillStyle = "#FFF8EC"; g.shadowColor = "rgba(255,236,200,.95)"; g.shadowBlur = r * 1.6;
  g.beginPath(); g.moveTo(0, -r); g.quadraticCurveTo(0, 0, r, 0); g.quadraticCurveTo(0, 0, 0, r); g.quadraticCurveTo(0, 0, -r, 0); g.quadraticCurveTo(0, 0, 0, -r); g.fill(); g.restore(); }
const _daRnd = s => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

// ---------- 1 · PIEL + LUZ DE DIODO (código): toma la pantalla un fondo BEIGE que respira · entra la tarjeta con la piel en macro (sube girando) · baja la BARRA DE DIODOS que se enciende
// LED por LED · su luz barre la piel y la deja LUMINOSA (destellos que nacen donde pasó) · el texto vive PEGADO a la tarjeta, en bloque
// o = {t0, t1, im, tLed, tBarre, tLum, tBel, tPiel}
function daPielLuz(g, t, o) { if (t < o.t0 || t > o.t1 + 0.3) return; const n = (t - o.t0) * 30, m = (t - o.t1) * 30, ent = eo(cl(n / 9)), sal = m > 0 ? eio(cl(m / 8)) : 0;
  g.save(); g.globalAlpha = 1 - sal;
  // fondo beige con dos manchas de luz cálida que se mueven despacio (materia + luz, nunca degradado de color)
  const gr = g.createLinearGradient(0, 0, 0, 1920); gr.addColorStop(0, "#F6EDE3"); gr.addColorStop(1, "#E4D2BF"); g.fillStyle = gr;
  g.save(); const cx0 = 540, cy0 = 960, rr = lerp(0, 1300, ent); g.beginPath(); g.arc(cx0, cy0, rr, 0, 2 * Math.PI); g.clip(); g.fillRect(0, 0, 1080, 1920);   // entra como un círculo que se abre desde el centro
  for (const [bx, by, br, f] of [[260, 420, 520, 0.3], [860, 1500, 620, 0.22]]) { const ox = 60 * Math.sin((t - o.t0) * 0.9 + bx), oy = 40 * Math.cos((t - o.t0) * 0.7 + by), rg = g.createRadialGradient(bx + ox, by + oy, 0, bx + ox, by + oy, br);
    rg.addColorStop(0, `rgba(255,250,242,${f + 0.25})`); rg.addColorStop(1, "rgba(255,250,242,0)"); g.fillStyle = rg; g.fillRect(0, 0, 1080, 1920); }
  // la tarjeta con la piel: sube 260 px girando 14° → 0 en 12 c, zoom lento dentro
  const w = 820, h = 1020, x = 540 - w / 2, y = 470, q = eo(cl((n - 3) / 12)), dy = (1 - q) * 260, rot = (1 - q) * 0.24;
  g.save(); g.translate(540, y + h / 2 + dy); g.rotate(rot * 0.3); g.transform(1, 0, -rot * 0.4, 1, 0, 0); g.translate(-540, -(y + h / 2)); g.globalAlpha *= cl((n - 3) / 5);
  g.save(); g.shadowColor = "rgba(90,50,30,.28)"; g.shadowBlur = 70; g.shadowOffsetY = 30; g.fillStyle = "#F7F0E8"; g.beginPath(); g.roundRect(x - 14, y - 14, w + 28, h + 28, 54); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 42); g.clip();
  const z = 1.06 + 0.07 * cl((t - o.t0) / 4), lum = cl((t - o.tBarre) / 1.1);
  g.filter = `brightness(${(0.9 + 0.16 * lum).toFixed(3)}) saturate(${(0.92 + 0.1 * lum).toFixed(3)})`;
  if (o.im && o.im.naturalWidth) _glCubre(g, o.im, x - w * (z - 1) / 2, y - h * (z - 1) / 2, w * z, h * z); else { g.fillStyle = "#D9A98C"; g.fillRect(x, y, w, h); }
  g.filter = "none";
  // la LUZ que barre (de arriba a abajo): franja cálida suave + lo que ya pasó queda más luminoso
  if (t >= o.tBarre) { const p = eio(cl((t - o.tBarre) / 1.1)), yb = y - 200 + (h + 400) * p;
    const lg = g.createLinearGradient(0, yb - 260, 0, yb + 120); lg.addColorStop(0, "rgba(255,226,190,0)"); lg.addColorStop(0.75, "rgba(255,214,170,.42)"); lg.addColorStop(0.9, "rgba(255,246,230,.75)"); lg.addColorStop(1, "rgba(255,240,220,0)");
    g.globalCompositeOperation = "screen"; g.fillStyle = lg; g.fillRect(x, y, w, h);
    const ya = g.createLinearGradient(0, y, 0, Math.max(y + 1, yb - 200)); ya.addColorStop(0, "rgba(255,236,214,.20)"); ya.addColorStop(1, "rgba(255,236,214,.12)"); g.fillStyle = ya; g.fillRect(x, y, w, Math.max(0, yb - 200 - y));
    g.globalCompositeOperation = "source-over";
    for (let i = 0; i < 26; i++) { const sx = x + 60 + _daRnd(i) * (w - 120), sy = y + 60 + _daRnd(i + 50) * (h - 160), tp = o.tBarre + 1.1 * (sy - y + 200) / (h + 400);   // nacen cuando la luz pasa por su sitio
      const v = (t - tp) * 30; if (v > 0) _daEstrella(g, sx, sy, (10 + 14 * _daRnd(i + 9)) * Math.sin(cl(v / 14) * Math.PI), Math.sin(cl(v / 14) * Math.PI) * 0.95); } }
  g.restore();
  g.save(); g.strokeStyle = "rgba(255,255,255,.55)"; g.lineWidth = 2; g.beginPath(); g.roundRect(x + 1, y + 1, w - 2, h - 2, 42); g.stroke(); g.restore();
  g.restore();
  // la BARRA DE DIODOS: baja desde arriba (8 c) y se enciende LED por LED (1 c cada uno) · cono de luz hacia la piel
  const nb = (t - o.tLed) * 30; if (nb > 0) { const qb = _vvAtras(cl(nb / 8), 1.3), bw = 640, bh = 92, bx = 540 - bw / 2, by = lerp(-140, 300, qb);
    const enc = Math.floor(cl((nb - 6) / 12) * 12), on = cl((nb - 6) / 12);
    if (on > 0) { const cg = g.createLinearGradient(0, by + bh, 0, by + bh + 760); cg.addColorStop(0, `rgba(255,190,150,${0.45 * on})`); cg.addColorStop(1, "rgba(255,190,150,0)");
      g.save(); g.fillStyle = cg; g.beginPath(); g.moveTo(bx + 30, by + bh - 10); g.lineTo(bx + bw - 30, by + bh - 10); g.lineTo(bx + bw + 160, by + bh + 760); g.lineTo(bx - 160, by + bh + 760); g.closePath(); g.fill(); g.restore(); }
    g.save(); g.shadowColor = "rgba(40,10,14,.35)"; g.shadowBlur = 30; g.shadowOffsetY = 10; const bg = g.createLinearGradient(0, by, 0, by + bh); bg.addColorStop(0, "#3A1B20"); bg.addColorStop(1, "#16080A");
    g.fillStyle = bg; g.beginPath(); g.roundRect(bx, by, bw, bh, 46); g.fill(); g.restore();
    for (let i = 0; i < 12; i++) { const lx = bx + 70 + i * (bw - 140) / 11, ly = by + bh / 2, ok = i < enc;
      g.save(); if (ok) { g.shadowColor = "rgba(255,120,90,.95)"; g.shadowBlur = 22; } g.fillStyle = ok ? "#FFB08A" : "#4A2A2E"; g.beginPath(); g.arc(lx, ly, 13, 0, 2 * Math.PI); g.fill();
      if (ok) { g.fillStyle = "#FFF4EC"; g.beginPath(); g.arc(lx, ly, 6, 0, 2 * Math.PI); g.fill(); } g.restore(); }
    _vvFont(g, "SLB", 64, -0.045); g.textAlign = "center"; g.fillStyle = `rgba(108,22,39,${cl((nb - 8) / 5)})`; g.fillText("luz de diodo", 540, by - 34 + 16 * (1 - eo(cl((nb - 8) / 6)))); }
  g.restore(); }

// ---------- 2 · ÓRBITA DE LAS 3 TECNOLOGÍAS alrededor de su cabeza (Juan aprobó la órbita en el abogado: «me gusta cómo da vueltas alrededor de él»; aquí reemplaza las píldoras)
// esferas de VIDRIO borgoña con su ícono, que nacen detrás de su cabeza y salen a la órbita; las de atrás pasan DETRÁS de ella (mate), las de adelante por delante
// capa = "atras" | "delante" · o = {cx, cy, rx, ry, t1, items: [{ico, txt, t, col}]}
function daOrbita(g, t, o, capa) { const it = o.items; if (t < it[0].t - 0.1 || t > o.t1 + 0.4) return; const sal = cl((t - o.t1) * 30 / 9);
  const giro = (t - it[0].t) * 0.85, N = it.length;
  if (capa === "atras") { g.save(); g.globalAlpha = 0.35 * (1 - sal) * cl((t - it[0].t) * 30 / 8); g.strokeStyle = "#FFFFFF"; g.lineWidth = 2.5; g.setLineDash([3, 14]); g.beginPath(); g.ellipse(o.cx, o.cy, o.rx, o.ry, -0.08, 0, 2 * Math.PI); g.stroke(); g.restore(); }
  it.forEach((b, i) => { const v = (t - b.t) * 30; if (v < 0) return; const e = _vvAtras(cl(v / 10), 1.4), ang = giro + i * 2 * Math.PI / N - 0.35,
      px = o.cx + Math.cos(ang) * o.rx * e * (1 + 0.6 * sal), py = o.cy + Math.sin(ang) * o.ry * e - 0.08 * Math.cos(ang) * o.rx * e, prof = Math.sin(ang);   // prof > 0 = adelante
    if ((capa === "delante") !== (prof > 0)) return;
    const s = (0.78 + 0.22 * (prof + 1) / 2) * lerp(0.3, 1, e), R = 100 * s, al = cl(v / 4) * (1 - sal) * (prof > 0 ? 1 : 0.85);
    g.save(); g.globalAlpha = al; g.shadowColor = "rgba(30,6,10,.35)"; g.shadowBlur = 30; g.shadowOffsetY = 12;
    const rg = g.createRadialGradient(px - R * 0.35, py - R * 0.4, R * 0.1, px, py, R); rg.addColorStop(0, "rgba(255,255,255,.95)"); rg.addColorStop(0.18, b.col || VV.borC); rg.addColorStop(1, VV.borO);
    g.fillStyle = rg; g.beginPath(); g.arc(px, py, R, 0, 2 * Math.PI); g.fill(); g.shadowColor = "transparent";
    g.strokeStyle = "rgba(255,255,255,.55)"; g.lineWidth = 2; g.stroke();
    g.globalAlpha = al * 0.55; g.fillStyle = "#FFFFFF"; g.beginPath(); g.ellipse(px - R * 0.32, py - R * 0.5, R * 0.34, R * 0.16, -0.5, 0, 2 * Math.PI); g.fill(); g.globalAlpha = al;   // reflejo de vidrio
    vvIcono(g, b.ico, px, py + 4 * s, R * 1.1, "#FFFFFF", cl((v - 3) / 6));
    const tl = cl((v - 6) / 6); if (tl > 0) { _vvFont(g, "SLB", 56 * s, -0.03); g.textAlign = "center"; g.globalAlpha = al * tl; g.shadowColor = "rgba(40,8,14,.6)"; g.shadowBlur = 14; g.shadowOffsetY = 3;
      g.fillStyle = "#FFFFFF"; g.fillText(b.txt, px, py + R + 62 * s + (1 - tl) * 14); }
    if (v < 12) { g.globalAlpha = (1 - v / 12) * 0.8; g.strokeStyle = b.col || VV.borC; g.lineWidth = 5; g.beginPath(); g.arc(px, py, R + v * 4, 0, 2 * Math.PI); g.stroke(); }   // onda al llegar
    g.restore(); }); }

// ---------- 3 · LA MELANINA POR DENTRO (corte de la piel en vidrio): capas de piel + gránulos de melanina HONDOS (la mancha es profunda) · baja el láser y los DESACTIVA (se rompen en chispas)
// o = {x, y, w, h, t0, t1, tRayo, tRompe}
function daMelanina(g, t, o) { if (t < o.t0 || t > o.t1 + 0.3) return; const n = (t - o.t0) * 30, m = (t - o.t1) * 30, sal = m > 0 ? eio(cl(m / 7)) : 0;
  const q = _vvAtras(cl(n / 10), 1.2), x = o.x, y = o.y + (1 - q) * 120 + sal * 80, w = o.w, h = o.h * lerp(0.2, 1, eo(cl(n / 8)));
  g.save(); g.globalAlpha = cl(n / 4) * (1 - sal);
  g.save(); g.shadowColor = "rgba(30,6,10,.30)"; g.shadowBlur = 40; g.shadowOffsetY = 16; g.fillStyle = "rgba(255,248,240,.9)"; g.beginPath(); g.roundRect(x, y, w, h, 34); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x + 10, y + 10, w - 20, h - 20, 26); g.clip();
  const capas = [[0, 0.16, "#F3D9C6"], [0.16, 0.34, "#E8BFA3"], [0.34, 1, "#D99C8A"]];   // epidermis · basal · dermis
  for (const [a, b, c] of capas) { g.fillStyle = c; g.fillRect(x, y + 10 + (h - 20) * a, w, (h - 20) * (b - a) + 1); }
  g.strokeStyle = "rgba(160,90,70,.35)"; g.lineWidth = 2; for (const a of [0.16, 0.34]) { g.beginPath(); for (let k = 0; k <= 20; k++) { const xx = x + w * k / 20, yy = y + 10 + (h - 20) * a + 6 * Math.sin(k * 1.3 + t * 2); k ? g.lineTo(xx, yy) : g.moveTo(xx, yy); } g.stroke(); }
  // gránulos de melanina: racimo hondo, laten; al romperse se vuelven chispas
  const r0 = (t - o.tRompe) * 30;
  for (let i = 0; i < 34; i++) { const gx = x + w * (0.18 + 0.64 * _daRnd(i + 3)), gy = y + (h - 20) * (0.42 + 0.46 * _daRnd(i + 77)), gr = 9 + 9 * _daRnd(i + 31), late = 1 + 0.08 * Math.sin(t * 6 + i);
    const ri = r0 - (gy - y) / h * 8;   // se rompen de arriba hacia abajo
    if (ri < 0) { g.fillStyle = i % 3 ? "#6B3A22" : "#4E2816"; g.beginPath(); g.arc(gx, gy, gr * late * cl(n / 10), 0, 2 * Math.PI); g.fill(); }
    else if (ri < 14) { const p = ri / 14; for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + i, d = gr * (1 + 3 * p); g.fillStyle = `rgba(255,236,210,${1 - p})`; g.beginPath(); g.arc(gx + Math.cos(a) * d, gy + Math.sin(a) * d, 4 * (1 - p) + 1, 0, 2 * Math.PI); g.fill(); } } }
  // el LÁSER baja (4 c) y se queda latiendo
  const rv = (t - o.tRayo) * 30; if (rv > 0) { const lx = x + w / 2, ly = y + 10 + (h - 20) * cl(rv / 4) * 0.92, an = 16 + 4 * Math.sin(t * 30);
    const lg = g.createLinearGradient(lx - an * 3, 0, lx + an * 3, 0); lg.addColorStop(0, "rgba(255,120,120,0)"); lg.addColorStop(0.5, "rgba(255,90,100,.55)"); lg.addColorStop(1, "rgba(255,120,120,0)");
    g.fillStyle = lg; g.fillRect(lx - an * 3, y, an * 6, ly - y); g.fillStyle = "rgba(255,245,245,.95)"; g.fillRect(lx - 3, y, 6, ly - y);
    g.save(); g.shadowColor = "rgba(255,90,100,.95)"; g.shadowBlur = 40; g.fillStyle = "#FFF"; g.beginPath(); g.arc(lx, ly, 10 + 3 * Math.sin(t * 25), 0, 2 * Math.PI); g.fill(); g.restore();
    // barrido lateral del láser cuando rompe
    if (r0 > 0) { const sw = Math.sin(cl(r0 / 18) * Math.PI) * w * 0.32; g.fillStyle = "rgba(255,200,200,.35)"; g.beginPath(); g.moveTo(lx - 3, y); g.lineTo(lx - sw, ly); g.lineTo(lx + sw, ly); g.lineTo(lx + 3, y); g.closePath(); g.fill(); } }
  g.restore();
  // rótulos finos
  _vvFont(g, "SFM", 28, -0.01); g.fillStyle = "rgba(60,20,24,.75)"; g.textAlign = "left"; g.fillText("epidermis", x + 26, y + 46); if (h > 300) g.fillText("melanina", x + 26, y + h - 30);
  g.restore(); }

// ---------- 4 · RAYO LÁSER que cruza el cuadro DETRÁS de ella en «láser» (6 c) con destello donde pega
function daRayo(g, t, o) { const v = (t - o.t) * 30; if (v < 0 || v > 16) return; const p = cl(v / 6), a = v < 10 ? 1 : 1 - (v - 10) / 6;
  const x0 = o.x0, y0 = o.y0, x1 = lerp(x0, o.x1, p), y1 = lerp(y0, o.y1, p);
  g.save(); g.globalAlpha = a; g.lineCap = "round"; g.globalCompositeOperation = "screen";
  for (const [lw, c] of [[46, "rgba(255,60,80,.18)"], [20, "rgba(255,80,100,.45)"], [6, "rgba(255,240,240,1)"]]) { g.strokeStyle = c; g.lineWidth = lw; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); }
  const rg = g.createRadialGradient(x1, y1, 0, x1, y1, 160 * a); rg.addColorStop(0, "rgba(255,250,250,1)"); rg.addColorStop(0.3, "rgba(255,100,120,.55)"); rg.addColorStop(1, "rgba(255,100,120,0)"); g.fillStyle = rg; g.fillRect(x1 - 170, y1 - 170, 340, 340);
  g.restore(); }

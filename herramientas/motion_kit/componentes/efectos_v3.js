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

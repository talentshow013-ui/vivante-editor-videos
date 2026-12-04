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

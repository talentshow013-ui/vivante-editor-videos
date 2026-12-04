// KIT · notificaciones iOS (canvas + DOM estilo Apple) y capas isométricas. Datos por video en piezas/esc.js: NOTI = [[app/empresa, texto, índice_palabra]], CAPAS = [[num, nombre, color]], NOTI_FIN = {titulo, txt, t: () => tiempo}
// notificaciones iOS (empresas que preguntan)
function notificacion(x, y, w, app, titulo, txt, q, k) { if (q <= 0) return; fctx.save(); fctx.globalAlpha = cl(q * 2); fctx.translate(x, y); fctx.scale(cl(q, 0, 1.04), cl(q, 0, 1.04));
  fctx.shadowColor = "rgba(0,0,0,.45)"; fctx.shadowBlur = 40; fctx.shadowOffsetY = 14; fctx.fillStyle = "rgba(235,236,242,.94)"; fctx.beginPath(); fctx.roundRect(-w / 2, -64, w, 128, 34); fctx.fill(); fctx.shadowColor = "transparent";
  fctx.fillStyle = k % 2 ? "#0A0A1A" : "#00E5CB"; fctx.beginPath(); fctx.roundRect(-w / 2 + 22, -38, 76, 76, 18); fctx.fill(); fctx.fillStyle = k % 2 ? "#00E5CB" : "#0A0A1A"; fctx.font = "40px SFB"; fctx.textAlign = "center"; fctx.textBaseline = "middle"; fctx.fillText(app, -w / 2 + 60, 2);
  fctx.textAlign = "left"; fctx.fillStyle = "#0A0A1A"; fctx.font = "30px SFB"; fctx.fillText(titulo, -w / 2 + 120, -18); fctx.font = "28px SFM"; fctx.fillStyle = "#3a3b48"; fctx.fillText(txt, -w / 2 + 120, 22);
  fctx.textAlign = "right"; fctx.font = "22px SFM"; fctx.fillStyle = "#8a8b99"; fctx.fillText("ahora", w / 2 - 26, -18); fctx.restore(); }
// capas del agente (vista explosionada isométrica)
function capaIso(cx, cy, s, col, k, al) { const W = 420, H = 300; fctx.save(); fctx.globalAlpha = al; fctx.setTransform(s * 0.86, s * 0.5, -s * 0.86, s * 0.5, cx, cy);
  fctx.fillStyle = "rgba(14,18,34,.92)"; fctx.strokeStyle = col; fctx.lineWidth = 3 / s; fctx.beginPath(); fctx.roundRect(-W / 2, -H / 2, W, H, 26); fctx.fill(); fctx.stroke();
  fctx.fillStyle = col; fctx.globalAlpha = al * 0.9;
  if (k === 0) { [[-150, -90, 220], [-30, -30, 200], [-150, 30, 160]].forEach(([x, y, w], i) => { fctx.globalAlpha = al * (i === 1 ? 0.5 : 0.9); fctx.beginPath(); fctx.roundRect(x, y, w, 44, 22); fctx.fill(); }); }
  if (k === 1) for (let i = 0; i < 34; i++) { const h = 20 + 90 * Math.abs(Math.sin(i * 0.7 + Date.now() * 0)) * (0.4 + 0.6 * R(i)); fctx.fillRect(-180 + i * 11, -h / 2, 6, h); }
  if (k === 2) for (let i = 0; i < 4; i++) { fctx.beginPath(); fctx.arc(-150, -95 + i * 62, 14, 0, Math.PI * 2); fctx.fill(); fctx.globalAlpha = al * 0.45; fctx.fillRect(-120, -105 + i * 62, 240 - i * 30, 20); fctx.globalAlpha = al * 0.9; }
  if (k === 3) for (let i = 0; i < 6; i++) { fctx.globalAlpha = al * (0.4 + 0.1 * i); fctx.fillRect(-170 + (i % 3) * 120, -100 + Math.floor(i / 3) * 110, 100, 90); }
  if (k === 4) { fctx.lineWidth = 22; fctx.strokeStyle = col; fctx.lineCap = fctx.lineJoin = "round"; fctx.beginPath(); fctx.moveTo(-70, 0); fctx.lineTo(-15, 55); fctx.lineTo(90, -60); fctx.stroke(); }
  fctx.restore(); fctx.setTransform(1, 0, 0, 1, 0, 0); }
// notificaciones estilo Apple (DOM real: vidrio esmerilado con desenfoque del fondo, ícono de app, tipografía SF)
const NCSS = document.createElement("style"); NCSS.textContent = `.noti{position:absolute;left:70px;width:940px;border-radius:44px;background:rgba(58,58,64,.48);backdrop-filter:blur(36px) saturate(1.9);-webkit-backdrop-filter:blur(36px) saturate(1.9);
  box-shadow:0 18px 50px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.12);display:flex;align-items:center;gap:24px;padding:26px 30px;color:#fff;transform-origin:50% 0%}
.noti .ic{flex:none;width:86px;height:86px;border-radius:21px;display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.noti .ic img{width:62px;height:62px}.noti .cu{flex:1;min-width:0}.noti .hd{display:flex;justify-content:space-between;align-items:baseline}
.noti b{font:31px/1.25 SFB;letter-spacing:-.01em}.noti small{font:25px/1 SFM;color:rgba(255,255,255,.55)}.noti p{margin:4px 0 0;font:30px/1.28 SFM;letter-spacing:-.01em;color:rgba(255,255,255,.92);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}`;
document.head.appendChild(NCSS);
const NOTIS = document.createElement("div"); NOTIS.className = "capa"; NOTIS.style.cssText += ";z-index:8;display:none"; document.body.insertBefore(NOTIS, $("#subs"));
const notiEls = NOTI.map(([emp, txt]) => { const d = document.createElement("div"); d.className = "noti";
  d.innerHTML = `<span class="ic" style="background:linear-gradient(180deg,#5af27a,#25D366)"><img src="img/wa_blanco.png" alt=""></span><span class="cu"><span class="hd"><b>${emp}</b><small>ahora</small></span><p>${txt}</p></span>`; NOTIS.appendChild(d); return d; });
const notiVenta = document.createElement("div"); notiVenta.className = "noti";
notiVenta.innerHTML = `<span class="ic" style="background:#0A0A1A"><img src="iteria.png" alt="" style="width:74px;height:74px"></span><span class="cu"><span class="hd"><b>${(typeof NOTI_FIN !== "undefined" ? NOTI_FIN.titulo : "Iteria")}</b><small>ahora</small></span><p>${(typeof NOTI_FIN !== "undefined" ? NOTI_FIN.txt : "")}</p></span>`; NOTIS.appendChild(notiVenta);
function pintarNotis(t, E, uiB) { NOTIS.style.display = E.notis || E.notiFin ? "block" : "none"; notiEls.forEach(d => d.style.display = "none"); notiVenta.style.display = "none";
  if (E.notis) NOTI.forEach(([, , i], k) => { const d = notiEls[k], q = eb((t - T(i) + 0.12) / 0.42); if (q <= 0) return; const encima = NOTI.filter(([, , j], kk) => kk > k && t > T(j) - 0.12).length;
    d.style.display = "flex"; const baja = eio(cl((t - T(NOTI[Math.min(NOTI.length - 1, k + encima)][2]) + 0.12) / 0.35)), NY = typeof NOTI_Y !== "undefined" ? NOTI_Y : 1170, y = NY + (encima - 1 + baja) * 152, s = 1 - 0.015 * encima; d.style.top = (encima ? y : NY) + "px"; d.style.zIndex = String(10 - encima);
    d.style.opacity = (cl(q * 2.5) * eo(uiB) * (1 - 0.08 * encima)).toFixed(3); d.style.transform = `translateY(${(170 * (1 - cl(q))).toFixed(1)}px) scale(${(s * (0.92 + 0.08 * cl(q, 0, 1.03))).toFixed(4)})`;
    d.style.filter = encima ? `brightness(${(1 - 0.12 * encima).toFixed(2)})` : "none"; });
  if (E.notiFin) { const q = eb((t - NOTI_FIN.t()) / 0.42); if (q > 0) { notiVenta.style.display = "flex"; notiVenta.style.top = "70px"; notiVenta.style.opacity = cl(q * 2.5).toFixed(3); notiVenta.style.transform = `translateY(${(-170 * (1 - cl(q))).toFixed(1)}px) scale(${(0.92 + 0.08 * cl(q, 0, 1.03)).toFixed(4)})`; } } }

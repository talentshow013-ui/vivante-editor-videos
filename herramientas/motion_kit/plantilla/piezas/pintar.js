  TEL.style.display = "none"; pintarNotis(t, E, uiB);
  // cámara viva: deriva lenta + punch en cada cambio de escena (nada queda quieto)
  const camZ = 1 + 0.035 * cl(u / Math.max(1, D)) + 0.05 * (1 - eo(u / 0.35)), camR = 0.6 * Math.sin(t * 0.7);
  // 0 · la fina línea roja que te parte en dos
  // WhatsApp en motion (5 momentos)
  if (E.wa) { const GUION = {
      1: [{lado: "otro", txt: "Hola, ¿tienen cita disponible mañana?", a: E.a + 0.25}, {lado: "yo", txt: "¡Hola! Claro que sí, ¿a qué hora te queda bien?", tec: [T(55) + 0.4, T(59) + 0.25]},
          {lado: "otro", txt: "¿Me ayudan con un pedido?", a: T(61) + 0.1}, {lado: "yo", robot: 1, txt: "RESPUESTA AUTOMÁTICA: su mensaje fue recibido. Marque 1, 2 o 3.", a: T(63) + 0.1}],
      2: [{lado: "yo", txt: "Muchas gracias por la info, qué amable", tec: [E.a + 0.15, T(115)]}, {lado: "otro", txt: "¡Con gusto! ¿Te ayudo con algo más?", escribe: T(115) + 0.2, a: T(118)},
          {lado: "yo", txt: "¿Y cómo te llamas?", tec: [T(119), T(121) + 0.1]}, {lado: "otro", txt: "Soy Sofía, la asistente de la empresa", escribe: T(121) + 0.35, a: T(124)},
          {lado: "yo", txt: "¿Te gustaría salir a tomar un café?", tec: [T(126) + 0.05, T(130)]}],
      3: [{lado: "yo", txt: "Hola, quiero información", tec: [E.a + 0.15, T(202)]}, {lado: "otro", robot: 1, txt: "Elija una opción: A) Precios  B) Horarios  C) Asesor", a: T(202) + 0.15},
          {lado: "yo", txt: "¿Tienen cita hoy?", tec: [T(204), T(206) + 0.2]}, {lado: "otro", robot: 1, txt: "Opción no válida. Responda A, B o C.", a: T(207)}],
      4: [{lado: "yo", txt: "Hola, vi el apartamento del anuncio", tec: [E.a + 0.1, T(219)]}, {lado: "otro", txt: "¡Hola Andrea! Qué bueno que te gustó. ¿Te muestro fotos del balcón?", escribe: T(219) + 0.1, a: T(221)},
          {lado: "yo", txt: "¡Sí, porfa!", tec: [T(224) + 0.05, T(225) + 0.2]}, {lado: "otro", txt: "Listo, ahí van. Y si quieres, te agendo la visita", escribe: T(225) + 0.4, a: T(228) + 0.2}],
      5: [{lado: "otro", txt: "Listo, ahí van. Y si quieres, te agendo la visita", a: E.a - 1}, {lado: "yo", txt: "¡Agéndame el sábado, lo quiero!", tec: [E.a + 0.05, T(234) - 0.1]},
          {lado: "otro", txt: "¡Hecho! Visita confirmada y separación pagada ✓", escribe: T(234), a: T(234) + 0.45}]}[E.wa];
    const NOMBRE = {1: ["Cliente", "#7B5EA7"], 2: ["Sofía", "#00E5CB"], 3: ["Bot Empresa", "#9aa3b5"], 4: ["Iteria · Agente", "#00E5CB"], 5: ["Iteria · Agente", "#00E5CB"]}[E.wa];
    const st = chat(GUION, t, {nombre: NOMBRE[0], color: NOMBRE[1], estado: E.wa === 3 ? "bot automático" : "en línea"}); const ent = eb((u - 0.05) / 0.45), sale = cl((t - E.b + 0.25) / 0.25);
    st.rot = 1.2 * Math.sin(t * 0.9) - 4 * (1 - cl(ent)); st.ry = -17 + 5 * Math.sin(t * 0.6) - 25 * (1 - cl(ent)); st.rx = 6 + 2 * Math.sin(t * 0.8); const s = (0.9 + (st.teclado ? 0.025 : 0)) * camZ;
    telefono(630, 1085 + 700 * (1 - cl(ent)), s, st, cl(ent * 2) * (1 - sale));
    if (E.wa === 1) { const pr = 1 - 0.82 * eio((t - T(63)) / 1.4), q = eo(u / 0.4) * (1 - sale); fctx.save(); fctx.globalAlpha = q; fctx.fillStyle = "rgba(12,16,30,.9)"; fctx.beginPath(); fctx.roundRect(250, 40, 580, 120, 30); fctx.fill();
        fctx.fillStyle = "rgba(255,255,255,.6)"; fctx.font = "22px SFM"; fctx.fillText("PARTE HUMANA", 280, 80); fctx.fillStyle = "rgba(255,255,255,.12)"; fctx.beginPath(); fctx.roundRect(280, 105, 420, 22, 11); fctx.fill();
        fctx.fillStyle = pr < 0.6 ? "#FF2B3A" : "#00E5CB"; fctx.beginPath(); fctx.roundRect(280, 105, 420 * pr, 22, 11); fctx.fill(); fctx.font = "34px SFB"; fctx.textAlign = "right"; fctx.fillText(Math.round(100 * pr) + "%", 810, 125); fctx.restore();
      if (t > T(63) && t < T(63) + 0.35) { fctx.save(); fctx.globalAlpha = 0.25 * (1 - (t - T(63)) / 0.35); fctx.fillStyle = "#FF2B3A"; fctx.fillRect(0, 0, 1080, 1920); fctx.restore(); }
      pastilla(630, 1855, "¿Dónde quedó la esencia?", eb((t - T(73) + 0.1) / 0.35) * (1 - sale), "#FF2B3A", "#fff", 38); }
    if (E.wa === 2) { sello(620, 1150, "¡LA INVITÓ A SALIR!", t - T(130) - 0.3, "#FF2B3A", 80, -7); chispas(620, 1150, t - T(130) - 0.35, 26, "#FF2B3A", 3, 750); }
    if (E.wa === 3) { sello(620, 1200, "ROBÓTICO", t - T(207) - 0.25, "#FF2B3A", 96, 7); }
    if (E.wa === 4) { pastilla(630, 600, "Más humanos ✓", eb((t - T(224) + 0.1) / 0.35) * (1 - sale), "#00E5CB", "#0A0A1A", 40); pastilla(630, 710, "Más cercanos ✓", eb((t - T(228) + 0.1) / 0.35) * (1 - sale), "#fff", "#0A0A1A", 40);
      chispas(630, 600, t - T(224), 14, "#00E5CB", 1, 450); chispas(630, 710, t - T(228), 14, "#fff", 5, 450); }
    if (E.wa === 5) { sello(540, 1150, "VENTA CERRADA", t - T(234) - 0.55, "#00E5CB", 80, -6); chispas(540, 1150, t - T(234) - 0.6, 30, "#00E5CB", 4, 900);
    } }
  // 2 · notificaciones de empresas que preguntan
  // 3 · la secretaria artificial HABLA: ondas de voz, burbujas que salen de ella, «escribiendo…»
  if (E.secre) { const im = $("#fi_recepcionista_androide"); im.style.transform = `scale(${(1.2 - 0.12 * cl(u / D)).toFixed(4)}) translate(${(-30 * cl(u / D)).toFixed(1)}px,${(-10 + 8 * Math.sin(t * 1.3)).toFixed(1)}px) rotate(${(0.8 * Math.sin(t * 0.8)).toFixed(2)}deg)`;
    const bx = 650, by = 745, hab = 0.5 + 0.5 * Math.abs(Math.sin(t * 11)) * Math.abs(Math.sin(t * 3.7));
    for (let k = 0; k < 3; k++) { const ph = ((t * 0.9 + k / 3) % 1); fctx.save(); fctx.strokeStyle = "#00E5CB"; fctx.globalAlpha = (1 - ph) * 0.7; fctx.lineWidth = 5; fctx.beginPath(); fctx.arc(bx, by, 120 + 260 * ph, -0.9, 0.9); fctx.stroke(); fctx.restore(); }
    fctx.save(); fctx.fillStyle = "#00E5CB"; for (let i = 0; i < 14; i++) { const h = 14 + 80 * hab * (0.35 + 0.65 * Math.abs(Math.sin(t * 13 + i * 1.7))); fctx.globalAlpha = 0.9; fctx.beginPath(); fctx.roundRect(830 + i * 14, 760 - h / 2, 8, h, 4); fctx.fill(); } fctx.restore();
    [["¡Hola! Soy la secretaria de Iteria", T(104) + 0.1], ["Te respondo en segundos", T(107)], ["¿Agendamos tu cita?", T(110)]].forEach(([tx, tt], k) => { const q = eb((t - tt) / 0.32), sube = NOTI && cl((t - tt - 0.2) / 3);
      if (q <= 0) return; fctx.save(); fctx.font = "34px SFM"; const w = fctx.measureText(tx).width + 60; fctx.globalAlpha = cl(q * 2); fctx.translate(70, 300 + k * 120 - 40 * sube); fctx.scale(cl(q, 0, 1.06), cl(q, 0, 1.06));
      fctx.shadowColor = "rgba(0,0,0,.5)"; fctx.shadowBlur = 30; fctx.fillStyle = "#202c33"; fctx.beginPath(); fctx.roundRect(0, -42, w, 84, [30, 30, 30, 8]); fctx.fill(); fctx.shadowColor = "transparent"; fctx.fillStyle = "#e9edef"; fctx.textBaseline = "middle"; fctx.fillText(tx, 30, 2); fctx.restore(); });
    const esc = [T(104) - 0.5, T(106) + 0.4, T(109) + 0.3].find(a => t > a && t < a + 0.55); if (esc) { fctx.save(); fctx.fillStyle = "#202c33"; fctx.beginPath(); fctx.roundRect(70, 1180, 140, 70, 30); fctx.fill(); for (let k = 0; k < 3; k++) { fctx.fillStyle = "#8696a0"; fctx.beginPath(); fctx.arc(110 + k * 30, 1215 - 8 * Math.max(0, Math.sin(t * 9 - k * 0.8)), 8, 0, Math.PI * 2); fctx.fill(); } fctx.restore(); }
    pastilla(540, 1330, "Secretaria IA · en línea 24/7", eb((t - T(104) + 0.2) / 0.35), "#00E5CB", "#0A0A1A", 40); }
  // 5 · da risa
  if (E.risa) { const el = $("#pola"), q = eb((u - 0.05) / 0.4); el.style.display = "block"; el.style.opacity = cl(q * 2) * eo(uiB); el.style.transform = `rotate(${(8 - 4 * cl(q) + 2 * Math.sin(t * 2)).toFixed(2)}deg) translateY(${(300 * (1 - cl(q))).toFixed(1)}px) scale(${(0.6 + 0.4 * cl(q, 0, 1.06)).toFixed(3)})`; el.style.filter = "none";
    ["jaja", "jajaja", "jaja", "jajajaja", "jaja"].forEach((tx, k) => { const v = t - T(139) - k * 0.14 + 0.2; if (v < 0 || v > 1.6) return; pastilla(110 + R(k) * 420, 1180 - 300 * eo(v / 1.6) - k * 50, tx, cl(v / 0.15) * (1 - cl((v - 1.2) / 0.4)), k % 2 ? "#fff" : "#00E5CB", "#0A0A1A", 40, "izq"); }); }
  // 6 · orgullo: chulitos que confirman
  if (E.orgullo) { pastilla(540, 1400, "Se siente humano ✓", eb((t - T(156) + 0.1) / 0.35) * eo(uiB), "#00E5CB", "#0A0A1A", 42); pastilla(540, 1520, "Haciendo bien las cosas ✓", eb((t - T(158) + 0.1) / 0.35) * eo(uiB), "#fff", "#0A0A1A", 42);
    chispas(540, 1400, t - T(156), 16, "#00E5CB", 2, 500); chispas(540, 1520, t - T(158), 16, "#fff", 6, 500); }
  // 7 · el agente abierto en capas (con barrido de luz por capa)
  if (E.capas) { const sep = eb((u - 0.1) / 0.5), cx = 400;
    for (let k = CAPAS.length - 1; k >= 0; k--) { const [n, nom, col] = CAPAS[k], ap = eo((u - 0.05 - (CAPAS.length - 1 - k) * 0.07) / 0.3); if (ap <= 0) continue;
      const y = 1000 + (k - 2) * (70 + 120 * sep) + 10 * Math.sin(t * 2.2 + k), luz = cl(1 - Math.abs(((u * 1.4) % CAPAS.length) - k)); capaIso(cx, y, 0.95 + 0.06 * luz, col, k, ap * eo(uiB));
      if (luz > 0.05) { fctx.save(); fctx.globalAlpha = 0.5 * luz; fctx.shadowColor = col; fctx.shadowBlur = 60; fctx.fillStyle = col; fctx.beginPath(); fctx.arc(cx, y, 8, 0, Math.PI * 2); fctx.fill(); fctx.restore(); }
      fctx.save(); fctx.globalAlpha = ap * sep * eo(uiB) * (0.55 + 0.45 * luz); fctx.strokeStyle = "rgba(255,255,255,.35)"; fctx.lineWidth = 2; fctx.beginPath(); fctx.moveTo(cx + 190, y); fctx.lineTo(760, y); fctx.stroke();
      fctx.fillStyle = col; fctx.font = "24px SFM"; fctx.fillText(n, 780, y - 22); fctx.fillStyle = "#fff"; fctx.font = `${Math.round(36 + 8 * luz)}px SFB`; fctx.fillText(nom.split(" ")[0], 780, y + 14);
      if (nom.includes(" ")) { fctx.font = "24px SFM"; fctx.fillStyle = "rgba(255,255,255,.6)"; fctx.fillText(nom.split(" ").slice(1).join(" "), 780, y + 44); } fctx.restore(); }
    sello(540, 1640, "¿ES UN ROBOT?", t - T(179) + 0.05, "#FF2B3A", 80, -6); if (t > T(179) + 0.35) trazo(250, 1640, 830, 1630, eo((t - T(179) - 0.35) / 0.25), "#FF2B3A", 12, 2); }
  // 8 · encuesta viva: votos que suben y comentarios que llegan
  if (E.encuesta) { const q = eb((t - T(182) + 0.1) / 0.4) * eo(uiB), osc = 0.5 + 0.22 * Math.sin(t * 3.3) * (1 - cl((t - T(193)) / 1.2)); if (q > 0) { fctx.save(); fctx.globalAlpha = cl(q * 2); fctx.translate(540, 1300); fctx.rotate(0.02 * Math.sin(t * 1.5)); fctx.scale(cl(q, 0, 1.05), cl(q, 0, 1.05));
      fctx.shadowColor = "rgba(0,0,0,.4)"; fctx.shadowBlur = 40; fctx.fillStyle = "#fff"; fctx.beginPath(); fctx.roundRect(-380, -150, 760, 300, 40); fctx.fill(); fctx.shadowColor = "transparent";
      fctx.fillStyle = "#0A0A1A"; fctx.font = "40px SFB"; fctx.textAlign = "center"; fctx.fillText("¿Es bueno o malo?", 0, -82); fctx.font = "22px SFM"; fctx.fillStyle = "#8a8b99"; fctx.fillText(`${(0.3 + 2.1 * cl((t - T(182)) / 3)).toFixed(1)}K votos`, 0, -46);
      [["BUENO", osc, "#00E5CB", 0], ["MALO", 1 - osc, "#FF2B3A", 88]].forEach(([n, v, c, yy]) => { fctx.fillStyle = "#ececf1"; fctx.beginPath(); fctx.roundRect(-330, yy - 34, 660, 68, 34); fctx.fill(); fctx.fillStyle = c; fctx.beginPath(); fctx.roundRect(-330, yy - 34, 660 * v, 68, 34); fctx.fill();
        fctx.fillStyle = "#0A0A1A"; fctx.font = "32px SFB"; fctx.textAlign = "left"; fctx.fillText(n, -300, yy + 11); fctx.textAlign = "right"; fctx.fillText(Math.round(100 * v) + "%", 300, yy + 11); }); fctx.restore(); }
    [["¡Bueno! Lo quiero", 186], ["Da miedo jaja", 188], ["Mi negocio lo necesita", 191], ["Malo, prefiero humanos", 193]].forEach(([tx, i], k) => { const v = t - T(i); if (v < 0 || v > 2.2) return;
      pastilla(k % 2 ? 1020 : 60, 1560 - 380 * eo(v / 2.2) + k * 10, tx, cl(v / 0.2) * (1 - cl((v - 1.7) / 0.5)), k % 2 ? "#FF2B3A" : "#0A0A1A", "#fff", 30, k % 2 ? "der" : "izq"); }); }

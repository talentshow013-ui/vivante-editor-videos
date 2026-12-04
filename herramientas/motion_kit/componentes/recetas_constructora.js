// ===== RECETAS INMOBILIARIAS · la constructora (estudio de 30 reels, 2026-11-28) =====
// Skill: .claude/skills/motion-constructora (catalogo.md dice QUÉ y CUÁNDO; aquí está el CÓMO). Estudio: motion_kit/biblioteca/estudio_constructora/.
// Funciones puras de t, sobre un contexto g de 1080x1920. Usan cl, lerp, eo, eio, eb, R (motor) + _cv113/_pinta113 (recetas_113) + vidrioIOS/_eoExpo (recetas_140).
// Letra: SF Pro de su archivo (sf-pro-display.zip), en 3 voces con tracking −1. Familias registradas con @font-face en cada html:
//   SLB = Bold (clave; se engruesa a «Heavy» con trazo del mismo color: el zip no trae Heavy derecha) · SLM = Medium (complemento/subtítulo) · SLR = Regular (rótulo espaciado) · SLLI = Light Italic (conector) · SLTI = Thin Italic (CTA)
//   SLSI = Semibold Italic (matiz) · SLHI = Heavy Italic (emoción grande). (El zip NO trae Light/Thin derechas: ver motion-constructora/referencias/letra.md.)

const SL = {rojo: "#F70C43", marino: "#121C2E", blanco: "#FFFFFF", negro: "#000000"};
const SLV = {clave: "SLB", conector: "SLLI", complemento: "SLM", matiz: "SLSI", emocion: "SLHI", rotulo: "SLR", cta: "SLTI"};
const _trSL = (fs, voz) => voz === "rotulo" ? fs * 0.3 : -0.01 * fs;
const _wsSL = (fs, voz, lw = 0) => voz === "rotulo" ? 0 : 0.01 * fs + 0.2 * lw;   // Juan (28-nov): el −1 es SOLO entre letras → el espacio entre palabras vuelve a su ancho normal   // tracking −1 (−1 % del cuerpo); el rótulo espaciado es la única excepción (+30 %)
const _c30 = n => n / 30;

// ---------- 1 · BLOQUE DE 3 VOCES (clave Heavy · conector Light Italic · complemento Medium · matiz Semibold Italic) · catálogo §1–§4 ----------
// v2 (28-nov, comparado cuadro a cuadro con Dc_EqJhRPKx «EVENT/THREE/MIAMI'S» y DfpCSOvC83M «Worried/Things»):
//  · PESO: la clave de las refs es Heavy/Black. El zip de Juan no trae Heavy derecha → «heavy» = Bold + trazo del mismo color (≈ +3,5 % del cuerpo),
//    con el tracking compensado para que siga en −1. peso: "bold" lo apaga.
//  · PEGADO: las chicas van PEGADAS a la esquina de la clave (≈ 4–8 px), no flotando. pega: "arriba" | "arriba-izq" | "arriba-der" | "abajo-izq" | "abajo-der" | "monta".
//  · SIN SOMBRA (las refs no llevan; el contraste se logra oscureciendo la toma). sombra: true la pone suave.
//  · ENTRADAS: el conector se ESCRIBE (≈ 45 letras/s) y entra antes que la clave; la clave pasa de gris a su color con foco 8 → 0 y escala 1,08 → 1 en 4 c (tono).
//  · VIDA: el bloque nunca está quieto: deriva ≈ 1,2 %/s.  · SALIDA (8 c): baja ~3 % con desenfoque 0 → 10 px; el conector cae un poco más (se «mete» en la clave).
// o: {piezas: [{txt, voz, x, y, fs, alin, t0, col, sombra, pega, peso, escribe}], t1, gancho: {t0, dur} (la clave cae de 2,4× a 1× en los cuadros del zoom out), karaoke}
const _capSL = 0.705;                                                        // altura de mayúscula de SF Pro Display (en em)
function _anchoSL(g, p) { const voz = p.voz || "clave", fs = p.fs || 120; g.save(); g.font = `${fs}px ${SLV[voz] || "SLB"}`; const lw = voz === "clave" && p.peso !== "bold" ? 0.035 * fs : 0; g.letterSpacing = `${(_trSL(fs, voz) + lw * 0.8).toFixed(1)}px`; g.wordSpacing = `${_wsSL(fs, voz, lw).toFixed(1)}px`; const w = g.measureText(p.txt).width + lw; g.restore(); return w; }
function _pegaSL(g, piezas) {                                                // coloca las chicas pegadas a la clave (la primera clave/emoción sin «pega»)
  piezas = piezas.map(p => { if (p.pega || !(p.voz === "clave" || p.voz === "emocion" || !p.voz)) return p;   // auto-ajuste: la clave nunca pasa de anchoMax (bordes de 40 px)
    const w = _anchoSL(g, p), m = p.anchoMax || 1000; return w > m ? {...p, fs: Math.floor((p.fs || 120) * m / w)} : p; });
  const C = piezas.find(p => !p.pega && (p.voz === "clave" || p.voz === "emocion" || !p.voz)); if (!C) return piezas;
  const fC = C.fs || 120, wC = _anchoSL(g, C), al = C.alin || "center", x0 = al === "left" ? C.x : al === "right" ? C.x - wC : C.x - wC / 2, x1 = x0 + wC, top = C.y - _capSL * fC;
  return piezas.map(p => { if (!p.pega) return p; const f = p.fs || 120, q = {...p};
    const arriba = top - 0.07 * fC, abajo = C.y + 0.1 * fC + _capSL * f;
    if (p.pega === "arriba") Object.assign(q, {x: (x0 + x1) / 2, y: arriba, alin: "center"});
    if (p.pega === "arriba-izq") Object.assign(q, {x: x0 + 0.02 * wC, y: arriba, alin: "left"});
    if (p.pega === "arriba-der") Object.assign(q, {x: x1 - 0.02 * wC, y: arriba, alin: "right"});
    if (p.pega === "abajo-izq") Object.assign(q, {x: x0 + 0.03 * wC, y: abajo, alin: "left"});
    if (p.pega === "abajo-der") Object.assign(q, {x: x1 - 0.02 * wC, y: abajo, alin: "right"});
    if (p.pega === "monta") Object.assign(q, {x: x1 - 0.02 * wC, y: C.y + 0.42 * f, alin: "right"});   // matiz montado ~20 % sobre la base de la clave
    return q; });
}
function bloqueSL(g, t, o) {
  const {gancho = null, karaoke = false} = o, t1 = o.t1 ?? Infinity, sal = cl((t - t1) / _c30(8));
  if (sal >= 1) return;
  const ses = eio(sal);
  for (const p of _pegaSL(g, o.piezas || [])) {
    if (t < p.t0) continue;
    const voz = p.voz || "clave", fam = SLV[voz] || "SLB", fs = p.fs || 120, grande = voz === "clave" || voz === "emocion";
    let k = 1, bl = 0, al = 1, col = p.col || SL.blanco, letras = Infinity;
    if (gancho && voz === "clave") { const q = _eoExpo(cl((t - gancho.t0) / (gancho.dur || _c30(10)))); k = lerp(2.4, 1, q); bl = 12 * (1 - q); al = lerp(0.4, 1, q); }
    else if (grande) { const q = eo(cl((t - p.t0) / _c30(karaoke ? 7 : 4))); k = lerp(1.08, 1, q); bl = 8 * (1 - q); al = lerp(0.35, 1, q); }   // tono: gris → color
    else if (p.escribe !== false && voz === "conector") { letras = (t - p.t0) * 45; al = 1; }
    else { const q = eo(cl((t - p.t0) / _c30(5))); k = lerp(1.1, 1, q); bl = 10 * (1 - q); al = q; }
    k *= 1 + 0.012 * Math.min(4, Math.max(0, t - p.t0));                    // vida: deriva lenta
    bl += 10 * ses; al *= 1 - ses; const dy = 1920 * (grande ? 0.03 : 0.045) * ses;
    g.save(); g.font = `${fs}px ${fam}`; const pesado = voz === "clave" && p.peso !== "bold", lw = pesado ? 0.035 * fs : 0;
    g.letterSpacing = `${(_trSL(fs, voz) + lw * 0.8).toFixed(1)}px`; g.wordSpacing = `${_wsSL(fs, voz, lw).toFixed(1)}px`; g.textBaseline = "alphabetic";
    g.translate(p.x, p.y + dy); g.scale(k, k); g.globalAlpha = al; if (bl > 0.3) g.filter = `blur(${bl.toFixed(1)}px)`;
    if (p.sombra === true) { g.shadowColor = "rgba(0,0,0,.22)"; g.shadowBlur = 14; g.shadowOffsetY = 3; }
    g.fillStyle = col; g.strokeStyle = col; g.lineJoin = "miter"; g.miterLimit = 3; g.lineWidth = lw;
    const alin = p.alin || "center";
    if (letras < p.txt.length) {                                             // se escribe: letras completas + la siguiente a medio aparecer (desde la izquierda, sin bailar)
      const W = g.measureText(p.txt).width, xi = alin === "left" ? 0 : alin === "right" ? -W : -W / 2, n = Math.floor(letras), pre = p.txt.slice(0, n);
      g.textAlign = "left"; g.fillText(pre, xi, 0);
      if (n < p.txt.length) { g.globalAlpha = al * (letras - n); g.fillText(p.txt[n], xi + g.measureText(pre).width, 0); }
    } else { g.textAlign = alin; g.fillText(p.txt, 0, 0); if (lw) g.strokeText(p.txt, 0, 0); }
    g.restore();
  }
}

// ---------- 2 · TEXTO ACOSTADO EN EL PISO + cápsula roja que crece («a 4 min») · catálogo §16 · ref Dfzlf6PudPi @ 42,9 ----------
// o: {txt, cx, y (borde de adelante), ancho, alto (profundidad en pantalla), t0, t1, cap: {txt, t0}, col, reflejo}
function textoPiso(g, t, o) {
  const {txt, cx = 540, y = 1500, ancho = 980, t0 = 0, t1 = Infinity, cap = null, col = SL.blanco, fs: fs0 = 200} = o, alto = o.alto ?? ancho * 0.25 * 0.72;   // alto por defecto = mismo factor que el ancho × 0,72 (escorzo), para que no quede condensada
  if (t < t0 || t >= t1 + _c30(5)) return;
  const sal = cl((t - t1) / _c30(5)), lev = eo(cl((t - t0) / _c30(7)));          // se «acuesta» de 90° a 72° en 7 c
  const [T, tx] = _cv113("piso_txt", 1600, 400); tx.font = `${fs0}px SLB`; tx.letterSpacing = `${(-0.01 * fs0).toFixed(1)}px`; tx.wordSpacing = `${_wsSL(fs0, "clave", 0.035 * fs0).toFixed(1)}px`;
  let fs = fs0; const w = tx.measureText(txt).width; if (w > 1520) { fs = Math.floor(fs0 * 1520 / w); tx.font = `${fs}px SLB`; tx.letterSpacing = `${(-0.01 * fs).toFixed(1)}px`; }
  tx.clearRect(0, 0, 1600, 400); tx.fillStyle = col; tx.strokeStyle = col; tx.lineJoin = "miter"; tx.lineWidth = 0.035 * fs; tx.textAlign = "center"; tx.textBaseline = "middle"; tx.shadowColor = "rgba(0,0,0,.25)"; tx.shadowBlur = 10; tx.fillText(txt, 800, 200); tx.shadowBlur = 0; tx.strokeText(txt, 800, 200);
  const hEf = alto * lerp(0.15, 1, lev), wFar = ancho * 0.62, N = 70;                // perspectiva por tiras: el borde de atrás más angosto
  g.save(); g.globalAlpha = (1 - sal) * cl((t - t0) / _c30(3));
  for (let i = 0; i < N; i++) { const v0 = i / N, v1 = (i + 1) / N, yA = y - hEf * (1 - Math.pow(v0, 1.35)), yB = y - hEf * (1 - Math.pow(v1, 1.35));
    const wA = lerp(wFar, ancho, v0); g.drawImage(T, 0, v0 * 400, 1600, 400 / N + 0.5, cx - wA / 2, yA, wA, Math.max(1, yB - yA) + 0.6); }
  if (o.reflejo !== false) { g.globalAlpha *= 0.15; g.translate(0, 2 * y); g.scale(1, -1);
    for (let i = N - 1; i >= N * 0.6; i--) { const v0 = i / N, yA = y - hEf * (1 - Math.pow(v0, 1.35)) * 0.4, wA = lerp(wFar, ancho, v0); g.drawImage(T, 0, v0 * 400, 1600, 400 / N + 0.5, cx - wA / 2, yA, wA, 4); } }
  g.restore();
  if (cap && t >= cap.t0) {                                                           // cápsula roja: crece de 0 a su ancho en 7 c y remata el dato
    const q = eo(cl((t - cap.t0) / _c30(7))); g.save(); g.globalAlpha = 1 - sal; g.font = `64px SLB`; g.letterSpacing = "-0.6px";
    const W = g.measureText(cap.txt).width + 80, H = 104, x = cx - W / 2, yy = y + 30; g.fillStyle = SL.rojo; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 24;
    g.beginPath(); g.roundRect(x, yy, Math.max(H, W * q), H, H / 2); g.fill(); g.shadowBlur = 0;
    if (q > 0.6) { g.globalAlpha = (1 - sal) * cl((q - 0.6) / 0.4); g.fillStyle = SL.blanco; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(cap.txt, cx, yy + H / 2 + 3); }
    g.restore(); }
}

// ---------- 3 · PIN ROJO QUE CAE + etiqueta de minutos en vidrio · catálogo §15 · ref Dc4Bnn0vCQj @ 10,25 ----------
// o: {x, y (punta), t0, lugar, min, fondo (para el vidrio), lado}
function pinMinutos(g, t, o) {
  const {x = 540, y = 1100, t0 = 0, t1 = Infinity, lugar = "", min = "", fondo = null, lado = 1} = o; if (t < t0 || t >= t1) return;
  const v = t - t0, caida = eb(cl(v / _c30(9))), yy = lerp(y - 260, y, caida), sq = v > _c30(9) && v < _c30(13) ? 1 - 0.12 * Math.sin(Math.PI * (v - _c30(9)) / _c30(4)) : 1;
  g.save(); g.globalAlpha = 0.35 * cl(v / _c30(6)); g.fillStyle = "#000"; g.filter = "blur(6px)"; g.beginPath(); g.ellipse(x, y + 6, 34 * caida, 10 * caida, 0, 0, 7); g.fill(); g.restore();
  g.save(); g.translate(x, yy); g.scale(1 / sq, sq); g.fillStyle = SL.rojo; g.shadowColor = "rgba(247,12,67,.5)"; g.shadowBlur = 24;
  g.beginPath(); g.moveTo(0, 0); g.bezierCurveTo(-46, -60, -54, -96, -54, -118); g.arc(0, -118, 54, Math.PI, 0); g.bezierCurveTo(54, -96, 46, -60, 0, 0); g.fill();
  g.shadowBlur = 0; g.fillStyle = SL.blanco; g.beginPath(); g.arc(0, -118, 20, 0, 7); g.fill(); g.restore();
  const q = eo(cl((v - _c30(10)) / _c30(8))); if (q <= 0) return;
  g.save(); g.font = "38px SLM"; g.letterSpacing = "-0.4px"; const w1 = g.measureText(lugar).width; g.font = "86px SLB"; g.letterSpacing = "-0.9px"; const w2 = g.measureText(min).width;
  g.font = "38px SLLI"; const w3 = g.measureText(" min").width; const W = Math.max(w1, w2 + w3) + 70, H = 170, bx = lado > 0 ? x + 70 : x - 70 - W, by = y - 290;
  g.globalAlpha = q; g.translate(bx + W / 2, by + H / 2); g.scale(lerp(0.9, 1, q), lerp(0.9, 1, q)); g.translate(-(bx + W / 2), -(by + H / 2));
  vidrioIOS(g, fondo, bx, by, W, H, 34, {tinte: "rgba(18,28,46,.5)"}); g.globalAlpha = q;
  g.fillStyle = "rgba(255,255,255,.8)"; g.font = "38px SLM"; g.letterSpacing = "-0.4px"; g.textBaseline = "alphabetic"; g.fillText(lugar, bx + 35, by + 58);
  g.fillStyle = SL.blanco; g.font = "86px SLB"; g.letterSpacing = "-0.9px"; g.fillText(min, bx + 35, by + 145); g.font = "38px SLLI"; g.letterSpacing = "-0.4px"; g.fillText(" min", bx + 35 + w2, by + 145); g.restore();
}

// ---------- 4 · ANILLO DE AVANCE DE OBRA · catálogo §14 · ref DeSBBMIuNv5 @ 18,33 ----------
// o: {cx, cy, r, pct (0–1), t0, t1, rotulo, dur}
function anilloAvance(g, t, o) {
  const {cx = 540, cy = 760, r = 300, pct = 0.78, t0 = 0, t1 = Infinity, rotulo = "avance de obra", dur = _c30(24)} = o; if (t < t0 || t >= t1 + _c30(5)) return;
  const sal = cl((t - t1) / _c30(5)), q = eo(cl((t - t0) / dur)), a0 = -Math.PI / 2;
  g.save(); g.globalAlpha = 1 - sal; g.lineCap = "round";
  g.strokeStyle = "rgba(255,255,255,.18)"; g.lineWidth = 0.13 * r; g.beginPath(); g.arc(cx, cy, r, 0, 7); g.stroke();
  g.strokeStyle = SL.rojo; g.shadowColor = "rgba(247,12,67,.55)"; g.shadowBlur = 26; g.beginPath(); g.arc(cx, cy, r, a0, a0 + 2 * Math.PI * pct * q); g.stroke(); g.shadowBlur = 0;
  const n = Math.round(100 * pct * q); g.fillStyle = SL.blanco; g.textAlign = "center"; g.textBaseline = "alphabetic"; g.shadowColor = "rgba(0,0,0,.4)"; g.shadowBlur = 20;
  g.font = `${Math.round(r * 0.78)}px SLB`; g.letterSpacing = `${(-0.01 * r * 0.78).toFixed(1)}px`; const wN = g.measureText(String(n)).width; g.font = `${Math.round(r * 0.34)}px SLB`; const wP = g.measureText("%").width;
  g.font = `${Math.round(r * 0.78)}px SLB`; g.fillText(String(n), cx - wP / 2, cy + r * 0.27); g.font = `${Math.round(r * 0.34)}px SLB`; g.fillText("%", cx + wN / 2 + 4, cy + r * 0.27);
  g.font = `${Math.round(r * 0.15)}px SLLI`; g.letterSpacing = "-0.4px"; g.globalAlpha = (1 - sal) * cl((t - t0 - _c30(10)) / _c30(6)); g.fillText(rotulo, cx, cy + r * 0.52); g.restore();
}

// ---------- 5 · FICHA TÉCNICA QUE SE REEMPLAZA SOBRE EL ESPACIO · catálogo §12 · ref DfzdkH7KA6_ @ 34,25 ----------
// o: {x, y, conector, datos: [{num, unidad}], remate, t0, paso (s), t1}
function fichaCambia(g, t, o) {
  const {x = 90, y = 900, conector = "este", datos = [], remate = "", t0 = 0, paso = 0.55, t1 = Infinity, fs = 170, col = SL.blanco} = o; if (t < t0 || t >= t1 + _c30(5)) return;
  const sal = cl((t - t1) / _c30(5)); g.save(); g.globalAlpha = 1 - sal; g.textAlign = "left"; g.textBaseline = "alphabetic"; g.shadowColor = "rgba(0,0,0,.2)"; g.shadowBlur = 12;
  const qc = eo(cl((t - t0) / _c30(6))); g.globalAlpha = (1 - sal) * qc; g.fillStyle = col; g.font = `${Math.round(fs * 0.3)}px SLLI`; g.letterSpacing = "-0.5px"; g.fillText(conector, x + 6, y - fs * 0.82);
  const i = Math.min(datos.length - 1, Math.floor(Math.max(0, t - t0 - _c30(3)) / paso)), ti = t0 + _c30(3) + i * paso, qd = eo(cl((t - ti) / _c30(4))), d = datos[i];
  if (d && t >= ti) { const off = 90 * (1 - qd); const lwN = 0.035 * fs; g.font = `${fs}px SLB`; g.letterSpacing = `${(-0.01 * fs + lwN * 0.8).toFixed(1)}px`; g.lineWidth = lwN; g.lineJoin = "miter"; g.miterLimit = 3; g.strokeStyle = col; const wN = g.measureText(d.num).width + lwN;
    for (let k = 3; k >= 1; k--) { g.globalAlpha = (1 - sal) * 0.12 * (1 - qd); g.fillText(d.num, x + off + k * 26 * (1 - qd), y); }   // estela de 4 c
    g.globalAlpha = (1 - sal) * qd; g.fillStyle = col; g.fillText(d.num, x + off, y); g.shadowBlur = 0; g.strokeText(d.num, x + off, y); g.font = `${Math.round(fs * 0.42)}px SLM`; g.letterSpacing = "-0.6px"; g.fillText(d.unidad, x + off + wN + fs * 0.08, y); }
  const tr = t0 + _c30(3) + datos.length * paso - paso + 0.7, qr = eo(cl((t - tr) / _c30(7)));
  if (remate && qr > 0) { g.globalAlpha = (1 - sal) * qr; g.fillStyle = SL.blanco; g.font = `${Math.round(fs * 0.34)}px SLSI`; g.letterSpacing = "-0.5px"; g.fillText(remate, x + 10, y + fs * 0.5 + 12 * (1 - qr)); }
  g.restore();
}

// ---------- 6 · FACHADA QUE PARPADEA DÍA ↔ NOCHE · catálogo §22 · ref DdUExlJo73- @ 5,83 ----------
// o: {dia (src), noche (src | null → noche sintética: −1,5 EV más azul), t0, ciclos, cada (cuadros)}
function parpadeoDiaNoche(g, t, o) {
  const {dia, noche = null, t0 = 0, ciclos = 4, cada = 3, terminaEn = "dia"} = o, f = Math.floor((t - t0) * 30), fin = f >= ciclos * 2 * cada;
  const enNoche = t >= t0 && (fin ? terminaEn === "noche" : Math.floor(f / cada) % 2 === 0);
  if (!enNoche) { _pinta113(g, dia); return false; }
  if (noche) { _pinta113(g, noche); return true; }
  g.save(); g.filter = "brightness(.38) saturate(.75) contrast(1.15)"; _pinta113(g, dia); g.restore();
  g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = "rgb(70,95,160)"; g.fillRect(0, 0, 1080, 1920); g.restore();
  const v = g.createLinearGradient(0, 0, 0, 1920); v.addColorStop(0, "rgba(18,28,46,.55)"); v.addColorStop(0.5, "rgba(18,28,46,0)"); g.save(); g.fillStyle = v; g.fillRect(0, 0, 1080, 1920); g.restore();
  return true;
}

// ---------- 7 · ANTES / DESPUÉS EN DOS TARJETAS SINCRONIZADAS · catálogo §21 · ref DduLd-RRDxa @ 0 ----------
// o: {antes (src), despues (src), rotA, rotD, t0, fondo (color), titulo}
function antesDespuesSL(g, t, o) {
  const {antes, despues, rotA = "ANTES", rotD = "HOY", t0 = 0, fondo = SL.marino, titulo = ""} = o; g.save(); g.fillStyle = fondo; g.fillRect(0, 0, 1080, 1920);
  const vi = g.createRadialGradient(540, 900, 200, 540, 960, 1200); vi.addColorStop(0, "rgba(255,255,255,.06)"); vi.addColorStop(1, "rgba(0,0,0,.45)"); g.fillStyle = vi; g.fillRect(0, 0, 1080, 1920); g.restore();
  const tarjeta = (src, x, y, w, h, r, bn, q, rot) => { if (q <= 0) return; g.save(); g.globalAlpha = q; g.translate(x + w / 2, y + h / 2 + 40 * (1 - q)); g.scale(lerp(0.92, 1, q), lerp(0.92, 1, q)); g.translate(-(x + w / 2), -(y + h / 2));
    g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 40; g.shadowOffsetY = 18; g.fillStyle = "#000"; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); g.shadowBlur = 0;
    g.beginPath(); g.roundRect(x, y, w, h, r); g.clip(); if (bn) g.filter = "grayscale(1) contrast(.92) brightness(.9)"; _pinta113(g, src, x, y, w, h); g.restore();
    g.save(); g.globalAlpha = q; g.font = "30px SLR"; g.letterSpacing = "9px"; g.fillStyle = SL.blanco; g.textBaseline = "alphabetic"; g.fillText(rot, x + 4, y - 22); g.restore(); };
  tarjeta(antes, 56, 620, 450, 800, 18, true, eo(cl((t - t0) / _c30(8))), rotA);
  tarjeta(despues, 476, 380, 550, 978, 24, false, eo(cl((t - t0 - _c30(6)) / _c30(8))), rotD);
  if (titulo) { const q = eo(cl((t - t0 - _c30(14)) / _c30(7))); g.save(); g.globalAlpha = q; g.fillStyle = SL.blanco; g.font = "64px SLSI"; g.letterSpacing = "-0.6px"; g.textAlign = "center"; g.fillText(titulo, 540, 1600); g.restore(); }
}

// ---------- 8 · CIERRE: «COMENTA "PALABRA"» + tarjeta de vidrio con WhatsApp + logo y eslogan espaciado · catálogo §33 ----------
// o: {palabra, t0, fondo (src del cuadro de atrás), logo (Image), tLogo, whatsapp, nombre}
function ctaComentaSL(g, t, o) {
  const {palabra = "COLINA", t0 = 0, fondo = null, logo = null, tLogo = 2.2, whatsapp = "", nombre = "Sala de ventas"} = o; if (t < t0) return;
  const v = t - t0, vl = t - t0 - tLogo;
  if (vl < 0) {
    const q1 = eo(cl(v / _c30(6))); g.save(); g.globalAlpha = q1; g.fillStyle = SL.blanco; g.textAlign = "center"; g.font = "96px SLTI"; g.letterSpacing = "-1px"; g.fillText("COMENTA", 540, 520); g.restore();
    const full = `«${palabra}»`, n = Math.min(full.length, Math.floor(Math.max(0, v - _c30(5)) * 30 / 2.5)); g.save(); g.font = "230px SLB"; let fsP = 230; const W0 = g.measureText(full).width; if (W0 > 960) fsP = Math.floor(230 * 960 / W0);
    const lwP = 0.035 * fsP; g.font = `${fsP}px SLB`; g.letterSpacing = `${(-0.01 * fsP + lwP * 0.8).toFixed(1)}px`; g.textAlign = "left"; g.textBaseline = "alphabetic"; const W = g.measureText(full).width; let xx = 540 - W / 2; g.fillStyle = SL.rojo; g.strokeStyle = SL.rojo; g.lineWidth = lwP; g.lineJoin = "miter"; g.miterLimit = 3;
    [...full].forEach((ch, i) => { const q = i <= n ? eo(cl((v - _c30(5) - i * _c30(2.5)) / _c30(4))) : 0; g.globalAlpha = q; g.fillText(ch, xx, 760 + 30 * (1 - q)); g.strokeText(ch, xx, 760 + 30 * (1 - q)); xx += g.measureText(ch).width; }); g.restore();
    const qc = eo(cl((v - 1.0) / _c30(8))); if (qc > 0 && whatsapp) { const x = 140, y = 1180, w = 800, h = 150; g.save(); g.globalAlpha = qc; g.translate(120 * (1 - qc), 0);
      vidrioIOS(g, fondo, x, y, w, h, 40, {tinte: "rgba(18,28,46,.45)"}); g.globalAlpha = qc; g.fillStyle = "#25D366"; g.beginPath(); g.arc(x + 82, y + 75, 46, 0, 7); g.fill();
      g.fillStyle = SL.blanco; g.font = "40px SLB"; g.letterSpacing = "-0.4px"; g.textBaseline = "alphabetic"; g.fillText(nombre, x + 150, y + 64, w - 360); g.font = "36px SLR"; g.letterSpacing = "4px"; g.fillText(whatsapp, x + 150, y + 112);
      const pu = 1 + 0.06 * Math.sin(v * 6); g.fillStyle = "#25D366"; g.beginPath(); g.roundRect(x + w - 190, y + 42, 150 * pu, 66, 33); g.fill(); g.fillStyle = SL.blanco; g.font = "32px SLB"; g.letterSpacing = "-0.3px"; g.fillText("Escribir", x + w - 168, y + 86); g.restore(); }
    return;
  }
  g.save(); g.fillStyle = SL.marino; g.fillRect(0, 0, 1080, 1920); const ql = eo(cl(vl / _c30(10)));
  if (logo && logo.naturalWidth) { const w = 520, h = w * logo.naturalHeight / logo.naturalWidth; g.globalAlpha = ql; g.filter = ql < 1 ? `blur(${(10 * (1 - ql)).toFixed(1)}px)` : "none"; g.drawImage(logo, 540 - w / 2, 820 - h / 2 + 20 * (1 - ql), w, h); g.filter = "none"; }
  const qs = eo(cl((vl - _c30(12)) / _c30(10))); g.globalAlpha = qs; g.fillStyle = SL.blanco; g.font = "30px SLR"; g.letterSpacing = "10px"; g.textAlign = "center"; g.fillText("CONFIANZA QUE CONSTRUYE", 540 + 5, 1120);
  g.restore();
}

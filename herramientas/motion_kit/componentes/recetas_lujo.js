// ===== LETRA DE LUJO · la joyería v2 (1-dic) =====
// Juan, sobre la v1: «los subtítulos están saliendo bien, solamente que son muy básicos… esos efectos de salida de letras son muy básicos»
// · «no podemos utilizar ese café» (el oro de la v1 tenía bandas oscuras #755C29 → se veía café) · «bien estructurado» (pila pegada, misma margen).
// Qué trae:
//   lxTexto(g, t, o)  → una línea animada LETRA POR LETRA: 7 entradas y 8 SALIDAS por letra (la v1 solo tenía salidas de bloque y casi todas quietas).
//   lxBloque(g, t, o) → pila pegada: líneas montadas sin aire, a la misma margen; con «ancho» las líneas fit quedan del MISMO ancho (justificado).
//   estilos: "blanco" (SF Pro blanco + sombra suave) · "oro" (oro CLARO con banda de luz, bisel fino y resplandor cálido, como las argollas «muy elegante»)
//            · "laca" (negro lacado con filo de oro, para letras gigantes sobre fondo claro).
//   lxLinea (punto + línea guía de oro + rótulo BLANCO) · lxNoti (notificación de iPhone en vidrio líquido) · lxCielo (oscurecido NEUTRO, nunca café).
// Uso: lxTexto(fctx, t, {txt, x, y (línea base), fs, fam: "SLB", alin: "left"|"center"|"right", estilo, t0, ent, t1, sal, paso, pasoS, lado, brillo, deriva})

const ORO_LUZ = [[0, "#FCE6A6"], [0.15, "#FFF5D6"], [0.28, "#F9DA86"], [0.50, "#EFC35A"], [0.74, "#DCA743"], [0.92, "#C08C31"], [1, "#A57627"]];   // de arriba (alto) a la línea base: banda casi blanca al 17 %, cuerpo claro, base apenas oscura (nunca café)
const _lxEO = p => 1 - Math.pow(1 - cl(p), 3), _lxEX = p => p >= 1 ? 1 : 1 - Math.pow(2, -10 * cl(p)), _lxEI = p => Math.pow(cl(p), 2.2);
let _lxCtx = null; const _lxCache = new Map();
function _lxMide(txt, fam, fs, track) {   // posiciones de cada letra con el −4,5 % · asc/desc reales de la tinta (para apilar sin aire)
  const trkF = track ?? ((typeof window !== "undefined" && window.TRACK !== undefined) ? window.TRACK : -0.045), k = `${txt}|${fam}|${fs}|${trkF}`;
  if (_lxCache.has(k)) return _lxCache.get(k);
  if (!_lxCtx) _lxCtx = document.createElement("canvas").getContext("2d");
  const x = _lxCtx, trk = trkF * fs; x.font = `${fs}px ${fam}`; x.letterSpacing = `${trk.toFixed(2)}px`;
  const L = [...txt], pos = [], w = []; for (let i = 0; i < L.length; i++) { pos.push(x.measureText(L.slice(0, i).join("")).width); x.letterSpacing = "0px"; w.push(x.measureText(L[i]).width); x.letterSpacing = `${trk.toFixed(2)}px`; }
  const W = Math.max(1, x.measureText(txt).width - trk), m = x.measureText(txt), r = {L, pos, w, W, trk, asc: m.actualBoundingBoxAscent, desc: Math.max(0, m.actualBoundingBoxDescent)};
  if (_lxCache.size > 400) _lxCache.clear(); _lxCache.set(k, r); return r; }
const lxFit = (txt, fam, fs, ancho, track) => Math.min(fs * 4, Math.floor(fs * ancho / _lxMide(txt, fam, fs, track).W));   // fs para que la línea mida EXACTO «ancho»

// ---------- ENTRADAS por letra · n = cuadros desde que arranca ESA letra · c = distancia al centro de la palabra (en letras) · x/y en em ----------
const LX_E = {
  mascara: {dur: 11, paso: 1.3, mask: true, f: n => ({dy: 1.05 * (1 - _lxEX(n / 11)), bl: 3 * (1 - _lxEO(n / 5))})},                                       // cada letra SUBE desde detrás de una línea invisible (revelado de lujo)
  sube:    {dur: 10, paso: 1.4, f: n => ({dy: 0.6 * (1 - _lxEX(n / 10)), al: cl(n / 4), bl: 9 * (1 - _lxEO(n / 7))})},                                         // sube 0,6 em con desenfoque que se limpia (la Dra. Evelyn, por letra)
  tracking:{dur: 15, paso: 0, f: (n, c) => { const q = 1 - _lxEX(n / 15); return {dx: c * 0.42 * q, dy: 0.22 * q, al: cl(n / 6), bl: 11 * q}; }},            // perfume: llega abierta y desenfocada y se CIERRA a −4,5 %
  flip:    {dur: 9, paso: 1.5, f: n => { const q = 1 - _lxEO(n / 9); return {rx: 88 * q, dy: -0.15 * q, al: cl(n / 3)}; }},                                   // cada letra gira en X y se para
  tren:    {dur: 12, paso: 0.5, ghost: true, f: (n, c, o) => ({dx: (o.lado ?? -1) * 1.9 * Math.pow(0.70, n) * (n < 12 ? 1 : 0), al: cl(n / 2.5), bl: 3 * Math.pow(0.6, n)})},   // lado −1 = desde la izquierda · paso corto: llegan casi juntas, como acordeón (con paso 1 se montaban unas sobre otras)              // tren de letras desde un lado (lado −1 = desde la izquierda), estela de velocidad
  cae:     {dur: 12, paso: 1.2, f: n => { const q = 1 - _lxEX(n / 12); return {dy: -0.9 * q, rot: -14 * q, al: cl(n / 3), bl: 6 * q}; }},                     // caen desde arriba girando apenas (sin rebote: el lujo no rebota)
  seco:    {dur: 0, paso: 0, f: () => ({})},
  teclea:  {dur: 1, paso: 1.1, f: () => ({})},                                                                                                          // como si lo estuvieran ESCRIBIENDO (una letra por cuadro; con o.cursor sale el cursor)
};
// ---------- SALIDAS por letra · m = cuadros desde que sale ESA letra ----------
const LX_S = {
  mascara: {dur: 9, paso: 0.9, mask: true, f: m => ({dy: 1.05 * _lxEI(m / 9)})},                                                                              // se hunden detrás de la misma línea
  vuela:   {dur: 12, paso: 0.8, orden: "centro", f: (m, c, o, i) => { const q = _lxEI(m / 12), r = R(i * 5.7 + 1) - 0.5; return {dy: -1.5 * q, dx: (c * 0.22 + r * 0.7) * q, rot: r * 55 * q, al: 1 - Math.pow(cl(m / 12), 1.6), bl: 10 * q}; }},   // se dispersan hacia arriba girando
  abre:    {dur: 9, paso: 0, f: (m, c) => { const q = _lxEI(m / 9); return {dx: c * 0.55 * q, dy: -0.18 * q, al: 1 - cl(m / 9), bl: 12 * q}; }},                // el espaciado se ABRE y se desenfoca (salida de perfume)
  flip:    {dur: 8, paso: 1.1, f: m => { const q = _lxEI(m / 8); return {rx: -88 * q, dy: -0.12 * q, al: 1 - cl((m - 4) / 4)}; }},                             // cada letra se dobla hacia atrás
  corte:   {dur: 9, paso: 0, corte: true, f: m => ({q: _lxEI(m / 9)})},                                                                                       // un filo de luz la corta: la mitad de arriba sale a un lado y la de abajo al otro
  lado:    {dur: 9, paso: 0.6, ghost: true, f: (m, c, o) => ({dx: (o.ladoS ?? 1) * 3.2 * _lxEI(m / 9), al: 1 - cl((m - 5) / 4), bl: 4 * _lxEI(m / 9)})},   // sale PRIMERO la letra que va adelante (no se montan)                           // tren de salida hacia un lado con estela
  cae:     {dur: 13, paso: 0.6, orden: "azar", f: (m, c, o, i) => { const q = m / 13, r = R(i * 3.3) - 0.5; return {dy: 2.3 * q * q, rot: r * 34 * q, al: 1 - cl((m - 7) / 6), bl: 5 * q}; }},   // caen con gravedad, cada una a su tiempo
  polvo:   {dur: 17, paso: 0.9, polvo: true, f: m => ({q: cl(m / 17)})},                                                                                      // se deshacen en POLVO DE ORO que vuela a la derecha (una sola vez por video)
  corteSeco: {dur: 0, paso: 0, f: () => ({})},
  relevo:  {dur: 5, paso: 0, f: m => { const q = _lxEI(m / 5); return {dy: -0.45 * q, al: 1 - q, bl: 6 * q}; }},                                 // subtítulo que CEDE el sitio al siguiente: sube y se va en 5 c, toda la línea junta (abogado v4, 2-dic)
};

function _lxRelleno(g, estilo, y, fs, alto) {   // OJO: la letra se pinta con su línea base en y = 0 (coordenadas locales) → el degradado va de −alto a 0 (con la y de pantalla todo salía del primer color: crema)
  if (estilo === "oro") { const gr = g.createLinearGradient(0, -alto, 0, fs * 0.04); ORO_LUZ.forEach(([p, c]) => gr.addColorStop(p, c)); return gr; }
  if (estilo === "laca") { const gr = g.createLinearGradient(0, -alto, 0, fs * 0.04); gr.addColorStop(0, "#56545A"); gr.addColorStop(0.22, "#2A292D"); gr.addColorStop(0.55, "#111013"); gr.addColorStop(1, "#050506"); return gr; }
  if (estilo === "rojo") { const gr = g.createLinearGradient(0, -alto, 0, fs * 0.04); gr.addColorStop(0, "#FF4A5C"); gr.addColorStop(0.45, "#E3192F"); gr.addColorStop(1, "#B10F22"); return gr; }      // la agencia de detectives: rojo #E3192F
  if (estilo === "carmesi") { const gr = g.createLinearGradient(0, -alto, 0, fs * 0.04); gr.addColorStop(0, "#D93A72"); gr.addColorStop(0.45, "#B5174B"); gr.addColorStop(1, "#860E36"); return gr; }   // la agencia de detectives: carmesí morado #B5174B
  if (estilo === "dorado") return "#F1C611";   // abogado el abogado: oro SÓLIDO medido de sus reels (nunca contorno oscuro)
  if (estilo === "marino") return "#001A3B";   // abogado el abogado: azul marino
  if (estilo === "tinta") return "#1C1C1E";   // texto oscuro dentro de una UI blanca (buscador)
  return estilo === "crema" ? "#FFF6E6" : "#FFFFFF"; }

// pinta UNA letra ya transformada (el contexto está en su sitio). capa: "sombra" | "letra"
function _lxPintaLetra(g, ch, estilo, fs, fill, capa, al) {
  if (capa === "sombra") {   // sombra y resplandor: solo la sombra (la letra se dibuja lejos)
    g.save(); g.globalAlpha = al; g.fillStyle = "#000"; const off = 6000;
    if (estilo === "oro") { g.shadowColor = "rgba(255,206,110,.42)"; g.shadowBlur = fs * 0.20; g.shadowOffsetX = off; g.shadowOffsetY = 0; g.fillText(ch, -off, 0); }
    const fino = /TI|UI|LI/.test(g.font); if (estilo === "tinta") { g.restore(); return; }   // sin sombra dentro de la UI
    g.shadowColor = estilo === "laca" ? "rgba(0,0,0,.28)" : estilo === "oro" ? "rgba(35,22,4,.40)" : (estilo === "rojo" || estilo === "carmesi") ? "rgba(20,0,6,.45)" : estilo === "dorado" ? "rgba(0,10,30,.42)" : fino ? "rgba(0,0,0,.62)" : "rgba(0,0,0,.34)"; g.shadowBlur = fs * (estilo === "blanco" ? (fino ? 0.07 : 0.10) : 0.12);   // las finas (Thin Italic) se perdían sobre la pared blanca g.shadowOffsetX = off; g.shadowOffsetY = fs * 0.045; g.fillText(ch, -off, 0);
    g.restore(); return; }
  g.save(); g.globalAlpha = al; const d = Math.max(1.2, fs * 0.011);
  if (estilo === "oro") { g.fillStyle = "#6E4D16"; g.fillText(ch, d * 0.4, d * 1.1); g.fillStyle = "#FFFBEA"; g.fillText(ch, -d * 0.4, -d * 0.9); }       // bisel fino: labio oscuro abajo · luz arriba-izquierda
  if (estilo === "laca") { g.fillStyle = "#E9C873"; g.fillText(ch, -d * 0.5, -d * 0.9); g.fillStyle = "#000"; g.fillText(ch, d * 0.3, d * 0.8); }              // filo de oro arriba
  g.fillStyle = fill; g.fillText(ch, 0, 0); g.restore(); }

// ---------- lxTexto: UNA línea animada por letra ----------
function lxTexto(g, t, o) {
  const E = LX_E[o.ent || "sube"] || LX_E.sube, S = LX_S[o.sal || "vuela"] || LX_S.vuela, t0 = o.t0 ?? 0, t1 = o.t1 ?? Infinity;
  const fam = o.fam || "SLB", fs = o.fs || 120, estilo = o.estilo || "blanco", M = _lxMide(o.txt, fam, fs, o.track), nL = M.L.length;
  const pasoE = o.paso ?? E.paso, pasoS = o.pasoS ?? S.paso, f = (t - t0) * 30;
  // orden de llegada y de salida (lineal · centro → afuera · azar estable · inverso)
  const rango = (orden) => { const idx = M.L.map((_, i) => i), cc = (nL - 1) / 2; if (orden === "centro") idx.sort((a, b) => Math.abs(a - cc) - Math.abs(b - cc)); else if (orden === "azar") idx.sort((a, b) => R(a * 3.7 + nL) - R(b * 3.7 + nL)); else if (orden === "inverso") idx.reverse();
    const r = new Array(nL); idx.forEach((li, k) => { r[li] = k; }); return r; };
  const oE = o.ordenE || E.orden || (o.ent === "tren" && (o.lado ?? -1) < 0 ? "inverso" : null), oS = o.ordenS || S.orden || (o.sal === "lado" && (o.ladoS ?? 1) > 0 ? "inverso" : null);
  const rE = rango(oE), rS = rango(oS), durE = E.dur + pasoE * (nL - 1), durS = S.dur + pasoS * (nL - 1);
  if (f < 0 || (t - t1) * 30 >= durS) return null;
  const alinK = o.alin === "left" ? 0 : o.alin === "right" ? 1 : 0.5, nv = Math.max(0, f - durE), dv = o.deriva || [0, -0.32];   // vida: deriva suave hacia arriba (nada quieto)
  const X0 = o.x - alinK * M.W + dv[0] * Math.min(nv, 150), Y = o.y + dv[1] * Math.min(nv, 150), cc = (nL - 1) / 2;
  const alto = /[A-ZÁÉÍÓÚÑ0-9]/.test(o.txt) ? fs * 0.73 : fs * 0.56, fill = _lxRelleno(g, estilo, Y, fs, alto), msk = fs * 0.25;
  const estadoL = (i, ff) => {   // estado de la letra i en el cuadro ff
    const L = {dx: 0, dy: 0, sx: 1, sy: 1, rot: 0, rx: 0, al: 1, bl: 0, mask: false, q: 0, corte: false, polvo: false, ghost: false};
    const ni = ff - rE[i] * pasoE; if (ni < 0) return null;
    if (ni < E.dur) { Object.assign(L, E.f(ni, i - cc, o, i)); L.mask = !!E.mask; L.ghost = !!E.ghost; }
    const mi = (t - t1) * 30 + (ff - f) - rS[i] * pasoS;   // cuadros de salida de ESTA letra (ff < f en las copias de estela)
    if (mi >= 0) { if (mi >= S.dur) return null; const s = S.f(mi, i - cc, o, i); L.dx += s.dx || 0; L.dy += s.dy || 0; L.rot += s.rot || 0; L.rx += s.rx || 0; L.al *= s.al ?? 1; L.bl += s.bl || 0; L.q = s.q || 0; L.mask = L.mask || !!S.mask; L.corte = !!S.corte; L.polvo = !!S.polvo; L.ghost = L.ghost || !!S.ghost; }
    return L; };
  const dibuja = (i, L, capa, aMul) => {
    const ch = M.L[i]; if (ch === " ") return; const xi = X0 + M.pos[i], wi = M.w[i], cx = xi + wi / 2, cy = Y - fs * 0.36;
    g.save(); g.font = `${fs}px ${fam}`; g.letterSpacing = "0px"; g.textBaseline = "alphabetic"; g.textAlign = "left";
    if (L.mask) { g.beginPath(); g.rect(xi - fs, Y - fs * 3, wi + 2 * fs, fs * 3 + msk); g.clip(); }
    if (L.bl > 0.4 && capa === "letra") g.filter = `blur(${L.bl.toFixed(1)}px)`;
    if (L.corte) {   // mitad de arriba → un lado, mitad de abajo → el otro
      const q = L.q, lado = o.ladoS ?? 1;
      for (const [y0, y1, s] of [[Y - fs * 2, cy, 1], [cy, Y + fs, -1]]) { g.save(); g.beginPath(); g.rect(xi - fs * 3, y0, wi + fs * 6, y1 - y0); g.clip(); g.translate(xi + s * lado * q * fs * 1.6, Y); _lxPintaLetra(g, ch, estilo, fs, fill, capa, aMul * (1 - q)); g.restore(); }
      g.restore(); return; }
    g.translate(cx + L.dx * fs, cy + L.dy * fs); if (L.rot) g.rotate(L.rot * Math.PI / 180);
    if (L.rx) { const c = Math.cos(L.rx * Math.PI / 180); g.scale(1 + 0.08 * (1 - Math.abs(c)), Math.max(0.02, Math.abs(c))); }
    g.translate(-wi / 2, fs * 0.36);
    if (L.polvo) { const q = L.q; _lxPintaLetra(g, ch, estilo, fs, fill, capa, aMul * Math.pow(1 - q, 1.4));
      if (capa === "letra") { g.filter = "none"; g.globalCompositeOperation = "lighter"; for (let k = 0; k < 24; k++) { const r1 = R(i * 31 + k * 7.1), r2 = R(i * 17 + k * 3.3), r3 = R(i * 5 + k * 11.9);
        const px = r1 * wi + (0.5 + r2) * fs * 1.5 * q, py = -r3 * alto - (0.2 + r1) * fs * 0.9 * q + fs * 0.25 * q * q, s = Math.max(0.8, (2.4 + 4.5 * r2) * fs / 200 * (1 - q * 0.6));
        g.globalAlpha = aMul * cl(q * 6) * (1 - q) * 0.9; g.fillStyle = r3 > 0.5 ? "#FFF3C8" : "#F2C760"; g.beginPath(); g.arc(px, py, s, 0, 2 * Math.PI); g.fill(); } }
      g.restore(); return; }
    _lxPintaLetra(g, ch, estilo, fs, fill, capa, aMul);
    g.restore(); };
  for (const capa of ["sombra", "letra"]) for (let i = 0; i < nL; i++) {
    const L = estadoL(i, f); if (!L || L.al <= 0.003) continue;
    if (L.ghost && capa === "letra") for (let k = 2; k >= 1; k--) { const Lg = estadoL(i, f - 0.5 * k); if (Lg && Math.abs(Lg.dx - L.dx) > 0.12) dibuja(i, Lg, "letra", cl(L.al) * 0.16); }   // estela de velocidad (solo si va rápido)
    dibuja(i, L, capa, cl(L.al) * (capa === "sombra" ? (L.bl > 3 ? 0.5 : 1) : 1));
  }
  if (o.cursor && o.ent === "teclea" && (t - t1) * 30 < 0) { let k = -1; for (let i = 0; i < nL; i++) if (f - rE[i] * pasoE >= 0) k = i; const xc = k < 0 ? X0 : X0 + M.pos[k] + M.w[k] + fs * 0.04, typing = k < nL - 1, blink = typing || Math.floor(f / 8) % 2 === 0;
    if (blink) { g.save(); g.fillStyle = o.cursorCol || "#E3192F"; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 6; g.fillRect(xc, Y - fs * 0.78, Math.max(3, fs * 0.06), fs * 0.92); g.restore(); } }   // cursor que titila (como si lo estuvieran escribiendo)
  // filo de luz del corte y brillo que cruza la palabra al aterrizar
  const ms = (t - t1) * 30; if (S.corte && ms >= 0 && ms < 6) { g.save(); g.globalCompositeOperation = "lighter"; g.globalAlpha = Math.sin(ms / 6 * Math.PI) * 0.9; const yc = Y - fs * 0.36, gr = g.createLinearGradient(X0 - 40, 0, X0 + M.W + 40, 0);
    gr.addColorStop(0, "rgba(255,240,200,0)"); gr.addColorStop(0.5, "rgba(255,248,225,1)"); gr.addColorStop(1, "rgba(255,240,200,0)"); g.fillStyle = gr; g.fillRect(X0 - 40, yc - 1.5, M.W + 80, 3); g.restore(); }
  if (o.brillo && t > o.brillo && t < o.brillo + 0.7 && ms < 0) { const p = (t - o.brillo) / 0.7, [c, x] = _glTmp("lxBrillo", Math.ceil(M.W + fs), Math.ceil(fs * 1.6));
    x.clearRect(0, 0, c.width, c.height); x.font = `${fs}px ${fam}`; x.letterSpacing = `${M.trk.toFixed(2)}px`; x.fillStyle = "#fff"; x.fillText(o.txt, fs * 0.5, fs * 1.15); x.globalCompositeOperation = "source-in";
    const bx = -fs * 0.6 + (M.W + fs * 1.7) * p, gr = x.createLinearGradient(bx - fs * 0.45, 0, bx + fs * 0.45, fs * 0.5); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.5, "rgba(255,255,248,.85)"); gr.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = gr; x.fillRect(0, 0, c.width, c.height); x.globalCompositeOperation = "source-over"; g.save(); g.globalCompositeOperation = "screen"; g.drawImage(c, X0 - fs * 0.5, Y - fs * 1.15); g.restore(); }
  return {x0: X0, x1: X0 + M.W, y: Y, W: M.W, asc: M.asc, desc: M.desc, fs}; }

// ---------- lxBloque: PILA PEGADA (feedback_pila_pegada · reel-lujo §2) ----------
// o = {x, y (línea base de la 1.ª línea), alin, ancho (las líneas con fit:true miden exacto ese ancho → bloque justificado), gap (fracción de fs, por defecto 0,06),
//      t1, sal, lineas: [{txt, fam, fs, estilo, t0, ent, sal, t1, fit, paso, brillo, dy}]}
function lxBloque(g, t, o) {
  let y = o.y, prev = null; const out = [];
  for (const L of o.lineas) {
    if (L.partes) {   // línea con PARTES de distinta letra (Juan 1-dic: SF Pro Bold + Thin Italic para palabritas + Bodoni Italic de acento), cada parte con su t0
      let k = 1; const anch = L.ancho || o.ancho, base = L.fs || 110;
      const med = () => { const Ms = L.partes.map(P => _lxMide(P.txt, P.fam || "SLB", Math.round((P.fs || base) * k), P.track)), esp = 0.34 * Math.max(...L.partes.map(P => P.fs || base)) * k, W = Ms.reduce((s, M) => s + M.W, 0) + esp * (Ms.length - 1); return {Ms, esp, W}; };
      let R = med(); if ((L.fit || o.justifica) && anch) { k = anch / R.W; R = med(); }
      const asc = Math.max(...R.Ms.map(M => M.asc)), desc = Math.max(...R.Ms.map(M => M.desc)), fsL = base * k;
      if (prev) y += prev.desc + (L.gap ?? o.gap ?? 0.06) * Math.min(fsL, prev.fs) + asc;
      const al = L.alin || o.alin || "left"; let cx = o.x + (L.dx || 0) - (al === "center" ? R.W / 2 : al === "right" ? R.W : 0);
      L.partes.forEach((P, j) => { lxTexto(g, t, {deriva: o.deriva, ent: L.ent, paso: L.paso, t1: L.t1 ?? o.t1, sal: L.sal ?? o.sal, ladoS: L.ladoS ?? o.ladoS, pasoS: L.pasoS ?? o.pasoS, estilo: L.estilo, ...P,
        fam: P.fam || "SLB", fs: Math.round((P.fs || base) * k), x: cx, y: y + (L.dy || 0), alin: "left", t0: P.t0 ?? L.t0}); cx += R.Ms[j].W + R.esp; });
      out.push({y, fs: fsL, W: R.W}); prev = {desc, fs: fsL}; continue; }
    const fam = L.fam || "SLB", fs = (L.fit || o.justifica) && o.ancho ? lxFit(L.txt, fam, L.fs || 120, L.ancho || o.ancho, L.track) : (L.fs || 120), M = _lxMide(L.txt, fam, fs, L.track);
    if (prev) y += prev.desc + (L.gap ?? o.gap ?? 0.06) * Math.min(fs, prev.fs) + M.asc;
    const r = lxTexto(g, t, {deriva: o.deriva, ...L, fam, fs, x: o.x + (L.dx || 0), y: y + (L.dy || 0), alin: L.alin || o.alin || "left", t1: L.t1 ?? o.t1, sal: L.sal ?? o.sal, ladoS: L.ladoS ?? o.ladoS, pasoS: L.pasoS ?? o.pasoS});
    out.push({y, fs, W: M.W, r}); prev = {desc: L.sinDesc ? 0 : M.desc, fs}; }
  return out; }

// ---------- SUBTÍTULO PALABRA POR PALABRA (Juan 2-dic, abogado v2: «ya se ve como mucho, como si se estuviera escribiendo… que salga palabra por palabra,
// como subtítulos automáticos, con el tipo de letra que usamos… e ir variando: uno por uno, cuadrito, largo, arriba, abajo») ----------
// Cada palabra entra ENTERA cuando la dice (p.t = su tiempo en la voz, T(i) − 0,03): nunca letra por letra. Las líneas se arman solas (ancho) o con salto: true.
// o = {x, y (línea base de la 1.ª línea), alin, ancho, fs, fam, estilo, gap (aire entre líneas en fracción de fs; 0 = pegadas), esp (espacio entre palabras, fracción de fs; 0,24),
//      ent: "pop" (crece y asienta) | "golpe" (llega desde la cámara) | "sube" | "cae" | "lado" (desliza con estela; lado −1 = desde la izquierda) | "mascara" (sube desde detrás de una línea),
//      envolver (salto automático por ancho; si no, la línea se ENCOGE hasta el ancho), interlinea (base a base mínima, fracción de fs; 0,9),
//      t1, sal (salida de cada palabra, entera), cascada (s entre la salida de una línea y la siguiente), deriva (px por cuadro del bloque entero), palabras: [{txt, t, fam, fs, estilo, ent, salto, lado}]}
LX_E.aparece = {dur: 4, paso: 0, f: n => ({al: cl((n + 1) / 3), bl: 5 * (1 - cl(n / 3))})};
function lxPalabras(g, t, o) {
  const fs0 = o.fs || 80, fam0 = o.fam || "SLB", ancho = o.ancho || 1e9, esp = o.esp ?? 0.24, gap = o.gap ?? 0, lineas = []; let cur = null;
  o.palabras.forEach(p => { const fam = p.fam || fam0, fs = p.fs || fs0, M = _lxMide(p.txt, fam, fs, p.track ?? o.track), e = esp * Math.max(fs, cur ? cur.fs : 0);
    if (!cur || p.salto || (o.envolver && cur.W + e + M.W > ancho && cur.ps.length)) { cur = {ps: [], W: 0, asc: 0, desc: 0, fs: 0}; lineas.push(cur); } else cur.W += e;
    cur.ps.push({...p, fam, fs, M, x: cur.W}); cur.W += M.W; cur.asc = Math.max(cur.asc, M.asc); cur.desc = Math.max(cur.desc, M.desc); cur.fs = Math.max(cur.fs, fs); });
  for (const L of lineas) if (o.ancho && L.W > ancho) {   // la línea no cabe (una palabra larga y grande): se encoge ENTERA hasta el ancho (nunca se corta en el borde)
    const k = ancho / L.W; let x = 0; L.asc = L.desc = 0; L.fs *= k;
    L.ps.forEach((P, j) => { P.fs *= k; P.M = _lxMide(P.txt, P.fam, P.fs, P.track ?? o.track); if (j) x += esp * L.fs; P.x = x; x += P.M.W; L.asc = Math.max(L.asc, P.M.asc); L.desc = Math.max(L.desc, P.M.desc); }); L.W = x; }
  const tA = Math.min(...o.palabras.map(p => p.t)), dv = (o.deriva ?? 0.32) * Math.min(Math.max(0, (t - tA) * 30 - 10), 150), alinK = o.alin === "left" ? 0 : o.alin === "right" ? 1 : 0.5;
  let y = o.y, prev = null; const out = [];
  lineas.forEach((L, li) => {
    if (prev) y += Math.max(prev.desc + gap * Math.min(L.fs, prev.fs) + L.asc, (o.interlinea ?? 0.9) * L.fs);   // nunca montadas: base a base ≥ 0,9 de la letra de la línea
    const x0 = o.x - alinK * L.W, t1 = (o.t1 ?? Infinity) + (o.cascada ?? 0.05) * li;
    for (const P of L.ps) { const ent = P.ent || o.ent || "pop", n = (t - P.t) * 30; if (n < 0) continue;
      const s = ent === "pop" ? (n < 4 ? lerp(0.6, 1.07, _lxEO(n / 4)) : n < 8 ? lerp(1.07, 1, _lxEO((n - 4) / 4)) : 1) : ent === "golpe" ? (n < 6 ? lerp(1.75, 1, _lxEX(n / 6)) : 1) : 1;
      const lx = ent === "pop" || ent === "golpe" ? "aparece" : ent === "lado" ? "tren" : ent, fsS = P.fs * s, cx = x0 + P.x + P.M.W / 2;
      lxTexto(g, t, {txt: P.txt, fam: P.fam, fs: fsS, estilo: P.estilo || o.estilo, track: P.track ?? o.track, x: cx - P.M.W * s / 2, y: y + (P.fs - fsS) * 0.36 - dv, alin: "left",
        t0: P.t, ent: lx, paso: 0, lado: P.lado ?? o.lado, t1: P.t1 ?? t1, sal: P.sal || o.sal || "abre", pasoS: o.pasoS ?? 0, ladoS: o.ladoS, deriva: [0, 0]}); }
    out.push({y: y - dv, W: L.W, x0, fs: L.fs}); prev = L; });
  return out; }

// ---------- oscurecido NEUTRO arriba (para que el blanco se lea sobre el techo claro; nunca café) ----------
function lxCielo(g, al = 0.26, alto = 900) { const gr = g.createLinearGradient(0, 0, 0, alto); gr.addColorStop(0, `rgba(0,0,0,${al})`); gr.addColorStop(0.6, `rgba(0,0,0,${al * 0.4})`); gr.addColorStop(1, "rgba(0,0,0,0)"); g.save(); g.fillStyle = gr; g.fillRect(0, 0, 1080, alto); g.restore(); }

// ---------- LÍNEA GUÍA: punto de oro que late → línea fina de oro que se dibuja (codo) → rótulo BLANCO por letra ----------
// o = {px, py, cx, cy, lx, txt, fs, fam, t0, t1, ent, sal}
function lxLinea(g, t, o) { const n = (t - o.t0) * 30; if (n < 0 || (o.t1 != null && t > o.t1 + 0.6)) return; const m = o.t1 != null ? (t - o.t1) * 30 : -1;
  const q1 = eo(cl(n / 5)) * (m > 0 ? 1 - eio(cl(m / 7)) : 1), q2 = eo(cl((n - 5) / 5)) * (m > 0 ? 1 - eio(cl(m / 7)) : 1), al = m > 0 ? 1 - cl((m - 4) / 4) : 1;
  g.save(); g.globalAlpha = al; const pr = 9 + 3 * Math.sin(n / 4), gr = g.createLinearGradient(0, Math.min(o.py, o.cy) - 20, 0, Math.max(o.py, o.cy) + 20); gr.addColorStop(0, "#FFF1C4"); gr.addColorStop(0.5, "#F6CD68"); gr.addColorStop(1, "#E2AE4A");
  g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 10; g.fillStyle = "#F6CD68"; g.beginPath(); g.arc(o.px, o.py, pr * cl(n / 3), 0, 2 * Math.PI); g.fill();
  g.globalAlpha = al * (1 - cl((n % 24) / 24)); g.strokeStyle = "#FFE7A0"; g.lineWidth = 2.5; g.beginPath(); g.arc(o.px, o.py, pr + 26 * cl((n % 24) / 24), 0, 2 * Math.PI); g.stroke(); g.globalAlpha = al;
  g.strokeStyle = gr; g.lineWidth = 3.5; g.lineCap = "round"; g.beginPath(); g.moveTo(o.px, o.py); g.lineTo(lerp(o.px, o.cx, q1), lerp(o.py, o.cy, q1)); if (q2 > 0) g.lineTo(lerp(o.cx, o.lx, q2), o.cy); g.stroke(); g.restore();
  const izq = o.lx >= o.cx; lxTexto(g, t, {txt: o.txt, fam: o.fam || "SLB", fs: o.fs || 92, x: izq ? o.cx + 8 : o.cx - 8, y: o.cy - 18, alin: izq ? "left" : "right", t0: o.t0 + 8 / 30, ent: o.ent || "sube", paso: 1, t1: o.t1, sal: o.sal || "lado", ladoS: izq ? 1 : -1, deriva: [0, 0]}); }

// ---------- NOTIFICACIÓN de iPhone en VIDRIO LÍQUIDO (feedback_vidrio_liquido: «tipo iPhone, transparente, más imponente») ----------
// o = {y, t0, t1, logo, titulo, txt, hora}
function lxNoti(g, t, o) { const n = (t - o.t0) * 30, m = (t - o.t1) * 30; if (n < 0 || m > 10) return;
  const w = 960, h = 178, x = 60, e = n < 14 ? _vvAtras(cl(n / 12), 1.15) : 1, sal = m > 0 ? eio(cl(m / 9)) : 0, y = o.y - (1 - e) * 260 - sal * 300, s = lerp(0.9, 1, cl(n / 8));
  g.save(); g.translate(540, y + h / 2); g.scale(s, s); g.translate(-540, -(y + h / 2)); g.globalAlpha = cl(n / 4) * (1 - sal);
  const F = _glFondo(); g.save(); g.shadowColor = "rgba(0,0,0,.28)"; g.shadowBlur = 50; g.shadowOffsetY = 16; g.fillStyle = "rgba(0,0,0,.01)"; g.beginPath(); g.roundRect(x, y, w, h, 46); g.fill(); g.restore();
  g.save(); g.beginPath(); g.roundRect(x, y, w, h, 46); g.clip(); const Mt = g.getTransform(); g.setTransform(1, 0, 0, 1, 0, 0); g.filter = "blur(26px) saturate(1.5) brightness(1.08)"; g.drawImage(F, 0, 0); g.filter = "none"; g.setTransform(Mt);
  g.fillStyle = "rgba(255,255,255,.30)"; g.fillRect(x, y, w, h); const gl = g.createLinearGradient(0, y, 0, y + h); gl.addColorStop(0, "rgba(255,255,255,.35)"); gl.addColorStop(0.5, "rgba(255,255,255,0)"); g.fillStyle = gl; g.fillRect(x, y, w, h * 0.6); g.restore();
  g.strokeStyle = "rgba(255,255,255,.65)"; g.lineWidth = 2; g.beginPath(); g.roundRect(x + 1, y + 1, w - 2, h - 2, 45); g.stroke();
  const L = o.logo, ic = 108, ix = x + 34, iy = y + (h - ic) / 2; g.save(); g.beginPath(); g.roundRect(ix, iy, ic, ic, 26); g.clip(); g.fillStyle = "#0D0D0F"; g.fillRect(ix, iy, ic, ic);
  if (L && L.naturalWidth) { const sc = Math.max(ic / L.naturalWidth, ic / L.naturalHeight) * 1.02; g.drawImage(L, ix + ic / 2 - L.naturalWidth * sc / 2, iy + ic / 2 - L.naturalHeight * sc / 2, L.naturalWidth * sc, L.naturalHeight * sc); } g.restore();
  g.fillStyle = "#111"; _vvFont(g, "SLB", 44, -0.02); g.textAlign = "left"; g.fillText(o.titulo, ix + ic + 30, y + 78); g.fillStyle = "rgba(20,20,22,.62)"; _vvFont(g, "SLM", 34, -0.01); g.textAlign = "right"; g.fillText(o.hora || "ahora", x + w - 38, y + 74);
  const nt = Math.floor(Math.max(0, n - 6) * 1.6), txt = o.txt.slice(0, Math.min(o.txt.length, nt)); g.textAlign = "left"; g.fillStyle = "#1C1C1E"; _vvFont(g, "SLM", 40, -0.01); g.fillText(txt, ix + ic + 30, y + 132);
  g.restore(); }

// ---------- oscurecido NEUTRO de un lado (columna de texto junto a la persona sobre pared clara / ventana) ----------
function lxLado(g, lado = -1, al = 0.28, ancho = 640) { const x0 = lado < 0 ? 0 : 1080, gr = g.createLinearGradient(x0, 0, x0 - lado * ancho, 0); gr.addColorStop(0, `rgba(0,0,0,${al})`); gr.addColorStop(0.55, `rgba(0,0,0,${al * 0.45})`); gr.addColorStop(1, "rgba(0,0,0,0)");
  g.save(); g.fillStyle = gr; g.fillRect(lado < 0 ? 0 : 1080 - ancho, 0, ancho, 1920); g.restore(); }

// ---------- TARJETA DE PRODUCTO tipo «la Dra» (Juan 1-dic: «herrajes y dijes puedes hacerlo mucho mejor… mejores gráficos… 3D»; refs: tarjeta blanca con la foto, el nombre y la tienda) ----------
// Entra girando en 3D desde la derecha, da la VUELTA a la cara siguiente en cada t de «vueltas», recibe un SELLO dorado y sale girando. Nunca precios inventados.
// o = {x, y (centro), w, h, caras: [{im, titulo, sub}], vueltas: [t…], t0, t1, sello: {t, txt}, logo, tienda}
function lxProducto(g, t, o) { const n = (t - o.t0) * 30, m = (t - o.t1) * 30; if (n < 0 || m > 10) return;
  const w = o.w ?? 400, h = o.h ?? 520, r = 30, V = o.vueltas || [];
  let k = 0, fl = 1; for (let i = 0; i < V.length; i++) if (t >= V[i]) { k = i + 1; fl = cl((t - V[i]) * 30 / 10); }
  const ent = n < 13 ? 1 - _lxEX(n / 12) : 0, sal = m > 0 ? _lxEI(m / 9) : 0;
  let ang = 72 * ent - 80 * sal, cara = o.caras[Math.min(k, o.caras.length - 1)];
  if (fl < 1) { const a = fl * 180; ang += a < 90 ? a : a - 180; if (a < 90) cara = o.caras[k - 1]; }
  const c = Math.cos(ang * Math.PI / 180), dx = 140 * ent + 260 * sal;
  const [cv, x] = _glTmp("lxProd", w + 80, h + 80); x.clearRect(0, 0, cv.width, cv.height); const X0 = 40, Y0 = 40;
  x.save(); x.shadowColor = "rgba(0,0,0,.30)"; x.shadowBlur = 36; x.shadowOffsetY = 14; x.fillStyle = "#FFFFFF"; x.beginPath(); x.roundRect(X0, Y0, w, h, r); x.fill(); x.restore();
  const ih = w - 84, im = cara.im; x.save(); x.beginPath(); x.roundRect(X0 + 18, Y0 + 18, w - 36, ih, 20); x.clip(); x.fillStyle = "#F3EFE8"; x.fillRect(X0 + 18, Y0 + 18, w - 36, ih);
  if (im && im.naturalWidth) { const s = Math.max((w - 36) / im.naturalWidth, ih / im.naturalHeight) * (1.04 + 0.03 * cl(n / 90)); x.drawImage(im, X0 + w / 2 - im.naturalWidth * s / 2, Y0 + 18 + ih / 2 - im.naturalHeight * s / 2, im.naturalWidth * s, im.naturalHeight * s); } x.restore();
  _vvFont(x, "SLB", 44, -0.03); x.fillStyle = "#141416"; x.textAlign = "left"; x.fillText(cara.titulo, X0 + 24, Y0 + 18 + ih + 58);
  if (cara.sub) { _vvFont(x, "SLB", 30, -0.02); const gr = x.createLinearGradient(0, Y0 + ih + 80, 0, Y0 + ih + 104); gr.addColorStop(0, "#E2AE4A"); gr.addColorStop(1, "#A57627"); x.fillStyle = gr; x.fillText(cara.sub, X0 + 24, Y0 + 18 + ih + 98); }
  const L = o.logo; if (L && L.naturalWidth) { const ic = 34, iy = Y0 + h - 50; x.save(); x.beginPath(); x.roundRect(X0 + 24, iy, ic, ic, 9); x.clip(); x.fillStyle = "#0D0D0F"; x.fillRect(X0 + 24, iy, ic, ic); const s = Math.max(ic / L.naturalWidth, ic / L.naturalHeight); x.drawImage(L, X0 + 24 + ic / 2 - L.naturalWidth * s / 2, iy + ic / 2 - L.naturalHeight * s / 2, L.naturalWidth * s, L.naturalHeight * s); x.restore();
    _vvFont(x, "SLM", 28, -0.01); x.fillStyle = "#3A3A3F"; x.fillText(o.tienda || "la joyería", X0 + 24 + ic + 12, iy + 26); }
  g.save(); g.globalAlpha = cl(n / 4) * (1 - cl((m - 5) / 5)); g.translate(o.x + dx, o.y); g.scale(Math.max(0.02, Math.abs(c)), 1 - 0.05 * (1 - Math.abs(c))); g.drawImage(cv, -(w + 80) / 2, -(h + 80) / 2);
  if (Math.abs(c) < 0.999) { g.fillStyle = `rgba(0,0,0,${(0.35 * (1 - Math.abs(c))).toFixed(3)})`; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, r); g.fill(); } g.restore();
  if (o.sello && t >= o.sello.t && m < 6) { const q = cl((t - o.sello.t) * 30 / 7), s = lerp(1.9, 1, _lxEX(q)), R = 92, cx = o.x + dx + w / 2 - 34, cy = o.y - h / 2 + 30;   // SELLO dorado que cae y se estampa
    g.save(); g.globalAlpha = cl(q * 2.5) * (1 - cl(m / 6)); g.translate(cx, cy); g.rotate((-14 + 10 * (1 - _lxEX(q))) * Math.PI / 180); g.scale(s, s);
    g.shadowColor = "rgba(40,25,5,.45)"; g.shadowBlur = 18; g.shadowOffsetY = 6; const gr = g.createLinearGradient(0, -R, 0, R); ORO_LUZ.forEach(([p, c2]) => gr.addColorStop(p, c2)); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, R, 0, 2 * Math.PI); g.fill(); g.shadowColor = "transparent";
    g.strokeStyle = "rgba(110,77,22,.65)"; g.lineWidth = 2.5; g.beginPath(); g.arc(0, 0, R - 10, 0, 2 * Math.PI); g.stroke();
    _vvFont(g, "SLB", 25, 0.06); g.fillStyle = "#4A3510"; g.textAlign = "center"; g.fillText((o.sello.txt || "EXCLUSIVO").toUpperCase(), 0, 9); _vvFont(g, "SLB", 22, 0); g.fillText("✦", 0, -22); g.fillText("✦", 0, 42); g.restore(); } }

// ---------- ícono de BOLSA de compras (línea blanca, como la canasta de la Dra) ----------
function lxBolsa(g, t, o) { const n = (t - o.t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1; if (n < 0 || m > 8) return; const s = (o.s ?? 70) * lerp(0.4, 1, _lxEX(cl(n / 8))), al = cl(n / 4) * (m > 0 ? 1 - cl(m / 8) : 1);
  g.save(); g.globalAlpha = al; g.translate(o.x, o.y - (m > 0 ? 40 * _lxEI(m / 8) : 0)); g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 10; g.shadowOffsetY = 3; g.strokeStyle = "#FFFFFF"; g.lineWidth = s * 0.085; g.lineJoin = "round"; g.lineCap = "round";
  g.beginPath(); g.moveTo(-s * 0.42, -s * 0.18); g.lineTo(s * 0.42, -s * 0.18); g.lineTo(s * 0.34, s * 0.42); g.lineTo(-s * 0.34, s * 0.42); g.closePath(); g.stroke();
  g.beginPath(); g.arc(0, -s * 0.18, s * 0.2, Math.PI, 2 * Math.PI); g.stroke(); g.restore(); }


// ---------- OBJETO 3D (PNG sin fondo de Higgsfield): entra girando en Y desde chico, flota, sombra suave, sale girando ----------
// o = {im, x, y (centro), s (ancho px), t0, t1, ent: "gira"|"cae"|"lado", lado, rot, parte: {t, dist} (se PARTE en dos por la mitad: corazón roto)}
function lxObjeto(g, t, o) { const im = o.im, n = (t - o.t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1; if (!im || !im.naturalWidth || n < 0 || m > 10) return;
  const e = n < 16 ? _lxEX(n / 15) : 1, sal = m > 0 ? _lxEI(m / 9) : 0, w = o.s ?? 420, h = w * im.naturalHeight / im.naturalWidth, flo = Math.sin(n / 30 * 2.2) * w * 0.02;
  let x = o.x, y = o.y + flo, sc = lerp(0.25, 1, e) * (1 + 0.012 * Math.sin(n / 30 * 3)), rotY = 0, rot = (o.rot || 0) + 4 * Math.sin(n / 30 * 1.6);
  if ((o.ent || "gira") === "gira") rotY = 260 * (1 - e); else if (o.ent === "cae") y -= 900 * (1 - e); else if (o.ent === "lado") x += (o.lado ?? 1) * 900 * (1 - e);
  rotY += 160 * sal; sc *= 1 - 0.5 * sal; const al = cl(n / 4) * (1 - cl((m - 4) / 5)), cY = Math.cos(rotY * Math.PI / 180);
  g.save(); g.globalAlpha = al * 0.35; g.fillStyle = "rgba(0,0,0,1)"; g.filter = `blur(${(w * 0.06).toFixed(0)}px)`; g.beginPath(); g.ellipse(x, o.y + h * 0.5 * sc + w * 0.06, w * 0.32 * sc * Math.abs(cY), w * 0.05 * sc, 0, 0, 2 * Math.PI); g.fill(); g.restore();
  const dibuja = (sx0, sw, dx, extraRot) => { g.save(); g.globalAlpha = al; g.translate(x + dx, y); g.rotate((rot + extraRot) * Math.PI / 180); g.scale(sc * Math.max(0.02, Math.abs(cY)), sc);
    g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = w * 0.08; g.shadowOffsetY = w * 0.04; const iw = im.naturalWidth, ih = im.naturalHeight;
    g.drawImage(im, sx0 * iw, 0, sw * iw, ih, -w / 2 + sx0 * w, -h / 2, sw * w, h); g.restore(); };
  if (o.parte && t >= o.parte.t) { const q = _lxEX(cl((t - o.parte.t) * 30 / 10)), d = (o.parte.dist ?? 0.22) * w * q;   // se PARTE: cada mitad para su lado, girando y cayendo un poco
    dibuja(0, 0.5, -d, -14 * q); dibuja(0.5, 0.5, d, 14 * q); }
  else dibuja(0, 1, 0, 0); }


// ===== Piezas de la agencia de detectives (1-dic noche): buscador · mapa genérico con pin · radar · sello de goma =====
// BUSCADOR tipo iPhone/Google: barra blanca con lupa donde la pregunta se ESCRIBE letra a letra (con cursor). o = {x, y (centro), w, txt, fs, t0, t1, paso}
function lxBuscador(g, t, o) { const n = (t - o.t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1; if (n < 0 || m > 9) return;
  const w = o.w ?? 960, h = o.h ?? 132, e = n < 13 ? _lxEX(n / 12) : 1, sal = m > 0 ? _lxEI(m / 8) : 0, x = o.x - w / 2, y = o.y - h / 2 - 90 * (1 - e) - 120 * sal, al = cl(n / 4) * (1 - sal);
  g.save(); g.globalAlpha = al; g.shadowColor = "rgba(0,0,0,.30)"; g.shadowBlur = 40; g.shadowOffsetY = 14; g.fillStyle = "#FFFFFF"; g.beginPath(); g.roundRect(x, y, w, h, h / 2); g.fill(); g.shadowColor = "transparent";
  const r = h * 0.2, cx = x + h * 0.5, cy = y + h * 0.47; g.strokeStyle = "#E3192F"; g.lineWidth = h * 0.065; g.lineCap = "round"; g.beginPath(); g.arc(cx - r * 0.2, cy - r * 0.2, r, 0, 2 * Math.PI); g.stroke(); g.beginPath(); g.moveTo(cx + r * 0.5, cy + r * 0.5); g.lineTo(cx + r * 1.15, cy + r * 1.15); g.stroke(); g.restore();
  lxTexto(g, t, {txt: o.txt, fam: o.fam || "SLB", fs: o.fs ?? 46, estilo: "tinta", x: x + h * 0.95, y: y + h * 0.5 + (o.fs ?? 46) * 0.35, alin: "left", t0: o.t0 + 0.25, ent: "teclea", paso: o.paso ?? 1.1, cursor: true, t1: o.t1, sal: "abre", deriva: [0, 0]}); }

// MAPA genérico en tarjeta de iPhone con un PIN rojo que cae y late (sin datos reales). o = {x, y (centro), w, h, t0, t1, titulo}
function lxMapa(g, t, o) { const n = (t - o.t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1; if (n < 0 || m > 10) return;
  const w = o.w ?? 440, h = o.h ?? 560, e = n < 13 ? _lxEX(n / 12) : 1, sal = m > 0 ? _lxEI(m / 9) : 0, x = o.x - w / 2 + 220 * (1 - e) + 300 * sal, y = o.y - h / 2, al = cl(n / 4) * (1 - sal);
  g.save(); g.globalAlpha = al; g.translate(o.x, o.y); g.rotate((6 * (1 - e) - 2) * Math.PI / 180); g.translate(-o.x, -o.y);
  g.shadowColor = "rgba(0,0,0,.32)"; g.shadowBlur = 40; g.shadowOffsetY = 16; g.fillStyle = "#FFFFFF"; g.beginPath(); g.roundRect(x, y, w, h, 34); g.fill(); g.shadowColor = "transparent";
  const mx = x + 16, my = y + 16, mw = w - 32, mh = h - 120; g.save(); g.beginPath(); g.roundRect(mx, my, mw, mh, 22); g.clip(); g.fillStyle = "#EEF0F3"; g.fillRect(mx, my, mw, mh);
  g.fillStyle = "#D7EBD3"; g.beginPath(); g.ellipse(mx + mw * 0.25, my + mh * 0.7, mw * 0.2, mh * 0.12, 0.3, 0, 2 * Math.PI); g.fill();
  g.strokeStyle = "#FFFFFF"; g.lineCap = "round"; for (const [a1, b1, a2, b2, lw] of [[0, 0.3, 1, 0.42, 14], [0.2, 0, 0.35, 1, 12], [0, 0.75, 1, 0.62, 10], [0.7, 0, 0.62, 1, 12], [0.45, 0.42, 1, 0.95, 8]]) { g.lineWidth = lw; g.beginPath(); g.moveTo(mx + mw * a1, my + mh * b1); g.lineTo(mx + mw * a2, my + mh * b2); g.stroke(); }
  g.strokeStyle = "#B9D4F0"; g.lineWidth = 10; g.beginPath(); g.moveTo(mx, my + mh * 0.12); g.quadraticCurveTo(mx + mw * 0.5, my + mh * 0.22, mx + mw, my + mh * 0.05); g.stroke();
  const px = mx + mw * 0.56, py = my + mh * 0.52, nd = n - 8, dq = nd > 0 ? _lxEX(cl(nd / 10)) : 0, pr = (nd % 30) / 30;
  if (nd > 0) { g.globalAlpha = al * (1 - pr) * 0.6; g.strokeStyle = "#E3192F"; g.lineWidth = 4; g.beginPath(); g.ellipse(px, py, 20 + 70 * pr, (20 + 70 * pr) * 0.45, 0, 0, 2 * Math.PI); g.stroke(); g.globalAlpha = al;
    const yy = py - 260 * (1 - dq); g.fillStyle = "#E3192F"; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 12; g.shadowOffsetY = 6; g.beginPath(); g.arc(px, yy - 46, 30, Math.PI, 0); g.lineTo(px, yy); g.closePath(); g.fill(); g.shadowColor = "transparent"; g.fillStyle = "#FFFFFF"; g.beginPath(); g.arc(px, yy - 48, 11, 0, 2 * Math.PI); g.fill(); }
  g.restore(); _vvFont(g, "SLB", 38, -0.03); g.fillStyle = "#141416"; g.textAlign = "left"; g.fillText(o.titulo || "¿Dónde está?", x + 26, y + h - 58); _vvFont(g, "SLM", 26, -0.01); g.fillStyle = "#8E8E93"; g.fillText(o.sub || "Ubicación", x + 26, y + h - 24);
  g.restore(); }

// RADAR genérico (anillos carmesí + barrido + puntos), detrás de él. o = {x, y, r, t0, t1}
function lxRadar(g, t, o) { const n = (t - o.t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1; if (n < 0 || m > 10) return; const R = (o.r ?? 380) * _lxEX(cl(n / 14)), al = cl(n / 5) * (1 - cl(m / 10));
  g.save(); g.globalAlpha = al; g.translate(o.x, o.y); for (let k = 1; k <= 4; k++) { g.strokeStyle = `rgba(181,23,75,${0.55 - k * 0.09})`; g.lineWidth = 3; g.beginPath(); g.arc(0, 0, R * k / 4, 0, 2 * Math.PI); g.stroke(); }
  g.strokeStyle = "rgba(181,23,75,.35)"; g.beginPath(); g.moveTo(-R, 0); g.lineTo(R, 0); g.moveTo(0, -R); g.lineTo(0, R); g.stroke();
  const a = n / 30 * 2.4; const gr = g.createConicGradient ? g.createConicGradient(a - 0.9, 0, 0) : null; if (gr) { gr.addColorStop(0, "rgba(227,25,47,0)"); gr.addColorStop(0.14, "rgba(227,25,47,.45)"); gr.addColorStop(0.15, "rgba(227,25,47,0)"); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, R, 0, 2 * Math.PI); g.fill(); }
  for (const [ang, rr, k] of [[0.8, 0.55, 0], [2.6, 0.78, 1], [4.4, 0.35, 2]]) { const d = ((a - ang) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI), b = d < 1.4 ? 1 - d / 1.4 : 0; g.fillStyle = `rgba(255,255,255,${(0.25 + 0.75 * b).toFixed(2)})`; g.shadowColor = "#E3192F"; g.shadowBlur = 16 * b; g.beginPath(); g.arc(Math.cos(ang) * R * rr, Math.sin(ang) * R * rr, 9 + 5 * b, 0, 2 * Math.PI); g.fill(); }
  g.restore(); }

// SELLO de goma rojo que se ESTAMPA (CERTIFICADOS / CONFIDENCIAL). o = {x, y, txt, fs, rot, t0, t1}
function lxSello(g, t, o) { const n = (t - o.t0) * 30, m = o.t1 != null ? (t - o.t1) * 30 : -1; if (n < 0 || m > 8) return; const q = _lxEX(cl(n / 6)), s = lerp(2.2, 1, q) * (n > 6 && n < 10 ? 1 - 0.03 * Math.sin((n - 6) / 4 * Math.PI) : 1), al = cl(n * 0.5) * (1 - cl(m / 8)), fs = o.fs ?? 64;
  g.save(); g.globalAlpha = al * 0.92; g.translate(o.x, o.y); g.rotate((o.rot ?? -10) * Math.PI / 180); g.scale(s, s); _vvFont(g, "SLB", fs, 0.08); const tw = g.measureText(o.txt).width, w = tw + fs * 1.0, h = fs * 1.55;
  g.strokeStyle = o.col || "#E3192F"; g.lineWidth = fs * 0.09; g.beginPath(); g.roundRect(-w / 2, -h / 2, w, h, fs * 0.18); g.stroke(); g.lineWidth = fs * 0.035; g.beginPath(); g.roundRect(-w / 2 + fs * 0.14, -h / 2 + fs * 0.14, w - fs * 0.28, h - fs * 0.28, fs * 0.12); g.stroke();
  g.fillStyle = o.col || "#E3192F"; g.textAlign = "center"; g.fillText(o.txt, 0, fs * 0.36);
  g.globalCompositeOperation = "destination-out"; for (let k = 0; k < 70; k++) { const rx = (R(k * 3.1 + 7) - 0.5) * w, ry = (R(k * 5.7 + 1) - 0.5) * h; g.globalAlpha = 0.5; g.beginPath(); g.arc(rx, ry, 1 + 3 * R(k * 9.3), 0, 2 * Math.PI); g.fill(); }   // textura de tinta de sello
  g.restore(); }

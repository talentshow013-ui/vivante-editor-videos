// ===== MOTOR DE ANIMACIONES DE TEXTO · estudio visual del 28-nov =====
// Base: 7 analistas, 40 refs (30 inmobiliarios + 10 de las 140) y ~460 lupas a 30 cps.
//   Fuente: ~/EditorVideosPro/cache/estudio_subtitulos/analisis/grupo_A–G/_RESUMEN.md.
// Juan: «es visual: algunas son brillantes, salen de abajo hacia arriba, hacen el zoom, van de un lado al otro, saltan… eso quiero».
// Uso: animaTexto(g, t, {txt, x, y, fs, fam, col, alin, t0, t1, entrada, vida, salida, acabado, ...})
//   Es una función pura de t sobre 1080×1920. (x, y) es la línea base del texto.
// Leyes que salen de las refs (por eso los valores por defecto son estos):
//  1. El lujo NO rebota. Las palabras enteras frenan (expo-out medido: factor 0,6–0,84 por cuadro). Solo SALTAN las letras sueltas.
//  2. Toda entrada trae un desenfoque que se limpia. El cuadro 0 es una mancha, no la letra.
//  3. Primero la forma y después el color: el «tono» y el brillo llegan 4–12 cuadros después del movimiento.
//  4. Una sola dirección: la vida deriva hacia donde entró y la salida sigue de largo, más corta (ease-in).
//  5. Lo grande va detrás de la persona: quien llama dibuja la persona encima con _encima113.
//  6. Las piezas ya puestas reaccionan cuando entra una nueva: o.pops = [t de las nuevas] y dan un pop de 1,06.
// Unidades:
//  - entradas, vidas y salidas de BLOQUE: x/y en px, desenfoque en px, rotación en grados;
//  - las de LETRA: x/y en em (fracción del cuerpo).

const _kf = (a, n) => { if (n <= 0) return a[0]; if (n >= a.length - 1) return a[a.length - 1]; const i = Math.floor(n), p = n - i; return a[i] + (a[i + 1] - a[i]) * p; };
const _fr = (k, n, d) => { const v = Math.pow(k, Math.max(0, n)); if (!d) return v; const e = Math.pow(k, d); return Math.max(0, (v - e) / (1 - e)); };   // frenada geométrica (expo-out por cuadro, medida en las refs); con d llega EXACTO a 0 en el cuadro d
const _GLIFOS = "ABCDEFGHJKLMNPQRSTUVWXYZ0123456789#$%&@";

// ---------- ENTRADAS de bloque ----------
// Cada una tiene: dur (en cuadros) · dir (hacia dónde viaja: la vida y la salida lo heredan) · f(n) → estado parcial.
const ANI_E = {
  // Sube desde detrás de la cabeza (DfPek @30,53 · Dfzl @22,67): y +11,6 % → 0 (×0,75/c), opacidad en 3 c, desenfoque 12 → 0
  sube:        {dur: 12, dir: [0, -1], f: n => ({y: 1920 * 0.116 * _fr(0.75, n, 12), al: cl(n / 3), bl: 12 * _fr(0.7, n, 12)})},
  // Golpe desde la cámara (DeSBB @2,80): escala 1,6 → 1,25 → 1,08 → 1,02 → 1; el cuadro 0 sale roto en franjas
  golpe:       {dur: 5, dir: [0, 0], f: n => { const s = _kf([1.6, 1.25, 1.08, 1.02, 1], n); return {sx: s, sy: s, al: lerp(0.45, 1, cl(n / 3)), bl: 10 * cl(1 - n / 4), franjas: n < 1 ? 1 : 0}; }},
  // Cae del tamaño del cuadro (DgK9 @0,07): escala 2,3 → 1 en 15 c (50 % en 4 c), opacidad 0,25 → 1, desenfoque 12 → 0 en 8 c
  cae:         {dur: 15, dir: [0, 0], f: n => { const s = lerp(1, 2.3, _fr(0.84, n, 15)); return {sx: s, sy: s, al: lerp(0.25, 1, cl(n / 8)), bl: 12 * cl(1 - n / 8)}; }},
  // Barrido con estela (DgNK @0,00): x −35/−12/−3/0 % y desenfoque de lado 90/45/12/0 en 4 c
  barrido:     {dur: 4, dir: [1, 0], f: n => { const s = _kf([1.15, 1.08, 1.02, 1], n); return {x: 1080 * _kf([-0.35, -0.12, -0.03, 0], n), bx: _kf([90, 45, 12, 0], n), sx: s, sy: s, al: cl(0.55 + n / 2)}; }},
  // Tren con frenada (DgP3 @0,00): entra de lado Y sube un 9 %, factor 0,78/c, y nunca para (vida «deriva»)
  tren:        {dur: 12, dir: [1, -0.25], f: n => ({x: -1080 * 0.4 * _fr(0.78, n, 12), y: 1920 * 0.09 * _fr(0.78, n, 12), bx: 150 * _fr(0.68, n, 12), al: cl(0.35 + n / 3)})},
  // Puerta giratoria (DfIP1 @0,10): giro 3D en Y con la bisagra a la izquierda, 72 → 0° en 5 c, más rotación en Z de −10° → 0
  puerta:      {dur: 6, dir: [1, 0], bis: 0, f: n => ({ry: _kf([72, 50, 23, 7, 0], n), rot: _kf([-10, -6, -3, -1, 0], n), bx: _kf([25, 14, 6, 2, 0], n), al: cl(0.3 + n / 2.5)})},
  // Volteo 3D desde detrás de la cabeza (DdZw @5,13): rotación en X 80 → 0° en 12 c, y +11 %, con 2 copias de estela
  volteo:      {dur: 12, dir: [0, -1], eco: true, f: n => { const r = _fr(0.72, n, 12); return {rx: 80 * r, y: 1920 * 0.11 * r, bl: 15 * r, al: lerp(0.2, 1, cl(n / 4))}; }},
  // Enfoque de lente (1086… @17,40): desenfoque 12 → 0 y escala 1,20 → 1,02 en 8 c; luego vida «achica» (1,02 → 0,95)
  enfoque:     {dur: 8, dir: [0, 0], f: n => { const s = lerp(1.2, 1.02, eo(n / 8)); return {bl: _kf([12, 11, 10, 8, 6, 3, 1, 0], n), sx: s, sy: s, al: lerp(0.55, 1, cl(n / 8))}; }},
  // Se entinta y sube (DfpCSOvC83M @4,03): sube 1,5 % en 4 c y el color llega en 9 c, DESPUÉS de la forma
  entinta:     {dur: 9, dir: [0, -1], f: n => ({y: 1920 * 0.015 * (1 - eo(n / 4)), tono: eo(n / 9), bl: 2 * cl(1 - n / 3), al: cl(0.6 + n / 3)})},
  // Nace dentro del destello (DdHg @0,93): la toma se quema a blanco y la palabra ya está cuando baja
  destello:    {dur: 5, dir: [0, 0], f: n => { const s = lerp(1.04, 1, eo(n / 4)); return {flash: _kf([0.95, 0.65, 0.3, 0.08, 0], n), sx: s, sy: s}; }},
  // Cifra desde la cámara (DdHg @3,17): de escala 6 a 1,6 acelerando (ease-in), corte en seco a 1 en el cuadro 13 con destello
  desdeCamara: {dur: 17, dir: [0, 0], f: n => { const v = n < 13; const s = v ? lerp(6, 1.6, Math.pow(n / 12, 1.6)) : 1; return {sx: s, sy: s, al: v ? lerp(0.3, 0.9, n / 13) : 1, bl: v ? lerp(10, 2, n / 13) : 0, flash: v ? 0 : _kf([0.85, 0.4, 0.12, 0], n - 13)}; }},
  // Estrobo que prende (Dc_Eq @0,03): se prende y se apaga cada cuadro durante 6 c
  estrobo:     {dur: 7, dir: [0, 0], f: n => ({al: [0.35, 0, 0.7, 0, 1, 0, 1][Math.min(6, Math.floor(n))], bl: 4 * cl(1 - n / 6)})},
  // Neón que parpadea (DeZO @1,37 · 8718 @20,10), con resplandor del mismo color
  neon:        {dur: 8, dir: [0, 0], f: n => ({al: [0.3, 1, 0.35, 1, 0.4, 1, 0.45, 1][Math.min(7, Math.floor(n))], glow: 1})},
  // Revelado por línea de luz (DaLd @0,13): una raya del 6 % se abre desde el centro hasta el ancho total en 5 c, con el glow apagándose
  lineaLuz:    {dur: 9, dir: [0, -1], f: n => ({revela: {modo: "centro", q: _kf([0.06, 0.2, 0.38, 0.56, 0.78, 1], n)}, raya: cl(1 - n / 9), glow: cl(1 - n / 7), y: 1920 * 0.034 * _fr(0.6, n, 9)})},
  // Revelado de arriba abajo (DdWc @3,50): máscara de degradado que baja en 5 c
  revelaArriba:{dur: 6, dir: [0, 1], f: n => ({revela: {modo: "arriba", q: eo(n / 5)}, al: lerp(0.25, 1, cl(n / 5)), bl: 3 * cl(1 - n / 5)})},
  // Tracking que se cierra (8718 @6,47): espaciado de 1 em → 0 en 9 c, con escala 1,04 → 1
  cierra:      {dur: 10, dir: [0, 0], f: n => { const s = lerp(1.04, 1, eo(n / 9)); return {tr: _kf([1, 0.8, 0.6, 0.45, 0.3, 0.2, 0.1, 0.03, 0], n), sx: s, sy: s, al: cl(0.3 + n / 4), bl: 4 * cl(1 - n / 5)}; }},
  // Corte seco: el subtítulo de la casa (las refs lo usan en el 95 % del texto chico)
  seco:        {dur: 0, dir: [0, 0], f: () => ({})},
};

// ---------- ENTRADAS por LETRA ----------
// letras: {paso (cuadros entre letras), orden: "lineal" | "azar" | "inverso"}. f(n) es el estado de UNA letra; x/y van en em.
const ANI_L = {
  // Letra por letra con salto (Dfmt @19,67): 1 letra cada 2 c, escala vertical 1,30 → 0,75 → 1,0 (ancla en la base). LO que «salta».
  salto:      {paso: 2, dur: 4, dir: [0, 0], f: n => ({sy: _kf([1.3, 0.75, 1.0], n), sx: _kf([0.85, 1.1, 1], n), y: -_kf([0.2, 0, 0], n), al: cl(n + 0.7)})},
  // Letra a letra con estela (Df-5 @0,33): opacidad .35/.75/1, desenfoque de lado 25/10/0, x +0,35 em → 0, 2,5 c entre letras
  estela:     {paso: 2.5, dur: 3, dir: [1, 0], f: n => { const s = _kf([1.08, 1.03, 1], n); return {al: _kf([0.35, 0.75, 1], n), bx: _kf([25, 10, 0], n), x: _kf([0.35, 0.12, 0], n), sx: s, sy: s}; }},
  // Ensamblado desde abajo (R5 @13,83): cada letra sube 0,3 em con opacidad .4 → 1 y desenfoque 6 → 0 en 3 c, 1,2 c entre letras
  ensambla:   {paso: 1.2, dur: 3, dir: [0, -1], f: n => ({y: _kf([0.3, 0.1, 0], n), al: _kf([0.4, 0.8, 1], n), bl: _kf([6, 2, 0], n)})},
  // Brotan de la línea base (8718 @7,33): escala .25 → .6 → 1 anclada abajo, 1,5 c entre letras
  brota:      {paso: 1.5, dur: 3, dir: [0, 0], f: n => { const s = _kf([0.25, 0.6, 1], n); return {sx: s, sy: s, al: cl(n + 0.5)}; }},
  // Decodificador (Ddew @22,23): letras al azar con parpadeo que se van fijando en desorden durante 15 c
  decodifica: {paso: 15, orden: "azar", antes: true, dur: 1, dir: [0, 0], f: n => n < 0 ? {glifo: true, al: 0.45 + 0.45 * ((Math.floor(-n) % 2) ? 1 : 0.4)} : ({})},
  // Máquina de escribir (Dek2 @13,60): una letra entera por cuadro
  teclea:     {paso: 1, dur: 1, dir: [0, 0], f: () => ({})},
};

// ---------- VIDAS (n = cuadros desde que terminó la entrada) ----------
const ANI_V = {
  quieta:   () => ({}),
  deriva:   (n, E) => ({x: E.dir[0] * 1.6 * n, y: E.dir[1] * 1.5 * n}),          // ≈ 0,15 %/c de lado y 0,08 %/c vertical (DgP3 · Dfzl, rebajado: las palabras de borde a borde se salían): «nunca quieto»
  respira:  n => ({sx: 1 + 0.0004 * n, sy: 1 + 0.0004 * n}),                        // +1,2 %/s
  achica:   n => { const s = lerp(1, 0.93, eo(n / 12)); return {sx: s, sy: s}; },     // después del enfoque de lente (1,02 → 0,95)
  lengueta: n => ({brillo: {p: _kf([0, 0.35, 0.45, 0.4, 0.25, 0.1, 0], n - 12), ancho: 0.16, ang: 12}}),   // DeZO V1: arranca 12 c después, llega a la mitad y se retira
  barre:    n => ({brillo: {p: cl((n - 4) / 10) * 1.3 - 0.15, ancho: 0.15, ang: 20}}),                     // Dc_Eq: franja del 15 %, 10 c, 4 c después de asentarse
  late:     n => ({glow: 0.75 + 0.25 * Math.sin(n / 30 * 2 * Math.PI)}),                                  // R5: resplandor que respira cada ~1 s
};
// Vidas por LETRA
const ANI_VL = {
  bailan: (n, i) => ({sy: 0.86 + 0.26 * R(i * 7.3 + Math.floor(n / 2)), sx: 0.95 + 0.1 * R(i * 13.1 + Math.floor(n / 2) + 3)}),   // Dfmt: cada 2 c, escala vertical 0,82–1,12
  ola:    (n, i) => { const a = n - (1 + 3.5 * i); return {acento: a < 0 ? 0 : a < 2 ? a / 2 : a < 6 ? 1 : a < 8 ? (8 - a) / 2 : 0}; },   // DgNK: cada letra se enciende 4 c, 3,5 c entre letras
};

// ---------- SALIDAS (n = cuadros desde t1) ----------
const ANI_S = {
  corte:      {dur: 0, f: () => ({})},
  desenfoque: {dur: 5, f: n => ({al: 1 - eo(n / 5), bl: 8 * n / 5})},
  sigue:      {dur: 6, f: (n, E) => { const q = Math.pow(n / 6, 2); const [dx, dy] = (E.dir[0] || E.dir[1]) ? E.dir : [0, -1];   // de largo, en la misma dirección (ease-in)
    return {x: dx * 1080 * 0.5 * q, y: dy * 1920 * 0.15 * q, bx: Math.abs(dx) * 70 * q, by: Math.abs(dy) * 40 * q, al: 1 - Math.pow(cl(n / 6), 1.5)}; }},
  sube:       {dur: 6, f: n => ({y: -1920 * 0.1 * Math.pow(n / 6, 1.6), by: lerp(2, 14, n / 6), al: 1 - cl(n / 6)})},        // Dfzl: sigue subiendo
  baja:       {dur: 8, f: n => ({y: 1920 * 0.03 * eio(n / 8), bl: 10 * eio(n / 8), al: 1 - eio(n / 8)})},
  franjas:    {dur: 5, f: n => ({x: 1080 * _kf([0.05, 0.15, 0.3, 0.45, 0.6], n), franjas: cl(0.35 + n / 3), al: 1 - cl((n - 2) / 3)})},   // DgNK: se rompe en franjas y se va
  esquirlas:  {dur: 6, f: n => ({esquirlas: n / 5})},                                                                       // DeSBB: 8 fragmentos que vuelan
  giro:       {dur: 4, f: n => ({ry: 72 * cl(n / 2.5), x: -1080 * 0.1 * cl(n / 2.5), flash: _kf([0, 0.35, 0.18, 0], n), al: 1 - cl((n - 1) / 2.5)})},   // DewT: giro en Y con flash
  eco:        {dur: 4, f: n => ({tr: lerp(0, 0.12, n / 4), ecoX: 0.04 * n / 4, bl: 12 * n / 4, al: _kf([1, 0.45, 0.25, 0.08, 0], n)})},   // Df-5: el espaciado se abre con una copia
  evapora:    {dur: 15, f: n => ({al: 1 - eo(n / 15), bl: 10 * n / 15, y: -1920 * 0.012 * eo(n / 15), sx: 1 + 0.03 * n / 15, sy: 1 + 0.03 * n / 15})},   // V06 (carrusel dental): se evapora hacia arriba en 15 c
  tijera:     {dur: 8, f: (n, E, o) => ({x: (o.lado || 1) * 1080 * 0.025 * (Math.pow(1.35, n) - 1) / 0.35, bx: 9 * n, al: 1 - cl(n / 8)})},    // DgP3: 2 líneas a lados opuestos
};

function _estadoBase() { return {x: 0, y: 0, sx: 1, sy: 1, rot: 0, rx: 0, ry: 0, al: 1, bl: 0, bx: 0, by: 0, tr: 0, tono: 1, glow: 0, flash: 0, franjas: 0, esquirlas: 0, ecoX: 0, raya: 0, brillo: null, revela: null}; }
function _mezclaANI(S, P) {
  if (!P) return S;
  for (const k of ["x", "y", "rot", "rx", "ry", "bl", "bx", "by", "tr", "ecoX"]) if (P[k] !== undefined) S[k] += P[k];
  for (const k of ["sx", "sy", "al"]) if (P[k] !== undefined) S[k] *= P[k];
  for (const k of ["glow", "flash", "franjas", "esquirlas", "raya"]) if (P[k] !== undefined) S[k] = Math.max(S[k], P[k]);
  if (P.tono !== undefined) S.tono = Math.min(S.tono, P.tono);
  if (P.brillo) S.brillo = P.brillo; if (P.revela) S.revela = P.revela;
  return S;
}

// Proyección 3D por tiras (canvas 2D no tiene 3D): giro en Y alrededor de la bisagra (0 = izquierda) o en X alrededor del centro
function _proyecta3D(g, T, X, Y, rx, ry, bis) {
  const w = T.width, h = T.height, d = 1500, N = 40;
  if (Math.abs(ry) > 0.05) { const a = ry * Math.PI / 180, hx = bis * w;
    const P = u => { const Xr = u * w - hx, z = Xr * Math.sin(a), s = d / (d + z); return {x: X + hx + Xr * Math.cos(a) * s, s}; };
    for (let i = 0; i < N; i++) { const A = P(i / N), B = P((i + 1) / N), s = (A.s + B.s) / 2, ww = B.x - A.x;
      if (Math.abs(ww) < 0.05) continue; g.drawImage(T, i * w / N, 0, w / N + 0.6, h, Math.min(A.x, B.x), Y + h / 2 - h * s / 2, Math.abs(ww) + 0.6, h * s); }
    return; }
  const a = rx * Math.PI / 180;
  const P = v => { const Yr = v * h - h / 2, z = -Yr * Math.sin(a), s = d / (d + z); return {y: Y + h / 2 + Yr * Math.cos(a) * s, s}; };
  for (let i = 0; i < N; i++) { const A = P(i / N), B = P((i + 1) / N), s = (A.s + B.s) / 2, hh = B.y - A.y;
    if (Math.abs(hh) < 0.05) continue; g.drawImage(T, 0, i * h / N, w, h / N + 0.6, X + w / 2 - w * s / 2, Math.min(A.y, B.y), w * s, Math.abs(hh) + 0.6); }
}

// Relleno del texto según el acabado: plano · degradado [c1, c2] (h|v) · metal · foto (img/canvas dentro de la letra) · contorno · vidrio (cristalina: refracta lo de atrás)
function _rellenoANI(x, o, cw, ch, by, fs) {
  const A = o.acabado || {}, col = o.col || "#FFFFFF";
  if (A.tipo === "degradado") { const [c1, c2] = A.c; const gr = A.dir === "v" ? x.createLinearGradient(0, by - fs * 0.75, 0, by) : x.createLinearGradient(0, 0, cw, 0); gr.addColorStop(0, c1); gr.addColorStop(1, c2); return gr; }
  if (A.tipo === "metal" && A.stops) { const gr = x.createLinearGradient(0, by - fs * (A.alto ?? 0.78), 0, by + fs * 0.05); A.stops.forEach(([p, c]) => gr.addColorStop(p, c)); return gr; }
  if (A.tipo === "metal") { const [osc, cla] = A.c || ["#8E1030", "#FFC3CF"]; const gr = x.createLinearGradient(0, by - fs * 0.78, 0, by + fs * 0.05); gr.addColorStop(0, cla); gr.addColorStop(0.45, col); gr.addColorStop(0.55, osc); gr.addColorStop(1, col); return gr; }
  return col;
}

// ---------- MOTOR ----------
function _trkANI(o) { return o.track ?? ((typeof window !== "undefined" && window.TRACK !== undefined) ? window.TRACK : -0.01); }   // 30-nov (Juan: «quítale un espacio entre letras… se sigue viendo»): el −1 era −1 % del cuerpo = invisible; cada proyecto fija window.TRACK
function animaTexto(g, t, o) {
  const E = ANI_E[o.entrada] || ANI_L[o.entrada] || ANI_E.enfoque, porLetra = !!ANI_L[o.entrada];
  const V = ANI_V[o.vida ?? "deriva"] || null, VL = ANI_VL[o.vida] || null, Sx = ANI_S[o.salida || "desenfoque"];
  const Ed = o.dir ? {...E, dir: o.dir} : E;                          // el BLOQUE deriva y sale junto: las chicas heredan la dirección de su clave (o.dir)
  const t0 = o.t0 || 0, t1 = o.t1 ?? Infinity, f = (t - t0) * 30, fsal = (t - t1) * 30;
  if (f < 0 || (fsal >= 0 && fsal >= (Sx.dur || 0))) return;
  let fs = o.fs || 160; const fam = o.fam || "SLB", col = o.col || "#FFFFFF", alinK = o.alin === "left" ? 0 : o.alin === "right" ? 1 : 0.5;
  let txt = o.txt || "";
  if (o.contar) { const C = o.contar, q = eo(cl(f / (C.dur || 40))); txt = (C.fmt || (v => String(Math.round(v))))(lerp(C.de || 0, C.a, q)); }
  { const [, m] = _cv113("ani_m", 8, 8), lw0 = o.peso === "heavy" ? 0.035 * fs : 0; m.font = `${o.wght ? o.wght + " " : ""}${fs}px ${fam}`; m.letterSpacing = `${(_trkANI(o) * fs + lw0 * 0.8).toFixed(2)}px`; m.wordSpacing = `${(-_trkANI(o) * fs + 0.2 * lw0).toFixed(2)}px`;   // ajuste: de borde a borde, nunca afuera
    const w0 = m.measureText(o.contar ? String(o.contar.a) : txt).width + lw0, am = o.anchoMax || 1000; if (w0 > am) fs = Math.floor(fs * am / w0); }
  const pesado = o.peso === "heavy", lw = pesado ? 0.035 * fs : 0;
  const letras = [...txt], nL = letras.length;
  // orden de las letras (lineal, inverso o azar estable)
  const ord = letras.map((_, i) => i);
  if (porLetra && E.orden === "azar") ord.sort((a, b) => R(a * 3.7 + nL) - R(b * 3.7 + nL));
  if (porLetra && E.orden === "inverso") ord.reverse();
  const rango = new Array(nL); ord.forEach((li, k) => { rango[li] = k; });
  const pasoL = porLetra ? (E.orden === "azar" ? E.paso / Math.max(1, nL) : E.paso) : 0;
  const durE = porLetra ? E.dur + pasoL * (nL - 1) : E.dur;
  // estado del BLOQUE en el cuadro n (las copias de estela del volteo piden cuadros anteriores)
  const estado = n => {
    const S = _estadoBase();
    if (!porLetra) _mezclaANI(S, E.f(Math.min(n, E.dur)));
    const nv = n - durE; if (V && nv > 0) _mezclaANI(S, V(nv, Ed));
    if (fsal >= 0) _mezclaANI(S, Sx.f(fsal, Ed, o));
    for (const tp of (o.pops || [])) { const m = (t - tp) * 30; if (m >= 0 && m < 4) { const b = 1 + 0.06 * Math.sin(Math.PI * m / 4); S.sx *= b; S.sy *= b; } }   // reacción a la pieza nueva
    return S;
  };
  const S = estado(f);
  // --- lámina del texto ---
  const [T0, x0] = _cv113("ani_m", 8, 8); x0.font = `${o.wght ? o.wght + " " : ""}${fs}px ${fam}`;
  const trk = (_trkANI(o) + S.tr) * fs + lw * 0.8, wsp = `${(-_trkANI(o) * fs + 0.2 * lw).toFixed(2)}px`; x0.letterSpacing = `${trk.toFixed(2)}px`; x0.wordSpacing = wsp;   // Juan: el −1 es SOLO entre letras; el espacio entre palabras queda normal
  const W = x0.measureText(txt).width + lw, P = Math.ceil(fs * 0.55), cw = Math.ceil(W + 2 * P), ch = Math.ceil(fs * 1.25 + 2 * P), by = P + fs * 0.95;
  const [T, x] = _cv113("ani_t", cw, ch); x.font = `${o.wght ? o.wght + " " : ""}${fs}px ${fam}`; x.letterSpacing = `${trk.toFixed(2)}px`; x.wordSpacing = wsp; x.textBaseline = "alphabetic"; x.textAlign = "left";
  const fill = _rellenoANI(x, o, cw, ch, by, fs), contorno = (o.acabado || {}).tipo === "contorno";
  x.fillStyle = fill; x.strokeStyle = contorno ? col : fill; x.lineJoin = "miter"; x.miterLimit = 3;
  const pinta = (s, px, py) => { if (contorno) { x.lineWidth = Math.max(1.5, fs * 0.012); x.strokeText(s, px, py); return; } x.fillText(s, px, py); if (lw) { x.lineWidth = lw; x.strokeText(s, px, py); } };
  if (!porLetra && !VL) pinta(txt, P, by);
  else {
    const pre = i => x.measureText(letras.slice(0, i).join("")).width;
    for (let i = 0; i < nL; i++) {
      let L = {x: 0, y: 0, sx: 1, sy: 1, al: 1, bl: 0, bx: 0, glifo: false, acento: 0};
      if (porLetra) { const ni = f - rango[i] * pasoL; if (ni < 0 && !E.antes) continue; Object.assign(L, E.f(Math.min(ni, E.dur))); }
      if (VL && f > durE) Object.assign(L, VL(f - durE, i), {});
      const ch_ = L.glifo ? _GLIFOS[Math.floor(R(i * 9.1 + Math.floor(f)) * _GLIFOS.length)] : letras[i];
      const xi = P + pre(i), wi = x.measureText(letras[i]).width;
      x.save(); x.globalAlpha = cl(L.al); if (L.bl > 0.3) x.filter = `blur(${L.bl.toFixed(1)}px)`;
      x.translate(xi + wi / 2 + L.x * fs, by + L.y * fs); x.scale(L.sx, L.sy); x.translate(-wi / 2, 0);
      const nC = L.bx > 2 ? 6 : 1;
      for (let k = 0; k < nC; k++) { if (nC > 1) x.globalAlpha = cl(L.al) * 2 / nC; pinta(ch_, nC > 1 ? (k / (nC - 1) - 0.5) * L.bx : 0, 0); }
      if (L.acento > 0 && o.acento) { x.globalAlpha = cl(L.al) * L.acento; x.fillStyle = o.acento; x.strokeStyle = o.acento; pinta(ch_, 0, 0); x.fillStyle = fill; x.strokeStyle = contorno ? col : fill; }
      x.restore();
    }
  }
  if (o.acabado && o.acabado.tipo === "vidrio") {                      // LETRA CRISTALINA (VIDEO 12 v2 «me gusta mucho más el estilo liquid… transparente tipo iPhone»)
    const A = o.acabado, Xs = o.x - alinK * W - P, Ys = o.y - by;           // dónde cae la lámina en pantalla (para refractar lo que hay detrás)
    let F = A.fondo; if (!F || F === "auto") { const [Fc, fx] = _cv113("ani_vfondo"); fx.drawImage(g.canvas, 0, 0); F = Fc; }
    const [Mk, mk] = _cv113("ani_vm", cw, ch); mk.drawImage(T, 0, 0); mk.globalCompositeOperation = "source-in"; mk.fillStyle = "#fff"; mk.fillRect(0, 0, cw, ch);
    const capa = (k, fn) => { const [L, lx] = _cv113(k, cw, ch); fn(lx); return L; };
    const recorte = (lx, c, dx = 0, dy = 0) => { lx.drawImage(Mk, 0, 0); if (dx || dy) { lx.globalCompositeOperation = "destination-out"; lx.drawImage(Mk, dx, dy); } lx.globalCompositeOperation = "source-in"; lx.fillStyle = c; lx.fillRect(0, 0, cw, ch); lx.globalCompositeOperation = "source-over"; };
    x.save(); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.filter = "none"; x.globalCompositeOperation = "source-over"; x.clearRect(0, 0, cw, ch);
    x.save(); x.filter = `blur(${(fs * 0.09).toFixed(1)}px)`; x.globalAlpha = 0.5; x.drawImage(capa("ani_vs", lx => recorte(lx, "rgba(0,0,0,.6)")), 0, fs * 0.07); x.restore();   // flota delante del fondo
    x.drawImage(capa("ani_vr", lx => { lx.save(); lx.filter = `blur(${A.blurR ?? 1.5}px) brightness(${A.brR ?? 1.12}) contrast(1.05) grayscale(${A.bn ? 1 : 0})`;   // refracción: lo de atrás, aumentado y corrido
      lx.translate(cw / 2, ch / 2); lx.scale(1.06, 1.06); lx.translate(-cw / 2, -ch / 2 - fs * 0.04); lx.drawImage(F, -Xs, -Ys, 1080, 1920); lx.restore();
      lx.globalCompositeOperation = "destination-in"; lx.drawImage(Mk, 0, 0); }), 0, 0);
    x.drawImage(capa("ani_vf", lx => recorte(lx, `rgba(255,255,255,${A.frost ?? 0.07})`)), 0, 0);                         // escarcha
    if (A.tinte) x.drawImage(capa("ani_vt", lx => recorte(lx, A.tinte)), 0, 0);                                            // tinte de marca muy suave (p. ej. NEURAL al 12 %)
    x.drawImage(capa("ani_vb", lx => recorte(lx, "rgba(10,10,26,.55)", 0, -fs * 0.028)), 0, 0);                           // sombra interna abajo
    const luz = capa("ani_vh", lx => recorte(lx, "rgba(255,255,255,.95)", 0, fs * 0.02)); x.drawImage(luz, 0, 0); x.save(); x.filter = "blur(3px)"; x.globalAlpha = 0.6; x.drawImage(luz, 0, 0); x.restore();   // canto de luz arriba
    x.drawImage(capa("ani_vl", lx => recorte(lx, "rgba(255,255,255,.5)", fs * 0.016, 0)), 0, 0); x.drawImage(capa("ani_vrr", lx => recorte(lx, "rgba(255,255,255,.22)", -fs * 0.016, 0)), 0, 0);   // cantos laterales
    const d = Math.max(1.2, fs * 0.006); x.drawImage(capa("ani_vo", lx => { lx.drawImage(Mk, 0, 0); const [E, ex] = _cv113("ani_ve", cw, ch);   // contorno fino = máscara − su erosión
      ex.drawImage(Mk, d, 0); ex.globalCompositeOperation = "destination-in"; ex.drawImage(Mk, -d, 0); ex.drawImage(Mk, 0, d); ex.drawImage(Mk, 0, -d);
      lx.globalCompositeOperation = "destination-out"; lx.drawImage(E, 0, 0); lx.globalCompositeOperation = "source-in"; lx.fillStyle = "rgba(255,255,255,.7)"; lx.fillRect(0, 0, cw, ch); }), 0, 0);
    if (A.solidifica) { const q = cl((f - A.solidifica[0]) / (A.solidifica[1] || 3)); if (q > 0) { x.globalAlpha = q; x.drawImage(capa("ani_vw", lx => recorte(lx, o.col || "#FFFFFF")), 0, 0); x.globalAlpha = 1; } }   // LETRAS DE AGUA (sl30·534521 @1,37): vidrio 2–4 c y luego blanca
    x.restore(); }
  if (o.acabado && o.acabado.tipo === "foto" && o.acabado.img) {   // la foto o la escena DENTRO de la letra (DdHg WORK/ALL · DgK9 hojas)
    x.save(); x.globalCompositeOperation = "source-atop"; const im = o.acabado.img, iw = im.width || im.naturalWidth || 1080, ih = im.height || im.naturalHeight || 1920;
    const esc = Math.max(cw / iw, ch / ih) * 1.15, desp = (o.acabado.desliza || 0) * f; x.drawImage(im, (cw - iw * esc) / 2 - desp, (ch - ih * esc) / 2, iw * esc, ih * esc); x.restore(); }
  if (S.tono < 1 && !(o.acabado && o.acabado.tipo === "vidrio")) { x.save(); x.globalCompositeOperation = "source-atop"; x.globalAlpha = 1 - S.tono; x.fillStyle = o.colIni || "#8C9099"; x.fillRect(0, 0, cw, ch); x.restore(); }   // forma primero, color después
  if (S.brillo && S.brillo.p > 0) {                                  // brillo que barre o lengüeta (screen sobre la letra)
    const B = S.brillo, cx = P + B.p * W, bw = (B.ancho || 0.15) * W; x.save(); x.globalCompositeOperation = "source-atop"; x.translate(cx, ch / 2); x.transform(1, 0, -Math.tan((B.ang || 15) * Math.PI / 180), 1, 0, 0);
    const gr = x.createLinearGradient(-bw, 0, bw, 0); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(0.5, "rgba(255,255,255,.7)"); gr.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = gr; x.fillRect(-bw, -ch, 2 * bw, 2 * ch); x.restore(); }
  if (S.revela) {                                                    // máscara de revelado con borde suave
    const q = cl(S.revela.q); x.save(); x.globalCompositeOperation = "destination-in"; let gr;
    if (S.revela.modo === "arriba") { const yb = (by - fs * 0.8) + q * fs * 1.2; gr = x.createLinearGradient(0, yb - fs * 0.3, 0, yb); gr.addColorStop(0, "#000"); gr.addColorStop(1, "rgba(0,0,0,0)"); }
    else { const c = P + W / 2, m = q * (W / 2 + fs * 0.2); gr = x.createLinearGradient(c - m - fs * 0.15, 0, c + m + fs * 0.15, 0); const e = Math.min(0.49, (fs * 0.15) / (2 * m + fs * 0.3)); gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(e, "#000"); gr.addColorStop(1 - e, "#000"); gr.addColorStop(1, "rgba(0,0,0,0)"); }
    x.fillStyle = gr; x.fillRect(0, 0, cw, ch); x.restore(); }
  // --- composición sobre el cuadro ---
  const X = o.x - alinK * W - P, Y = o.y - by, cxp = o.x - alinK * W + W / 2, cyp = o.y - fs * 0.36;
  const componer = (S, aMul) => {
    g.save(); const a = cl(S.al) * aMul; if (a <= 0.003) { g.restore(); return; }
    if (S.bl > 0.3) g.filter = `blur(${S.bl.toFixed(1)}px)`;
    const gR = (o.glowR || fs * 0.14) * S.glow; if (gR > 0.5) { g.shadowColor = o.glowCol || col; g.shadowBlur = gR; } else if (o.sombra) { g.shadowColor = o.sombra.c || "rgba(40,28,8,.35)"; g.shadowBlur = o.sombra.blur ?? fs * 0.12; g.shadowOffsetY = o.sombra.dy ?? fs * 0.05; }
    if (o.mezcla) g.globalCompositeOperation = o.mezcla;                 // p. ej. "difference" (DdCn: letra que se invierte con el fondo)
    g.translate(cxp + S.x, cyp + S.y); g.rotate(S.rot * Math.PI / 180); g.scale(S.sx, S.sy); g.translate(-cxp, -cyp);
    const dib = (dx, dy) => {
      if (S.rx || S.ry) { _proyecta3D(g, T, X + dx, Y + dy, S.rx, S.ry, E.bis ?? 0.5); return; }
      if (S.franjas > 0.01) { const K = 7; for (let k = 0; k < K; k++) { const off = (R(k * 5.3 + Math.floor(f / 2)) - 0.5) * 2 * S.franjas * 0.14 * W; g.drawImage(T, 0, k * ch / K, cw, ch / K + 0.5, X + dx + off, Y + dy + k * ch / K, cw, ch / K + 0.5); } return; }
      g.drawImage(T, X + dx, Y + dy);
    };
    if (S.esquirlas > 0) {                                               // 8 fragmentos que vuelan a la derecha y arriba, girando
      const q = S.esquirlas; for (let k = 0; k < 8; k++) { const cx_ = k % 4, cy_ = Math.floor(k / 4), sw = cw / 4, sh = ch / 2, r1 = R(k * 4.1), r2 = R(k * 7.7);
        g.save(); g.globalAlpha = a * cl(1 - q); g.translate(X + (cx_ + 0.5) * sw + (0.04 + 0.05 * r1) * 1080 * q * 4, Y + (cy_ + 0.5) * sh - (0.02 + 0.05 * r2) * 1920 * q * 2); g.rotate((15 + 25 * r2) * q * 3 * Math.PI / 180 * (r1 > 0.5 ? 1 : -1));
        g.drawImage(T, cx_ * sw, cy_ * sh, sw, sh, -sw / 2, -sh / 2, sw, sh); g.restore(); }
      g.restore(); return; }
    const nC = (S.bx > 2 || S.by > 2) ? 8 : 1;
    for (let k = 0; k < nC; k++) { const u = nC > 1 ? k / (nC - 1) - 0.5 : 0; g.globalAlpha = nC > 1 ? Math.min(a, a * 2.2 / nC) : a; dib(u * S.bx, u * S.by); }
    if (S.ecoX > 0) { g.globalAlpha = a * 0.45; dib(S.ecoX * W, 0); }
    g.restore();
  };
  if (E.eco && f < durE + 2) { componer(estado(f - 2), 0.35); componer(estado(f - 4), 0.15); }   // estela del volteo: 2 copias (35 % y 15 %)
  componer(S, 1);
  if (S.raya > 0.01) { g.save(); g.globalAlpha = S.raya; g.shadowColor = o.glowCol || col; g.shadowBlur = 18; g.fillStyle = o.glowCol || col;   // la raya de luz
    g.fillRect(cxp - W * 0.6 + S.x, o.y + fs * 0.06 + S.y, W * 1.2, Math.max(2, fs * 0.012)); g.restore(); }
  if (S.flash > 0.01) { const fa = S.flash * (o.flashMax ?? 1); g.save(); g.globalCompositeOperation = "screen"; g.fillStyle = o.flashCol ? o.flashCol : `rgba(255,255,255,${fa.toFixed(3)})`; if (o.flashCol) g.globalAlpha = fa; g.fillRect(0, 0, 1080, 1920); g.restore(); }   // flashMax: tope del destello (un destello de color al 85 % pinta toda la pantalla)
}

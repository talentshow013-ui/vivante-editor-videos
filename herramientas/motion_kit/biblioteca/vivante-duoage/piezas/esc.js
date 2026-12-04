// ================= ESCENAS · VIVANTE Medicina Estética · «DuoAge / melasma» (4-dic) = la receta v4 APROBADA (skill reel-impacto) sobre su crudo nuevo =================
// master (prep_duoage.py): solo lo que ella habla (Juan: «quita los espacios que no se habla») + la paciente con melasma como B-roll en «una mancha / muy profunda» (2,62–4,40)
// tomas de ella: 0–2,62 · 4,40–5,39 · 5,39–12,75 · 12,75–22,07 (salto en 21,44: pausa quitada) · 22,07–26,80 (recortada: traía franja negra) · 26,80–31,19 (salto en 28,04)
const SUBS_PROPIOS = 1;
window.TRACK = -0.045;   // v2 (Juan 1-dic: «menos −1 en cada letra»)
const CORTES = [2.62];   // B-roll de la paciente (v3: una sola toma de frente; la mejilla va en la tarjeta de vidrio)
const SALTOS = [4.40, 5.39, 12.75, 21.44, 22.07, 26.80, 28.04];   // cortes entre tomas de ella (golpe de zoom + sonido en cada uno)
const TOMAS = [[0, 2.62, {x: 562, y: 914, h: 254}], [4.40, 5.39, {x: 605, y: 785, h: 262}], [5.39, 12.75, {x: 584, y: 971, h: 331}], [12.75, 22.07, {x: 588, y: 744, h: 255}],
  [22.07, 26.80, {x: 586, y: 707, h: 284}], [26.80, 1e9, {x: 582, y: 876, h: 359}]];   // cara (mediana de caras.json, lienzo 1080x1920)
const cabT = t => (TOMAS.find(([a, b]) => t >= a - 1e-6 && t < b - 1e-6) || TOMAS[TOMAS.length - 1])[2];
const CAB = {gancho: TOMAS[0][2], laser: TOMAS[2][2], melanina: TOMAS[2][2], photoage: TOMAS[3][2], bolitas: TOMAS[3][2], definitivo: TOMAS[4][2], cierre: TOMAS[5][2]};
const ESC = [
  {a: 0, b: 2.62, pers: "full", k: "gancho"},
  {a: 2.62, b: 4.40, pers: "full", k: "piel", br: 1},
  {a: 4.40, b: 8.30, pers: "full", k: "laser"},
  {a: 8.30, b: 12.75, pers: "full", k: "melanina"},
  {a: 12.75, b: 17.92, pers: "full", k: "photoage"},
  {a: 17.92, b: 22.07, pers: "full", k: "bolitas"},
  {a: 22.07, b: 26.80, pers: "full", k: "definitivo"},
  {a: 26.80, b: VIDEO_FIN + 0.05, pers: "full", k: "cierre"},
  {a: VIDEO_FIN + 0.05, b: 1e9, pers: null, k: "fin", fondo: null, fin: 1},
];
ESC.forEach(e => { if (!e.fondo) e.fondo = null; e[e.k] = 1; });
const RECT = {full: [0, 0, 1080, 1920, 0]};
const escena = t => { const q = Math.floor(t * 30 + 1e-6) / 30; return ESC.find(e => q >= e.a - 1e-6 && q < e.b - 1e-6) || ESC[ESC.length - 1]; };
const TR = 0.001;
function YC(E) { return 1340; }
const BH = [{a: 0, b: VIDEO_FIN + 0.05, html: "", alto: 0}];
const NOTI = [], CAPAS = [];
const NOTI_FIN = {titulo: "", txt: "", t: () => 1e9};
// ---- CÁMARA = la de la v4: alejamiento + destello al abrir cada toma, patadas en lo que vende, acercamiento con las tarjetas + ENCUADRES (se acerca 1,5× y la corre a un lado → columna en el espacio libre)
// ENC = [t, zoom, x del lienzo que queda al centro]: x > 540 = ella a la IZQUIERDA y columna a la DERECHA · x < 540 = ella a la DERECHA y columna a la IZQUIERDA
function camAcerca(t, a, b, z = 1.15) { if (t < a || t > b + 0.3) return 1; const i = eo(cl((t - a) * 30 / 8)), o = eio(cl((t - b) * 30 / 8)); return lerp(1, z, i * (1 - o)); }
const ENC = [[0, 1.0, 540], [T(2) - 0.08, 1.5, 704], [4.40, 1.0, 540],
  [T(25) - 0.08, 1.5, 420], [T(31) - 0.10, 1.0, 540],            // melanina: columna IZQUIERDA → la tarjeta grande que gira (paciente)
  [12.75, 1.0, 540], [T(44) - 0.08, 1.5, 720],                   // PhotoAge detrás de su cabeza (vive 13,0–13,9) → columna DERECHA
  [17.92, 1.0, 540],                                              // bolitas: plano abierto (la barra abajo)
  [22.07, 1.0, 540], [T(77) - 0.08, 1.5, 420],                   // «definitivamente» detrás → columna IZQUIERDA
  [26.80, 1.0, 540], [T(89) - 0.08, 1.5, 704]];                  // cierre: «comenta» → columna DERECHA
function encuadre(t) { let k = 0; for (let i = 0; i < ENC.length; i++) if (t >= ENC[i][0]) k = i; const [a, z1, x1] = ENC[k], [, z0, x0] = ENC[Math.max(0, k - 1)], q = k ? eio(cl((t - a) * 30 / 10)) : 1;
  return {z: lerp(z0, z1, q), x: lerp(x0, x1, q)}; }   // empuje suave de 10 c entre encuadres
function ZOOM_P(t0) { const t = Math.floor(t0 * 30 + 1e-6) / 30, E = escena(t);
  if (E.br) { const k = CORTES.findIndex(c => c > t + 1e-6), a = k > 0 ? CORTES[k - 1] : E.a, b = k >= 0 ? CORTES[k] : E.b, u = cl((t - a) / Math.max(0.1, b - a));
    let z = k % 2 ? lerp(1.12, 1.0, eio(u)) : lerp(1.0, 1.12, eio(u)); for (const c of CORTES) z *= zoomGlow(t, c, 1.25, 0.3);
    z *= patadaGlow(t, T(11) - 1 / 30, 0.10, 0.3, 0.35);   // «profunda»
    return z; }
  let z = encuadre(t).z * (1 + 0.008 * Math.max(0, t - E.a));
  for (const [c, de, d] of [[0, 1.9, 0.55], [4.40, 1.5, 0.45], [12.75, 1.6, 0.5], [17.92, 1.25, 0.35], [22.07, 1.5, 0.45], [26.80, 1.5, 0.45]]) z *= zoomGlow(t, c, de, d);
  for (const c of [5.39, 21.44, 28.04]) z *= zoomGlow(t, c, 1.12, 0.25);   // saltos dentro de la misma escena: golpe corto que los tapa
  if (E.gancho) z *= patadaGlow(t, T(6) - 1 / 30, 0.06, 0.3, 0.4);
  if (E.laser) z *= camAcerca(t, T(20) - 0.2, 8.20, 1.08) * patadaGlow(t, T(16) - 1 / 30, 0.08, 0.3);
  if (E.melanina) z *= patadaGlow(t, T(26) - 1 / 30, 0.06, 0.3) * patadaGlow(t, T(28) - 1 / 30, 0.05, 0.25) * camAcerca(t, T(31), 12.60, 1.06);
  if (E.photoage) z *= patadaGlow(t, T(41) - 1 / 30, 0.08, 0.3, 0.35) * patadaGlow(t, T(47) - 1 / 30, 0.06, 0.25) * patadaGlow(t, T(53) - 1 / 30, 0.06, 0.3);
  if (E.bolitas) z *= patadaGlow(t, T(61) - 1 / 30, 0.04, 0.1) * patadaGlow(t, T(62) - 1 / 30, 0.04, 0.1) * patadaGlow(t, T(68) - 1 / 30, 0.10, 0.4, 0.3);
  if (E.definitivo) z *= patadaGlow(t, T(76) - 1 / 30, 0.08, 0.35, 0.35) * patadaGlow(t, T(83) - 1 / 30, 0.06, 0.25);
  if (E.cierre) z *= patadaGlow(t, T(88) - 1 / 30, 0.06, 0.3) * patadaGlow(t, T(96) - 1 / 30, 0.08, 0.4);
  return z; }
function FOCO_P(t0, f) { const E = escena(t0); if (E.br || E.fin) return {x: 675, y: 1200, yp: 960, z: ZOOM_P(t0), k: 1};
  const C = cabT(t0), z = ZOOM_P(t0), xc = encuadre(Math.floor(t0 * 30 + 1e-6) / 30).x, xl = Math.min(1080 - 540 / z, Math.max(540 / z, xc));
  return {x: xl / 0.8, y: C.y / 0.8, yp: C.y, z, k: 1}; }   // x = qué parte del lienzo queda al centro (nunca muestra bordes) · zoom anclado a la altura de su cabeza

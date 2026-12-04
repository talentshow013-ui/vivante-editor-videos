// ================= ESCENAS · VIVANTE Medicina Estética · «Ultrahifu» (1-dic) · sistema de la Dra. Evelyn Bello (BIBLIA_VIVANTE.md) con los colores de Vivante =================
// master (prep_vivante.py): su toma + B-roll de Vivante en cortes secos: 3D del aparato (2,99–4,70) · aplicación (9,32–12,31) · aplicación (15,72–19,30)
const SUBS_PROPIOS = 1;
window.TRACK = -0.045;   // v2 (Juan 1-dic: «menos −1 en cada letra»): el −4,5 % de la V8 de SL
const CORTES = [2.99, 4.70, 9.32, 10.95, 12.31, 15.72, 17.23, 19.30];
const CAB = {gancho: {x: 564, y: 734, h: 316}, bolitas: {x: 581, y: 725, h: 308}, resultados: {x: 549, y: 716, h: 318}, valoracion: {x: 603, y: 673, h: 318}, cierre: {x: 603, y: 673, h: 318}};   // cara (mediana de caras.json, lienzo 1080x1920)
const ESC = [
  {a: 0, b: 2.99, pers: "full", k: "gancho"},
  {a: 2.99, b: 4.70, pers: "full", k: "piel", br: 1},
  {a: 4.70, b: 9.32, pers: "full", k: "bolitas"},
  {a: 9.32, b: 12.31, pers: "full", k: "aparato", br: 1},
  {a: 12.31, b: 15.72, pers: "full", k: "resultados"},
  {a: 15.72, b: 19.30, pers: "full", k: "aparato2", br: 1},
  {a: 19.30, b: 21.98, pers: "full", k: "valoracion"},
  {a: 21.98, b: VIDEO_FIN + 0.05, pers: "full", k: "cierre"},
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
// ---- CÁMARA v4 = la de la v2 (alejamiento 1,9 → 1 + destello al abrir cada toma de ella, patadas, acercamientos) + ENCUADRES con sentido
// (Juan 1-dic: «acerca la imagen, haces un zoom y se ve un espacio a mano derecha donde van saliendo los subtítulos 1, 2, abajo, como el carrusel de la doctora… después alejas, después a mano izquierda,
// después al centro, detrás de ella, arriba»). ENC = [t, zoom, x del lienzo que queda al centro]: x > 540 = ella a la IZQUIERDA y el espacio libre a la DERECHA.
function camAcerca(t, a, b, z = 1.15) { if (t < a || t > b + 0.3) return 1; const i = eo(cl((t - a) * 30 / 8)), o = eio(cl((t - b) * 30 / 8)); return lerp(1, z, i * (1 - o)); }
const ENC = [[0, 1.0, 540], [T(2) - 0.08, 1.5, 704], [4.70, 1.0, 540], [12.31, 1.0, 540], [19.30, 1.0, 540], [21.98, 1.5, 420], [T(69) - 0.08, 1.06, 540]];
function encuadre(t) { let k = 0; for (let i = 0; i < ENC.length; i++) if (t >= ENC[i][0]) k = i; const [a, z1, x1] = ENC[k], [, z0, x0] = ENC[Math.max(0, k - 1)], q = k ? eio(cl((t - a) * 30 / 10)) : 1;
  return {z: lerp(z0, z1, q), x: lerp(x0, x1, q)}; }   // empuje suave de 10 c entre encuadres: se VE el acercamiento
function ZOOM_P(t0) { const t = Math.floor(t0 * 30 + 1e-6) / 30, E = escena(t);
  if (E.br) { const k = CORTES.findIndex(c => c > t + 1e-6), a = k > 0 ? CORTES[k - 1] : E.a, b = k >= 0 ? CORTES[k] : E.b, u = cl((t - a) / Math.max(0.1, b - a));
    let z = k % 2 ? lerp(1.12, 1.0, eio(u)) : lerp(1.0, 1.12, eio(u)); for (const c of CORTES) z *= zoomGlow(t, c, 1.25, 0.3);
    if (E.aparato2) z *= patadaGlow(t, T(50) - 1 / 30, 0.10, 0.25, 0.35) * patadaGlow(t, T(52) - 1 / 30, 0.08, 0.3);
    if (E.aparato) z *= patadaGlow(t, T(29) - 1 / 30, 0.10, 0.3);
    return z; }
  let z = encuadre(t).z * (1 + 0.008 * Math.max(0, t - E.a));
  for (const [c, de, d] of [[0, 1.9, 0.55], [4.70, 1.5, 0.45], [12.31, 1.5, 0.45], [19.30, 1.6, 0.5]]) z *= zoomGlow(t, c, de, d);
  if (E.gancho) z *= patadaGlow(t, T(4) - 1 / 30, 0.06, 0.3, 0.4);
  if (E.bolitas) z *= patadaGlow(t, T(16) - 1 / 30, 0.08, 0.2) * patadaGlow(t, T(18), 0.04, 0.1) * patadaGlow(t, T(20), 0.04, 0.1) * patadaGlow(t, T(23), 0.04, 0.1) * patadaGlow(t, T(24) - 1 / 30, 0.16, 0.5, 0.3);
  if (E.resultados) z *= camAcerca(t, 12.36, 15.55, 1.08) * patadaGlow(t, T(37) - 1 / 30, 0.08, 0.3) * patadaGlow(t, T(40) - 1 / 30, 0.08, 0.3);
  if (E.valoracion) z *= (t >= T(56) - 1 / 30 ? 1.12 : 1) * patadaGlow(t, T(58) - 1 / 30, 0.06, 0.3);
  if (E.cierre) z *= patadaGlow(t, T(64) - 1 / 30, 0.05, 0.25) * patadaGlow(t, T(72) - 1 / 30, 0.08, 0.4);
  return z; }
function FOCO_P(t0, f) { const E = escena(t0); if (E.br || E.fin) return {x: 675, y: 1200, yp: 960, z: ZOOM_P(t0), k: 1};
  const C = CAB[E.k] || CAB.gancho, z = ZOOM_P(t0), xc = encuadre(Math.floor(t0 * 30 + 1e-6) / 30).x, xl = Math.min(1080 - 540 / z, Math.max(540 / z, xc));
  return {x: xl / 0.8, y: C.y / 0.8, yp: C.y, z, k: 1}; }   // x = qué parte del lienzo queda al centro (nunca muestra bordes) · zoom anclado a la altura de su cabeza

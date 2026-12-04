// Clasifica cada entrada y salida de texto del motion_kit como CON VIAJE o QUIETA, leyendo sus keyframes.
// No pinta ni renderiza: carga las tablas ANI_E / ANI_L / ANI_S / ANI_V / ANI_VL en un contexto aislado y evalúa f(n).
//
// Criterio (regla central del 30-nov): hay viaje si el texto se mueve más del 5 % de la pantalla en x o en y,
// o si llega desde la cámara con escala ≥ 1,5. El 5 % justo NO cuenta: es el caso de «kicker», que la guardia prohíbe.
//
// Uso:  node clasifica_viaje.js [carpeta componentes]      → tabla separada por tabuladores
//       node clasifica_viaje.js [carpeta componentes] --md → tabla en Markdown
// Cuándo correrlo: cada vez que se agrega un video a componentes/biblioteca/ o se toca una entrada o salida.
const fs = require("fs"), path = require("path"), vm = require("vm"), os = require("os");
const args = process.argv.slice(2), md = args.includes("--md");
const K = args.find(a => !a.startsWith("--")) || path.join(os.homedir(), "EditorVideosPro/herramientas/motion_kit/componentes");

// mismo orden en que los carga ensamblar.py
const archivos = ["animaciones.js", "recetas_nov29.js", "recetas_camara.js",
  ...fs.readdirSync(path.join(K, "biblioteca")).filter(f => f.endsWith(".js")).sort().map(f => "biblioteca/" + f)];
// auxiliares del motor base (motor_base.html) y sustitutos de lo que solo existe en el navegador
const pre = `
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, p) => a + (b - a) * p;
const eo = p => 1 - Math.pow(1 - cl(p), 3), eio = p => { p = cl(p); return p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2; };
const R = k => Math.abs((Math.sin(k * 12.9898) * 43758.5453) % 1);
class Path2D { constructor() {} }
const window = {}; const elm = () => null;
`;
// se evalúa por etapas para saber en qué archivo nace cada clave
const origen = {}, vistos = {E: new Set(), L: new Set(), S: new Set(), V: new Set(), VL: new Set()};
let acumulado = pre, T = null;
for (const a of archivos) {
  acumulado += "\n" + fs.readFileSync(path.join(K, a), "utf8");
  const c = {Math, JSON, Object, Array, String, Number, Map, Set, Infinity, __fin: t => { c.__T = t; }};
  vm.createContext(c);
  vm.runInContext(acumulado + "\n;__fin({E: ANI_E, L: ANI_L, S: ANI_S, V: ANI_V, VL: ANI_VL});", c, {timeout: 5000});
  for (const t of Object.keys(vistos)) for (const k of Object.keys(c.__T[t])) if (!vistos[t].has(k)) { vistos[t].add(k); origen[t + ":" + k] = a; }
  T = c.__T;
}

const r1 = v => String(Math.round(v * 10) / 10);
function mide(fn, dur, extra) {
  const m = {x: 0, y: 0, x0: 0, y0: 0, smax: 1, smin: 1, estela: 0, amin: 1, giro: 0, otros: new Set()};
  for (let n = 0; n <= Math.max(1, Math.ceil(dur)); n += 0.5) {
    const s = fn(Math.min(n, dur), ...extra) || {};
    if (n === 0) { m.x0 = s.x || 0; m.y0 = s.y || 0; }
    if (s.x !== undefined) m.x = Math.max(m.x, Math.abs(s.x));
    if (s.y !== undefined) m.y = Math.max(m.y, Math.abs(s.y));
    for (const k of ["sx", "sy"]) if (s[k] !== undefined) { m.smax = Math.max(m.smax, s[k]); m.smin = Math.min(m.smin, s[k]); }
    for (const k of ["bl", "bx", "by"]) if (s[k] !== undefined) m.estela = Math.max(m.estela, s[k]);
    if (s.al !== undefined) m.amin = Math.min(m.amin, s.al);
    for (const k of ["rx", "ry", "rot"]) if (s[k] !== undefined) m.giro = Math.max(m.giro, Math.abs(s[k]));
    for (const k of Object.keys(s)) if (!["x", "y", "sx", "sy", "bl", "bx", "by", "al", "rx", "ry", "rot"].includes(k) && s[k]) m.otros.add(k);
  }
  return m;
}
const alias = (tabla, k) => Object.keys(tabla).find(o => o !== k && tabla[o] === tabla[k] && Object.keys(tabla).indexOf(o) < Object.keys(tabla).indexOf(k)) || "";
const desde = (x0, y0) => [x0 < -1 ? "izquierda" : x0 > 1 ? "derecha" : "", y0 > 1 ? "abajo" : y0 < -1 ? "arriba" : ""].filter(Boolean).join("+");

const filas = [];
for (const [k, e] of Object.entries(T.E)) {
  const m = mide(e.f, e.dur, []), xp = m.x / 1080 * 100, yp = m.y / 1920 * 100;
  const viaje = xp > 5 || yp > 5 || m.smax >= 1.5;
  const nota = viaje ? (m.smax >= 1.5 && xp <= 5 && yp <= 5 ? "desde la cámara" : "desde " + (desde(m.x0, m.y0) || "?")) : m.giro >= 30 ? "gira en el sitio" : m.smin <= 0.7 ? "crece en el sitio" : "";
  filas.push(["entrada", k, alias(T.E, k), origen["E:" + k], r1(e.dur), r1(xp), r1(yp), r1(m.smax), r1(m.smin), r1(m.estela), r1(m.giro), [...m.otros].join("+"), viaje ? "VIAJE" : "quieta", nota]);
}
for (const [k, e] of Object.entries(T.L)) {
  const m = mide(e.f, e.dur, []);
  filas.push(["letra", k, alias(T.L, k), origen["L:" + k], `${e.dur} (una cada ${e.paso}${e.orden ? ", " + e.orden : ""})`, r1(m.x) + " em", r1(m.y) + " em", r1(m.smax), r1(m.smin), r1(m.estela), r1(m.giro), [...m.otros].join("+"), "por letra", ""]);
}
for (const [k, e] of Object.entries(T.S)) {
  const m = mide(e.f, e.dur, [{dir: [1, 0]}, {lado: 1}]), xp = m.x / 1080 * 100, yp = m.y / 1920 * 100;
  const vuelan = m.otros.has("esquirlas");                          // los 8 fragmentos vuelan 17–39 % del ancho (lo mueve el compositor, no x/y)
  const viaje = xp > 5 || yp > 5 || vuelan;
  const nota = vuelan ? "los fragmentos vuelan" : !viaje && m.smax >= 1.5 ? "se estira en el sitio" : "";
  filas.push(["salida", k, alias(T.S, k), origen["S:" + k], r1(e.dur), r1(xp), r1(yp), r1(m.smax), r1(m.smin), r1(m.estela), r1(m.giro), [...m.otros].join("+"), viaje ? "VIAJE" : "quieta", nota]);
}
for (const k of Object.keys(T.V)) filas.push(["vida", k, "", origen["V:" + k], "", "", "", "", "", "", "", "", "", ""]);
for (const k of Object.keys(T.VL)) filas.push(["vida por letra", k, "", origen["VL:" + k], "", "", "", "", "", "", "", "", "", ""]);

const cab = ["tabla", "clave", "igual a", "archivo", "cuadros", "x %", "y %", "escala máx", "escala mín", "estela px", "giro °", "otros", "clase", "nota"];
if (md) {
  console.log("| " + cab.join(" | ") + " |\n|" + cab.map(() => "---").join("|") + "|");
  for (const f of filas) console.log("| " + f.map((v, i) => i === 1 || i === 2 ? (v ? "`" + v + "`" : "") : v).join(" | ") + " |");
} else { console.log(cab.join("\t")); for (const f of filas) console.log(f.join("\t")); }

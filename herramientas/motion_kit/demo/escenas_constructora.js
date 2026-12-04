// Banco de prueba de las recetas INMOBILIARIAS (componentes/recetas_constructora.js) con material real de la constructora:
// dron de Altos de la Colina (DJI_0061 y DJI_0087), sala del apartamento modelo, render de la piscina y el logo. Lo renderiza demo/clip.py con BANCO=constructora, sin red.
// Las cifras son DE EJEMPLO (la constructora debe dar las reales antes de publicar).
const g = document.getElementById("c").getContext("2d");
const IM = {}, SEQ = {};
const carga = (k, src) => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; IM[k] = i; });
const secuencia = (k, dir, n, ext) => { SEQ[k] = []; const ps = []; for (let i = 0; i < n; i++) { const im = new Image(); ps.push(new Promise(r => { im.onload = im.onerror = r; })); im.src = `medios/${dir}/${String(i).padStart(3, "0")}.${ext}`; SEQ[k].push(im); } return Promise.all(ps); };
const cuadro = (k, t) => { const s = SEQ[k], n = s.length, i = Math.floor(t * 30) % (2 * n - 2); return s[i < n ? i : 2 * n - 2 - i]; };
const D1 = t => cuadro("d1", t), D3 = t => cuadro("d3", t), IN = t => cuadro("in", t);
// zoom out del gancho (1,6 → 1,0 en 10 c) + empuje lento después
const conZoom = (src, t, t0 = 0, z0 = 1.6) => x => { const q = _eoExpo(cl((t - t0) / (10 / 30))), z = lerp(z0, 1, q) * (1 + 0.012 * Math.max(0, t - t0)); x.save(); x.translate(540, 900); x.scale(z, z); x.translate(-540, -900); _pinta113(x, src); x.restore(); };
const ejemplo = () => { g.save(); g.font = "24px SLR"; g.letterSpacing = "5px"; const w = g.measureText("DATOS DE EJEMPLO").width + 36; g.fillStyle = "rgba(18,28,46,.7)"; g.beginPath(); g.roundRect(1040 - w, 96, w, 48, 24); g.fill(); g.fillStyle = "#fff"; g.textBaseline = "middle"; g.fillText("DATOS DE EJEMPLO", 1058 - w, 121); g.restore(); };
const arriba = (a, h = 900) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, `rgba(18,28,46,${a})`); gr.addColorStop(1, "rgba(18,28,46,0)"); g.save(); g.fillStyle = gr; g.fillRect(0, 0, 1080, h); g.restore(); };   // contraste como las refs: oscurecer arriba, no sombra en la letra
const oscurece = (a) => { g.save(); g.fillStyle = `rgba(18,28,46,${a})`; g.fillRect(0, 0, 1080, 1920); g.restore(); };

const ESCENAS = [
  {nombre: "ganchoColina", rotulo: "GANCHO · zoom out + 3 voces SF Pro −1 (conector · clave · matiz)", dur: 3.2,
    pinta: t => { conZoom(D1(t), t, 0)(g); const gr = g.createLinearGradient(0, 0, 0, 900); gr.addColorStop(0, "rgba(18,28,46,.55)"); gr.addColorStop(1, "rgba(18,28,46,0)"); g.save(); g.fillStyle = gr; g.fillRect(0, 0, 1080, 900); g.restore();
      bloqueSL(g, t, {t1: 2.9, gancho: {t0: 0, dur: 10 / 30}, piezas: [
        {txt: "Altos de la", voz: "conector", pega: "arriba-izq", fs: 92, t0: 0.1},
        {txt: "COLINA", voz: "clave", x: 540, y: 600, fs: 290, t0: 0},
        {txt: "tu casa propia", voz: "matiz", pega: "abajo-der", fs: 84, t0: 0.45, col: SL.rojo}]}); }},
  {nombre: "ubicacionPiso", rotulo: "UBICACIÓN · texto acostado en el piso + cápsula roja «a 4 min»", dur: 3.4,
    pinta: t => { _pinta113(g, D3(t)); oscurece(0.12); arriba(0.5); const gp = g.createLinearGradient(0, 1150, 0, 1920); gp.addColorStop(0, "rgba(18,28,46,0)"); gp.addColorStop(1, "rgba(18,28,46,.7)"); g.save(); g.fillStyle = gp; g.fillRect(0, 1150, 1080, 770); g.restore();
      bloqueSL(g, t, {t1: 3.1, piezas: [{txt: "uno de los", voz: "conector", pega: "arriba", fs: 70, t0: 0.1}, {txt: "SECTORES", voz: "clave", x: 540, y: 470, fs: 190, t0: 0.3}, {txt: "más buscados", voz: "matiz", pega: "abajo-der", fs: 76, t0: 0.55}]});
      textoPiso(g, t, {txt: "NORTE DE NEIVA", cx: 540, y: 1560, ancho: 1060, t0: 0.7, t1: 3.1, cap: {txt: "a 4 min del centro", t0: 1.35}}); ejemplo(); }},
  {nombre: "pinIris", rotulo: "PIN ROJO + MINUTOS EN VIDRIO → IRIS AL APARTAMENTO", dur: 3.6,
    pinta: t => { const B = x => { _pinta113(x, IN(Math.max(0, t - 1.7))); };
      if (t < 1.7 + 11 / 30) { _pinta113(g, D3(t)); oscurece(0.12);                      // primero la toma A; el iris se abre ENCIMA (antes la tapaba)
        const [F] = _cv113("pin_f"); F.getContext("2d").drawImage(g.canvas, 0, 0); pinMinutos(g, t, {x: 560, y: 1180, t0: 0.15, t1: 1.75, lugar: "C.C. Unicentro", min: "4", fondo: F}); }
      if (t >= 1.7) portalDetalle(g, t, {x: 560, y: 1180, t0: 1.7, escena: B});
      if (t > 2.3) bloqueSL(g, t, {piezas: [{txt: "y adentro…", voz: "matiz", x: 540, y: 420, fs: 96, t0: 2.35}]}); if (t < 1.8) ejemplo(); }},
  {nombre: "fichaInterior", rotulo: "FICHA QUE SE REEMPLAZA SOBRE EL ESPACIO", dur: 3.6,
    pinta: t => { _pinta113(g, IN(t + 1.9)); const gl = g.createLinearGradient(0, 0, 0, 1100); gl.addColorStop(0, "rgba(18,28,46,.55)"); gl.addColorStop(1, "rgba(18,28,46,0)"); g.save(); g.fillStyle = gl; g.fillRect(0, 0, 1080, 1100); g.restore();
      fichaCambia(g, t, {x: 90, y: 560, conector: "este apartamento tiene", datos: [{num: "3", unidad: "alcobas"}, {num: "2", unidad: "baños"}, {num: "72", unidad: "m²"}], remate: "listo para estrenar", t0: 0.15, paso: 0.62, t1: 3.3}); ejemplo(); }},
  {nombre: "avanceObra", rotulo: "ANILLO DE AVANCE DE OBRA (rojo de la marca)", dur: 3.2,
    pinta: t => { modoApagado(g, t, {fondo: D3(t), t0: 0.05, brillo: 0.42, rampa: 0.25, tinte: 0.3}); anilloAvance(g, t, {cx: 540, cy: 820, r: 280, pct: 0.78, t0: 0.25, t1: 2.95}); ejemplo(); }},
  {nombre: "diaNoche", rotulo: "LA FACHADA PARPADEA DÍA ↔ NOCHE (noche sintética si no hay toma)", dur: 3.0,
    pinta: t => { const noche = parpadeoDiaNoche(g, t, {dia: D3(t), t0: 0.7, ciclos: 4, cada: 3, terminaEn: "noche"}); if (t < 0.7) arriba(0.5);
      if (t < 0.7) bloqueSL(g, t, {t1: 0.68, piezas: [{txt: "de día", voz: "conector", pega: "arriba-izq", fs: 80, t0: 0.02}, {txt: "Fresco", voz: "clave", x: 540, y: 520, fs: 230, t0: 0.1}]});
      if (t >= 1.5) bloqueSL(g, t, {piezas: [{txt: "de noche", voz: "conector", pega: "arriba-izq", fs: 80, t0: 1.5}, {txt: "Tuyo", voz: "emocion", x: 540, y: 540, fs: 260, t0: 1.68, col: SL.rojo}]}); }},
  {nombre: "antesDespues", rotulo: "ANTES / DESPUÉS · así lo prometimos, así lo entregamos", dur: 3.4,
    pinta: t => antesDespuesSL(g, t, {antes: IM.render, despues: D1(t), rotA: "EL RENDER", rotD: "HOY", t0: 0.1, titulo: "así lo prometimos, así lo entregamos"})},
  {nombre: "cierreComenta", rotulo: "CIERRE · «COMENTA» + vidrio con WhatsApp + logo y eslogan espaciado", dur: 4.6,
    pinta: t => { conZoom(D1(t * 0.5), t, -1)(g); oscurece(0.45); const [F] = _cv113("cta_f"); F.getContext("2d").drawImage(g.canvas, 0, 0);
      ctaComentaSL(g, t, {palabra: "COLINA", t0: 0.1, fondo: F, logo: IM.logo, tLogo: 2.7, whatsapp: "300 000 0000", nombre: "Sala de ventas"}); if (t < 2.7) ejemplo(); }},
];

const listo = Promise.all([
  ...["64px SLB", "64px SLM", "64px SLR", "64px SLLI", "64px SLTI", "64px SLSI", "64px SLHI", "64px SFB"].map(f => document.fonts.load(f)),
  carga("render", "medios/img/sl_render_exterior.jpg"), carga("logo", "medios/img/sl_logo.png"),
  secuencia("d1", "sl_dron1", 120, "jpg"), secuencia("d3", "sl_dron3", 120, "jpg"), secuencia("in", "sl_interior", 120, "jpg"),
]);
let actual = ESCENAS[0];
function rotulo(e, i) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.font = "24px SLB"; g.letterSpacing = "1px";
  const txt = `${String(i + 1).padStart(2, "0")} · ${e.rotulo}`, w = Math.min(1040, g.measureText(txt).width + 44);
  g.fillStyle = "rgba(18,28,46,.78)"; g.beginPath(); g.roundRect(540 - w / 2, 1840, w, 50, 25); g.fill();
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 540, 1866, 1000); g.restore();
}
listo.then(() => { window.__evp = {
  fuentes: () => [...document.fonts].map(f => ({familia: f.family, estado: f.status})),
  capa: n => { actual = ESCENAS.find(e => e.nombre === n) || ESCENAS[0]; },
  seek: t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.globalCompositeOperation = "source-over"; g.letterSpacing = "0px";
    g.clearRect(0, 0, 1080, 1920); g.fillStyle = "#000"; g.fillRect(0, 0, 1080, 1920); actual.pinta(t); rotulo(actual, ESCENAS.indexOf(actual)); },
  auditar: () => ({errores: window.__errs}),
}; window.__escenas = ESCENAS.map(e => [e.nombre, e.dur]); });

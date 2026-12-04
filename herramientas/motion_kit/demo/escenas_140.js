// Banco de prueba de las recetas del ESTUDIO TOTAL de las 140 refs (componentes/recetas_140.js), con la toma de Juan del VIDEO 12 (pared blanca).
// Lo renderiza demo/clip.py con BANCO=140, sin red. Material en demo/medios/ (juan12 = 4 s a 1080x1920 + su mate; logos reales).
const g = document.getElementById("c").getContext("2d");
const IM = {}, SEQ = {};
const carga = (k, src) => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; IM[k] = i; });
const secuencia = (k, dir, n, ext) => { SEQ[k] = []; const ps = []; for (let i = 0; i < n; i++) { const im = new Image(); ps.push(new Promise(r => { im.onload = im.onerror = r; })); im.src = `medios/${dir}/${String(i).padStart(3, "0")}.${ext}`; SEQ[k].push(im); } return Promise.all(ps); };
const cuadro = (k, t) => { const s = SEQ[k], n = s.length, i = Math.floor(t * 30) % (2 * n - 2); return s[i < n ? i : 2 * n - 2 - i]; };
const J = t => cuadro("juan12", t), M = t => cuadro("juan12_m", t);
const MSG = [{nom: "Laura", txt: "¿Tienen cita para mañana?"}, {nom: "Andrés", txt: "¿Precio del servicio?"}, {nom: "Paola", txt: "Hola?? nadie responde"}, {nom: "Carlos", txt: "¿Hacen envíos a Neiva?"},
  {nom: "Diana", txt: "Necesito una cotización"}, {nom: "el joyero", txt: "¿Siguen abiertos?"}, {nom: "Sofía", txt: "Les escribí ayer…"}, {nom: "Mateo", txt: "¿Aceptan tarjeta?"}];

const ESCENAS = [
  {nombre: "modoApagado", rotulo: "MODO APAGADO + ENCENDIDO · la pared se apaga, tú quedas a color", dur: 3.4,
    pinta: t => { modoApagado(g, t, {fondo: J(t), t0: 0.5, t1: 3.0, brillo: 0.18});
      palabraEnciende(g, t, {txt: "NADIE", x: 540, y: 640, fs: 330, t0: 0.62, t1: 3.0, cumbre: true});
      if (t >= 0.5 && t < 3.0) _encima113(g, J(t), M(t), "dem1");
      palabraEnciende(g, t, {txt: "te está respondiendo", x: 540, y: 330, fs: 78, fam: "ISI", col: "#00E5CB", halo: "rgba(0,229,203,.35)", t0: 1.25, t1: 3.0}); }},
  {nombre: "palabraBicolor", rotulo: "PALABRA BICOLOR · BLANCA en la pared apagada, COSMOS sobre tu camisa", dur: 2.8,
    pinta: t => { modoApagado(g, t, {fondo: J(t), persona: J(t), mate: M(t), t0: 0.15, brillo: 0.2, rampa: 0.25, soloPared: true});
      palabraBicolor(g, t, {txt: "AUTOMATIZA", t0: 0.35, t1: 2.45, mate: M(t), y: 1340, fs: 300, colPared: "#FFFFFF", colPersona: "#0A0A1A"}); }},
  {nombre: "palabraSandwich", rotulo: "SÁNDWICH · palabra detrás de ti, letra a letra desde el desenfoque", dur: 3.2,
    pinta: t => palabraSandwich(g, t, {fondo: x => modoApagado(x, t, {fondo: J(t), t0: 0, brillo: 0.22, rampa: 0.25}), persona: J(t), mate: M(t), txt: "RESPONDE", t0: 0.25, t1: 2.85, y: 700, fs: 340,
      delante: [{src: IM.wa, x: 790, y: 1560, w: 440, h: 440, blur: 24, al: 0.55, deriva: -1.0}]})},
  {nombre: "posterPalabras", rotulo: "PÓSTER DE JERARQUÍAS · SF + Tusker detrás + Instrument Serif", dur: 3.4,
    pinta: t => posterPalabras(g, t, {fondo: x => modoApagado(x, t, {fondo: J(t), t0: 0, brillo: 0.34, rampa: 0.2, tinte: 0.25}), persona: J(t), mate: M(t), t1: 3.05, bloques: [
      {txt: "tu", voz: "fina", x: 70, y: 700, fs: 84, t0: 0.2, desde: -1},
      {txt: "negocio", voz: "fina", x: 70, y: 792, fs: 84, t0: 0.32, desde: -1},
      {txt: "VENDE", voz: "concepto", x: 540, y: 600, fs: 330, alin: "center", t0: 0.55, desde: 1, detras: true},
      {txt: "mientras", voz: "matiz", x: 1015, y: 790, fs: 100, alin: "right", t0: 1.15, desde: 1, col: "#00E5CB"},
      {txt: "duermes", voz: "matiz", x: 1015, y: 880, fs: 100, alin: "right", t0: 1.3, desde: 1, col: "#00E5CB"}]})},
  {nombre: "cifraAterriza", rotulo: "CIFRA QUE ATERRIZA · saltos, destello y sufijo que recentra", dur: 3.4,
    pinta: t => { modoApagado(g, t, {fondo: J(t), persona: J(t), mate: M(t), t0: 0, brillo: 0.2, rampa: 0.2, soloPared: true});
      g.save(); g.font = "44px SFM"; g.fillStyle = "rgba(255,255,255,.75)"; g.textAlign = "center"; g.globalAlpha = cl((t - 0.5) / 0.2); g.fillText("Lo que pierdes sin responder", 540, 300); g.restore();
      cifraAterriza(g, t, {de: 0, a: 4800000, t0: 0.3, x: 540, y: 470, fs: 190, prefijo: "$", colPrefijo: "#FF2B3A", sufijo: "/mes", fsSuf: 84}); }},
  {nombre: "notiTransforma", rotulo: "NOTIFICACIÓN QUE SE TRANSFORMA · pellizco líquido + luz que te tiñe", dur: 3.4,
    pinta: t => { _pinta113(g, J(t)); luzTine(g, {mate: M(t), col: "#00E5CB", fuerza: 0.28, lado: 1, al: cl((t - 1.55) / 0.3)});
      notiTransforma(g, t, {x: 86, y: 1250, w: 908, t0: 0.25, tc: 1.35, a: {app: "WhatsApp", ini: "W", col: "#25D366", titulo: "Nuevo lead · Laura Gómez", txt: "¿Tienen cita para mañana?"},
        b: {app: "Iteria", ini: "I", col: "#7B5EA7", titulo: "Cita agendada por tu agente", txt: "Mañana · 3:00 p. m."}}); }},
  {nombre: "caosOrden", rotulo: "CAOS → ORDEN · mensajes reales detrás y delante, pila, sistema", dur: 4.6,
    pinta: t => caosOrden(g, t, {fondo: x => modoApagado(x, t, {fondo: J(t), t0: 0.1, brillo: 0.3, rampa: 0.3}), persona: J(t), mate: M(t), mensajes: MSG, t0: 0.1, tPila: 2.0, tOrden: 3.0, n: 22,
      destino: {x: 110, y: 520, w: 860, h: 760, titulo: "Todo en un solo lugar"}})},
  {nombre: "anilloTejido", rotulo: "ANILLO TEJIDO · detrás y delante de ti, con tus herramientas reales", dur: 3.6,
    pinta: t => anilloTejido(g, t, {fondo: x => modoApagado(x, t, {fondo: J(t), t0: 0, brillo: 0.3, rampa: 0.2}), persona: J(t), mate: M(t), cx: 540, cy: 1040, rx: 470, ry: 120, t0: 0.15, dur: 1.0,
      logos: [IM.wa, IM.gmail, IM.meta, IM.google, IM.gpt]})},
  {nombre: "portalCorte", rotulo: "PORTAL DESDE UN DETALLE + CORTE ESCONDIDO POR TU SILUETA", dur: 3.4,
    pinta: t => { const B = x => { modoApagado(x, t, {fondo: J(t), t0: 0, brillo: 0.18, rampa: 0.01}); palabraEnciende(x, t, {txt: "24/7", x: 540, y: 660, fs: 380, t0: 1.0, dur: 0.2}); _encima113(x, J(t), M(t), "dem9"); };
      if (t < 2.45) { if (t < 0.7 + 11 / 30) _pinta113(g, J(t));                 // la toma A sigue viva fuera del círculo mientras se abre
        const lleno = t >= 0.7 && portalDetalle(g, t, {x: 812, y: 1020, t0: 0.7, escena: B});
        if (!lleno) { g.save(); const p = cl((t - 0.15) / 0.2); g.globalAlpha = p * (t < 0.7 ? 1 : 0); g.fillStyle = "#00E5CB"; g.shadowColor = "#00E5CB"; g.shadowBlur = 24; g.beginPath(); g.arc(812, 1020, 12 * eb(p), 0, 7); g.fill(); g.restore(); } }
      else _pinta113(g, J(t));
      corteLente(g, t, {mate: M(t), t0: 2.35, dur: 0.2, dir: -1}); }},
];

const listo = Promise.all([
  ...["64px SFB", "64px SFM", "64px ISI", "64px MB", "64px TG"].map(f => document.fonts.load(f)),
  carga("wa", "medios/logos/whatsapp__simbolo_verde.png"), carga("gmail", "medios/logos/gmail__simbolo.png"), carga("meta", "medios/logos/meta__simbolo.png"),
  carga("google", "medios/logos/google__simbolo.png"), carga("gpt", "medios/logos/chatgpt__simbolo.png"),
  secuencia("juan12", "juan12", 120, "jpg"), secuencia("juan12_m", "juan12_m", 120, "png"),
]);
let actual = ESCENAS[0];
function rotulo(e, i) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.font = "24px SFB"; g.letterSpacing = "2px";
  const txt = `${String(i + 1).padStart(2, "0")} · ${e.rotulo}`, w = Math.min(1040, g.measureText(txt).width + 44);
  g.fillStyle = "rgba(10,10,26,.72)"; g.beginPath(); g.roundRect(540 - w / 2, 1840, w, 50, 25); g.fill();
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 540, 1866, 1000); g.restore();
}
listo.then(() => { window.__evp = {
  fuentes: () => [...document.fonts].map(f => ({familia: f.family, estado: f.status})),
  capa: n => { actual = ESCENAS.find(e => e.nombre === n) || ESCENAS[0]; },
  seek: t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.globalCompositeOperation = "source-over"; g.letterSpacing = "0px";
    g.clearRect(0, 0, 1080, 1920); g.fillStyle = "#000"; g.fillRect(0, 0, 1080, 1920); actual.pinta(t); rotulo(actual, ESCENAS.indexOf(actual)); },
  auditar: () => ({errores: window.__errs}),
}; window.__escenas = ESCENAS.map(e => [e.nombre, e.dur]); });

// Banco de prueba de las recetas de las 113 referencias (componentes/recetas_113.js). Lo renderiza demo/clip.py, sin red.
// Cada escena: {dur, rotulo, f (fuentes del cliente), pinta(t)}. El material está en demo/medios/ (copias locales, sin red).
const g = document.getElementById("c").getContext("2d");
const IM = {}, SEQ = {};
const carga = (k, src) => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; IM[k] = i; });
const secuencia = (k, dir, n, ext) => { SEQ[k] = []; const ps = []; for (let i = 0; i < n; i++) { const im = new Image(); ps.push(new Promise(r => { im.onload = im.onerror = r; })); im.src = `medios/${dir}/${String(i).padStart(3, "0")}.${ext}`; SEQ[k].push(im); } return Promise.all(ps); };
// Cuadro de una secuencia en ida y vuelta (sin salto al repetir).
const cuadro = (k, t) => { const s = SEQ[k], n = s.length, i = Math.floor(t * 30) % (2 * n - 2); return s[i < n ? i : 2 * n - 2 - i]; };

const FUENTES = {
  iteria: {pesada: px => `${px}px MB`, fina: px => `${px}px SFM`, serif: px => `${px}px ISI`, detras: px => `${px}px TG`},
  abogado: {pesada: px => `900 ${px}px INT`, fina: px => `500 ${px}px INT`, serif: px => `${px}px ISI`, detras: px => `${px}px BEB`},
  santa: {pesada: px => `${px}px SFB`, fina: px => `${px}px SFM`, serif: px => `${px}px ISI`, detras: px => `${px}px SFB`},
};
const usa = c => Object.assign(F113, FUENTES[c]);
const NEURAL = "#00E5CB", ORO = "#F1C611";
const PANT = {si: [166, 761], sd: [638, 709], id: [728, 1095], ii: [272, 1232]};

const ESCENAS = [
  {nombre: "antesDespues", rotulo: "ANTES / DESPUÉS · Iteria (vende la edición)", c: "iteria", dur: 3.4,
    pinta: t => antesDespues(g, t, {antes: x => _pinta113(x, cuadro("juan", t)), despues: x => _pinta113(x, cuadro("final", t)), t0: 0.1, acento: NEURAL})},
  {nombre: "chatPantalla", rotulo: "CHAT A PANTALLA COMPLETA · Iteria", c: "iteria", dur: 4.8,
    pinta: t => chatPantalla(g, t, {fondo: x => _pinta113(x, cuadro("juan", t)), nombre: "Laura Gómez", acento: "#FFD400",
      mensajes: [{yo: false, txt: "Hola, ¿tienen cita para mañana?", t0: 0.2, dur: 0.8}, {yo: true, txt: "¡Claro! Tengo 3:00 p. m. y 5:30 p. m. ¿Cuál te sirve?", t0: 1.1, dur: 1.7},
        {yo: false, txt: "Perfecto, a las 3", t0: 3.0, dur: 0.6}],
      notis: [{t0: 3.5, titulo: "Cita agendada", txt: "Mañana · 3:00 p. m.", col: "#25D366", letra: "C"}, {t0: 4.0, titulo: "Pago recibido", txt: "$150.000 COP", col: "#7B5EA7", letra: "$"}]})},
  {nombre: "palabraDetras", rotulo: "PALABRA GIGANTE DETRÁS · Iteria", c: "iteria", dur: 2.9,
    pinta: t => palabraDetras(g, t, {fondo: x => _pinta113(x, cuadro("juan", t)), mate: x => _pinta113(x, cuadro("juan_m", t)), txt: "AGENTE", t0: 0.15, y: 640, fs: 330, col: NEURAL, eco: 1, brillo: 0.5})},
  {nombre: "pantallaCuarto", rotulo: "PANTALLA QUE TIÑE EL CUARTO · Iteria", c: "iteria", dur: 3.6,
    pinta: t => pantallaCuarto(g, t, {fondo: IM.portatil, esquinas: PANT, luz: "#E0A84A", t0: 0, wC: 1280, hC: 820,
      contenido: (x, w, h) => { const im = IM.web, s = w / im.naturalWidth, alto = im.naturalHeight * s, y = -Math.min(alto - h, eio(t / 3.4) * 420); x.drawImage(im, 0, y, w, alto); }})},
  {nombre: "pilaTarjetas", rotulo: "TARJETAS QUE SE APILAN + TOTAL · Iteria", c: "iteria", dur: 4.6,
    pinta: t => { pilaTarjetas(g, t, {fondo: IM.lino, titulo: [{txt: "Un equipo", voz: "p"}, {txt: "TE CUESTA", voz: "g"}], t0: 0.1, acento: "#E5322D",
      items: [{titulo: "Recepcionista", valor: "$1.800.000"}, {titulo: "Community manager", valor: "$2.200.000"}, {titulo: "Vendedor", valor: "$2.000.000"}, {titulo: "Soporte de noche", valor: "$1.900.000"}],
      total: {txt: "al mes", valor: 7900000, pre: "$"}});
      marcaMano(g, t, {tipo: "tachon", x: 150, y: 1190, w: 780, h: 150, t0: 3.6, col: "#E5322D", grosor: 12, semilla: 5}); }},
  {nombre: "interludio", rotulo: "INTERLUDIO + MARCA A MANO · Iteria", c: "iteria", dur: 3.0,
    pinta: t => { interludio(g, t, {txt: "24/7", sub: "tu agente no duerme", t0: 0.1, modo: "blanco", caja: "#D7262E"});
      marcaMano(g, t, {tipo: "flecha", x: 120, y: 1560, x2: 205, y2: 1150, t0: 1.2, col: "#111", grosor: 8, semilla: 2});
      marcaMano(g, t, {tipo: "subrayado", x: 560, y: 1262, w: 300, t0: 1.7, col: "#D7262E", grosor: 9}); }},
  {nombre: "posterObjeto", rotulo: "PÓSTER CON OBJETO · Abogado", c: "abogado", dur: 3.4,
    pinta: t => posterObjeto(g, t, {fondo: IM.mesa, oscuro: 0.35, palabra: "ESTRATEGIA", colPal: ORO, obj: IM.rey, etiqueta: "Defensa penal", sobre: "Lo que nadie te dice", colSobre: "#ffffff", t0: 0.1, acento: ORO, yObj: 1080, hObj: 1060, wObj: 860})},
  {nombre: "triada", rotulo: "TRÍADA CON ZOOM · Abogado", c: "abogado", dur: 2.3,
    pinta: t => triada(g, t, {palabras: ["IMPUTAR", "ACUSAR", "JUZGAR"], t0: 0.1, paso: 0.55, fondo: x => _pinta113(x, cuadro("abogado", t)), acento: ORO})},
  {nombre: "fichaLey", rotulo: "ARTÍCULO DE LA LEY + NÚMERO · Abogado", c: "abogado", dur: 3.6,
    pinta: t => fichaLey(g, t, {fondo: IM.oficina, numero: "239", ley: "Código Penal · Ley 599 de 2000", titulo: "Artículo 239 · Hurto", t0: 0.1, acento: ORO,
      texto: "El que se apodere de una cosa mueble ajena, con el propósito de obtener provecho para sí o para otro…", resaltar: "cosa mueble ajena"})},
  {nombre: "tarjetaHablante", rotulo: "HABLANTE EN TARJETA SOBRE SU ESCRITORIO · Abogado", c: "abogado", dur: 3.6,
    pinta: t => tarjetaHablante(g, t, {fuente: x => _pinta113(x, cuadro("abogado", t)), fondo: IM.mesaRoble, t0: 0.4, t1: 3.0, caja: [110, 420, 860, 1080], etiqueta: "DERECHO PENAL", foco: [0.5, 0.55], acento: ORO})},
  {nombre: "semitono", rotulo: "MUNDO EN SEMITONO, ÉL A COLOR · Abogado", c: "abogado", dur: 2.6,
    pinta: t => { g.save(); const z = 1.04 + 0.02 * t; g.translate(540, 960); g.scale(z, z); g.translate(-540, -960);
      semitono(g, IM.salvador, {celda: 12, mate: IM.salvadorM}); g.restore(); }},
  {nombre: "galeriaLampara", rotulo: "GALERÍA CON LÁMPARA · la constructora 30 años", c: "santa", dur: 3.8,
    pinta: t => galeriaLampara(g, t, {pared: IM.pared, foto: IM.torres, t0: 0.1, anio: "30 años", leyenda: "la constructora · Neiva", gris: true})},
];

const listo = Promise.all([
  ...["64px SFB", "64px SFM", "64px ISI", "64px MB", "900 64px INT", "500 64px INT", "64px TG", "64px BEB"].map(f => document.fonts.load(f)),
  carga("portatil", "medios/img/portatil_cuarto_oscuro.jpg"), carga("web", "medios/img/web_iteria.png"), carga("lino", "medios/img/tela_lino_palma.jpg"),
  carga("mesa", "medios/img/mesa_madera_cenital.jpg"), carga("rey", "medios/img/rey_ajedrez_dorado.png"), carga("oficina", "medios/img/fondo_oficina.jpg"),
  carga("mesaRoble", "medios/img/fondo_mesa.jpg"), carga("salvador", "medios/img/lug_salvador.jpg"), carga("salvadorM", "medios/img/lug_salvador_m.png"),
  carga("pared", "medios/img/pared_boiserie_lampara.jpg"), carga("torres", "medios/img/sl_torres.jpg"),
  secuencia("juan", "juan", 88, "jpg"), secuencia("juan_m", "juan_m", 88, "png"), secuencia("final", "final", 89, "jpg"), secuencia("abogado", "abogado", 78, "jpg"),
]);
let actual = ESCENAS[0];
function rotulo(e, i) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.font = "26px SFB"; g.letterSpacing = "3px";
  const txt = `${String(i + 1).padStart(2, "0")} · ${e.rotulo}`, w = g.measureText(txt).width + 44;
  g.fillStyle = "rgba(0,0,0,.62)"; g.beginPath(); g.roundRect(540 - w / 2, 1836, w, 52, 26); g.fill();
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 540, 1863); g.restore();
}
listo.then(() => { window.__evp = {
  fuentes: () => [...document.fonts].map(f => ({familia: f.family, estado: f.status})),
  capa: n => { actual = ESCENAS.find(e => e.nombre === n) || ESCENAS[0]; },
  seek: t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.globalCompositeOperation = "source-over"; g.letterSpacing = "0px";
    g.clearRect(0, 0, 1080, 1920); g.fillStyle = "#000"; g.fillRect(0, 0, 1080, 1920); usa(actual.c); actual.pinta(t); rotulo(actual, ESCENAS.indexOf(actual)); },
  auditar: () => ({errores: window.__errs}),
}; window.__escenas = ESCENAS.map(e => [e.nombre, e.dur]); });

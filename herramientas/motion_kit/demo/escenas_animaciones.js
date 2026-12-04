// Banco de prueba del MOTOR DE ANIMACIONES DE TEXTO (componentes/animaciones.js), sacado del estudio visual del 28-nov.
// 7 analistas · 40 refs · ~460 lupas a 30 cps.
// Material:
//   · Juan en VIDEO 12, con su mate → escenas de Iteria, con la palabra detrás de la cabeza;
//   · el dron y la sala de la constructora → escenas de la constructora.
// Lo renderiza demo/clip.py con BANCO=animaciones, sin red. Cada marca va con SUS colores; las cifras son DE EJEMPLO.
const g = document.getElementById("c").getContext("2d");
const IM = {}, SEQ = {};
const carga = (k, src) => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; IM[k] = i; });
const secuencia = (k, dir, n, ext) => { SEQ[k] = []; const ps = []; for (let i = 0; i < n; i++) { const im = new Image(); ps.push(new Promise(r => { im.onload = im.onerror = r; })); im.src = `medios/${dir}/${String(i).padStart(3, "0")}.${ext}`; SEQ[k].push(im); } return Promise.all(ps); };
const cuadro = (k, t) => { const s = SEQ[k], n = s.length, i = Math.floor(t * 30) % (2 * n - 2); return s[i < n ? i : 2 * n - 2 - i]; };
const J = t => cuadro("juan12", t), M = t => cuadro("juan12_m", t), D1 = t => cuadro("d1", t), D3 = t => cuadro("d3", t), IN = t => cuadro("in", t);
const IT = {void: "#000000", cosmos: "#0A0A1A", neural: "#00E5CB", synapsis: "#7B5EA7", blanco: "#FFFFFF"};
// Juan con la pared apagada (las refs apagan el fondo antes de la palabra grande); la persona va ENCIMA del texto
const juanApagado = (t, b = 0.32) => modoApagado(g, t, {fondo: J(t), persona: J(t), mate: M(t), t0: 0, brillo: b, rampa: 0.15, soloPared: true});
const juanEncima = (t, k = "pe") => _encima113(g, J(t), M(t), k);
const oscurece = (a, h = 1920) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, `rgba(18,28,46,${a})`); gr.addColorStop(1, "rgba(18,28,46,0)"); g.save(); g.fillStyle = gr; g.fillRect(0, 0, 1080, h); g.restore(); };
const plano = (a) => { g.save(); g.fillStyle = `rgba(18,28,46,${a})`; g.fillRect(0, 0, 1080, 1920); g.restore(); };
const ejemplo = () => { g.save(); g.font = "24px SLR"; g.letterSpacing = "5px"; const w = g.measureText("DATOS DE EJEMPLO").width + 36; g.fillStyle = "rgba(18,28,46,.7)"; g.beginPath(); g.roundRect(1040 - w, 96, w, 48, 24); g.fill(); g.fillStyle = "#fff"; g.textBaseline = "middle"; g.fillText("DATOS DE EJEMPLO", 1058 - w, 121); g.restore(); };
const A = (t, o) => animaTexto(g, t, o);

const ESCENAS = [
  // ---------------- ITERIA (Juan, VIDEO 12) ----------------
  {nombre: "vidrioJuan", rotulo: "LETRA CRISTALINA · se enfoca detrás de la cabeza, brillo que barre y se EVAPORA (V06 · VIDEO 12)", dur: 2.6,
    pinta: t => { juanApagado(t, 0.3); { const gr = g.createRadialGradient(540, 700, 40, 540, 700, 560); gr.addColorStop(0, "rgba(255,255,255,.26)"); gr.addColorStop(1, "rgba(255,255,255,0)"); g.save(); g.fillStyle = gr; g.fillRect(0, 0, 1080, 1920); g.restore(); }   // una sola luz detrás: el vidrio necesita algo claro que refractar
      A(t, {txt: "AUTOMATICE", fam: "SLB", peso: "heavy", fs: 250, x: 540, y: 790, acabado: {tipo: "vidrio", tinte: "rgba(0,229,203,.05)", brR: 1.7, frost: 0.13}, entrada: "enfoque", vida: "barre", t0: 0.18, t1: 2.2, salida: "evapora"});
      juanEncima(t, "ev");   // lo chico DELANTE de la persona
      A(t, {txt: "deja que la IA", fam: "SLLI", fs: 76, x: 120, y: 585, alin: "left", dir: [0, 0], entrada: "entinta", t0: 0.02, t1: 2.2, salida: "evapora", colIni: IT.synapsis}); }},
  {nombre: "caeCuadro", rotulo: "CAE DEL TAMAÑO DEL CUADRO · detrás de la cabeza + lengüeta de brillo (DgK9 @0,07 · DeZO)", dur: 2.4,
    pinta: t => { juanApagado(t);
      A(t, {txt: "CLIENTES", fam: "SLB", peso: "heavy", fs: 230, x: 540, y: 760, entrada: "cae", vida: "lengueta", t0: 0.22, t1: 2.1, salida: "sube"});
      juanEncima(t, "e1");   // lo chico DELANTE de la persona
      A(t, {txt: "deja de perder", fam: "SLLI", fs: 74, x: 120, y: 585, alin: "left", dir: [0, 0], entrada: "entinta", t0: 0.02, t1: 2.1, salida: "sube", colIni: IT.synapsis}); }},
  {nombre: "golpeEsquirlas", rotulo: "GOLPE DESDE LA CÁMARA · sale en ESQUIRLAS (DeSBB @2,80)", dur: 2.2,
    pinta: t => { juanApagado(t, 0.28);
      A(t, {txt: "AHORA", fam: "SLB", peso: "heavy", fs: 330, x: 540, y: 820, entrada: "golpe", vida: "respira", t0: 0.18, t1: 1.6, salida: "esquirlas", pops: []});
      juanEncima(t, "e2");   // lo chico DELANTE de la persona
      A(t, {txt: "empieza", fam: "SLLI", fs: 80, x: 130, y: 590, alin: "left", dir: [0, 0], entrada: "entinta", t0: 0.05, t1: 1.75, salida: "sube", colIni: IT.synapsis}); }},
  {nombre: "volteo", rotulo: "VOLTEO 3D DESDE DETRÁS DE LA CABEZA · pasa de detrás a delante en el cuadro 6 (DdZw @5,13)", dur: 2.2,
    pinta: t => { juanApagado(t, 0.3); const f = (t - 0.2) * 30;
      if (f >= 6) juanEncima(t, "e3");                                  // a partir del cuadro 6 la palabra queda DELANTE
      A(t, {txt: "RESPONDE", fam: "SLB", peso: "heavy", fs: 210, x: 540, y: 1180, entrada: "volteo", vida: "deriva", t0: 0.2, t1: 1.9, salida: "sigue"});
      if (f < 6) juanEncima(t, "e3");
      A(t, {txt: "por ti, 24 horas", fam: "SLLI", fs: 72, x: 540, y: 1290, dir: [0, -1], entrada: "entinta", t0: 0.55, t1: 1.9, salida: "sigue", colIni: IT.synapsis}); }},
  {nombre: "letraEstela", rotulo: "LETRA A LETRA CON ESTELA · Heavy Italic · sale en ECO (Df-5 @0,33 · @1,23)", dur: 2.2,
    pinta: t => { juanApagado(t, 0.25);
      A(t, {txt: "iteria.ai", fam: "SLHI", fs: 220, x: 540, y: 760, entrada: "estela", vida: "deriva", t0: 0.1, t1: 1.85, salida: "eco"});
      juanEncima(t, "e4"); }},
  {nombre: "decodifica", rotulo: "DECODIFICADOR · letras al azar que se fijan en desorden (Ddew @22,23)", dur: 2.2,
    pinta: t => { juanApagado(t, 0.22);
      A(t, {txt: "AUTOMÁTICO", fam: "SLB", peso: "heavy", fs: 175, x: 540, y: 770, col: IT.neural, entrada: "decodifica", vida: "late", glowR: 26, t0: 0.12, t1: 1.9, salida: "baja"});
      juanEncima(t, "e5");   // lo chico DELANTE de la persona
      A(t, {txt: "es", fam: "SLLI", fs: 80, x: 150, y: 620, alin: "left", dir: [0, 0], entrada: "entinta", t0: 0.02, t1: 1.9, salida: "baja", colIni: IT.synapsis}); }},
  {nombre: "lineaLuz", rotulo: "REVELADO POR LÍNEA DE LUZ · NEURAL · el glow se apaga (DaLd @0,13)", dur: 2.2,
    pinta: t => { juanApagado(t, 0.2);
      A(t, {txt: "AGENTES", fam: "SLB", peso: "heavy", fs: 250, x: 540, y: 770, col: IT.blanco, glowCol: IT.neural, glowR: 40, entrada: "lineaLuz", vida: "deriva", t0: 0.12, t1: 1.9, salida: "sube"});
      A(t, {txt: "que trabajan por ti", fam: "SLLI", fs: 70, x: 540, y: 860, dir: [0, -1], entrada: "entinta", t0: 0.55, t1: 1.9, salida: "sube", colIni: IT.synapsis});
      juanEncima(t, "e6"); }},
  // ---------------- LA CONSTRUCTORA (dron y sala) ----------------
  {nombre: "vidrioColina", rotulo: "LETRA CRISTALINA sobre el dron · sube, lengüeta de brillo y se evapora", dur: 2.6,
    pinta: t => { _pinta113(g, D1(t)); oscurece(0.45, 1100);
      A(t, {txt: "Altos de la", fam: "SLLI", fs: 84, x: 110, y: 480, alin: "left", dir: [0, -1], entrada: "entinta", t0: 0.02, t1: 2.2, salida: "evapora", colIni: SL.marino});
      A(t, {txt: "COLINA", fam: "SLB", peso: "heavy", fs: 300, x: 540, y: 720, acabado: {tipo: "vidrio"}, entrada: "sube", vida: "lengueta", t0: 0.12, t1: 2.2, salida: "evapora"}); }},
  {nombre: "letrasAgua", rotulo: "LETRAS DE AGUA · cada letra es vidrio 2–4 cuadros y se vuelve blanca (sl30·534521 @1,37)", dur: 2.4,
    pinta: t => { _pinta113(g, D3(t)); oscurece(0.4, 1000);
      A(t, {txt: "FRESCURA", fam: "SLB", peso: "heavy", fs: 230, x: 540, y: 700, acabado: {tipo: "vidrio", solidifica: [16, 4]}, entrada: "ensambla", vida: "deriva", dir: [0, -1], t0: 0.1, t1: 2.1, salida: "sube"});
      A(t, {txt: "todo el año", fam: "SLLI", fs: 84, x: 540, y: 800, dir: [0, -1], entrada: "entinta", t0: 0.75, t1: 2.1, salida: "sube", colIni: SL.marino}); }},
  {nombre: "tren", rotulo: "TREN CON FRENADA · entra de lado y sube, nunca para · sale en TIJERA (DgP3 @0,00 · @60,75)", dur: 2.4,
    pinta: t => { _pinta113(g, D1(t)); oscurece(0.55, 1100);
      A(t, {txt: "ALTOS DE", fam: "SLB", peso: "heavy", fs: 165, anchoMax: 860, x: 540, y: 560, entrada: "tren", vida: "deriva", t0: 0.05, t1: 2.05, salida: "tijera", lado: -1});
      A(t, {txt: "LA COLINA", fam: "SLB", peso: "heavy", fs: 190, anchoMax: 880, x: 540, y: 740, entrada: "tren", vida: "deriva", t0: 0.12, t1: 2.05, salida: "tijera", lado: 1, col: SL.rojo}); }},
  {nombre: "puerta", rotulo: "PUERTA GIRATORIA · giro 3D en Y desde el borde (DfIP1 @0,10)", dur: 2.3,
    pinta: t => { _pinta113(g, D3(t)); oscurece(0.55, 1100);
      A(t, {txt: "CONFIANZA", fam: "SLB", peso: "heavy", fs: 175, anchoMax: 900, x: 80, y: 640, alin: "left", col: SL.rojo, entrada: "puerta", vida: "deriva", t0: 0.1, t1: 2.0, salida: "sigue"});
      A(t, {txt: "que construye", fam: "SLLI", fs: 80, x: 92, y: 745, alin: "left", dir: [1, 0], entrada: "entinta", t0: 0.45, t1: 2.0, salida: "sigue", colIni: SL.marino}); }},
  {nombre: "relevoFranjas", rotulo: "BARRIDO CON ESTELA → RELEVO EN FRANJAS → la nueva entra igual (DgNK @0,00 · @15,37)", dur: 2.4,
    pinta: t => { _pinta113(g, IN(t)); oscurece(0.5, 1000);
      A(t, {txt: "SALA", fam: "SLB", peso: "heavy", fs: 260, x: 540, y: 700, entrada: "barrido", vida: "deriva", t0: 0.1, t1: 1.05, salida: "franjas"});
      A(t, {txt: "COMEDOR", fam: "SLB", peso: "heavy", fs: 230, x: 540, y: 700, entrada: "barrido", vida: "deriva", t0: 1.1, t1: 2.15, salida: "sigue"}); }},
  {nombre: "saltoCTA", rotulo: "LETRAS QUE SALTAN + BAILAN · el CTA (Dfmt @19,67 · @14,4)", dur: 2.4,
    pinta: t => { _pinta113(g, D1(t)); plano(0.35);
      A(t, {txt: "comenta", fam: "SLLI", fs: 90, x: 150, y: 860, alin: "left", dir: [0, 0], entrada: "entinta", t0: 0.02, t1: 2.15, salida: "baja", colIni: SL.marino});
      A(t, {txt: "PRADOS", fam: "SLB", peso: "heavy", fs: 280, x: 540, y: 1060, col: SL.rojo, entrada: "salto", vida: "bailan", t0: 0.18, t1: 2.15, salida: "baja"}); }},
  {nombre: "cierra", rotulo: "TRACKING QUE SE CIERRA (1 em → 0) + lengüeta de brillo (8718 @6,47 · DeZO)", dur: 2.3,
    pinta: t => { _pinta113(g, D3(t)); oscurece(0.6, 1100);
      A(t, {txt: "norte de", fam: "SLLI", fs: 80, x: 160, y: 545, alin: "left", dir: [0, 0], entrada: "entinta", t0: 0.05, t1: 2.0, salida: "sube", colIni: SL.marino});
      A(t, {txt: "NEIVA", fam: "SLB", peso: "heavy", fs: 300, x: 540, y: 780, entrada: "cierra", vida: "lengueta", t0: 0.1, t1: 2.0, salida: "sube"}); }},
  {nombre: "focoSePasa", rotulo: "ENFOQUE DE LENTE · «el foco se pasa» al bloque nuevo (1086… @17,40 · @6,37)", dur: 2.6,
    pinta: t => { _pinta113(g, D1(t)); oscurece(0.55, 1100);
      A(t, {txt: "VISTA", fam: "SLB", peso: "heavy", fs: 280, x: 540, y: 620, entrada: "enfoque", vida: "achica", t0: 0.1, t1: 1.15, salida: "baja"});
      A(t, {txt: "a la ciudad", fam: "SLLI", fs: 84, x: 540, y: 860, entrada: "enfoque", vida: "achica", t0: 1.05, t1: 2.3, salida: "desenfoque"});
      A(t, {txt: "TUYA", fam: "SLB", peso: "heavy", fs: 300, x: 540, y: 780 - 80, col: SL.rojo, entrada: "enfoque", vida: "achica", t0: 1.15, t1: 2.3, salida: "desenfoque"}); }},
  {nombre: "cifraCamara", rotulo: "CIFRA DESDE LA CÁMARA · acelera y frena en seco con destello (DdHg @3,17)", dur: 2.4,
    pinta: t => { _pinta113(g, D3(t)); plano(0.42);
      A(t, {txt: "120", fam: "SLB", peso: "heavy", fs: 420, x: 540, y: 900, entrada: "desdeCamara", vida: "respira", t0: 0.05, t1: 2.1, salida: "sube"});
      A(t, {txt: "familias ya viven aquí", fam: "SLLI", fs: 76, x: 540, y: 1010, dir: [0, 0], entrada: "entinta", t0: 0.62, t1: 2.1, salida: "sube", colIni: SL.marino}); ejemplo(); }},
  {nombre: "cascadaEntinta", rotulo: "SE ENTINTA Y SUBE · de azul marino a blanco, la forma antes que el color (DfpCSOvC83M @4,03)", dur: 2.4,
    pinta: t => { _pinta113(g, IN(t + 1)); oscurece(0.55, 1100);
      A(t, {txt: "tu primer", fam: "SLLI", fs: 84, x: 130, y: 590, alin: "left", entrada: "entinta", t0: 0.05, t1: 2.1, salida: "sube", colIni: SL.marino, pops: [0.25, 0.5]});
      A(t, {txt: "Hogar", fam: "SLB", peso: "heavy", fs: 250, x: 120, y: 760, alin: "left", entrada: "entinta", t0: 0.25, t1: 2.1, salida: "sube", colIni: SL.marino, pops: [0.5]});
      A(t, {txt: "en el norte", fam: "SLLI", fs: 84, x: 960, y: 850, alin: "right", entrada: "entinta", t0: 0.5, t1: 2.1, salida: "sube", colIni: SL.marino}); }},
  {nombre: "destelloFoto", rotulo: "NACE DEL DESTELLO con la ESCENA DENTRO de la letra + brillo que barre (DdHg @0,93)", dur: 2.4,
    pinta: t => { g.fillStyle = SL.marino; g.fillRect(0, 0, 1080, 1920);
      A(t, {txt: "ESTRENA", fam: "SLB", peso: "heavy", fs: 250, x: 540, y: 900, acabado: {tipo: "foto", img: D1(t), desliza: 0}, entrada: "destello", vida: "barre", t0: 0.1, t1: 2.1, salida: "desenfoque"});
      A(t, {txt: "tu apartamento", fam: "SLLI", fs: 80, x: 540, y: 1000, dir: [0, 0], entrada: "entinta", t0: 0.45, t1: 2.1, salida: "desenfoque", colIni: SL.marino}); }},
  {nombre: "ensamblaOla", rotulo: "ENSAMBLADO DESDE ABAJO letra a letra + OLA ROJA por letra (R5 @13,83 · DgNK @4,33)", dur: 2.6,
    pinta: t => { _pinta113(g, D3(t)); oscurece(0.6, 1100);
      A(t, {txt: "ENTREGADO", fam: "SLB", peso: "heavy", fs: 200, x: 540, y: 720, entrada: "ensambla", t0: 0.1, t1: 2.3, salida: "sube"});
      A(t, {txt: "ENTREGADO", fam: "SLB", peso: "heavy", fs: 200, x: 540, y: 720, entrada: "seco", vida: "ola", acento: SL.rojo, t0: 0.6, t1: 2.3, salida: "sube", col: "rgba(255,255,255,0)"});
      A(t, {txt: "a tiempo", fam: "SLLI", fs: 84, x: 540, y: 820, dir: [0, 0], entrada: "entinta", t0: 0.5, t1: 2.3, salida: "sube", colIni: SL.marino}); }},
];

const listo = Promise.all([
  ...["64px SLB", "64px SLM", "64px SLR", "64px SLLI", "64px SLTI", "64px SLSI", "64px SLHI"].map(f => document.fonts.load(f)),
  secuencia("juan12", "juan12", 120, "jpg"), secuencia("juan12_m", "juan12_m", 120, "png"),
  secuencia("d1", "sl_dron1", 120, "jpg"), secuencia("d3", "sl_dron3", 120, "jpg"), secuencia("in", "sl_interior", 120, "jpg"),
]);
let actual = ESCENAS[0];
function rotulo(e, i) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.globalCompositeOperation = "source-over"; g.font = "24px SLB"; g.letterSpacing = "1px";
  const txt = `${String(i + 1).padStart(2, "0")} · ${e.rotulo}`, w = Math.min(1040, g.measureText(txt).width + 44);
  g.fillStyle = "rgba(10,10,26,.8)"; g.beginPath(); g.roundRect(540 - w / 2, 1840, w, 50, 25); g.fill();
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(txt, 540, 1866, 1000); g.restore();
}
listo.then(() => { window.__evp = {
  fuentes: () => [...document.fonts].map(f => ({familia: f.family, estado: f.status})),
  capa: n => { actual = ESCENAS.find(e => e.nombre === n) || ESCENAS[0]; },
  seek: t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.globalCompositeOperation = "source-over"; g.letterSpacing = "0px"; g.shadowBlur = 0;
    g.clearRect(0, 0, 1080, 1920); g.fillStyle = "#000"; g.fillRect(0, 0, 1080, 1920); actual.pinta(t); rotulo(actual, ESCENAS.indexOf(actual)); },
  auditar: () => ({errores: window.__errs}),
}; window.__escenas = ESCENAS.map(e => [e.nombre, e.dur]); });

// ================= ESCENAS (EJEMPLO del VIDEO 5: reescribir por video) =================
const ESC = [
  {a: 0, b: T(55) - 0.1, fondo: null, pers: "full", linea: 1},
  {a: T(55) - 0.1, b: T(78) - 0.1, fondo: "oscuro", pers: "pip", wa: 1},
  {a: T(78) - 0.1, b: T(97) - 0.1, fondo: "oscuro", pers: "arriba", notis: 1},
  {a: T(97) - 0.1, b: T(112) - 0.1, fondo: "oscuro", pers: null, img: "recepcionista_androide", op: 1, secre: 1},
  {a: T(112) - 0.1, b: T(139) - 0.1, fondo: "oscuro", pers: "pip", wa: 2},
  {a: T(139) - 0.1, b: T(145) - 0.1, fondo: null, pers: "full", risa: 1},
  {a: T(145) - 0.1, b: T(161) - 0.1, fondo: null, pers: "full", orgullo: 1},
  {a: T(161) - 0.1, b: T(180) - 0.1, fondo: "oscuro", pers: null, capas: 1},
  {a: T(180) - 0.1, b: T(196) - 0.1, fondo: null, pers: "full", encuesta: 1},
  {a: T(196) - 0.1, b: T(213) - 0.1, fondo: "oscuro", pers: "pip", img: "robot_viejo_abc", op: 0.4, wa: 3},
  {a: T(213) - 0.1, b: T(232) - 0.1, fondo: "oscuro", pers: "pip", wa: 4},
  {a: T(232) - 0.1, b: VIDEO_FIN, fondo: "oscuro", pers: "pip", img: "apreton_venta", op: 0.45, wa: 5, notiFin: 1},
  {a: VIDEO_FIN, b: 1e9, fondo: "sLogo", pers: null, fin: 1},
];
const RECT = {full: [0, 0, 1080, 1920, 0], arriba: [90, 150, 900, 960, 46], der: [530, 340, 490, 880, 42], pip: [26, 1250, 226, 330, 36]};
const escena = t => ESC.find(e => t >= e.a && t < e.b) || ESC[ESC.length - 1];
const TR = 0.32;

// centro vertical del subtítulo por escena (regla: centrado y en zona segura 230–1150; nunca abajo)
function YC(E) { const i = ESC.indexOf(E); return [1060, 250, 840, 1080, 250, 760, 1060, 230, 900, 250, 250, 250, 760][i] ?? 1000; }
// textos detrás de la cabeza (necesitan mates.py en ese tramo)
const BH = [{a: T(147) - 0.08, b: T(147) + 0.85, html: '<span style="font:300px/1 ISI;letter-spacing:-.03em;color:#00E5CB">orgullo</span>', alto: 300}];

// datos de componentes del kit para ESTE video
const NOTI = [["Clínica estética", "¿Cómo funciona su agente de WhatsApp?", 82], ["Inmobiliaria", "Queremos uno para responder 24/7", 86], ["Restaurante", "¿Cuánto cuesta el sistema?", 89], ["Constructora", "¿Se siente humano?", 93]];
const CAPAS = [["01", "WhatsApp", "#00E5CB"], ["02", "Tono humano", "#7B5EA7"], ["03", "Memoria del cliente", "#ffffff"], ["04", "Datos de tu empresa", "#00E5CB"], ["05", "Cierre de ventas", "#FF2B3A"]];
const NOTI_FIN = {titulo: "Iteria · Agente WhatsApp", txt: "Nueva venta cerrada ✓  Visita del sábado", t: () => T(234) + 0.7};

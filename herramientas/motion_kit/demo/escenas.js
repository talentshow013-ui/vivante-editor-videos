// Escenas de prueba: una por receta. probar.py usa cada nombre como «capa» y renderiza los tiempos de TIEMPOS.
const g = document.getElementById("c").getContext("2d"), ISO = new Image(); ISO.src = "../plantilla/comp/iteria.png";
const ESCENAS = {
  aurora: t => { aurora(g, t); },
  fraseDosVoces: t => { aurora(g, t); fraseDosVoces(g, t, {palabras: [{txt: "Tu", voz: "sans", t0: 0.1}, {txt: "agente", voz: "sans", t0: 0.35}, {txt: "nunca duerme", voz: "serif", t0: 0.7}], y: 980, fs: 104, t1: 2.6}); },
  rankingRevela: t => { g.fillStyle = PAL_IT.cosmos; g.fillRect(0, 0, 1080, 1920); g.fillStyle = "#fff"; g.font = "64px SFB"; g.textAlign = "center"; g.fillText("Herramientas IA", 540, 400); g.textAlign = "left";
    rankingRevela(g, t, {t0: 0, items: [{nombre: "Agente WhatsApp", tag: "TOP", tono: "top"}, {nombre: "CRM con IA", tag: "SIRVE", tono: "sirve"}, {nombre: "Chatbot de menú", tag: "EVÍTALA", tono: "evita"}, {nombre: "Voz con IA", tag: "TOP", tono: "top"}]}); },
  penduloBarrido: t => { penduloBarrido(g, t, {preguntas: ["¿Contestas\ntarde?", "¿Pierdes\nclientes?"], respuesta: "Lo hace\ntu agente", img: ISO}); },
  tecleoGrande: t => { g.fillStyle = PAL_IT.cosmos; g.fillRect(0, 0, 1080, 1920); tecleoGrande(g, t, {txt: "Activa tu agente hoy", t0: 0.1, acentos: ["agente"]}); },
  marcoHUD: t => { aurora(g, t, {fuerza: 0.35}); marcoHUD(g, t, {seccion: 3, total: 7, titulo: "Responde por WhatsApp"}); fraseDosVoces(g, t, {palabras: [{txt: "Responde", voz: "sans", t0: 0.4}, {txt: "en segundos", voz: "serif", t0: 0.75}], y: 980, fs: 92}); },
  listaVidrio3D: t => { aurora(g, t, {fuerza: 0.4}); listaVidrio3D(g, t, {t0: 0.1, filas: [{nombre: "Laura Gómez", rol: "Pidió cita · 9:41", estado: "Agendada", color: "#7B5EA7"}, {nombre: "Carlos Ruiz", rol: "Preguntó precios", estado: "Respondido", color: "#2E8C83"}, {nombre: "Ana Torres", rol: "Nuevo lead · Instagram", estado: "Nuevo", color: "#5A4A8A"}, {nombre: "Diego Paz", rol: "Pago confirmado", estado: "Cerrado", color: "#3B3B55"}]}); },
};
let actual = "aurora";
const listo = Promise.all(["64px SFB", "64px SFM", "64px ISI"].map(f => document.fonts.load(f))).then(() => new Promise(r => ISO.complete ? r() : (ISO.onload = ISO.onerror = r)));
listo.then(() => { window.__evp = {
  fuentes: () => [...document.fonts].map(f => ({familia: f.family, estado: f.status})),
  capa: n => { actual = n; },
  seek: t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.clearRect(0, 0, 1080, 1920); ESCENAS[actual](t); },
  auditar: () => ({errores: window.__errs}),
}; });

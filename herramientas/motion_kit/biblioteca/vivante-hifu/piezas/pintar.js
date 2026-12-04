  TEL.style.display = "none"; pintarNotis(t, E, uiB); document.body.style.transform = "";
  const cvEl = $("#cv"), peEl = $("#pers"); cvEl.style.filter = peEl.style.filter = ""; cvEl.style.transform = peEl.style.transform = ""; cvEl.style.opacity = peEl.style.opacity = "";
  for (const f of frases) f.el.style.display = "none";
  // ================= VIVANTE · «Ultrahifu» v4 (1-dic noche) = la v2 (Juan: «me gustó más la versión 2, los efectos de la letra») + lo que pidió sobre la v3:
  // · letras MÁS GRANDES (SF Pro Bold −4,5 %) · subtítulos SIEMPRE en la misma zona, como la skill de 70 mil: en sus tomas arriba y detrás de ella, en el B-roll al centro («unas me las haces arriba, otras abajo»)
  // · bolitas con ÍCONO de colores que brillan, como la Dra. Evelyn · RESULTADOS mucho más grandes: tarjeta que gira y da vueltas (la jefe: «que los cambios se vean mucho más grandes»)
  // COBERTURA subs=- grandes=0-56,58-72 (el «en» de 20,48 s va dentro de la isla)
  const BOR = VV.bor, BLA = VV.blanco, SOMB = {c: "rgba(40,8,14,.52)", blur: 24, dy: 5}, K = {col: BLA, sombra: SOMB}, AURA = VV_AURA;
  const W = (i, o = {}) => ({txt: (o.txt ?? PAL[i].texto).replace(/[.,]/g, ""), t: T(i), fam: "SLB", fs: 96, trk: -0.045, ...o});
  const FIT = (txt, fam, fs, ancho = 960) => Math.min(fs, Math.floor(fs * ancho / Math.max(1, _mideNov(txt, fam, fs))));   // lo más grande que quepa
  const persona = () => { fctx.save(); personaEncima(fctx); fctx.restore(); };
  const cielo = (al = 0.32) => { const gr = fctx.createLinearGradient(0, 0, 0, 860); gr.addColorStop(0, `rgba(45,12,18,${al})`); gr.addColorStop(0.6, `rgba(45,12,18,${al * 0.45})`); gr.addColorStop(1, "rgba(45,12,18,0)"); fctx.save(); fctx.fillStyle = gr; fctx.fillRect(0, 0, 1080, 860); fctx.restore(); };
  const A = (txt, o) => animaTexto(fctx, t, {txt, x: 540, alin: "center", fam: "SLB", vida: "deriva", salida: "dgp3Tijera", ...K, ...o, fs: FIT(txt, o.fam || "SLB", o.fs || 120, o.ancho || 960)});
  const YB = 1170;   // zona del B-roll (siempre la misma)
  sacudidaGlow(t, [[T(4) + 0.05, 9], [T(24) + 0.04, 8], [T(50) + 0.02, 7], [T(72) + 0.05, 7]]);

  // ================= 1 · GANCHO (0–2,99): «ultrahifu» GIGANTE detrás de su cabeza, letra a letra (#2) → se va hacia arriba · PILA arriba, detrás de ella:
  // «no busca» llega por la IZQUIERDA · «cambiarte» serif BORGOÑA sube y se TACHA · «el rostro» llega por la DERECHA y queda detrás de su cabeza =================
  if (E.gancho) luego(() => { cielo(0.36);
    const fsU = Math.min(360, Math.floor(360 * 940 / _vvMide("ultrahifu", "SLB", 360, -0.045))), yU = 610;
    enPlano(fctx, () => { vvTeclea(fctx, t, {txt: "ultrahifu", x: 540, y: yU, fam: "SLB", fs: fsU, trk: -0.045, alin: "center", col: BLA, sombra: SOMB, t0: T(1) - 0.03, paso: 0.042, t1: T(2) - 0.06, sube: 30, salSube: 60});
      vvFrase(fctx, t, {lineas: [[W(0, {txt: "el", fam: "SLSI", fs: 90, trk: -0.02})]], x: 540 - _vvMide("ultrahifu", "SLB", fsU, -0.045) / 2 + 8, y: yU - fsU * 0.78, alin: "left", col: BLA, sombra: SOMB, t1: T(2) - 0.06}); });
    persona();
    // v4 (Juan: «acerca la imagen y en el espacio de la derecha van saliendo los subtítulos 1, 2, abajo, como el carrusel de la doctora»): la cámara se acerca y la corre a la IZQUIERDA (esc.js · ENC) →
    // columna a la DERECHA (x 590), una línea debajo de otra: «no busca» → «cambiarte» serif borgoña tachada → «el rostro»
    A("no busca", {x: 565, alin: "left", y: 640, fs: 130, ancho: 430, t0: T(2) - 1 / 30, t1: 2.88, entrada: "estelaDer", lado: 1, salida: "sube"});
    const L = vvFrase(fctx, t, {lineas: [[W(4, {fam: "ISI", fs: FIT("cambiarte", "ISI", 230, 400), trk: -0.03})]], x: 565, y: 810, alin: "left", col: BOR, sombra: AURA, sube: 44, t1: 2.88});
    const c = L && L[0]; if (c) vvTacha(fctx, t, {t0: T(4) + 0.30, t1: 2.88, x0: c.x - 14, x1: c.x + c.ancho + 14, y0: c.y - c.fs * 0.27, y1: c.y - c.fs * 0.31, col: BLA, ancho: 12});
    A("el rostro", {x: 565, alin: "left", y: 950, fs: 130, ancho: 430, t0: T(5) - 1 / 30, t1: 2.88, entrada: "sube", salida: "evapora"});
  });

  // ================= 2 · LA PIEL POR DENTRO (2,99–4,70, su 3D): «lo que busca este» CAE · «tratamiento es» GIGANTE sube en OLA (zona de arriba, como en sus tomas) =================
  if (E.piel) luego(() => {
    A("lo que busca este", {y: 300, fs: 110, t0: T(7) - 1 / 30, t1: 4.62, entrada: "cae", salida: "evapora"});
    A("tratamiento es", {y: 500, fs: 220, fam: "ISI", track: -0.03, t0: T(11) - 1 / 30, t1: 4.62, entrada: "sube", vida: "ola", salida: "evapora"});
  });

  // ================= 3 · BOLITAS (4,70–9,32): alejamiento + destello · par Glow «que tengas un / rostro» · bolitas con ÍCONO de colores que brillan · «contigo» borgoña detrás de su cabeza =================
  if (E.bolitas) luego(() => { cielo(0.32);
    if (t < T(17) + 0.1) parGlow(fctx, t, {arriba: "que tengas un", grande: "rostro", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 280, estilo: "vivante", x: 540, y: 450, t0: T(13), t1: T(17) - 0.1, anchoMax: 960, brillo: T(16) + 0.1});
    enPlano(fctx, () => vvFrase(fctx, t, {lineas: [[W(24, {fam: "ISI", fs: 290, trk: -0.03})]], x: 540, y: 560, col: BOR, sombra: AURA, sube: 54, t1: 9.24, salSube: 30}));
    persona();
    vvBolitas(fctx, t, {y: 1318, r: 66, t1: T(24) - 0.06, items: [{ico: "firme", kick: "más", txt: "firme", t: T(17), tTxt: T(18), col: BOR}, {ico: "definido", kick: "más", txt: "definido", t: T(19), tTxt: T(20), col: "#C25A6E"},
      {ico: "alineado", kick: "y más", txt: "alineado", t: T(21), tTxt: T(23), col: "#C9A45C"}]});
  });

  // ================= 4 · APLICACIÓN (9,32–12,31, su B-roll): bloque escalera «este es un tratamiento / diseñado» (estela + TREN) · par Glow «para aquellas / personas» — zona del B-roll =================
  if (E.aparato) luego(() => {
    if (t < T(30)) bloqueEscalera(fctx, t, {t0: T(29) - 0.08, t1: T(30) - 0.12, x: 540, y: YB, anchoMax: 980, adelanto: (T(29) - 0.08 - T(25)) * 30, salida: "dgp3Tijera",
      kicker: {txt: "este es un tratamiento", fam: "SLSI", fs: 90, entrada: "estelaIzq", ...K}, grande: {txt: "diseñado", fam: "SLB", fs: 280, entrada: "dgp3Tren"}});
    if (t >= T(30) - 0.2) parGlow(fctx, t, {arriba: "para aquellas", grande: "personas", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 270, estilo: "vivante", x: 540, y: YB, t0: T(30), t1: 12.24, anchoMax: 980, brillo: T(32) + 0.1});
  });

  // ================= 5 · RESULTADOS (12,31–15,72): alejamiento + destello · arriba: «que desean» sube · par Glow «revertir el / envejecimiento» · «y también / prevenir» ·
  // la TARJETA GRANDE con SUS antes/después que GIRA y da vueltas: antes → después → antes → después =================
  if (E.resultados) luego(() => { cielo(0.32);
    A("que desean", {y: 430, fs: 120, fam: "SLSI", t0: T(33) - 1 / 30, t1: T(35) - 0.05, entrada: "sube", salida: "evapora"});
    if (t >= T(35) - 0.2 && t < T(38) + 0.1) parGlow(fctx, t, {arriba: "revertir el", grande: "envejecimiento", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 220, estilo: "vivante", x: 540, y: 450, t0: T(35), t1: T(38) - 0.1, anchoMax: 980, brillo: T(37) + 0.15});
    if (t >= T(38) - 0.2) parGlow(fctx, t, {arriba: "y también", grande: "prevenir", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 280, estilo: "vivante", x: 540, y: 450, t0: T(38), t1: 15.62, anchoMax: 980, brillo: T(40) + 0.1});
    persona();
    vvGiraAD(fctx, t, {x: 540, y: 1290, w: 1000, h: 560, t0: 12.31, t1: 15.60, vueltas: [T(37) + 0.10, T(38) + 0.05, T(40) + 0.05],
      caras: [{im: elm("ad_mayor_antes"), rot: "ANTES"}, {im: elm("ad_mayor_despues"), rot: "DESPUÉS", ajuste: "brightness(.94) contrast(1.05)"}, {im: elm("ad_joven_antes"), rot: "ANTES"}, {im: elm("ad_joven_despues"), rot: "DESPUÉS"}]});
  });

  // ================= 6 · APLICACIÓN 2 (15,72–19,30): zona del B-roll · «y sobre todo» CAE · «que les gusten» BARRIDO · «los tratamientos» PUERTA · «que NO son / invasivos» (blur-in de la Dra.) =================
  if (E.aparato2) luego(() => {
    A("y sobre todo", {y: YB, fs: 150, t0: T(41) - 1 / 30, t1: T(44) - 0.08, entrada: "cae"});
    A("que les gusten", {y: YB, fs: 150, t0: T(44) - 1 / 30, t1: T(47) - 0.08, entrada: "barrido"});
    A("los tratamientos", {y: YB, fs: 150, t0: T(47) - 1 / 30, t1: T(49) - 0.08, entrada: "puerta"});
    vvFrase(fctx, t, {lineas: [[W(49, {fs: 112}), W(50, {fs: 148}), W(51, {fs: 112})], [W(52, {fam: "ISI", fs: 250, trk: -0.03, monta: 1, sube: 44})]], x: 540, y: YB - 70, col: BLA, sombra: SOMB, sube: 24, t1: 19.22});
    brilloTexto(fctx, t, {txt: "invasivos", fam: "ISI", fs: 250, x: 540, y: YB - 70 + 250 * 0.84, alin: "center", t0: T(52) + 0.25, dur: 0.6});
  });

  // ================= 7 · VALORACIÓN (19,30–21,98): alejamiento + destello · par Glow «asiste a una / valoración» arriba, detrás de ella · ISLA con SU monograma =================
  if (E.valoracion) luego(() => { cielo(0.30);
    persona();
    if (t < T(58)) parGlow(fctx, t, {arriba: "asiste a una", grande: "valoración", famA: "SLSI", famG: "SLB", fsA: 96, fsG: 260, estilo: "vivante", x: 540, y: 1270, t0: T(53), t1: T(58) - 0.12, anchoMax: 960, brillo: T(56) + 0.1});   // v4: al CENTRO, debajo de la cara (la isla va arriba)
    vvIsla(fctx, t, {y: 172, t0: T(56) - 0.32, t1: 21.86, titulo: "Vivante Medicina Estética", tTit: T(58) - 0.06, durTit: 0.95, sub: "Valoración 360° · Barranquilla", boton: {txt: "Agendar", t: T(60) + 0.1},
      logo: elm("logoB"), logoRect: [24, 6, 132, 144]});
  });

  // ================= 8 · CIERRE (21,98–fin): arriba, lados alternos («solo si» ← · «estás listo» → · «a realizarte» sube · «un tratamiento» cae) · ENCUESTA tecleada ·
  // «ajustado a tus» + «necesidades» borgoña detrás de su cabeza · SU botón de WhatsApp + cursor =================
  if (E.cierre) luego(() => { cielo(0.32);
    // v4: la cámara se acerca y la corre a la DERECHA (ENC) → columna a la IZQUIERDA (x 50): «solo si» → «estás listo» → (se van) «a realizarte» → «un tratamiento» + la ENCUESTA debajo
    A("solo si", {x: 50, alin: "left", y: 560, fs: 120, ancho: 450, fam: "SLSI", t0: T(61) - 1 / 30, t1: T(65) - 0.08, entrada: "estelaIzq", lado: -1, salida: "sube"});
    A("estás", {x: 50, alin: "left", y: 740, fs: 200, ancho: 470, t0: T(63) - 1 / 30, t1: T(65) - 0.08, entrada: "estelaIzq", lado: -1, salida: "evapora"});   // v4: una palabra por línea, GRANDE (carrusel de la Dra.)
    A("listo", {x: 50, alin: "left", y: 920, fs: 200, ancho: 470, t0: T(64) - 1 / 30, t1: T(65) - 0.08, entrada: "estelaIzq", lado: -1, salida: "evapora"});
    A("a realizarte", {x: 50, alin: "left", y: 470, fs: 96, ancho: 450, fam: "SLSI", t0: T(65) - 1 / 30, t1: T(69) - 0.08, entrada: "sube", salida: "evapora"});
    A("un tratamiento", {x: 50, alin: "left", y: 580, fs: 110, ancho: 460, t0: T(67) - 1 / 30, t1: T(69) - 0.08, entrada: "sube", salida: "evapora"});
    vvFrase(fctx, t, {lineas: [[W(69, {fs: 120}), W(70, {fs: 120}), W(71, {fs: 120})]], x: 540, y: 300, col: BLA, sombra: SOMB, sube: 26, t1: VIDEO_FIN - 0.06});
    vvFrase(fctx, t, {lineas: [[W(72, {fam: "ISI", fs: FIT("necesidades", "ISI", 260, 900), trk: -0.03})]], x: 540, y: 560, col: BOR, sombra: AURA, sube: 44, t1: VIDEO_FIN - 0.06});   // v4: fuera de enPlano (con la patada se salía del cuadro)
    persona();
    vvEncuesta(fctx, t, {x: 285, y: 650, w: 510, t0: T(65) - 0.12, preg: "¿Estás listo?", tPreg: T(65) - 0.02, ops: [{txt: "Sí, agéndame", t: T(65) + 0.08}, {txt: "Todavía no", t: T(65) + 0.18}], elegida: 0,
      tTec: [T(65) + 0.25, T(67) + 0.25], tOk: T(67) + 0.32, t1: T(69) - 0.08});
    vvMarca(fctx, t, {im: elm("cta"), x: 540, y: 1470, w: 900, t0: T(72) + 0.28, de: 1.35, sombra: 1, pulso: 26.0});
    cursorClic(fctx, t, {x: 905, y: 1478, click: 26.0, viaje: 0.45, queda: 0.3, desde: [160, 360], dedo: 1});
  });

  // ================= 9 · FIN: fondo crema con empuje lento · SU logo apilado · SU botón (el cursor lo pulsa) · SU insignia =================
  if (E.fin) luego(() => { const tf = VIDEO_FIN + 0.05, zp = 1 + 0.04 * cl((t - tf) / 1.75);
    fctx.save(); const gr = fctx.createRadialGradient(540, 820, 80, 540, 960, 1300); gr.addColorStop(0, "#FFFBF6"); gr.addColorStop(1, "#EFE3D7"); fctx.fillStyle = gr; fctx.fillRect(0, 0, 1080, 1920);
    fctx.translate(540, 960); fctx.scale(zp, zp); fctx.translate(-540, -960);
    vvMarca(fctx, t, {im: elm("logoA"), x: 540, y: 590, w: 560, t0: tf, de: 1.55, dur: 12, sube: 40});
    vvMarca(fctx, t, {im: elm("cta"), x: 540, y: 1160, w: 920, t0: tf + 0.2, de: 1.3, sombra: 1, pulso: tf + 0.95});
    vvMarca(fctx, t, {im: elm("insignia"), x: 540, y: 1560, w: 330, t0: tf + 0.4, de: 1.4, giro: -12, dur: 10});
    cursorClic(fctx, t, {x: 920, y: 1168, click: tf + 0.95, viaje: 0.45, queda: 0.6, desde: [180, 300], dedo: 1});
    fctx.restore();
  });

  // transiciones ENCIMA de todo (la v2): doble destello BLANCO de su silueta al abrir cada toma · desenfoque de zoom en cada corte
  luego(() => { for (const c of [0, 4.70, 12.31, 19.30]) destelloDoble(fctx, t, c); for (const c of [0, 2.99, 4.70, 9.32, 12.31, 15.72, 19.30]) zoomBlurGlow(fctx, t, c); });
  // «📍 Barranquilla» SIEMPRE arriba a la derecha (Juan 1-dic)
  luego(() => vvPin(fctx, t, {t0: 0.3}));

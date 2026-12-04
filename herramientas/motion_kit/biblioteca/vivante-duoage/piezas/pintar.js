  TEL.style.display = "none"; pintarNotis(t, E, uiB); document.body.style.transform = "";
  const cvEl = $("#cv"), peEl = $("#pers"); cvEl.style.filter = peEl.style.filter = ""; cvEl.style.transform = peEl.style.transform = ""; cvEl.style.opacity = peEl.style.opacity = "";
  for (const f of frases) f.el.style.display = "none";
  // ================= VIVANTE · «DuoAge / melasma» (4-dic) = la receta v4 APROBADA (skill reel-impacto) TAL CUAL, con sus palabras:
  // cámara que compone (columnas al lado) · letra blanca grande SF Pro −4,5 % + palabra-promesa serif borgoña · bolitas con ÍCONO · tarjeta GRANDE que gira · isla de iPhone · cierre crema + insignia 30 %
  // COBERTURA subs=- grandes=0-98
  const BOR = VV.bor, BLA = VV.blanco, SOMB = {c: "rgba(40,8,14,.52)", blur: 24, dy: 5}, K = {col: BLA, sombra: SOMB}, AURA = VV_AURA;
  const W = (i, o = {}) => ({txt: (o.txt ?? PAL[i].texto).replace(/[.,]/g, ""), t: T(i), fam: "SLB", fs: 96, trk: -0.045, ...o});
  const FIT = (txt, fam, fs, ancho = 960) => Math.min(fs, Math.floor(fs * ancho / Math.max(1, _mideNov(txt, fam, fs))));   // lo más grande que quepa
  const persona = () => { fctx.save(); personaEncima(fctx); fctx.restore(); };
  const cielo = (al = 0.32) => { const gr = fctx.createLinearGradient(0, 0, 0, 860); gr.addColorStop(0, `rgba(45,12,18,${al})`); gr.addColorStop(0.6, `rgba(45,12,18,${al * 0.45})`); gr.addColorStop(1, "rgba(45,12,18,0)"); fctx.save(); fctx.fillStyle = gr; fctx.fillRect(0, 0, 1080, 860); fctx.restore(); };
  const A = (txt, o) => animaTexto(fctx, t, {txt, x: 540, alin: "center", fam: "SLB", vida: "deriva", salida: "dgp3Tijera", ...K, ...o, fs: FIT(txt, o.fam || "SLB", o.fs || 120, o.ancho || 960)});
  const DER = {x: 565, alin: "left", ancho: 450}, IZQ = {x: 50, alin: "left", ancho: 470};   // columnas (la cámara la corre al otro lado)
  // v2 (Juan 4-dic: «los errores que corregimos en la constructora… mucho espacio en las letras»): TODA columna o bloque se arma con vvPila (pila pegada, grande/chica alternas)
  // y sus líneas NO derivan por su cuenta (QUIETO): en la v1 «para saber si» se corría 140 px a la izquierda y «este tratamiento» no → el margen quedaba torcido
  const QUIETO = {dir: [0, 0], ancho: 9999};
  sacudidaGlow(t, [[T(11) + 0.05, 9], [T(41) + 0.05, 8], [T(68) + 0.04, 7], [T(76) + 0.05, 7]]);

  // ================= 1 · GANCHO (0–2,62): «melasma» GIGANTE detrás de su cabeza, letra a letra (#2) · la cámara se acerca y la corre a la IZQUIERDA →
  // columna DERECHA: «no es una» (estela) · «mancha» (sube) · «superficial» serif BORGOÑA que se TACHA (no es superficial) =================
  if (E.gancho) luego(() => { cielo(0.34);
    const fsU = Math.min(330, Math.floor(330 * 940 / _vvMide("melasma", "SLB", 330, -0.045))), yU = 800;
    enPlano(fctx, () => { vvTeclea(fctx, t, {txt: "melasma", x: 540, y: yU, fam: "SLB", fs: fsU, trk: -0.045, alin: "center", col: BLA, sombra: SOMB, t0: T(1) - 0.03, paso: 0.045, t1: T(2) - 0.06, sube: 30, salSube: 60});
      vvFrase(fctx, t, {lineas: [[W(0, {txt: "el", fam: "SLSI", fs: 90, trk: -0.02})]], x: 540 - _vvMide("melasma", "SLB", fsU, -0.045) / 2 + 8, y: yU - fsU * 0.78, alin: "left", col: BLA, sombra: SOMB, t1: T(2) - 0.06}); });
    persona();
    const P1 = vvPila([{txt: "no es una", fam: "SLSI", fs: 70, ancho: 450}, {txt: "mancha", fs: 220, ancho: 450}, {txt: "superficial", fam: "ISI", fs: 240, ancho: 450}], {y: 900, ancla: 1});
    A("no es una", {...DER, ...QUIETO, y: P1[0].y, fs: P1[0].fs, fam: "SLSI", t0: T(2) - 1 / 30, t1: 2.55, entrada: "estelaDer", lado: 1, salida: "sube"});
    A("mancha", {...DER, ...QUIETO, y: P1[1].y, fs: P1[1].fs, t0: T(5) - 1 / 30, t1: 2.55, entrada: "sube", salida: "evapora"});
    const L = vvFrase(fctx, t, {lineas: [[W(6, {fam: "ISI", fs: P1[2].fs, trk: -0.03})]], x: 565, y: P1[2].y, alin: "left", col: BOR, sombra: AURA, sube: 44, t1: 2.55});
    const c = L && L[0]; if (c) vvTacha(fctx, t, {t0: T(6) + 0.38, t1: 2.55, x0: c.x - 14, x1: c.x + c.ancho + 14, y0: c.y - c.fs * 0.27, y1: c.y - c.fs * 0.31, col: BLA, ancho: 12});
  });

  // ================= 2 · LA PACIENTE (2,62–4,40, su B-roll): «es una mancha» CAE · «muy profunda» serif GIGANTE sube en OLA (la mejilla en primer plano) =================
  if (E.piel) luego(() => {
    const P2 = vvPila([{txt: "es una mancha", fs: 110, ancho: 900}, {txt: "muy profunda", fam: "ISI", fs: 240, ancho: 960}], {y: 560, ancla: 1});
    A("es una mancha", {...QUIETO, y: P2[0].y, fs: P2[0].fs, t0: 2.62 - 1 / 30, t1: 4.32, entrada: "cae", salida: "evapora", sombra: VV_SOMBRA});
    A("muy profunda", {...QUIETO, y: P2[1].y, fs: P2[1].fs, fam: "ISI", track: -0.03, t0: T(10) - 1 / 30, t1: 4.32, entrada: "sube", vida: "ola", salida: "evapora", sombra: VV_SOMBRA});
    // v3 · ARSENAL UI-018 (Juan la escogió): la cara completa de la paciente queda de fondo y SUBE la tarjeta de VIDRIO con su mejilla de cerca; en «profunda» se dibuja
    // el círculo a mano sobre la mancha y entra el rótulo «melasma» (ref Dra. Evelyn DfKmqvsiIbf 18,7 s / 29,5 s)
    vvNotaVidrio(fctx, t, {im: elm("pac_mejilla"), x: 540, y: 1400, w: 885, h: 460, t0: T(10) - 0.06, foco: [717, 883, 1300],
      circ: {x: 705, y: 875, rx: 245, ry: 255, t: T(11) + 0.04}, rot: {txt: "melasma", t: T(11) + 0.04 + 8 / 30}});
  });

  // ================= 3 · EL LÁSER (4,40–8,30): alejamiento + destello · par Glow «se compone de un / láser» arriba · ISLA de iPhone «Hollywood Peel» tecleado ·
  // «que se llama el» y «como tratamiento» al centro, bajo la cara =================
  if (E.laser) luego(() => { cielo(0.30);
    daRayo(fctx, t, {t: T(16) - 0.05, x0: 1120, y0: 180, x1: 210, y1: 760});   // v2 (Juan: «crea cosas con código»): el láser cruza DETRÁS de ella
    if (t < T(17)) parGlow(fctx, t, {arriba: "se compone de un", grande: "láser", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 300, estilo: "vivante", x: 540, y: 470, t0: T(12), t1: T(17) - 0.1, anchoMax: 960, brillo: T(16) + 0.1});
    persona();
    vvIsla(fctx, t, {y: 172, t0: T(20) - 0.32, t1: 8.22, titulo: "Hollywood Peel", tTit: T(21) - 0.06, durTit: 0.6, sub: "Láser · Vivante Barranquilla", boton: {txt: "Agendar", t: T(23) + 0.1},
      logo: elm("logoB"), logoRect: [24, 6, 132, 144]});
  });

  // ================= 4 · MELANINA (8,30–12,75): se acerca y la corre a la DERECHA → columna IZQUIERDA: «es» · «espectacular» serif borgoña · «para desactivar» · «la melanina» TACHADA (se desactiva) ·
  // luego se aleja y entra la TARJETA GRANDE QUE GIRA con SU paciente: frente → mejilla («pigmento» → «melasma») + par Glow arriba =================
  if (E.melanina) luego(() => { cielo(0.32);
    if (t >= T(31) - 0.2 && t < T(35) + 0.1) parGlow(fctx, t, {arriba: "que es el", grande: "pigmento", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 270, estilo: "vivante", x: 540, y: 470, t0: T(31), t1: T(35) - 0.1, anchoMax: 960, brillo: T(34) + 0.12});
    if (t >= T(35) - 0.2) parGlow(fctx, t, {arriba: "que genera el", grande: "melasma", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 270, estilo: "vivante", x: 540, y: 470, t0: T(35), t1: 12.66, anchoMax: 960, brillo: T(38) + 0.12});
    persona();
    const PE = vvPila([{txt: "es", fam: "SLSI", fs: 104}, {txt: "espectacular", fam: "ISI", fs: 260, ancho: 540, trk: -0.035}], {y: 742, ancla: 1});   // Juan: «júntalos más y ese espectacular más grande»
    A("es", {...IZQ, ...QUIETO, y: PE[0].y, fs: PE[0].fs, fam: "SLSI", t0: T(25) - 1 / 30, t1: T(31) - 0.15, entrada: "estelaIzq", lado: -1, salida: "sube"});
    vvFrase(fctx, t, {lineas: [[W(26, {fam: "ISI", fs: PE[1].fs, trk: -0.035})]], x: 40, y: PE[1].y, alin: "left", col: BOR, sombra: AURA, sube: 44, t1: T(31) - 0.15});
    daMelanina(fctx, t, {x: 46, y: 812, w: 470, h: 540, t0: T(27) - 0.12, t1: T(31) - 0.15, tRayo: T(28) + 0.05, tRompe: T(30) + 0.12});   // v2: «para desactivar la melanina» = el láser rompe los gránulos
    vvGiraAD(fctx, t, {x: 540, y: 1410, w: 1000, h: 480, t0: T(31) - 0.15, t1: 12.62, vueltas: [T(38) + 0.05],
      caras: [{im: elm("pac_frente"), rot: "PIGMENTO"}, {im: elm("pac_mejilla"), rot: "MELASMA"}]});
  });

  // ================= 5 · PHOTOAGE (12,75–17,92): alejamiento + destello · «y el» + «PhotoAge» GIGANTE detrás de su cabeza · se acerca y la corre a la IZQUIERDA →
  // columna DERECHA: «una luz de» · «diodo» (tren) · «que le va a aportar» · «luminosidad» serif borgoña con brillo · «y belleza» · «a la piel» =================
  if (E.photoage) luego(() => { cielo(0.34);
    const fsP = Math.min(300, Math.floor(300 * 940 / _vvMide("PhotoAge", "SLB", 300, -0.045)));
    enPlano(fctx, () => vvFrase(fctx, t, {lineas: [[W(39, {txt: "y", fam: "SLSI", fs: 90}), W(40, {fam: "SLSI", fs: 90})], [W(41, {txt: "PhotoAge", fs: fsP, monta: 1, sube: 50})]], x: 540, y: 620 - fsP * 0.84, col: BLA, sombra: SOMB, sube: 24, t1: T(44) - 0.06, salSube: 40}));   // «PhotoAge» con la base justo sobre su frente (cara y 744)
    A("que es", {y: 1250, fs: 110, fam: "SLSI", t0: T(42) - 1 / 30, t1: T(44) - 0.1, entrada: "cae", salida: "sube"});
    persona();
    daPielLuz(fctx, t, {t0: T(44) - 0.15, t1: 17.86, im: elm("piel"), tLed: T(44) + 0.05, tBarre: T(52) - 0.05});   // v2 (Juan: «fondo beige y que se vea la piel… métele más motions»)
    if (t >= T(48) - 0.1 && t < 17.95) { const K2 = {col: BLA, sombra: {c: "rgba(70,30,20,.55)", blur: 22, dy: 4}};
      const P3 = vvPila([{txt: "que le va a aportar", fam: "SLSI", fs: 70, ancho: 760}, {txt: "luminosidad", fam: "ISI", fs: 230, ancho: 800}, {txt: "y belleza a la piel", fs: 92, ancho: 780}], {y: 1360, ancla: 1});
      A("que le va a aportar", {...QUIETO, y: P3[0].y, fs: P3[0].fs, fam: "SLSI", ...K2, t0: T(48) - 1 / 30, t1: 17.80, entrada: "sube", salida: "evapora"});
      vvFrase(fctx, t, {lineas: [[W(53, {fam: "ISI", fs: P3[1].fs, trk: -0.03})]], x: 540, y: P3[1].y, col: BLA, sombra: K2.sombra, sube: 40, t1: 17.80});
      brilloTexto(fctx, t, {txt: "luminosidad", fam: "ISI", fs: P3[1].fs, x: 540, y: P3[1].y, alin: "center", t0: T(53) + 0.25, dur: 0.6});
      A("y belleza a la piel", {...QUIETO, y: P3[2].y, fs: P3[2].fs, ...K2, t0: T(54) - 1 / 30, t1: 17.80, entrada: "estelaDer", lado: 1, salida: "evapora"}); }
  });

  // ================= 6 · LAS 3 TECNOLOGÍAS (17,92–22,07): alejamiento · par Glow «adicional a estas / dos tecnologías» · «tenemos un sistema de» · par «que nos va a / ayudar» ·
  // BOLITAS con ÍCONO en barra de VIDRIO: láser «Hollywood Peel» · luz «PhotoAge» · capa «peeling» =================
  if (E.bolitas) luego(() => { cielo(0.32);
    if (t < T(64) + 0.1) parGlow(fctx, t, {arriba: "adicional a estas", grande: "dos tecnologías", famA: "SLSI", famG: "SLB", fsA: 96, fsG: 230, estilo: "vivante", x: 540, y: 470, t0: T(59), t1: T(64) - 0.1, anchoMax: 980, brillo: T(63) + 0.12});
    if (t >= T(69) - 0.2) parGlow(fctx, t, {arriba: "que nos va a", grande: "ayudar", famA: "SLSI", famG: "SLB", fsA: 100, fsG: 280, estilo: "vivante", x: 540, y: 470, t0: T(69), t1: 22.0, anchoMax: 960, brillo: T(73) + 0.1});
    const ORB = {cx: 560, cy: 900, rx: 370, ry: 175, t1: 21.98, items: [{ico: "laser", txt: "Hollywood Peel", t: T(61), col: VV.borC}, {ico: "luz", txt: "PhotoAge", t: T(62), col: "#C25A6E"}, {ico: "peeling", txt: "peeling", t: T(68), col: "#B8894A"}]};
    daOrbita(fctx, t, ORB, "atras");   // v2 (Juan: «tipo píldora ya lo hicimos, dame algo diferente»): las 3 tecnologías DAN VUELTAS alrededor de ella
    persona();
    daOrbita(fctx, t, ORB, "delante");
  });

  // ================= 7 · DEFINITIVAMENTE (22,07–26,80): alejamiento + destello · «a que» + «definitivamente» GIGANTE detrás de su cabeza · la corre a la DERECHA → columna IZQUIERDA:
  // «ese» · «melasma» serif borgoña que se TACHA («ya no se vea») · «ya no se vea» · «más» desde la cámara · después «en nuestro / rostro» =================
  if (E.definitivo) luego(() => { cielo(0.34);
    const fsD = Math.min(300, Math.floor(300 * 950 / _vvMide("definitivamente", "SLB", 300, -0.045)));
    enPlano(fctx, () => vvFrase(fctx, t, {lineas: [[W(74, {fam: "SLSI", fs: 86}), W(75, {fam: "SLSI", fs: 86})], [W(76, {fs: fsD, monta: 1, sube: 50})]], x: 540, y: 470, col: BLA, sombra: SOMB, sube: 24, t1: T(77) - 0.06, salSube: 40}));
    persona();
    const P4 = vvPila([{txt: "ese", fam: "SLSI", fs: 76}, {txt: "melasma", fam: "ISI", fs: 250, ancho: 470}, {txt: "ya no se vea", fs: 120, ancho: 470}, {txt: "más", fs: 230, ancho: 470}], {y: 560});
    vvFrase(fctx, t, {lineas: [[W(77, {fam: "SLSI", fs: P4[0].fs})]], x: 50, y: P4[0].y, alin: "left", col: BLA, sombra: SOMB, sube: 26, t1: T(84) - 0.1});
    const L = vvFrase(fctx, t, {lineas: [[W(78, {fam: "ISI", fs: P4[1].fs, trk: -0.03})]], x: 50, y: P4[1].y, alin: "left", col: BOR, sombra: AURA, sube: 44, t1: T(84) - 0.1});
    const c = L && L[0]; if (c) vvTacha(fctx, t, {t0: T(79) + 0.30, t1: T(84) - 0.1, x0: c.x - 14, x1: c.x + c.ancho + 14, y0: c.y - c.fs * 0.27, y1: c.y - c.fs * 0.31, col: BLA, ancho: 12});
    A("ya no se vea", {...IZQ, ...QUIETO, y: P4[2].y, fs: P4[2].fs, t0: T(79) - 1 / 30, t1: T(84) - 0.1, entrada: "estelaIzq", lado: -1, salida: "sube"});
    A("más", {...IZQ, ...QUIETO, y: P4[3].y, fs: P4[3].fs, t0: T(83) - 1 / 30, t1: T(84) - 0.1, entrada: "desdeCamara", salida: "evapora"});
    const P5 = vvPila([{txt: "en nuestro", fam: "SLSI", fs: 80, ancho: 470}, {txt: "rostro", fam: "ISI", fs: 280, ancho: 470}], {y: 640});
    A("en nuestro", {...IZQ, ...QUIETO, y: P5[0].y, fs: P5[0].fs, fam: "SLSI", t0: T(84) - 1 / 30, t1: 26.72, entrada: "cae", salida: "evapora"});
    vvFrase(fctx, t, {lineas: [[W(86, {fam: "ISI", fs: P5[1].fs, trk: -0.03})]], x: 50, y: P5[1].y, alin: "left", col: BOR, sombra: AURA, sube: 44, t1: 26.72});
  });

  // ================= 8 · CIERRE (26,80–fin): alejamiento + destello · «comenta» GIGANTE detrás de su cabeza · ISLA de iPhone donde se TECLEA «melasma» (el comentario) y se envía ·
  // la corre a la IZQUIERDA → columna DERECHA: «para saber si» · «este tratamiento» · «es el» · «indicado» · «para ti» serif borgoña · SU botón de WhatsApp + cursor =================
  if (E.cierre) luego(() => { cielo(0.32);
    persona();
    // v3 · ARSENAL 3D-013 (Juan la escogió): «comenta» NACE DE SU BOCA en una esfera de vidrio líquido que sube al centro (la toma cae a B/N), se teclea adentro y revienta en vidrio
    { const C = cabT(t), G = window.__G, kk = G && G.s ? G.s / 0.8 : 1, boca = G && G.s ? [G.dx + C.x * kk, G.dy + (C.y + 0.30 * C.h) * kk] : [540, 1150];
      vvBurbujaBoca(fctx, t, {boca, t0: T(87) - 0.05, tTxt: T(87) + 0.12, tRev: T(88) + 0.15, txt: "comenta", cx: 540, cy: 900, D: 864}); }
    vvIsla(fctx, t, {y: 172, t0: T(87) - 0.25, t1: VIDEO_FIN - 0.06, titulo: "melasma", tTit: T(88) - 0.04, durTit: 0.45, sub: "Comenta para saber si es para ti", boton: {txt: "Enviar", t: T(88) + 0.55},
      logo: elm("logoB"), logoRect: [24, 6, 132, 144]});
    // «para saber si este» chica palabra a palabra (blur-in de la Dra.) + «tratamiento» GRANDE pegada abajo · luego «es el» chica + «indicado» grande + «para ti» serif borgoña
    const P6 = vvPila([{txt: "para saber si este", fam: "SLSI", fs: 64, ancho: 450}, {txt: "tratamiento", fs: 200, ancho: 450}], {y: 760});
    vvFrase(fctx, t, {lineas: [[89, 90, 91, 92].map(i => W(i, {fam: "SLSI", fs: P6[0].fs, trk: -0.045}))], x: 565, y: P6[0].y, alin: "left", col: BLA, sombra: SOMB, sube: 26, t1: T(94) - 0.1, salSube: 40});
    A("tratamiento", {...DER, ...QUIETO, y: P6[1].y, fs: P6[1].fs, t0: T(93) - 1 / 30, t1: T(94) - 0.1, entrada: "cae", salida: "evapora"});
    const P7 = vvPila([{txt: "es el", fam: "SLSI", fs: 72, ancho: 450}, {txt: "indicado", fs: 220, ancho: 450}, {txt: "para ti", fam: "ISI", fs: 230, ancho: 450}], {y: 760});
    A("es el", {...DER, ...QUIETO, y: P7[0].y, fs: P7[0].fs, fam: "SLSI", t0: T(94) - 1 / 30, t1: VIDEO_FIN - 0.06, entrada: "sube", salida: "evapora"});
    A("indicado", {...DER, ...QUIETO, y: P7[1].y, fs: P7[1].fs, t0: T(96) - 1 / 30, t1: VIDEO_FIN - 0.06, entrada: "dgp3Tren", salida: "evapora"});
    vvFrase(fctx, t, {lineas: [[W(97, {fam: "ISI", fs: P7[2].fs, trk: -0.03}), W(98, {fam: "ISI", fs: P7[2].fs, trk: -0.03})]], x: 565, y: P7[2].y, alin: "left", col: BOR, sombra: AURA, sube: 44, t1: VIDEO_FIN - 0.06});
  });

  // ================= 9 · FIN (la v4): fondo crema con empuje lento · SU logo apilado · SU botón (el cursor lo pulsa) · SU insignia 30 % (Juan 4-dic: «sí va») =================
  if (E.fin) luego(() => { const tf = VIDEO_FIN + 0.05, zp = 1 + 0.04 * cl((t - tf) / 1.75);
    fctx.save(); const gr = fctx.createRadialGradient(540, 820, 80, 540, 960, 1300); gr.addColorStop(0, "#FFFBF6"); gr.addColorStop(1, "#EFE3D7"); fctx.fillStyle = gr; fctx.fillRect(0, 0, 1080, 1920);
    fctx.translate(540, 960); fctx.scale(zp, zp); fctx.translate(-540, -960);
    vvMarca(fctx, t, {im: elm("logoA"), x: 540, y: 590, w: 560, t0: tf, de: 1.55, dur: 12, sube: 40});
    vvMarca(fctx, t, {im: elm("cta"), x: 540, y: 1160, w: 920, t0: tf + 0.2, de: 1.3, sombra: 1, pulso: tf + 0.95});
    vvMarca(fctx, t, {im: elm("insignia"), x: 540, y: 1560, w: 330, t0: tf + 0.4, de: 1.4, giro: -12, dur: 10});
    cursorClic(fctx, t, {x: 920, y: 1168, click: tf + 0.95, viaje: 0.45, queda: 0.6, desde: [180, 300], dedo: 1});
    fctx.restore();
  });

  // transiciones ENCIMA de todo (la v4): doble destello BLANCO de su silueta al abrir cada toma · desenfoque de zoom en cada corte y salto
  luego(() => { for (const c of [0, 4.40 + 0.10, 12.75 + 0.10, 22.07 + 0.10]) destelloDoble(fctx, t, c);   /* v3: en los cortes con latigazo el destello llega 3 c después (encima del barrido lo dejaba blanco) */ for (const c of [0, 2.62, 4.40, 5.39, 12.75, 21.44, 22.07, 26.80, 28.04]) zoomBlurGlow(fctx, t, c); });
  // v3 · ARSENAL TR-001 (Juan lo escogió): LATIGAZO con desenfoque en los 4 cambios de toma (máx. 4 por video), alternando el lado; pasada final: todo viaja junto
  luego(() => { for (const [c, L] of [[4.40, -1], [12.75, 1], [22.07, -1], [26.80, 1]]) vvLatigazo(fctx, t, c, {lado: L}); });
  // «📍 Barranquilla» SIEMPRE arriba a la derecha (Juan 1-dic)
  luego(() => vvPin(fctx, t, {t0: 0.3}));

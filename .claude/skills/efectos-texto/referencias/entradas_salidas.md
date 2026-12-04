# Entradas, salidas, por letra y vidas: la tabla completa

Todo lo que acepta `animaTexto` en `entrada`, `vida` y `salida`, con los números del código y su clase.

**Cómo se midió.** `scripts/clasifica_viaje.js` carga las tablas `ANI_E`, `ANI_L`, `ANI_S`, `ANI_V` y `ANI_VL` (de `animaciones.js`, `recetas_nov29.js`, `recetas_camara.js` y `biblioteca/*.js`) y evalúa sus keyframes. No renderiza. Vuelve a correrlo cuando se agregue un video o se toque una entrada.

**El criterio.** Una entrada o salida tiene VIAJE si mueve el texto más del 5 % de la pantalla en x (54 px) o en y (96 px), o si llega desde la cámara con escala ≥ 1,5. El 5 % justo no cuenta: es el caso de `kicker`, que la guardia prohíbe.

**Las cuentas de hoy (30-nov):** 80 entradas de bloque (32 con viaje, 48 quietas), 10 por letra, 36 salidas (14 con viaje y 22 quietas por la medida; una de esas, `dfiTorsion`, se trata como viaje corto), 9 vidas de bloque y 5 por letra.

c = cuadro a 30 cps · % = del cuadro de 1080×1920 · estela = desenfoque en la dirección del movimiento, en px · ✓ = validada REF contra NUESTRO en Torre 3.

**Origen:**
- «estudio 28-nov» = `animaciones.js` (40 refs a 30 cps);
- «refs 29-nov» = `recetas_nov29.js` (las 34 refs de subtítulos);
- «DgP3·C01» = librería, video y código (`biblioteca/<id>.js`).

## 1. Entradas CON VIAJE (32)

### Desde un lado

| Clave | Origen | Qué hace | Viaje | Cuándo |
|---|---|---|---|---|
| `dgp3Tren` · `dgp3TrenDer` | DgP3·C01 ✓ | entra de lado y sube en diagonal; lo que falta × 0,78 por c; estela 170/90/60/40/25/15/0; opacidad 100 % desde el c0; 15 c | x 40 %, y 9 % | nombre de lugar, gancho, palabra que se repite al cierre |
| `tren` | estudio 28-nov (DgP3 @0,00) | la versión vieja: opacidad 0,35 → 1, estela 150, 12 c, siempre desde la izquierda | x 40 %, y 9 % | usa `dgp3Tren` |
| `dgnkBarrido` = `barrido` | DgNK·C01 ✓ | x −35/−12/−3/0 %, escala 1,15/1,08/1,02/1, estela 90/45/12/0, 4 c | x 35 % | palabra de arriba del titular, ítems |
| `estelaIzq` · `estelaDer` | refs 29-nov T2 (DfZrB · DeO53 @0,00) | el borde entra desde 20 % del ancho en 6 c, expo-out; estela 35/25/12/6/3/1/0 | x 20 % | líneas finas y kickers |
| `ddgDesliza` | DdGs·C07 | x −60/−45/−30/−12/−2/0 %, estela 30/20/14/6/2/0, opacidad 0,3 → 1, 5 c; luego deriva | x 60 % | nombre del proyecto |
| `desdeBorde` | refs 29-nov E8 (DfCU @30,83) | x −60/−25/−5/−1/0 %, estela 20 → 0; nace en `colIni` y llega a su color | x 60 % | palabra de color |
| `ddhBarridoLento` | DdHg·C07 | x −45/−35/−22/−12/−5/0 % en 15 c (ease-out largo), de gris a color | x 45 % | CTA final |
| `dsbMarquesina` | DeSBB·C03 | entra de la derecha: rápido en el c0 (27 → 17 %) y luego deriva lenta, 16 c | x 27 % | letrero del gancho |
| `dgnkFranjasEntra` | DgNK·C03 | llega rota en franjas: x −20/−12/−4/0 %, 4 c | x 20 % | relevo del piso de abajo, con `dgnkFranjas` |
| `dwzDesliza` | DewT·C02 | x −12 % → 0 en 12 c y casi no frena; el color llega en 5 c | x 12 % | la clave que se desliza detrás de la cabeza |
| `dfiDiagonal` | DfIP1·C01 | x −8 % e y +4 % en 8 c, estela 25/12/5/0 | x 8 % (corto) | la línea de color que sube hasta pisar la anterior |
| `dwzDesdeIzq` | DewT·C01 | x −8 % → 0 en 5 c, sin estela | x 8 % (corto) | el bloque siguiente de la escalera |

### Desde abajo

| Clave | Origen | Qué hace | Viaje | Cuándo |
|---|---|---|---|---|
| `sube` | estudio 28-nov (DfPek @30,53 · Dfzl @22,67) | y +11,6 % → 0 (× 0,75 por c), opacidad en 3 c, desenfoque 12 → 0, 12 c | y 11,6 % | emoción; desde detrás de la cabeza |
| `subeKicker` = `ddgSube` | refs 29-nov T9 · DdGs·C01 | sube 14 % en 6 c, opacidad 0,4 → 1, desenfoque 6 → 0 | y 14 % | primera palabra del gancho |
| `dgp3Estiron` | DgP3·C02 ✓ | sube 13,5 % (0,135/0,082/0,058/0,044…); c0 estirado en Y × 1,57; sin fundido; 14 c | y 13,5 % | pila de 3–4 palabras que entran golpe a golpe |
| `dfiHalo` | DfIP1·C02 | sube 8,2 % (× 0,6 por c), estirada en Y × 1,6, −4°, desenfoque vertical 40 en c0–c1; el halo nace al 100 % y se apaga × 0,9 por c; raya de luz por la base a los 10 c | y 8,2 % | la palabra de decisión, detrás del torso |
| `dfiBandera` | DfIP1·C03 | rota +15° → 0 y sube 12 % en 9 c | y 12 % | cierre o CTA (falta la curva del arco) |
| `dgnkSubeEco` | DgNK·C08 | sube 10/4/1/0 %, escala 0,85 → 1, 4 c. Con `dgnkEco` lleva 3 copias apiladas en el c0 | y 10 % | remate que «salta desde la mesa» |
| `volteo` | estudio 28-nov (DdZw @5,13) | giro en X 80 → 0° y sube 11 % en 12 c, con 2 copias de estela (35 % y 15 %) | y 11 % | palabra que «sale» de la persona |
| `ddhP1` | DdHg·C01 ✓ | desde la izquierda y abajo: x −20 %, y +13 %, estela 15, 7 c | x 20 %, y 13 % | piso 1 de `ddhCascada` |
| `ddgGigante` | DdGs·C02 | entra a escala 1,17 (cortada por los bordes) y se encoge a 1 en 13 c; sube 6 % | y 6 % (corto) | la palabra de color del gancho |
| `ddhCrece` | DdHg·C08 | escala 0,82/0,88/0,94/0,98/1,02/1 y sube 6 % en 6 c | y 6 % (corto) | palabra de giro en la historia |

### Desde la cámara

| Clave | Origen | Qué hace | Viaje | Cuándo |
|---|---|---|---|---|
| `dsbGolpe` = `golpe` | DeSBB·C05 ✓ | escala 1,6/1,25/1,08/1,02/1 en 5 c; el c0 sale roto en franjas; opacidad 0,45 → 1 | escala 1,6 | palabra de impacto detrás de la cabeza |
| `ddhCamara` = `desdeCamara` | DdHg·C03 | escala 6 → 1,6 ACELERANDO en 12 c; en el c13 corta a 1 con destello. Dura 17 c: arranca 13 c antes de la sílaba | escala 6 | cifras |
| `cae` | estudio 28-nov (DgK9 @0,07) | escala 2,3 → 1 en 15 c (la mitad en 4 c), desenfoque 12 → 0 en 8 c | escala 2,3 | gancho en el c0, con el zoom out de la toma |
| `lente` | refs 29-nov E9 (DfCU @48,57) | escala 5/3,2/2/1,55/1,4/1,25/1,15/1,08/1,03/1 en 10 c, sin desenfoque | escala 5 | la V8 la usó una vez |

## 2. Entradas QUIETAS (48): prohibidas en la constructora

**Las 4 que la guardia rechaza:**

| Clave | Origen | Qué hace |
|---|---|---|
| `enfoqueSitio` | refs 29-nov T1 (Kelsie) | opacidad 0,10 → 1 y desenfoque 14 → 0 en 6 c, escala 1,05 → 1 |
| `enfoqueCorto` | refs 29-nov T1 | opacidad 0,25/0,6/0,9/1, desenfoque 8/3/0, 4 c |
| `kicker` | refs 29-nov T9 (Dc_Eq) | baja 5 % justo en 5 c, opacidad 0,45 → 1 |
| `seco` | todas las refs | 0 c |

**Quietas por la misma medida, que la guardia NO ve (36):**
- **Se enfocan o se aclaran en el sitio:** `enfoque` (desenfoque 12 → 0, escala 1,20 → 1,02, 8 c) · `enfoqueMeseta` · `rayaVertical` · `aparece` · `golpeCerca` (escala 1,35 → 1: no llega a 1,5) · `df5Trozo` · `ddgEnfoca` · `ddgEstela` · `dceMetal` · `dklRespira` (escala 1,15 → 1 en 10 c) · `dklGolpe` · `dklCursiva` · `dklEndereza` · `dsbCrece` · `dwzConector` · `dwzFunde` · `ddhP2` · `ddhP3` · `dgnkGlitchE`.
- **Se mueven menos del 5 %:** `apila` (5 % justo) · `dceBaja` (5 % justo) · `dsbAclara` (4 %) · `lineaLuz` (3,4 %) · `dceCuerpo` (3 %) · `entinta` (1,5 %) · `dceBajaHeavy` (1,5 %).
- **Se encienden, parpadean o se revelan:** `destello` = `ddhDestello` · `estrobo` · `dceEstrobo` · `dgp3Estrobo` · `neon` · `dsbNeon` · `revelaArriba` · `cierra` (el tracking se cierra) · `dwzTine` (nace gris y se tiñe).

**Quietas por el criterio, pero con otro movimiento (8).** No pasan la medida de x/y ni llegan desde la cámara. No están en la lista de llegadas válidas del 30-nov y tampoco en la de prohibidas. Las decide la tira a 30 cps (¿se ve viajando en 2–3 cuadros?) y Juan:
- **Crecen desde chicas** (viaje en profundidad desde el fondo): `desdeFondo` (escala 0,1 → 1 en 18 c; Juan: «que venga del fondo») · `delRegalo` (0,15 → 1,1 → 1) · `brotaCrece` (0,65 → 1) · `dgp3ZoomPop` (ancho 0,53 → 1,25 → 1, DgP3·C04 ✓) · `dgnkEscala` (0,55 → 1,10 → 1, DgNK·C02).
- **Giran 3D en el sitio:** `puerta` = `dfiPuerta` (giro en Y 72 → 0° con la bisagra a la izquierda, DfIP1·C01 ✓) · `dsbGiroY` (80 → 0° en 3 c, DeSBB·C08).

**Usadas hoy en el segundo video de SL (v7):** `dklRespira` en «agenda tu / visita» y, por letra, `ddhTeclea` en «sobre planos». No hay registro de que Juan las haya revisado con esta regla.

## 3. Salidas CON VIAJE (14)

| Clave | Origen | Qué hace | Viaje | Cuándo |
|---|---|---|---|---|
| `dgp3Tijera` | DgP3·C10 ✓ | cada línea sale hacia su `lado` (±1): 2,5/6,4/11,4/19,2/29,2/41,9/59,7/80 %, estela 10 → 120, 8 c, sin fundido. Sin `lado` toma la dirección de la entrada | x 80 % | bloque de 2 líneas |
| `tijera` | estudio 28-nov (DgP3 @60,75) | la versión vieja: paso × 1,35, con fundido | x 72 % | usa `dgp3Tijera` |
| `dgnkFuera` | DgNK·C10 | +3/+18/+40/+72/+105 %, rota en franjas desde el c1, 5 c | x 105 % | fin de un titular |
| `dgnkFranjas` = `franjas` | DgNK·C03 | se rompe en franjas y se va +5/+15/+30/+45/+60 %, 5 c | x 60 % | relevo en el mismo sitio |
| `dfiTajadas` | DfIP1·C04 | tajadas corridas a la derecha 0/5/12/20/30/40 %, estela 40, 6 c | x 40 % | fin de bloque |
| `dsbEsquirlas` = `esquirlas` | DeSBB·C07 ✓ | 8 fragmentos que vuelan a la derecha y arriba girando, 6 c. El texto no usa x/y: vuelan los pedazos, entre 17 y 39 % del ancho | fragmentos | la única salida explosiva del video |
| `estelaSale` | refs 29-nov T3 | x +1/+3/+8/+20/+30/+42 % hacia `lado`, estela 4 → 30, 7 c | x 42 % | espejo de `estelaIzq` y `estelaDer`; la usa `cintaLateral` |
| `sigue` | estudio 28-nov (DgP3 · DfPek) | de largo en la dirección de la entrada, ease-in de 6 c: 50 % del ancho o 15 % del alto, estela 70 | x 50 % | después de `tren`, `barrido`, `ddhCascada` |
| `sube` | estudio 28-nov (Dfzl) | sigue subiendo 10 % con desenfoque vertical 2 → 14, 6 c | y 10 % | después de `sube` |
| `hunde` | refs 29-nov S4 (Ded3 @36,57) | cae +16 % acelerando con desenfoque 1 → 18, 6 c; la persona va encima | y 16 % | se hunde detrás de ella |
| `dwzGiro` | DewT·C01 ✓ | gira ~70° en Y y se va 10 % a la izquierda, 4 c | x 10 % | cerrar un consejo |
| `giro` | estudio 28-nov (DewT @2,80) | lo mismo, con un flash de 0,35 | x 10 % | usa `dwzGiro` (el flash va una vez por bloque) |

**Viaje corto, dada por válida el 30-nov:** `dfiTorsion` (DfIP1·C10): se dobla 8°, baja 4,5 % y se corre 4,5 % con desenfoque 30, en 3 c. Queda medio punto por debajo del umbral. La memoria del 30-nov la lista entre las salidas que sirven y está en el segundo video de SL.

## 4. Salidas QUIETAS (21): prohibidas en la constructora

**Las 4 que la guardia rechaza:** `fundido` (opacidad 0,8 → 0 en 5 c) · `persiana` (baja 2 % con desenfoque vertical 6 → 20, 5 c) · `dgp3Fundido` (100 → 0 en 5 c, DgP3·C11) · `desenfoque` (opacidad → 0 y desenfoque 0 → 8 en 5 c). La guardia también rechaza `salida: "seco"`.

**Quietas que la guardia NO ve:**
- **Se apagan en el sitio:** `deshace` (3 c) · `apaga4` · `dgnkDisuelve` (DgNK·C11) · `ddgEnfoca` · `ddgEstela` · `evapora` (sube 1,2 % en 15 c).
- **Se mueven menos del 5 %:** `caeApaga` (4 %) · `relevo` (4 %) · `baja` (3 %).
- **Parpadean:** `estroboSale` · `dgp3Estrobo` (DgP3·C03) · `dklParpadeo` (Ddkl·C05).
- **El tracking se abre:** `eco` = `df5Eco` (Df-5·C04).
- **Se estiran en el sitio:** `dgp3Evapora` (alto × 2,2 anclada abajo, 4 c, DgP3·C09) · `dfiDerrite` (alto × 2,5 y baja 5 % justo, 3 c, DfIP1·C11).

**`corte` (0 c) no es una salida.** Es el texto que se queda hasta el cambio de toma. En la skill comprada, el par del nombre tampoco tiene salida: se queda toda la escena.

## 5. Por letra (10)

Las letras se arman una por una en el sitio de la palabra. Los movimientos van en em (fracción del cuerpo). De estas, solo `saltarin` está en la lista de llegadas válidas del 30-nov.

| Clave | Origen | Qué hace | Cuándo |
|---|---|---|---|
| `saltarin` | V8 de Torre 3 (Juan: «que la letra salga una por una, tipo saltarín, ta-ta-ta») | cada letra cae 0,55 em, se aplasta al tocar la base (alto 0,74), rebota 0,08 em y asienta; 7 c por letra, una cada 1,2 c | palabra con énfasis; va con su sonido |
| `salto` | estudio 28-nov (Dfmt @19,67) · Dfmt·C06 | alto 1,30 → 0,75 → 1, sube 0,2 em; una cada 2 c | CTA, «comenta…» |
| `df5Letra` | Df-5·C01 ✓ | opacidad 0,35/0,75/1, estela 25/10/0, x +0,04 em, escala 1,08 → 1; una cada 2,5 c | nombre propio o palabra grande detrás de la cabeza |
| `estela` | estudio 28-nov (Df-5 @0,33) | la versión vieja: igual, con x +0,35 em | usa `df5Letra` |
| `ensambla` | estudio 28-nov (R5 @13,83) | cada letra sube 0,3 em, desenfoque 6 → 0 en 3 c; una cada 1,2 c | palabra que se arma |
| `brota` | estudio 28-nov (8718 @7,33) | escala 0,25 → 0,6 → 1 desde la línea base; una cada 1,5 c | concepto que «crece» |
| `ddhTeclea` | DdHg·C04 | 2 letras por cuadro, sin fundido | conector antes de la cifra |
| `teclea` | estudio 28-nov (Dek2 @13,60) | 1 letra por cuadro | buscador, mensaje |
| `decodifica` | estudio 28-nov (Ddew @22,23) | letras al azar que se van fijando en desorden durante 15 c | «automático», datos |
| `parpadeo` | refs 29-nov E5 (Casas @2,20) | orden al azar en ~10 c; cada letra prende y apaga 1–2 veces | — |

## 6. Vidas (9 de bloque, 5 por letra)

`animaTexto` acepta UNA vida por texto: de bloque o por letra.

| Clave | Origen | Qué hace |
|---|---|---|
| `deriva` (por defecto) | estudio 28-nov (DgP3 · Dfzl) | 1,6 px por c de lado y 1,5 px por c en vertical, multiplicados por `dir` de la entrada. Con `dir: [0, 0]` no mueve nada |
| `respira` | estudio 28-nov | la escala crece 0,04 % por c (1,2 % por segundo) |
| `achica` | estudio 28-nov (1086 @17,40) | 1 → 0,93 en 12 c; iba después de `enfoque` |
| `quieta` | — | nada |
| `lengueta` | estudio 28-nov (DeZO @8,80) | franja de brillo del 16 % a 12°: llega a la mitad y se retira (0/35/45/40/25/10/0 %), 12 c después de asentar |
| `barre` | estudio 28-nov (Dc_Eq @24,30) · Dc_Eq·C05 | franja del 15 % a 20° que cruza en 10 c, 4 c después de asentar |
| `late` | estudio 28-nov (R5) | el resplandor respira entre 0,75 y 1, una vez por segundo |
| `dsbParpadeo` | DeSBB·C04 | el resplandor cambia ±20 % cada ~5 c |
| `dfiNeon` | DfIP1·C03 | a los 18 c parpadea como neón (opacidad 0,7/0,45/1/1/0,55/0,75/1) |
| `bailan` (letra) | estudio 28-nov · Dfmt·C04 ✓ | cada 2 c cada letra cambia de alto (0,86–1,12) y de ancho (0,95–1,05), con la base fija |
| `ola` (letra) | estudio 28-nov · DgNK·C05 | cada letra pasa al color `acento` 4 c y vuelve; 3,5 c entre letras |
| `dklPulso` (letra) | Ddkl·C08 ✓ | un tono `acento` recorre la palabra, 1,2 c por letra |
| `dwzBrillo` (letra) | DewT·C03 | brillo de color `acento` que recorre la clave, 0,9 c por letra |
| `dsbOndea` (letra) | DeSBB·C06 | onda de bandera: ±0,07 em, un ciclo cada 0,5 s; la cresta se aclara con `acento` |

Además de la vida: `pops: [t…]` (pop de 1,06 en 4 c cada vez que entra otra pieza) y `enPlano(g, fn)` (el texto vive en la toma y el zoom de cámara lo agranda o se lo lleva).

## 7. La guardia

Está en `~/EditorVideosPro/cache/sl-segundo/ensamblar.py` (proyectos cuyo nombre empieza por `sl-`):

```python
_quietos = sorted(set(_re.findall(r'(?:entrada|salida): "(enfoqueSitio|enfoqueCorto|kicker|fundido|persiana|dgp3Fundido|desenfoque|seco)"', _pj)))
assert not _quietos, f"SL: textos que aparecen o se funden EN EL SITIO {_quietos} → entrada/salida con viaje …"
```

**Lo que no ve:**
- los valores por defecto (un `animaTexto` con `t1` y sin `salida` sale con `desenfoque`);
- las piezas compuestas que traen quietos por dentro (`referencias/compuestas.md`);
- las otras quietas de las secciones 2 y 4;
- `ent` y `sal` de `palabraGlow` y `cifraImponente`.

**Dónde falta:** no está en `motion_kit/plantilla/ensamblar.py` ni en `cache/sl-torre3/ensamblar.py`. Un proyecto nuevo de la constructora nace sin ella hasta que alguien la copie.

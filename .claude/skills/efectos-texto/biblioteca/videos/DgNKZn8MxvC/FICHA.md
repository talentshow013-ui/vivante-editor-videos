# DgNKZn8MxvC · «Last year / highest sale EVER» (agente veterano en sala de juntas)

- **Video:** 47,5 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DgNKZn8MxvC.mp4`.
- **Qué vende:** confianza en el agente, con cifras ($10M, $20M, $30M).
- **Pantallazos de Juan (30-nov):** «Last year / highest sale EVER», «the good news? / it was us!», «$10M / we listed».
- **Números:** 30 cps (`cache/estudio_subtitulos/analisis/grupo_D/…DgNKZn8MxvC.md`).
- **Código:** `motion_kit/componentes/biblioteca/DgNKZn8MxvC.js`.

## El look

| Capa | Regla |
|---|---|
| **Titular de 2 pisos** | ARRIBA (y 15–30 %), detrás de la cabeza, la cifra o el gancho; la cabeza tapa el centro. ABAJO (y 50–62 %), delante del pecho, el remate. Debajo de la cara, nunca encima. |
| **Pila pegada** | Interlineado −30 a −40 %. La palabra chica se monta en una esquina de la grande («Last»/year arriba a la izquierda, «news?» abajo a la derecha) o se pisa en la base («sale» + «EVER»). |
| **Tamaños** | La grande ocupa 70–85 % del ancho; la chica montada, 25–35 %; el subtítulo suelto mide ~3 % del alto. |
| **Color con significado** | Rojo = récord o alarma. Blanco = base. Las cifras escalan de color (cian → azur → azul rey). En SL: blanco → rojo #F70C43 → azul marino #121C2E. |
| **Letra** | Geométrica redondeada Heavy en minúscula, con las letras pisándose. En SL: Montserrat Black (MONB) o SF Pro Bold. |
| **Ritmo** | Titular nuevo cada 2,5–4,5 s; el piso de abajo cambia cada 1–1,5 s; el subtítulo chico cada 0,17–0,33 s. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Barrido con estela** (la firma, ~25 veces) | 0,00 · 1,27 · 14,47 · 18,0 | x −35/−12/−3/0 %, escala 1,15/1,08/1,02/1, desenfoque X 90/45/12/0 px, opacidad 0,8 → 1 en 4 c | `entrada: "dgnkBarrido"` | Swish en f0 | Palabra de arriba del titular |
| **C02** | **Barrido con escala** («highest») | 1,27 | Escala 0,55/0,62/0,85/1,10/1,04/1,0 (sobreimpulso del 10 %), se estira a lo ancho en f2 y baja 2 % | `entrada: "dgnkEscala"` | Swish | Piso de abajo, delante del pecho |
| **C03** | **Relevo con barrido de bloques** | 15,37 · 20,0 · 24,6 | La vieja se rompe en 7–9 franjas y se va (+5/+15/+30/+45 %); la nueva llega en franjas (−20/−12/−4/0 %). Solape de 1 c | `salida: "dgnkFranjas"` + `entrada: "dgnkFranjasEntra"` | Whoosh digital doble | Cambiar SOLO el piso de abajo |
| **C04** | **Glitch que se monta** («EVER») | 2,40 · 38,9 | Fantasmas magenta (+12 px) y cian (−8 px) que se juntan en 3 c. Pisa a la palabra anterior | `dgnkGlitch(g, t, {…})` | — (por medir) | La palabra récord |
| **C05** | **Ola de color letra por letra** | 4,33 · 26,08 | Cada letra pasa blanco → rojo → blanco: se enciende 4 c, con 3,5 c de desfase entre letras (17 c en total) | `vida: "ola", acento: ROJO` | — (por medir) | Cifra o palabra que hay que mirar |
| **C06** | **Banderín detrás del titular** | 2,80 | Entra de la derecha en 3 c (+60 % → 0, desenfoque 40/15/0). Capas: video → banderín → texto → persona | `dgnkBanderin(g, t, {x, y, w, h, col})` | — | Objeto que «firma» el titular (en SL, el azul marino) |
| **C07** | **Reemplazo en el sitio** | 4,0 | Cambia solo la palabra de arriba, en 1 c y en el mismo lugar; el resto no se mueve | `entrada: "seco"` | — | «El titular se actualiza» ($10M → $20M → $30M) |
| **C08** | **Sube con eco vertical** («it was us!») | 9,33 | f0: 3 copias apiladas cada 6 % (op 1/0,4/0,25). Sube 10 % en 3 c; escala 0,85 → 1 | `dgnkEco(g, t, {…})` | — | Remate que «salta desde la mesa» |
| **C09** | **Pegado al plano** | 9,43 | Con el punch-in ×1,12 el titular crece exactamente un 12 % | `enPlano(…)` (ya existe) | — | Siempre que haya zoom de cámara |
| **C10** | **Barrido de bloques hacia afuera** | 16,43 · 44,83 | Los 2 pisos salen JUNTOS: +3/+18/+40 %, se rompen en franjas y se van en 4 c | `salida: "dgnkFuera"` | Whoosh | Fin de un titular |
| **C11** | **Disolución con desenfoque** (la única salida suave) | 34,53 | Opacidad 1/0,8/0,6/0,45/0,3/0,15/0 con desenfoque de 0 a 4 px; las palabras se van una tras otra | `salida: "dgnkDisuelve"` | — | Cierre de capítulo |
| **C12** | **Titular de 2 pisos detrás y delante** (la composición) | 3,50 · 9,60 · 13,80 | Lo de arriba detrás de la cabeza; lo de abajo delante del pecho, 12–18 c después | `pilaPegada(…, capa "detras"/"delante")` + C01/C02 | Los de sus piezas | Gancho y frases-cifra |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C12 + C01 + C02 + C05 + C06 | En Torre 3: «muchas / personas» detrás de ella con barrido, banderín azul marino, y «nos han / preguntado» delante con escala y ola roja. Misma estructura que «Last year / highest sale EVER» | `img/C12_vs.jpg` |

## No copiar

- La letra redondeada ni los azules de su marca.
- El agente no lleva subtítulos sobre la cara; nosotros tampoco: lo de adelante va del mentón para abajo.

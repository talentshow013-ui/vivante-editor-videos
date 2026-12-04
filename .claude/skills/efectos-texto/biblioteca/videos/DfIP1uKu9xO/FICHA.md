# DfIP1uKu9xO · «NO Edit vs FINAL»: buyers / to buy a new CONSTRUCTION (realtora dentro de una tarjeta)

- **Video:** 53,7 s. Está en `MATERIAL/6_REFERENCIAS/descargadas/refs_constructora_nov28/videos/DfIP1uKu9xO.mp4`.
- **Ojo:** todo pasa dentro de una tarjeta de x 37–93 %, y el texto entra y sale por su borde.
- **Números:** 30 cps, medidos con máscara de color (`cache/estudio_subtitulos/analisis/*/…DfIP1uKu9xO.md`).
- **Código:** `motion_kit/componentes/biblioteca/DfIP1uKu9xO.js`.

## El look

| Capa | Regla |
|---|---|
| **El más «producido»** | Cada línea tiene su entrada, su vida (deriva, halo, raya de luz) y su salida. |
| **3 voces** | Heavy MAYÚSCULA como clave, Heavy cursiva como matiz, y una palabra puente chica (1/3) pegada arriba-izquierda que la pisa un 20 %. |
| **Colores** | Lima, oro, rojo y blanco. En SL: blanco + rojo, con el halo en rojo. |
| **Separador** | Un destello de tarjeta cada ≈ 5 s; el texto nuevo nace DENTRO del destello. |

## Códigos

| Código | Nombre | Dónde en la ref | Números | Cómo se llama en el motor | Sonido | Cuándo usarlo |
|---|---|---|---|---|---|---|
| **C01** | **Puerta giratoria desde el borde** (la firma, ~14 líneas) | 0,10 · 2,63 · 3,10 · 6,13 · 28,47 | Giro en Y 72 → 50 → 23 → 0° con la bisagra a la izquierda; rotación Z −10° → 0; desenfoque X 25 → 0 (5 c). Las líneas entran cada 5–6 c y la de color sube en diagonal hasta pisar el 20 % de la anterior | `entrada: "dfiPuerta"` (= `puerta`) + `"dfiDiagonal"`, `vida: "deriva"` | Whoosh corto por línea | Pila de 2–3 líneas |
| **C02** | **Sube desde la cadera con halo que se apaga** | 1,83 «THE DECISION» · 10,63 | Sube 8,2 % en 5 c, estirada en Y 1,6 → 1, desenfoque vertical 40 px en f0–f1, −4°; el resplandor nace al 100 % y se apaga ×0,9/c; a los 10 c una raya de luz recorre la base | `entrada: "dfiHalo"`, `glowCol` | — | La palabra de decisión, detrás del torso |
| **C03** | **Bandera que se endereza** | 46,03 · 52,60 | Rota +15° → 0 y sube 12 % en 9 c; a los 18 c parpadea como neón | `entrada: "dfiBandera"`, `vida: "dfiNeon"` | — | Cierre o CTA (sin la curva del arco, que falta) |
| **C04** | **Salida en tajadas horizontales** | 8,33 · 15,4 | Franjas corridas a la derecha (5–25 %), desenfoque 40 px, opacidad 100 → 0 en 5–6 c; la línea de arriba sale primero | `salida: "dfiTajadas"` | Glitch digital | Fin de bloque |
| **C05** | **Barrido con arco + ícono puente** | 4,67 | El bloque sale a la derecha; pasa un arco blanco; un ícono de vidrio cruza dando una voltereta y cambia de dibujo | pendiente | — | Paso de un tema a otro |
| **C06** | **Cinta que se desenrolla** | 10,30 | Entra curvada (cilindro) y se aplana en 6 c, barriendo el subtítulo | pendiente | — | — |
| **C07** | **Barrido de color dentro de la palabra** | 28,67 «BASICALLY» | Entra blanca; un relleno rojo avanza 1 letra cada 1,2 c y el blanco queda de contorno | `dfiRellena(g, t, {…, colRelleno})` | — | Palabra que «se carga» |
| **C08** | **Ficha de vidrio que cae dando vueltas + contador** | 30,17 «$1,850/MO» | Entra girando en 3D (canto → 0° en 6 c), crece 0,6 → 1; el ícono llega con destello; el contador sube lineal | `dfiFicha(g, t, {x, y, titulo, valor})` | — | Datos con cifra (solo verificados) |
| **C09** | **Letras acostadas en el piso** | 19,13 | Texto en la perspectiva del suelo, pegado al terreno | pendiente (necesita seguimiento del plano) | — | Lote o terreno |
| **C10** | **Torsión y caída** | 1,33 | Se dobla +8°, baja al 40 % con desenfoque 30 px y se va en 3 c; lo remata un destello | `salida: "dfiTorsion"` + `dfiDestello` | — | Salida del gancho |
| **C11** | **Se derrite hacia abajo** | 52,57 | Escala Y 1 → 2,5 con desenfoque vertical en 3 c, mientras sube el bloque nuevo | `salida: "dfiDerrite"` | — | Relevo vertical |
| **C12** | **Destello de tarjeta** (separador) | 10 veces | Blanco 35/70/70/20 % en 4 c; el texto nuevo nace dentro | `dfiDestello(g, t, tCorte)` | — | Entre frases |

## Validado contra la referencia (30-nov)

| Código | Resultado | Foto |
|---|---|---|
| C01 | En Torre 3: «zonas» (puerta) → «sociales» roja en diagonal → «ENTREGADAS» (puerta), como «to buy / a new / CONSTRUCTION» | `img/C01_vs.jpg` |

**Pendientes:** C05, C06, C09, y la curva del arco de C03.

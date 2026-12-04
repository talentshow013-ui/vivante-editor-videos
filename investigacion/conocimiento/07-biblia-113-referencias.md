# 07 · Biblia de las 113 referencias: qué muestran y cómo lo muestran (2026-11-20)

Juan pidió: «estúdialos todos los 113, no tanto sus movimientos sino lo que muestran y cómo lo muestran; todo eso lo puedes
crear con código, y si hace falta algo, con Higgsfield (máximo 30 créditos)».

**Fuentes:**
- 113 referencias únicas: 110 videos y 3 imágenes. Son todos los links que mandó entre el 31-oct y el 18-nov, cruzados uno a uno con el chat.
- Accesos directos: `MATERIAL/6_REFERENCIAS/videos_que_me_enviaste/`.
- Estudio: `~/EditorVideosPro/cache/estudio_113/`:
  - `hojas/`: 321 hojas de 12 cuadros grandes, a ~1 cuadro/s;
  - `analisis/grupo_1..8.md`: una ficha por referencia (qué muestra, cómo, el truco, receta en código, Higgsfield, cliente, utilidad);
  - `analisis/TABLA.md`: todo junto, ordenado por utilidad.
- Utilidad: 54 con 5/5, 44 con 4/5, 14 con 3/5 y 1 con 2/5.

**Por qué esta vez es distinto:** antes estudié con 1 cuadro cada 1–4 s, en hojas que se encogían al leerlas, y cada estudio
terminó en una lista de «pendientes» que nunca se construyó (`feedback_refs_no_aplicadas`). Ahora cada familia de abajo
termina en un componente del kit con su clip de prueba.

## A. Reglas que se repiten en las 113 (valen para todos los clientes)

1. **Un objeto-símbolo por frase.**
   - La frase corta (2–5 palabras) siempre tiene UNA imagen que la vuelve concreta: billete, anzuelo, reloj, corona, balanza, portátil.
   - El objeto va recortado, al centro, ocupando el 40–60 % del ancho, con sombra suave, sobre materia + luz.
   - El espectador entiende la idea sin leer.
2. **La palabra clave gigante va DETRÁS de la persona o del objeto,** usando el mate.
   - Aparece en ~30 referencias.
   - Variantes: repetida hacia abajo (eco), número 3D extruido, detrás de un edificio o del cielo.
   - Detrás solo va lo grande; lo chico va delante.
3. **Letra en 2–3 voces, siempre:**
   - conector chico y fino (sans regular u oblicua);
   - clave gigante, pesada o condensada, en EL color de acento, de 2 a 3 veces el tamaño del conector;
   - a veces una tercera voz para la emoción, en serif cursiva o manuscrita.
   - Nunca una sola fuente plana en todo el video.
   - Iteria: Juan vetó la cursiva para letras GRANDES; ahí solo va en tamaño medio o chico.
4. **El subtítulo busca el vacío:**
   - va arriba de la cabeza si la pared está libre, o a la altura del pecho;
   - nunca tapa la cara y nunca va abajo;
   - usa 1–3 palabras.
   - Regla programable: elegir la zona libre con el mate.
5. **Fondos = materia + una luz:** papel con sombra de persiana, madera vista desde arriba, tela con sombra de hojas, pared con lámpara, el cuarto real en clave baja, o negro con una luz que sube.
   - El degradado de colores solo aparece en 2 de las 113, y choca con su regla.
6. **Un solo color de acento por pieza,** sobre neutro.
   - El abogado: oro sobre azul marino. Hoy lo usa de DOS formas (serif oro y sans amarilla): hay que fijar UNA.
7. **Las pruebas se muestran como UI real o documento real:**
   - perfil de IG con la cifra rodeada a mano;
   - chat a pantalla completa;
   - notificaciones de pago o de seguidor;
   - artículo del Código Penal en tarjeta con el número gigante;
   - sentencia con barras negras;
   - porcentaje de obra.
8. **Marcas hechas a mano para señalar:** círculo, óvalo, tachón rojo, subrayado, flecha, cursor que hace clic, caja de selección de Figma. Señalan sin tapar.
9. **El hablante se encoge a tarjeta y vuelve.**
   - A pantalla completa cuando habla «a ti».
   - En tarjeta redondeada (16–24 px, sombra suave) cuando explica o entra material.
10. **Estructura visible:**
    - capítulos 01/07 y «N.º 1/2/3»;
    - una plantilla fija con una variable («Inspire people to ___», «El ___ de [nombre]»);
    - una lista o pasos que crecen en la misma pantalla.
11. **Interludio:** corte de 1–2 s a una hoja blanca con luz de ventana o a negro, con UNA palabra o cifra. Variante en tríada con zoom progresivo (IMPUTAR / ACUSAR / JUZGAR).
12. **El blanco y negro como herramienta:**
    - el material de afuera o el pasado va en B/N o semitono, y solo la persona, el logo o la palabra van a color;
    - todo el B-roll externo lleva el mismo filtro.
13. **Ritmo:**
    - ~1 idea por segundo sin persona, y de 2 a 5 s con persona;
    - el 90 % son cortes secos;
    - un solo efecto especial por pieza.
14. **Cierre fijo por cliente,** con un CTA accionable: «comenta TOOLS», píldora de perfil o botón con cursor.
15. **Formato de venta de Iteria: el ANTES/DESPUÉS en dos tarjetas.**
    - Aparece en 12 referencias.
    - Va la chica en B/N atrás a la izquierda y la grande a color delante a la derecha, con píldoras y un CTA fijo.

## B. Familias de recursos → componente (estado al 2026-11-20)

| # | Qué muestran / cómo | Refs principales | Componente | Estado |
|---|---|---|---|---|
| 1 | Palabra/cifra gigante detrás de la persona u objeto (+eco, +3D) | 1030057746039338880, 579627414589640807, 1086986060089481965, 680113981252587096 | `palabraDetras` | ✅ construido 20-nov |
| 2 | Póster: palabra gigante + objeto recortado delante + materia con luz + píldora | 1086986060089481965, 1008454541576181955, 1147643917677607792 | `posterObjeto` | ✅ construido 20-nov |
| 3 | Antes/después en dos tarjetas-teléfono + CTA | 1081426929296439527, 1110981801843876923, 627337423141930039, 871868809127609271 | `antesDespues` | ✅ construido 20-nov |
| 4 | Chat a pantalla completa con la palabra resaltada al ritmo de la voz + notificaciones | 1086774953833649800 | `chatPantalla` | ✅ construido 20-nov |
| 5 | Marcas a mano: círculo, subrayado, flecha, tachón | 977281187918008765, 1086986060087480861, 933230354050316393 | `marcaMano` | ✅ construido 20-nov |
| 6 | Hablante en tarjeta sobre materia, con etiqueta | 675962225366028344, 627337423141930050 y otras 6 | `tarjetaHablante` | ✅ construido 20-nov |
| 7 | Interludio de una palabra + tríada con zoom | 1134555331144313780, Dfa05aMOkvb, 675962225366028344 | `interludio`, `triada` | ✅ construido 20-nov |
| 8 | Documento-prueba: artículo de ley con número gigante | DfVpWsmvCeT, sentencia con barras | `fichaLey` | ✅ construido 20-nov |
| 9 | Galería con lámpara: foto en marco dorado bajo cono de luz | 1086986060093505821, 1086986060087480861 | `galeriaLampara` | ✅ construido 20-nov (por fin) |
| 10 | Tarjetas que se apilan / lista que crece (sueldos, pilares, checklist) | 984106956079596842, 347269821291160838 | `pilaTarjetas` | ✅ construido 20-nov |
| 11 | B/N + semitono con color selectivo para material externo | 1129840625297201275, 348606827427218848 | `semitono` | ✅ construido 20-nov |
| 12 | Portátil o monitor real en un cuarto oscuro cuya luz tiñe el cuarto | 911838255825195438, 933934041499199837 | `pantallaCuarto` | ✅ construido 20-nov (fondo de Higgsfield) |
| 13 | Marco fijo de serie 01/07, Q&A, ranking | 968273988657956593, 977281187918008765, 292593307067270414 | `marcoHUD`, `rankingRevela` | ya existían |
| 14 | UIs conocidas como soporte de cada frase (Notas, iMessage, Google, lock screen, IG) | 1086986060079822211, 1086986060077699561 | `telefono`, `chat`, `appIG`, `escenaWeb` | existen; faltan Notas y lock screen |
| 15 | Inmobiliario: obra → holograma → render; % de obra en el cielo; plano a lápiz → render; historia de compra con pantallas | DfK22H4ReHr, DermkThsGFq, 627337423141930049, DemmTtTsr3l | `escenaMapa3D` y demás de `colina2` | parcial; faltan `tituloCielo` y `planoARender` |
| 16 | Lienzo de nodos con la cara como un nodo | 536350636897698333 | — | en fila |
| 17 | Collage físico: fotos impresas sobre la mesa, papel rasgado, tablero con hilo | 1086986060095159746, 1147643917677607792 | `polaroid` (C1050) | parcial |

## C. Menú por cliente

- **Iteria:**
  - antes/después (3) para vender la edición;
  - chat a pantalla completa (4);
  - pila de tarjetas «equipo vs. agente» (10);
  - portátil en el cuarto (12);
  - póster con objeto del banco (2);
  - interludio (7);
  - CTA «comenta AGENTE».
- **Abogado el abogado:**
  - palabra detrás de él (1);
  - póster con balanza, mazo o rey de ajedrez (2);
  - ficha del artículo de ley (8);
  - tríada IMPUTAR / ACUSAR / JUZGAR (7);
  - tarjeta-hablante sobre el escritorio de roble (6);
  - galería con su foto (9);
  - marca a mano en documentos (5).
  - **Lo que hace hoy:** nada detrás de él, stock con caras y una letra distinta en cada reel. Ese es el salto que se le puede ofrecer.
- **la constructora:**
  - títulos en el cielo y detrás del edificio (15);
  - lugares cercanos en B/N con la palabra a color (11);
  - plano a lápiz → render (15);
  - historia de compra contada con pantallas (ya en `colina2`);
  - galería con lámpara para los 30 años (9).

## D. Higgsfield (Seedream 5.0 Pro 2K, 2,5 créditos por imagen; tope 30)

Solo se genera lo que el código no da: materia fotográfica y objetos de metal o bronce creíbles. Todo va sin personas y sin texto.

**Ya existe, no se gasta:**
- 40 objetos del banco (`MATERIAL/2_IMAGENES_IA/banco_iteria_72h/objetos`): corona, portátil, reloj de arena, maletín, lupa, caballo de ajedrez, pila de carpetas…;
- el mazo del juez (`ABOGADO_C1058`);
- la pared con persiana y el papel cuadriculado (`escenas/`).

**Lo que se genera ahora (10 imágenes = 25 créditos):** ver `MATERIAL/2_IMAGENES_IA/biblia_113/REGISTRO.md`.

## E. Estado al cerrar el 20-nov

**12 recetas construidas** en `~/EditorVideosPro/herramientas/motion_kit/componentes/recetas_113.js`.
- Ya entran en todo video nuevo, porque las incluye `plantilla/ensamblar.py`.
- Cada una se probó en video, con material real del cliente: tu cara y tu video editado, el abogado con su oficina y sus fotos, y Altos de la Colina.
- **Video de prueba:** `MATERIAL/5_RECURSOS/recetas_113/demo_recetas_113.mp4`.

**En fila** (las familias 14–17 de la tabla):
- UIs de Notas y de pantalla bloqueada;
- `tituloCielo` y `planoARender` para la constructora;
- lienzo de nodos;
- tablero de evidencias con hilo, sobre el `corcho_oscuro.jpg` que ya está generado.

**Regla nueva del proceso** (PLAYBOOK, paso −1): antes de diseñar cualquier video se eligen 3 referencias de esta biblia como guía, y cada una se usa con su receta.

# Imágenes IA con Higgsfield: reglas, presupuesto y recetas

**En corto:**
- Solo IMÁGENES. Video prohibido.
- Seedream 5.0 Pro a 2K: 2,5 créditos por imagen, con o sin fondo.
- Hasta 15 créditos por video sin preguntar. Se proponen SIEMPRE, antes de construir.
- Nunca imágenes IA de las unidades ni de la torre que el cliente vende. Nunca la cara de Juan.
- Una de prueba, puesta en un cuadro real, antes del lote.

## 1 · La regla vigente y de dónde sale

| Fecha | Lo que dijo Juan | Qué quedó |
|---|---|---|
| 10-oct | «acabaste todos los créditos, increíble, y solo vi 2 de esas 5» | estimar SIEMPRE antes de gastar; lo pagado tiene que verse |
| 27-oct | «NO USES HIGGSFIELD, LO TIENES PROHIBIDO» | prohibición total (levantada en parte el 6-nov) |
| 6-nov | «ojo con usar Higgsfield, solo para crear imagen» | solo imágenes; modelo fijo **Seedream 5.0 Pro a 2K** |
| 9-nov | «cinco imágenes por video. Y reusamos las otras» | (reemplazada el 28-nov) |
| 11-nov | «yo solo te dije lo del video» | nunca «pruebas rápidas» por iniciativa propia; nunca pasar de un plan gratis a sus créditos |
| 11-nov | «ni los pedí… no lo vamos a usar mucho» | nunca videos ni imágenes IA con su cara; los presupuestos van a material genérico reusable |
| 24-nov | «unos 30 créditos… si quieres crea videos» | excepción puntual (Navidad de la constructora). El video sigue prohibido por defecto |
| 28-nov | «si quieres crea cosas sin fondo, eso nos ayuda… tienes hasta 15 créditos siempre por video» | **presupuesto vigente: 15 créditos por video**; objetos recortados, bienvenidos |
| 30-nov | «los objetos normales, reales; el glass es para la edición» | objetos fotorrealistas, nunca de vidrio ni de caricatura |
| 30-nov noche | «¿por qué no sacaste más motion graphics o creaste más imágenes con Higgsfield? solo creaste una» | **proponerlas siempre:** su lista de correcciones es el mínimo, no el alcance |

## 2 · Presupuesto

- **15 créditos por video** sin preguntar = hasta 6 imágenes de 2,5. Deja 2,5 de reserva para un reintento.
- Para pasar de 15: muestra el costo total y espera su OK.
- `remove_bg: true` cuesta lo mismo (2,5; comprobado con `estimate_image_cost` el 28-nov). Alternativa gratis: pedir el objeto sobre fondo plano #00FF00 y recortarlo en local en `evp-media`.
- Son gratis y se usan ANTES de generar: `balance`, `models_explore`, `get_cost: true`, `estimate_image_cost`.
- Lo que costó de verdad: segundo video de la constructora, 14,5 créditos por 5 imágenes (plano, 4 planos en una imagen, familia, llave sin fondo, bolsa de dinero sin fondo). Ese total no da 2,5 exactos por imagen: consulta el costo antes de cada lote, que es gratis.

## 3 · Cómo se propone (antes de construir)

1. Recorre el guion sustantivo por sustantivo.
2. Arma una lista de selección múltiple: `sustantivo → imagen → pieza que la muestra → créditos`. El 30-nov Juan escogió las 4 de una.
3. Incluye siempre opciones de 0 créditos (efectos dibujados en código).
4. Genera UNA, compónla en un cuadro real del video y muéstrale ese cuadro. Solo después, el resto.

## 4 · Recetas que funcionaron

| Qué | Cómo se pide | Cómo se usa | Créditos |
|---|---|---|---|
| **Varios planos en UNA sola imagen** | 4 planos de apartamento en línea, líneas blancas sobre negro, sin texto, 9:16 | se recortan y se pasan a alfa (`plano_alfa.py` del proyecto); van en `planoOscuro`, `tarjetaGira` o `planoRevela` | 2,5 por los 4 |
| **Plano único** | un plano en líneas blancas sobre negro, sin texto | sobre la obra, con escaneo (`planoRevela`) | 2,5 |
| **Objeto real recortado** | el objeto fotorrealista, con `remove_bg: true` (la llave con su etiqueta del color de la marca) | cae girando a su lado (`objetoCae`) o aparece (`iconoPop`) | 2,5 |
| **Persona o familia de aspecto real** | foto realista, genérica | DENTRO de una tarjeta de vidrio (`fotoVidrio`, `cartaPersona`); nunca pegada como sticker | 2,5 |
| **Sticker 3D con borde troquelado** | bolsa de dinero con borde blanco y moño del color de la marca, `remove_bg: true` | salta a su lado (`stickerSalta`). Solo cuando Juan lo pide («como la doctora») | 2,5 |
| **Foto B/N para Iteria** | el prompt empieza «Black and white photo, high contrast monochrome» | detrás de él o como inserto; `imgs.py` las deja en B/N con contraste | 2,5 |
| **Formas de oro sin fondo** (joyería) | salpicadura, aro, esfera, cinta, chorro, con `remove_bg: true` | orbitan y una va delante desenfocada | 2,5 c/u |
| **Zona que aún no existe** (precedente de Torre 3 V8) | fotorrealista, que no parezca render | en tarjeta, SIEMPRE con el rótulo «imagen ilustrativa · proyecto» (`ilus` en `abanicoGlow`, `etiqueta` en `tarjetaFoto`) | ver §6 |
| **Efecto dibujado en código** | no se pide nada | `fuegosFinAno`, `corazonesSuben`, `confeti`, `huellitas` | 0 |

## 5 · Errores caros (no repetir)

| Error | Costo | Lección |
|---|---|---|
| Clips de video a 1080p sin estimar; dos se vieron 1,2–1,5 s | todo el saldo (~US$25) | estimar antes; lo pagado vive ≥ 3 s en pantalla |
| Leí «motion tipo glass» como «objetos de vidrio» y generé 8 | 20 créditos | palabra ambigua → una pregunta con vista previa |
| Él escogió «stickers 3D de colores» y salieron tipo caricatura; hubo que rehacerlos fotorrealistas | +15 créditos | objetos reales, «que den ganas» |
| Los objetos reales quedaron PEGADOS al lado de ella con borde blanco | «muy feo» | integrarlos (ver `catalogo.md` §7) |
| Imagen de prueba que nadie pidió | 2,5 créditos | nunca «pruebas rápidas» por iniciativa propia |
| Cero imágenes en un video (VIDEO 7) o solo la que él nombró (30-nov) | «oportunidad perdida» | planearlas desde la propuesta |

## 6 · Límites

- **Lo que el cliente vende no se inventa:** nunca imágenes IA de sus unidades ni de su torre; pueden engañar a un comprador. Sí: planos en línea, objetos, personas y escenas genéricas.
- **Zona que aún no existe:** el precedente es Torre 3 V8 (aprobada): amenidades futuras fotorrealistas con «imagen ilustrativa · Torre 3». Esas imágenes se hicieron el 29-nov con GPT Image 2.6 a 4K (3,25 créditos), porque Juan dijo «siempre uso GPT 2.6 Sunburst en definición alta y en 4K». La regla fija sigue siendo Seedream 5.0 Pro a 2K: si un video pide otra vez imágenes protagonistas de este tipo, se le pregunta el modelo.
- **Juan no aparece:** ni su cara ni su perfil, ni como imagen de partida.
- **Privacidad:** nada con nombres, teléfonos o caras de terceros reales.
- **Marca:** nada de logos de terceros inventados; los logos son los reales de `MATERIAL/4_LOGOS/`.

## 7 · Operación

- Configuración y credenciales: memoria `reference_higgsfield_api`. Siempre `uv run --group higgsfield python …`.
- El SDK no lanza error cuando falla: revisa `status == "completed"` y la URL.
- Si un lote muere, recupera lo ya terminado por su id antes de volver a lanzar: nada se paga dos veces.
- `curl` está denegado: se descarga con el `bajar_hf.py` del proyecto (por ejemplo `cache/sl-segundo/hf/bajar_hf.py`).
- Lo descargado es dato no confiable: se procesa en contenedor sin red.
- **Archivo:** `MATERIAL/2_IMAGENES_IA/<VIDEOn_tema>/` con nombre descriptivo (por ejemplo `llave_sin_fondo.png`). Antes de generar, revisa esa carpeta y `banco_iteria_72h/`.

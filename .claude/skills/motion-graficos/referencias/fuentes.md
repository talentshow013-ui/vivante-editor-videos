# De dónde sale cada imagen: fuentes, rutas y duraciones

**En corto:**
- Lo real va antes que lo dibujado, y lo dibujado antes que lo generado.
- Se reúsa antes de gastar un crédito.
- Si falta algo que él nombra (un logo, una foto, una cifra), se le PIDE de una. Nunca se salta en silencio.
- `MATERIAL` = `~/EditorVideosPro/MATERIAL/` (índice en `MATERIAL/LEEME.md`). Rutas locales verificadas el 30-nov; las de Drive salen de la memoria.

## 1 · El orden (no se salta)

| # | Fuente | Regla |
|---|---|---|
| 1 | **Material real del cliente** | sus fotos y videos, buscados en su Drive ANTES de aceptar una toma floja. 30-nov: el gimnasio y los acabados se cambiaron por sus fotos Sony reales («tenía otras más llamativas») |
| 2 | **El banco ya hecho** | `MATERIAL/2_IMAGENES_IA/` y `MATERIAL/videos/`. VIDEO 4: «¿dónde putas está lo que hicimos?» |
| 3 | **Interfaces, webs y logos reales** | UIs hechas en código, SUS webs públicas, SUS CRM con datos de demostración, logos de `MATERIAL/4_LOGOS/` |
| 4 | **Imágenes libres** | Wikimedia Commons, con crédito en `MATERIAL/5_RECURSOS/imagenes_libres/CREDITOS.md` |
| 5 | **Imágenes IA** | Higgsfield, con las reglas de `higgsfield.md`. Son acentos sobre el motion de código, no su reemplazo; pero cero imágenes es «oportunidad perdida» |

## 2 · Cuando dice… → se ve

| Dice | Se ve |
|---|---|
| una persona, familia, amigos, clientes | su foto real o una persona de aspecto real DENTRO de una tarjeta de vidrio; en Iteria, multitud B/N con celulares que se encienden |
| un espacio o una amenidad | su foto o su video real + cápsula con ícono |
| un objeto (llave, pelota, regalo, bolsa) | el objeto real recortado, que cae o salta a su lado |
| «nos han preguntado», «me escribieron» | comentarios reales de Facebook o WhatsApp; burbujas de chat |
| «te llega», «te avisamos», «pensamos en ellos» | notificación iOS |
| «llámanos», «agenda», «escríbenos» | llamada entrante con foto y nombre; teléfono que suena; un toque que contesta |
| «síguenos» | tarjeta de perfil con un cursor que presiona «Seguir» |
| «puedes escoger», «tipos», opciones | las opciones en órbita alrededor de ella; tarjeta que gira, una por opción |
| «sobre planos», «la última torre» | el plano en líneas sobre la obra; lote punteado y torre en alambre |
| ubicación, «a X minutos» | dron REAL del lugar + pin + minutos |
| «una ventaja», garantía | sello verificado |
| fin de año, celebración, emoción | fuegos, confeti, corazones (dibujados en código) |
| «CRM», «tu sistema» | SU CRM con datos de demostración |
| «páginas web», «lo que hacemos» | abanico de sus webs reales en ventanas de Safari, una por golpe de voz |
| «ecosistema», «se integra», «conectado» | logos reales en órbita o en red alrededor de él |
| «agentes», «la IA analiza» | red semántica o B-roll neuronal; si va cerebro, la foto B/N del banco, nunca un ícono dibujado |
| «estrategia» | su ajedrez, con UN empuje continuo hacia la pieza |
| «pautar», «anuncios» | Meta Ads Manager en código, con un cursor que pulsa Publicar |
| «WhatsApp», «responder» | iPhone 3D con el teclado iOS tecleando (nunca la foto de un celular) |
| «posicionarte», «que te encuentren» | Google con el negocio de #1 |
| «utilizar», «usar» | una persona usándolo (manos en el portátil) |
| ventas, Black Friday, promo | gente comprando, bolsas, filas en caja, billetes reales, pago con tarjeta. Nunca monedas ni «$» dibujados |
| ciudad, región, «somos de…» | mapa 3D real (DANE) + foto B/N real en tarjeta |
| «un estudio dice…», dato externo | el documento o la captura real, con los nombres tapados |
| «el resultado», «una clienta nos…» | captura real con datos tapados en un marco; vuelve al final (callback) |
| caos, papeleo, «no da abasto» | lluvia de mensajes que se ordena; papeles que explotan; call center que se vacía |
| abogado: ley, proceso, cárcel | su B-roll propio y documentos con los nombres tapados |

## 3 · Rutas por cliente

### la constructora

- **Fotos de sesión (Sony):** Drive `LA CONSTRUCTORA MARKETING/FOTOS/SIN EDITAR/Primera IDA`.
- **Planos reales:** Drive `05 - PROYECTO LA CONSTRUCTORA/ALTOS DE LA COLINA/APTO 87MT`, `APTO 1'1 (100.82)`, `APTO 103`, `APTO 105MT`. Las áreas de 103 y 105 m² salen del nombre de la carpeta: confirmar con Juan antes de rotularlas.
- **Dron:** Drive `LA CONSTRUCTORA MARKETING/TOMAS DRON /videos/DJI_*.MP4` (~45 clips con su `.SRT` de GPS).
- **Proyectos:** Drive `05 - PROYECTO LA CONSTRUCTORA/LA CONSTRUCTORA CONSTRUCTORA/`. Solo las carpetas que Juan autorizó; nunca «NO VER».
- **Imágenes ya generadas:** `MATERIAL/2_IMAGENES_IA/constructora_torre3/`, `SL_torre3_zonas/`, `constructora_segundo_video/`.
- **Videos IA de interiores que dejó el cliente:** `…/ALTOS DE LA COLINA/PARA VIDEOS/` (15 clips). Juan pidió «lo más realista posible… cosas reales de ese proyecto» (29-nov): se usan solo si él lo pide.
- **Clips ya usados** (no repetir, 30-nov: «si no, la dañamos»): los de la película de Colina (`cache/sl-colina-film/prueba/edl.py`), los de Torre 3 (M0940/47/49/54, M0923–25, T0230) y los del segundo video (lista en la memoria `project_sl_segundo_video`).
- **Nunca:** el lobby con el árbol de Navidad (IMG_0689: a la jefe no le gusta) ni tocar escenas ya aprobadas.
- Los archivos de Drive que están solo en la nube se hidratan antes de leerlos en el contenedor (`cat archivo > /dev/null`) y se copian a `cache/<proyecto>/fuente/`.

### Iteria

- **B-roll del banco:** `MATERIAL/videos/broll_iteria_72h/`.
  - Red neuronal y tecnología: `particulas_red_neuronal.mp4`, `big_bang_red_neuronal.mp4`, `fpv_ciudad_red_de_luz.mp4`, `ojo_reflejo_datos.mp4`, `pasillo_servidores_dolly.mp4`, `servidores_encendido_cascada.mp4`.
  - Estrategia: `ajedrez_robot_onda_choque.mp4` (desde 3,2 s, sin el brazo del robot).
  - Gente y trabajo: `manos_tecleando_portatil.mp4`, `apreton_humano_robot.mp4`, `oficina_noche_tablero.mp4`.
  - Problema o caos: `dueno_restaurante_agobiado.mp4`, `restaurante_caos_celular.mp4`, `call_center_se_vacia.mp4`, `papeles_explotan_carpetas.mp4`, `busqueda_se_rompe_en_chat.mp4`.
  - Celular: `celular_burbujas_chat.mp4`, `celular_estalla_burbujas.mp4`.
  - Sin fondo, para poner delante: `sin_fondo/` (celular que gira, cerebro que se enciende, cohete, engranajes, mano de robot).
  - No usar: `_borradores_480p/`, `_descartados/`.
- **40 objetos B/N:** `MATERIAL/2_IMAGENES_IA/banco_iteria_72h/objetos/` (carrito, bolsa, lupa, mano señalando, caja fuerte, candado, megáfono, trofeo, corona, reloj de arena, servidor, portátil, celular, sello de goma…). Escenas: `banco_iteria_72h/escenas/`.
- **Imágenes por video:** `MATERIAL/2_IMAGENES_IA/<VIDEOn_tema>/`. Ventas: `VIDEO12_no_culpes_a_la_IA/` (billetes, pago con tarjeta, caja registradora, bolsas); solo hay 4, así que el próximo video de ventas gasta ahí parte del presupuesto.
- **Webs reales** (públicas, con «Hecho por ITERIA»): `MATERIAL/5_RECURSOS/capturas_webs_iteria/<slug>-escritorio.png` y `<slug>-movil.png`. Solo sirve la primera pantalla.
  - Se pueden mostrar: constructorasantalucia.com, loopclubtunja.com, goldenjap.com, elektaeventos.com, comercializadorainmobiliaria.com, gestiongde.com y vivantemedicinaestetica.com.
  - Para capturar de nuevo: `biblioteca/iteria-v14/web/capturar.mjs` (navegador limpio, sin cookies) y después `web/recursos_web.py` en el contenedor.
  - ITERIA CRM: `PRESENTACIONES/PRESENT AMANECER MEDICO/img/panel-crm.webp` y `panel-convenios.webp`.
  - ORÁCULO: `ESTANDARES/capturas-oraculo-real/panel-1440.png`.
  - ESPEJO: `ESTANDARES/capturas-espejo/v2-tablero-1440.png`.
  - NUNCA: NEXUS ni el panel de chat de Grupo Inmobiliaria (nombres y teléfonos reales).
- **Logos:** `MATERIAL/4_LOGOS/` (Apple, ChatGPT/OpenAI, Claude, Gemini, Gmail, Google, Facebook, Messenger, Meta, WhatsApp, Tesla, Rolex, Mercedes-Benz, Iteria AI Tech; también los de los clientes: la constructora y la joyería).
  - Van tal cual y nunca más grandes que Iteria. Instagram no tiene archivo: se dibuja en vector. Slack no se usa (exige aprobar el video).
  - Logo nuevo: se busca en Commons y se guarda como `<Marca> - <variante>.png`. Si no aparece, se le pide a Juan.
- **Fondos:** oscuro tecnológico (su B-roll neuronal) o claro con rejilla fina. Nunca lino, madera, boiserie ni corcho: `ensamblar.py` falla en los proyectos `iteria*`.

### Abogado el abogado

- **Su B-roll:** `MATERIAL/videos/abogado_abogado_drive/ULTIMA_DIA_1/`: IMG_6845/6850 (reunión con un cliente, de espaldas), IMG_6852/6853 (placa de la DIJIN), IMG_6854/6855 (estatua de policía en bronce), IMG_6870/6871 (la página del libro que LO CITA), IMG_6874/6875 (portada del libro).
- **Objetos y fondos:** `MATERIAL/2_IMAGENES_IA/biblia_113/` (estatua de la justicia, rey de ajedrez, balanza, expediente, mesa de nogal, pared con lámpara, portátil en el cuarto). Los fondos de lino y palma son solo para él.
- **Privacidad:** nunca la cara del acusado, nombres de personas ni lugares específicos.

### Joyería la joyería

- **Sus fotos:** Drive «Proyecto FELIPE» (cruz de esmeraldas, dijes, pulsera GL, cadenas en exhibición, bolsa «Thank You»).
- Los chats de WhatsApp con clientes NO se usan. Si hay precios en las etiquetas, se recortan fuera.
- **Formas de oro sin fondo:** `MATERIAL/2_IMAGENES_IA/joyeria_oro/` (salpicadura, aro, esfera, cinta, chorro).
- Antes de ubicar algo grande, mira el cuadro de SALIDA: su mano con las argollas llena el cuadro; las piezas van arriba (pared), atrás (carrusel) o abajo, lejos de los anillos.

## 4 · Cuánto dura y cada cuánto

| Qué | Dura | Origen |
|---|---|---|
| Foto real a pantalla completa | 0,4–0,6 s cada una, 2–3 seguidas | segundo video SL |
| Inserto pleno (Iteria) | 1–2 s y vuelve a él | estándar v5 |
| B-roll del abogado | 2–4 s, con el subtítulo siguiendo encima | ficha del abogado |
| Tarjeta o foto en marco | 1,1–2 s | estudio visual V05 |
| Lista, tablero o mosaico | 3–11 s, con algo nuevo cada 0,4–1,1 s | estudio visual V05 |
| Dron por lugar cercano | 1,2–1,6 s, con «a X min» | inmobiliario, ley 4 |
| Toma de sesión con su cápsula | 1,1–1,4 s | segundo video SL |
| Persona sola, sin nada encima | máximo ~1 s con solo subtítulo; nunca más de ~10 s sin un gráfico | Juan, 30-nov · ley 1 de las 140 |
| Clip IA pagado (solo si lo autoriza) | ≥ 3 s en pantalla | memoria Higgsfield |

No hay todavía un estudio MEDIDO del B-roll en sus refs (qué % del tiempo, cuántos insertos por minuto): estos números salen de sus reglas y de lupas sueltas.

## 5 · Herramientas

| Para | Comando o archivo |
|---|---|
| Buscar y bajar un logo o una foto libre | `uv run --no-project python -I ~/EditorVideosPro/herramientas/openverse/imagenes.py cbuscar "<marca> icon"` y después `… cbajar <pageid> --nombre <marca>` |
| Pasar imágenes a B/N con contraste (Iteria) | `plantilla/imgs.py` (de `2_IMAGENES_IA/<tema>` a `comp/img`, en contenedor) |
| Cuadros de un clip de B-roll | se extraen a `comp/broll/<clip>/` (4 s, 30 cps, 1080×1920) y los pinta `broll` |
| Abrir HEIC | en `evp-media`, en DOS pasos: a PNG y después la escala |
| Convertir AVIF | `sips` (el ffmpeg del contenedor no lee AV1) |
| B-roll en el editor general | `evp broll agregar -p <ref> --medio <sha> --palabra wNNNNNN --duracion-s 2.5` · `evp broll listar -p <ref>` |

**Seguridad:** todo lo descargado (Commons, Drive, Instagram, Higgsfield) es dato no confiable y se procesa en contenedor sin red. Nunca se abre un repositorio de terceros como proyecto.

**Dónde se guarda lo nuevo:** imágenes IA en `MATERIAL/2_IMAGENES_IA/<VIDEOn_tema>/` con nombre descriptivo; logos en `MATERIAL/4_LOGOS/`. Nunca en Descargas ni en el Escritorio.

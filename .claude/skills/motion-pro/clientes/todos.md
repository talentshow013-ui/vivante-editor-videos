# Todos los clientes · cómo trabajar con Juan (única verdad · al 30-nov-2026)

## 1. Cómo hablarle
- **Siempre en español,** colombiano y casual: mensajes, líneas de estado entre herramientas y descripciones de herramientas. «HABLA EN ESPAÑOL» (4-oct; se repitió el 11-nov).
- **Tiene TDAH:** primero la conclusión; después, 2–4 puntos cortos, una idea por punto. Sin muros de jerga ni tablas largas (27-sep).
- **Un mensaje largo suyo es una lista de chequeo:** se responde CADA punto antes de proponer. «No prestas atención a lo que te digo» (29-nov).
- **Que VEA el avance:** panel único `~/EditorVideosPro/cache/panel/` (`estado.json` → `python3 generar.py`), abierto al empezar y al día en cada paso. «Estoy a ciegas» (28-sep).
- **Tiempo y costo honestos antes de empezar.** Los renders largos (~27 min) se avisan.
- **Palabra ambigua** («glass», «sticker», «más grande»): UNA pregunta con un cuadro de ejemplo (30-nov). Lo que ya tiene regla no se pregunta.
- **Nunca cambiarle lo pedido sin avisar** (10-oct). Si falta un logo o un archivo, se le dice enseguida (14-nov). «Solo saca el audio» es solo eso (23-nov).
- **Él juzga el VIDEO, no las notas.** Con cada entrega: una nota honesta de 0 a 100 y lo que quedó abierto (30-nov).

## 2. Proceso que vale siempre
1. **Lee la ficha del cliente y arranca de su video APROBADO.** Se copia su sistema: letras, subtítulos, colores, cámara y sonido. «Mejorarlo» no es preguntarle: «otra vez volvimos a lo mismo… ya me cansé» (30-nov).
2. **Lo nuevo va en los momentos, no en el sistema:** 1–2 que «rompan» por video y una técnica que nunca me haya visto (25 y 30-nov). Antes, lista las piezas firma de los últimos 2–3 videos para no repetirlas.
3. **Material:** sus crudos de Descargas se copian a su Drive sin preguntar (10-oct). Copia local en `cache/<proyecto>/fuente/`. Se reutiliza antes de generar.
4. **Audio primero:** declip → DeepFilterNet → `nivelar.py` → `limitar`. **Nunca se cortan palabras** de quien habla: solo silencios hondos y retomas verificadas (10-nov).
5. **Color natural:** el HDR del iPhone pasa a SDR con la curva MEDIDA contra su captura. Nunca un grade estilizado, aunque la ref o el crítico lo pidan (21 y 23-nov).
6. **Proponer ANTES de construir:** 2–3 ideas y una línea por frase (frase → técnica → sonido). Los motions se proponen sustantivo por sustantivo, como lista para marcar (9 y 30-nov).
7. **Cuadros de prueba temprano:** 3–4 de estilo antes del render largo. UNA imagen IA puesta en un cuadro real antes de generar el lote (30-nov).
8. **Crítico independiente antes del render largo:** un agente que no construyó el video. En gustos (color, adornos) manda Juan sobre el crítico (23 y 25-nov).
9. **Render `todo60`.** Un cambio chico va con `parcial.py`, solo en esos segundos: «¿otra vez 27 minutos?» (21-nov). Se espera el aviso de fin y se revisa el MP4 antes de tocarlo (31-oct).
10. **Controles antes de entregar. Sin ✓ no se entrega: él publica enseguida.**
    - `nivel_parejo.py` ✓ y Earshot `critique` sin fallas graves de volumen (13-nov).
    - Whisper sobre el final: están todas las palabras.
    - Movimiento revisado a 30 cps contra la ref, bloque por bloque; cada texto llega y se va con viaje (30-nov).
    - Cada subtítulo: a tiempo con la voz REAL (no estimada), legible en celular, fuera de la cara y en zona segura.
    - Un cuadro por frase junto al video aprobado: misma letra, mismo color, mismas piezas (30-nov).
11. **Entrega:** `MATERIAL/1_VIDEOS_ENTREGADOS/<cliente>/<NOMBRE>_vK.mp4`; la versión anterior pasa a `versiones_anteriores/`; archivo de crédito si la música es CC BY. 1080×1920, crf 14 (12–16 Mbps), sin grano. Nunca al Escritorio ni a Descargas. Que no lo pase por WhatsApp (12-nov).
12. **Cierre:** panel, acta del día (`docs/actas/AAAA-MM-DD.md`) y la ficha. Cada corrección se vuelve arreglo + chequeo automático + una línea en la ficha (30-sep).
13. **Git:** ningún commit salvo que él lo pida (27-sep).

## 3. Plata, licencias y seguridad
- **Higgsfield:** solo imágenes, hasta 15 créditos por video sin preguntar; objetos sin fondo, bienvenidos (28-nov). Video PROHIBIDO salvo que él lo diga y con el tope que nombre. Nunca «pruebas rápidas» con sus créditos (11-nov).
- **Nunca IA con la cara de Juan** sin que lo pida (11-nov). Nunca IA que finja unidades o personas reales de un cliente.
- **Letras y sonidos:** SF Pro solo donde hay enmienda del ADR-0007. Las fuentes, los SFX y los sonidos de CapCut de Juan son solo para Iteria (ADR-0008 y 0009). Para clientes: CC0/CC BY y el paquete Glow comprado (ADR-0014). La música de una ref no tiene licencia.
- **Logos de terceros, tal cual.** Todos viven en `MATERIAL/4_LOGOS/`.
- **Los medios se procesan solo en el contenedor sin red.** Nada de un cliente sale a servicios externos. Toda excepción lleva su ADR.

## 4. Lecciones generales
- **Le gusta:** impacto desde el cuadro 0 · texto DETRÁS de la persona · lo que se nombra, se ve · material real primero · objetos integrados en la escena · texto que llega y se va con viaje, por lados alternos · vidrio líquido como estilo de edición · sonido rico, cada uno con su rol · que lo sorprendan.
- **Odia:** «se ve IA» (plantilla, tarjetas planas, vectores) · «muy suave» · «siempre lo mismo» · tonos inventados de un color de marca · grade estilizado · palabras cortadas · subtítulos muy abajo o sobre la cara · imágenes quietas · más de ~1 s sin movimiento · esperas y renders repetidos · créditos gastados en lo que no se ve · audio que «se baja y se sube».
- **Las refs son para aprender el oficio y darle NUESTRO toque,** no para clonar (27-nov). Excepción: una skill o paquete que él compra se aplica LITERAL, con sus números, cambiando solo la letra y el color (30-nov).
- **«Efectos» es cómo llegan las cosas** (de dónde, qué tan rápido, con qué zoom), no los colores (30-nov noche).
- **Un «dato» equivocado, guardado como regla, se riega.** Antes de anotar algo como verdad, se verifica contra el video aprobado (caso de los colores de la constructora, 30-nov).
- **El movimiento se estudia y se revisa en movimiento** (12–30 cps), no en fotos sueltas (20-nov). Una receta no está aprendida hasta que se renderiza.
- **«Más grande» pedido por un cliente = animación sobre la escena aprobada,** no un diseño nuevo (26-nov).
- **Cada corrección SE SUMA, nunca reemplaza lo que ya le gustó** (2-dic, abogado v4: «le quitaste lo de los cuadritos… quitas algo y vuelves a otro… tienes que UNIR TODO y ser creativo en momentos»). Antes de rehacer, se hace la lista de lo que ya aprobó en ESE video y en su video base, y todo eso se queda. Lo que se quita es solo lo que él nombró como problema (en la v3, «mucho texto»: se recortó cada bloque a 3 líneas, no se borró el cuadrito).
- **Una pieza de otro cliente se adapta, nunca trae su letra ni su nivel de música** (2-dic, abogado v5: los subtítulos chicos salieron en el SF Pro Bold de la constructora y la música con la ganancia de Iteria: «¿tú estás utilizando el tipo de letra del abogado? Porque no… la canción está súper arriba»). Al copiar un componente: la familia de letra y la ganancia de música se cambian por las del video BASE del cliente, y se mide la música sola contra la del aprobado.

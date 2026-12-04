# Decisiones, pendientes y dudas

Esta skill salió de fundir seis fuentes que se contradecían (`sonido`, `efectos-sonido`, las referencias de sonido de `motion-creativo` y `motion-constructora`, `motion-pro` y la memoria de Juan). Aquí queda escrito qué decía cada una y qué quedó, para que nadie reabra lo ya resuelto.

Qué manda cuando dos fuentes chocan: (1) un video aprobado por Juan, (2) la corrección más reciente de Juan, (3) las palabras de Juan sobre cualquier estudio.

## Decisiones

**1. Cuántos efectos y qué tan fuertes.** Es el choque más grande y no se resuelve mezclando las reglas, sino separándolas.

| Fecha | Quién | Qué dijo |
|---|---|---|
| 9-oct | Juan, Iteria (brief del video 03) | No tantos al inicio: en el VIDEO 02 un tic cada 2 letras + pops + whooshes saturaron la apertura. Menos, más fuertes, mejor elegidos |
| 28-nov | Juan, Iteria VIDEO 12 | Bajé de 103 a 65 efectos sin música → «falta como sonidos… colócale una música… hazlo genial» |
| 29-nov | Estudio de 34 refs | Sonido solo en eventos grandes, 15–40 por minuto |
| 30-nov | Juan, Torre 3 v3 y v4 | Con los efectos chicos 6 dB abajo → «¿dónde están los efectos de sonido?». Sobre la v4 volvió a pedir más sonidos |
| 30-nov | Juan, Torre 3 V6 | 94 efectos en unos 35 s → «todo quedó muy bien, excelente» |
| siempre | Earshot | Marca `major` por encima de 1,86 golpes salientes por segundo |

Queda así:
- **El arranque limpio y sin ráfagas sigue vigente** (9-oct). Nunca se revocó. Habla de los primeros segundos y de repetir el mismo sonido, no del total.
- **La riqueza del total es lo más reciente** (28-nov y 30-nov) y manda sobre el total: nada importante pasa en silencio y no se recortan efectos para cumplir un estudio.
- **El conteo del estudio no es un techo.** Lo que sí queda de los estudios es el límite de los golpes GRANDES: uno cada ~3 cortes.
- **La marca de Earshot es un diagnóstico, no una puerta.** Cuenta las sílabas de la voz (ver `controles_earshot.md`).
- **Por cliente**, según su video aprobado:
  - Iteria (VIDEO 12 v3): unos 120–130 efectos en 80 s, con los chicos 4 dB abajo y los grandes intactos. Earshot dio 1,70–1,72, sin marca.
  - la constructora (Torre 3 V8): efectos chicos SIN bajar y ducking de efectos de 0,18. Earshot da cerca de 1,9 con la marca, y se reporta.
  - Abogado (C1060 v2): sobrio, un clic suave más un swipe en cada palabra clave. Earshot dio 1,57.
- Dos medidas que no son la misma: «efectos puestos por segundo» (los eventos de `EV` entre la duración) y «golpes salientes por segundo» de Earshot, que incluye voz y música.
- **Queda un cabo suelto:** el `sonido.py` del segundo video de la constructora volvió a bajar los chicos 4 dB, al contrario de la V8. Ese video no está aprobado. Está en la lista de dudas.

**2. La puerta de Earshot.** `efectos-sonido` pedía «launch-grade, sin critical ni major, sincronía de 81 % o más». `motion-pro` pedía «sin major de volumen». Queda la segunda como puerta y la primera como meta. Razón: la Torre 3 aprobada (medida en la V7, la última crítica guardada) tiene un `major` que no se puede quitar sin tocar la voz, y el segundo video v5 se entregó con 74 %.

**3. El nivel de la voz de los que no son Juan.** Las skills decían «Juan a −13, los demás a −14». El código aprobado pone a la gerente de la constructora a −12,5 y al abogado a −12,8, que es su nivel crudo. Queda el código: a nadie se le baja la voz. El «−14» confundía el nivel de la voz con el volumen integrado del archivo.

**4. El «pop».** Juan lo descartó en Iteria el 10-nov. La ficha DgP3 (30-nov) lo pide en cuatro reglas, y a Juan le gustaron los sonidos de ese video. Queda: como sonido de interfaz o de texto, nunca, en ningún cliente. En la constructora se hace como en la V8: toques secos del paquete Glow y un pop solo cuando es el sonido real de lo que se ve (el regalo que se abre). Si Juan quiere el pop suave de DgP3, lo decide él (lista de dudas).

**5. Quién pone la música en Iteria.** `motion-pro`, `motion-creativo` y la memoria vieja decían «la pone él». Desde el 28-nov («colócale una música… hazlo genial») el video terminado va con música real. Si Juan dice que la pone él, se entrega sin música y se le avisa que Earshot la va a marcar.

**6. La música en las pausas.** Las skills decían −11,5 dB. El código de la constructora usa −9 dB, porque con −11,5 falló el control de nivel, y además sube +5,5 dB en los tramos sin voz. Queda por cliente: Iteria −11,5 (VIDEO 12 v3) y la constructora −9 (V8). El comentario dentro del código de la constructora todavía dice −11,5: está viejo.

**7. Licencias por cliente.** `efectos-sonido` (28-nov) decía que el abogado y la constructora solo podían usar Openverse. El ADR-0014 (30-nov) permite el paquete Glow en todos los clientes. Queda el ADR.

**8. Licencia de la música.** `motion-pro` decía «música CC0». Todo lo demás y el ADR-0012 aceptan también CC BY con crédito, y los videos aprobados de Iteria y la constructora llevan pistas CC BY. Queda CC0, dominio público o CC BY con crédito.

**9. En qué cuadro cae el sonido.** `efectos-sonido` decía «en el cuadro del evento». El estudio del 29-nov y la ficha DgP3 dicen «en el aterrizaje, no en el arranque». No chocan: el sonido del movimiento empieza antes, el golpe cae cuando el elemento aterriza y el brillo va después. Así está en la V8.

**10. Al pulso o a la imagen.** Las skills viejas decían «cortes al beat»; la ficha DgP3, «los efectos van a la imagen, no al beat». Queda: los CORTES del montaje buscan el pulso (eligiendo el arranque de la música) y cada EFECTO va a su evento visual. Un efecto nunca se mueve para que caiga en el pulso.

**11. Un tic por letra.** 6-oct: más efectos, uno por cada letra. 9-oct: sin tic por letra. 29-nov (estudio): el subtítulo chico nunca suena. 30-nov, Juan: letras «saltarinas» con el sonido «tiqui-tiqui-tin». Queda: el subtítulo chico nunca suena; un tic por letra solo en la palabra destacada que entra letra por letra o cuando se ve un tecleo, y nunca en el arranque.

**12. Otras, menores.**
- **«Golpes salientes hasta 1,86 en las refs de Juan».** El 1,86 es el límite de tolerancia de Earshot contra sus 7 películas. El resumen de las 140 refs (`sonido_resumen.md`) no mide esa cifra. Corregido.
- **«Los 28 sonidos» del paquete Glow.** La carpeta tiene 30: `shine_1` y `shine_5` no están en la lista de la diseñadora.
- **Limpieza de la voz del abogado.** Una fuente decía 18–20 dB y otra 22. Sus `proyecto.json` usan 20 y 22. Queda 20–22.
- **Cierre del abogado.** Una nota decía 3,5 dB por debajo del cuerpo. Con 3,5 el control marcaba +5,4 dB; quedó en 4 dB y sin el arranque mudo.
- **El corte que vuelve a quien habla.** La ficha DgP3 (S4) dice «al volver a la persona, nada: manda la voz». La diseñadora del paquete Glow pone ahí `whoosh_smooth`, y así suena la V8 aprobada. Queda la V8.
- **Ancho estéreo de la música.** ×1,8 en una fuente y ×2,2 en otra. Son de clientes distintos (Iteria y la constructora/abogado).
- **Tiempos de palabra.** El acta del 30-nov dice «whisper adelanta 0,2–0,6 s, usar el alineador» y, más tarde, que el alineador se quedó sin pesos y se midió con whisper frase por frase. Queda: el alineador cuando tenga sus pesos; mientras tanto whisper frase por frase, comprobado con cuadros. La dueña es `subtitulos`.
- **`real-sfx critique` como control obligatorio.** Lo pedía `efectos-sonido`. No hay rastro de que se haya corrido sobre una mezcla nuestra: necesita una lista de eventos en el formato de Real SFX y las mezclas se hacen con el `sonido.py` del proyecto. Sale de los controles obligatorios y pasa a pendientes.

## Pendiente (no existe todavía)

| Qué falta | Por qué importa |
|---|---|
| Un verificador de palabras genérico | Hoy cada proyecto copia `whisper_final.py` con rutas fijas; el de `sl-segundo` aún apunta a `cache/sl-torre3/` |
| Un perfil de Earshot hecho con las refs de Juan (`earshot profile`) | `critique` compara con 7 películas ajenas |
| `model.safetensors` en `~/EditorVideosPro/modelos/wav2vec2-es/` | Se perdió el 30-nov; sin él no hay alineador y los tiempos de palabra hay que medirlos con whisper |
| El paquete Glow como biblioteca del envoltorio (`BIBLIO` en `herramientas/sonido/sonido.py`) | Real SFX no lo encuentra; solo se elige con `earshot rank` sobre la carpeta |
| El aviso al usar sonidos de Iteria en otro cliente | Lo piden los ADR-0008 y 0009; hoy se cuida a mano |
| Un exportador de `EV` al formato de Real SFX | Sin él no se pueden usar `real-sfx mix` ni `real-sfx critique` en nuestros videos |
| Una voz limpia de Juan guardada fuera del caché | `realzar.py` busca por defecto dos archivos que ya no existen |
| Poner al día `motion_kit/plantilla/sonido.py` | Trae los «pop» descartados y no tiene música |
| Reglas que nadie ha escrito: qué suena en un apagón, en el cambio de cámara del abogado, en el corte de una retoma y en un blooper | Hoy se improvisa. Se propone, se mide y se anota aquí |
| Qué suena en cada animación de texto de las refs, medido evento por evento | El mapa actual sale del estudio visual, no de una medición |
| Los sonidos limpios y los pantallazos de CapCut que Juan ofreció mandar | Para armar su biblioteca propia |

## Dudas que solo Juan puede resolver

1. **la constructora, efectos chicos:** ¿como en la V8 (a su volumen) o 4 dB más suaves, como quedó el segundo video?
2. **El «pop» suave en inmobiliario:** le gustaron los sonidos de DgP3, que lo usa. ¿Lo quiere o seguimos con toques secos?
3. **La música de Torre 3:** la V8 salió con la opción 3 y nunca eligió entre las tres. ¿Esa queda como la línea de la constructora?
4. **Música en Iteria:** ¿la ponemos nosotros siempre en el video terminado, o solo cuando la pida?
5. **Sus sonidos limpios de CapCut:** ¿los va a mandar?

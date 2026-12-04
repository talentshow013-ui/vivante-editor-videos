# Research — Fase 2: Edición de metraje real

Decisiones técnicas con su motivo y las alternativas descartadas. Las reglas de oficio salen de `investigacion/conocimiento/01-edicion-cinematografica.md` (§1.4 J/L, §1.10 respiración, §5 sonido, §10 reglas duras) y de las ideas del student-kit (`investigacion/02` §2), reimplementadas.

## R201 — La propuesta es una función pura sobre palabras y regiones

- **Decisión**: `edicion/propuesta.py` recibe palabras, regiones y candidatos de la fase 1 y devuelve rangos de corte con su motivo. No lee archivos ni toca la línea de tiempo. Después, `edicion/__init__.py` los convierte en cortes `candidato` con el ajuste de la fase 1 (límite de palabra y rejilla).
- **Reglas**:
  - **Silencio**: con un hueco `G` entre dos palabras conservadas, si `G` supera el umbral del estilo, se quita `[fin_prev + 0,55·R, ini_sig − 0,45·R]`. `R` es la respiración según el contexto: base, tras `. ? !`, o tras una pausa ≥ 2 s. Así el reparto favorece la cola de la frase anterior.
  - **Colchón**: el rango nunca invade `[ini − 40 ms, fin + 80 ms]` de una palabra conservada.
  - **Inhalación**: si una región `respiracion` toca el borde del rango, se amplía o se encoge para quedar entera fuera o entera dentro. Por defecto queda dentro de lo conservado (humaniza), salvo en estilo redes si dura más de 0,35 s.
  - **Muletilla** (confianza ≥ 0,6): se quita desde el final (con colchón) de la palabra conservada anterior hasta el inicio (con colchón) de la siguiente, dejando `R`.
  - **Retoma y falso arranque**: `[inicio de la toma mala, inicio de la buena − 0,45·R]`. La toma buena queda entera.
  - **Fusión**: los rangos que se tocan o se solapan se unen. Un tramo conservado de menos de 0,5 s y sin palabras entre dos rangos se absorbe.
- **Alternativa descartada**: usar auto-editor para el primer pase. Corta por nivel de audio, no conoce palabras ni muletillas, y exportar a NLE con varias fuentes es de pago.

## R202 — J/L como desfase de la transición de audio

- **Modelo**: en un corte, el video cambia en el cuadro `T` y el audio cambia en `T + d`. Con `d < 0` es J: el audio del plano siguiente entra antes. Con `d > 0` es L: la cola del anterior sigue sobre la imagen nueva. Cada segmento conserva su sincronía: el audio del segmento *i* se toma de `[v_ini_i + d_{i−1}, v_fin_i + d_i]` del mismo origen. Por eso la duración total y la sincronía no cambian.
- **Factibilidad**:
  - con **L**, suena `[v_fin, v_fin + d]` del tramo quitado y se deja de oír `[v_ini_sig, v_ini_sig + d]`;
  - con **J**, se deja de oír `[v_fin + d, v_fin]` y suena `[v_ini_sig + d, v_ini_sig]`;
  - ninguno de esos tramos puede tocar la **zona de voz** de una palabra (`[ini − 20 ms, fin + 40 ms]`), sea conservada o quitada;
  - solo se aplica si los bordes de audio y video coinciden (sin el silenciado δ de la fase 1).
- **Selección**: `|d|` va de 2 cuadros al margen disponible, con un máximo de 3 cuadros en cortes internos del mismo plano. **J** si hay una inhalación antes de la frase siguiente, **L** tras un fin de frase y alternando en los demás. Se busca que 30–60 % de los cortes de diálogo sean J/L; si el margen no alcanza, se informa.
- **En render**: si un cambio posterior vuelve infactible un `d`, se recorta al margen o a 0 y se registra en el render.

## R203 — Room tone de la propia grabación en cada corte

- **Fuente**: la región `silencio` más estable (mínima varianza de energía, ≥ 0,4 s), del 80 % central, leída del `audio_trabajo.wav` de 48 kHz.
- **Relleno**: en cada "valle" del diálogo (los micro-fundidos y los tramos silenciados δ), un parche de room tone con rampas de 20 ms que cubre el valle más 20 ms a cada lado. Se suma **antes** de la cadena de voz, así que pasa por el mismo tratamiento. Si el valle es más largo que la fuente, se hace loop con fundidos de potencia constante de 50 ms.
- **Por qué no una cama continua**: duplicaría el ruido de fondo mientras se habla (+3 dB).
- **Verificación**: en cada transición de audio del render final, el RMS mínimo en ventanas de 5 ms a ±30 ms no puede caer más de 10 dB por debajo del percentil 10 del programa. Si ese piso está por debajo de −80 dBFS (silencio digital en el origen), el chequeo queda "no aplica".

## R204 — Análisis de ritmo propio, sin librosa

- **Onsets**: STFT con numpy (ventana Hann de 2048, salto de 512 a 48 kHz → 10,7 ms), flujo espectral positivo sobre magnitud logarítmica, normalizado.
- **Tempo**: autocorrelación de la envolvente entre 60 y 200 BPM, con un peso log-normal centrado en 120 BPM e interpolación parabólica.
- **Tiempos**: programación dinámica de Ellis (2007), determinista.
- **Tiempos fuertes (4/4)**: de las 4 fases posibles, gana la que tiene más energía de graves (< 150 Hz) en los tiempos.
- **Final natural**: el último tiempo con onset fuerte es el golpe final. La cola termina cuando el RMS cae 40 dB por debajo del máximo.
- **Claridad del pulso**: el valor del pico de la autocorrelación normalizada. Con pulso claro vale 0,6–0,95 y en música ambiental menos de 0,1. Por debajo de 0,3, el pulso "no es claro" (FR-225). Además se exige **fuerza de ataques** (subida logarítmica media por bin en el percentil 99 del flujo crudo) ≥ 0,1: la normalización amplificaba patrones periódicos minúsculos de tonos puros (batería ≈ 3,5; colchón sostenido ≈ 0,02). *Cambio tras las pruebas: la relación pico/mediana daba valores altos en ruido.*
- **Por qué no librosa** (ISC, ~7k★, admisible): arrastra numba, llvmlite, scipy, soundfile, audioread, pooch (descarga datos), joblib, scikit-learn y más. Para 4 funciones, el costo en superficie no compensa.

## R205 — Edición de la música a la imagen

- **Objetivo**: que el **final natural** (golpe final + cola) termine en el último cuadro, entrando en un tiempo fuerte.
- **Si la pista sobra**: se quita un bloque de `k` compases enteros entre tiempos fuertes, conservando al menos los 4 primeros y los 4 últimos compases. El punto se elige por el mayor parecido espectral entre los dos lados del empalme. El residuo (menos de medio tiempo) se absorbe retrasando la entrada. Si hay que quitar más de lo disponible, se pasa a un final con fundido y se avisa.
- **Si la pista falta**: se repite un bloque central de compases (las veces que haga falta) con el mismo criterio.
- **Empalmes**: 10 ms antes del transiente, con un fundido de potencia constante de 12 ms.
- **Final**: por defecto "natural". El fundido solo se usa si se pide.

## R206 — Ducking por automatización

- **Bloques de voz**: palabras vigentes en tiempo editado, fusionadas si el hueco es menor de 1,2 s.
- **Curva**, por bloque `[s, e]`:
  - baja de 0 a −D dB entre `s − 0,5` y `s − 0,2`;
  - se mantiene hasta `e + 0,2`;
  - sube a 0 entre `e + 0,2` y `e + 0,8`.
- La curva se interpola en dB y los bloques cercanos se combinan tomando el mínimo, así que nunca sube en un hueco corto.
- **Nivel**: la música sola queda `nivel_relativo_lu` (−4 por defecto) respecto al diálogo, ambos medidos con el LUFS propio (R209). El loudnorm final lleva todo al objetivo.

## R207 — Mezcla

- DIA = concat de segmentos + parches de room tone (`amix=inputs=2:normalize=0`) → cadena de voz.
- Final = `[DIA][camas]amix=inputs=2:normalize=0:duration=first` → `alimiter=limit=0.794:attack=5:release=50:level=disabled:latency=1` → loudnorm en dos pasadas → `aresample=48000`.
- `latency=1` compensa el retardo del lookahead (sin eso, el audio se corre 5 ms). `level=disabled` evita la nivelación automática.
- **Cadenas de voz**:
  - `natural` = `highpass=f=80:poles=2, acompressor=threshold=0.1:ratio=2.5:attack=10:release=120:makeup=1, equalizer=f=3500:t=q:w=1.2:g=2`;
  - `limpieza` = `afftdn=nr=8:nf=-45` + `natural`.

## R208 — Página de revisión estática

- **Archivo**: `revision/eNNNN/index.html` autocontenido, abierto con `file://`.
- **Política de contenido**: `default-src 'none'; script-src 'sha256-…'; style-src 'sha256-…'; media-src file: 'self'; img-src 'self' data:; base-uri 'none'; form-action 'none'`. No hay `connect-src`, así que no hay conexiones.
- **Datos**: van en un bloque `application/json` con `<` escapado. Todo el texto entra al DOM con `textContent`, nunca con `innerHTML`.
- **Reproductor virtual**: reproduce los proxies originales y salta los rangos cortados según las decisiones actuales, sin volver a renderizar. Al lado va el render de la propuesta.
- **Exportación**: descarga `decisiones-eNNNN.json` (Blob). Contiene el identificador y la huella de la propuesta y los pares `(corte, estado)`, sin texto.
- **Aplicación**: `evp revision aplicar`. Valida con esquema estricto, tamaño ≤ 1 MB, huella vigente y todos los cortes existentes en estado `candidato`. Todo o nada.
- **Descartado**: un servidor en 127.0.0.1. Habría que abrir una excepción en la guardia de red irrevocable, y no aporta nada que no dé el archivo estático.

## R209 — LUFS propio (BS.1770-4)

K-weighting con dos biquads (estante de +4 dB en 1681 Hz y paso alto en 38 Hz, coeficientes para 48 kHz), bloques de 400 ms con 75 % de solape, compuerta absoluta de −70 LUFS y relativa de −10 LU. Solo sirve para **niveles relativos** (música frente a voz). La verificación final sigue usando `ebur128` de FFmpeg sobre el archivo.

## R210 — Montaje exacto en cuadros y muestras

- Los tiempos de programa se manejan en **cuadros enteros** (video) y **muestras enteras** a 48 kHz (audio), con posiciones acumuladas. Así no hay deriva por redondeo.
- **Video**: cada pieza (segmento del principal, o trozo de B-roll) se procesa así: `trim` → `setpts` → escala/recorte → `fps` → `tpad` de seguridad → `trim=end_frame=N`. Queda con exactamente N cuadros.
- **Audio**: `aresample=48000` antes de dividir y `atrim=start_sample/end_sample`.
- **B-roll**: se hace por **reemplazo** en el concat, no con `overlay`: el principal se parte en los bordes del B-roll.

## R211 — Punch-in sin zoom digital

- Se alterna 100 % / escala (1,12 por defecto) en cada salto del mismo plano no cubierto por B-roll, y se reinicia al cambiar de clip.
- Solo se aplica si `ancho_origen ≥ ancho_salida × escala` y `alto_origen ≥ alto_salida × escala` (regla 17). Si no, se niega y se listan los saltos.
- **Recorte**: centrado horizontal, con el centro vertical en el 45 % para no comer aire sobre la cabeza.

## R212 — Esquema 1.1.0 y migración

- `esquema_version` acepta "1.0.0" y "1.1.0". Los campos nuevos tienen valores por defecto, así que un documento 1.0.0 valida y se guarda como 1.1.0.
- El contrato vigente pasa a `specs/002-edicion-metraje-real/contracts/linea-de-tiempo.schema.json`. El de la fase 1 queda como histórico.

## R213 — Caché por proyecto

- `proyecto/cache.py` guarda JSON en `<proyecto>/cache/<espacio>/<clave>.json`. La clave es el SHA-256 de (espacio, huella del medio, versión del algoritmo, parámetros).
- Escritura atómica. Nunca es global ni se comparte entre clientes.
- Se borra con `proyecto cerrar --borrar-derivados` y con `evp cache limpiar`.
- Una entrada corrupta se descarta y se recalcula.

## R214 — Solo WAV propios en el host

- `audio/wav.py` acepta únicamente RIFF/WAVE PCM de 16/24/32 bits o float de 32 bits, con límites de tamaño y de número de canales.
- Lee **por bloques con memmap**, sin cargar horas en memoria. Rechaza todo lo demás.
- En el host solo se leen WAV que produjo `evp-media` dentro del aislamiento (`audio_trabajo.wav` de la ingesta). Los archivos del cliente nunca se parsean en el host.

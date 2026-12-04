# Research — Fase 6

## R601 · Plantillas

- **Fuente:** `conocimiento/04` §1.3 (inmobiliario A, B y C), §2.3 (estética A y C), §3.3 (médica A, B y C), §4.3 (cine A, B y C) y la tabla §6.
- **Estilo de corte:** ASL ≤ 2,5 s → `redes`; talking head con B-roll → `youtube`; testimonio o documental → `premium`.
- **Personalidad de motion:**
  - lujo → `lujo_editorial`;
  - película de inmueble → `arquitectonico`;
  - preventa → `social_premium`;
  - salud → `clinico_sereno`;
  - cine → `cine_epico`.
- **Módulos gráficos:**
  - `doctor_credential_CO` → rótulo;
  - `data_card` y precio → cifra;
  - `disclaimer_block`, `legal_line_CO` y `render_label` → legal;
  - `title_card` y `date_card` → título.

## R602 · Camarógrafo virtual

- **Entrada:** la pista titular de `privacidad/<medio>.json`, con muestras (t, x, y, w, h, conf) normalizadas a 4 por segundo.
- **Pasos:**
  1. Objetivo = centro de la cara × ancho del origen. Primero pasa por una mediana de 3 muestras (quita el temblor de la detección). Si faltan muestras, se mantiene la última.
  2. La cámara arranca centrada en el objetivo (con límites para no salirse del cuadro).
  3. Si |objetivo − cámara| > zona muerta × ancho del recorte, se programa un movimiento hasta el objetivo:
     - duración = max(0,5 s, |Δ| / (velocidad_max × ancho del recorte));
     - empieza `anticipacion_s` antes del disparo, sin pisar el movimiento anterior.
  4. Durante el movimiento no se dispara otro; al terminar se vuelve a evaluar.
- **Salida:** keyframes (t, x_izquierda) con smoothstep entre cada par (3u² − 2u³).
- **Valores por defecto** (oficio de camarógrafo documental):
  - zona muerta: 10 % del ancho del recorte;
  - velocidad máxima: 0,6 anchos por segundo;
  - anticipación: 0,25 s.
- **Por qué no un paso bajo continuo:** la cámara «flota» (siempre en movimiento), que es el sello del autoreframe barato. El humano deja la cámara quieta y la mueve con intención.

## R603 · Expresión para FFmpeg

- **Forma:** `crop=w=W:h=H:x='if(lt(t,T1),X0,if(lt(t,T2),X1+(X2-X1)*(3*pow((t-T1)/D,2)-2*pow((t-T1)/D,3)),…))':y=Y:exact=1`.
- **Dónde va:** después de `trim` y antes de `setpts`, así `t` es el tiempo de ORIGEN.
- **Contenido por pieza:** solo los keyframes de su rango ± 1 s, más el valor constante antes y después.

## R604 · Resolución

- **Tamaño del recorte:** para 9:16 desde 16:9, el ancho es alto × 9/16 y el alto es el completo.
- **Aviso de calidad:** si la escala de salida supera 1,5× (por ejemplo, 1080p → 1080×1920 es 1,78×), sale `REENCUADRE_CON_POCA_RESOLUCION`. Lo ideal es grabar en 4K para vertical.
- **Punch-in:** recorte / escala, centrado en la cámara, con y = 45 % del sobrante (igual que en horizontal).

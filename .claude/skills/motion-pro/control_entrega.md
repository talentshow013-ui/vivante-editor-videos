# Control antes de entregar

Ningún video se le muestra a Juan sin estos 8 controles. Nacieron del 30-nov: cinco versiones seguidas rechazadas por cosas que un control habría atajado.

Las herramientas están en `~/EditorVideosPro/herramientas/control_entrega/`. Se corren desde la raíz del repo con `uv run python`. Abrevio `C=~/EditorVideosPro/herramientas/control_entrega` y `P=~/EditorVideosPro/cache/<proyecto>`.

## 1 · Sincronía con la voz

**Qué falla si se salta:** el texto sale tarde. Pasó el 30-nov: hasta 0,68 s de atraso porque los tiempos de palabra eran estimados.

1. Mide la voz dentro del MP4 final (whisper por palabra, una pasada por frase).
2. Saca un cuadro en el instante en que se dice cada palabra clave:

   ```
   uv run python $C/cuadros_mp4.py <final.mp4> <salida.jpg> 7 1.75:"dice año" 3.6:"dice gran proyecto" …
   ```
3. **Pasa** si en cada cuadro el texto de esa palabra ya está en pantalla y legible.

## 2 · El texto llega y se va con movimiento

**Qué falla si se salta:** Juan ve «ninguna animación» aunque haya zooms y gráficos. La v5 tenía 9 fundidos y 4 textos que aparecían en el sitio.

1. Pide a `renderizar.py prueba` 3–4 tiempos seguidos (cada 1/30 o 2/30 s) alrededor de cada entrada y de cada salida.
2. Arma la tira:

   ```
   uv run python $C/tira_prueba.py $P <salida.jpg> 10 entra-0.47 0.53 0.6 sale-1.9 1.97 …
   ```
3. **Pasa** si en al menos 2–3 cuadros el texto se ve viajando (corrido, con estela), no solo más transparente.
4. La guardia de `ensamblar.py` ya prohíbe las entradas y salidas quietas; este control mira que el viaje se **vea**.

## 3 · Contra el video base aprobado

**Qué falla si se salta:** se «mejora» lo aprobado y se rompe. El 30-nov cambié los colores y dejé los subtítulos de la V8.

1. Hoja con 8 cuadros del aprobado arriba y 8 del nuevo abajo (`cuadros_mp4.py` dos veces y se apilan).
2. **Pasa** si coinciden: color de la letra, subtítulo chico, sistema de palabras grandes, piezas firma, fuerza de la cámara.
3. Lo que cambie a propósito se le dice a Juan en la entrega.

## 4 · Contra la referencia de cada efecto nuevo

**Qué falla si se salta:** el efecto «parecido» que no lo es.

1. Tira de la referencia y tira del nuestro, mismo tramo:

   ```
   uv run python $C/tira_ref.py <ref.mp4> <a> <b> 15 <salida.jpg> 10
   ```
2. Video lado a lado, normal y al 40 %: copia y adapta `ejemplo_lado_a_lado_sl_segundo.py`.
3. **Pasa** si coinciden: de dónde llega, cuántos cuadros tarda, cómo se asienta y cómo se va.
4. Se entrega el video comparativo en `pruebas/`.

## 5 · Cara libre

**Qué falla si se salta:** un texto «detrás de la cabeza» termina encima de la cara cuando el recorte de la persona falla en algunos cuadros (pasó con el «2026» el 30-nov).

1. En cada escena con texto a la altura de la cabeza, mira **varios** cuadros (no uno): inicio, mitad, final y durante cada patada de cámara.
2. Si el recorte falla en alguno, el texto sube por encima de la cabeza.
3. El recorte también se lleva cosas del fondo (lámparas, mesa, cama): revisa el cuadro del destello de silueta a tamaño completo.

## 6 · Zonas seguras de Instagram

- Nada importante por debajo de y ≈ 1650 ni en la columna derecha (x > ~950 desde y ≈ 1100).
- Todo dentro de x 60–1020.
- El barrido de `renderizar.py` (cada 0,25 s) debe salir sin errores.

## 7 · Audio

Los tres son obligatorios (detalle en la skill `sonido`):

```
uv run python ~/EditorVideosPro/herramientas/sonido/nivel_parejo.py <final.mp4>
uv run python ~/EditorVideosPro/herramientas/sonido/sonido.py earshot critique <final.mp4> --out ~/EditorVideosPro/cache/sonido/critica.json
```

- Nivel parejo ✓.
- Earshot sin problemas mayores de volumen. Lo que marque se reporta con su número.
- La voz final transcrita: están todas las palabras.

## 8 · Crítico independiente

Un subagente que no construyó el video recibe las hojas del barrido y la lista de lo que pidió Juan, y responde punto por punto (`referencias/critico.md`). Sus hallazgos se **verifican en los cuadros** antes de arreglarlos: a veces se equivoca.

## Qué se entrega junto al video

- La hoja de sincronía.
- La hoja contra el video base.
- El comparativo contra las referencias (si hubo efectos nuevos).
- Una tabla corta: «lo que pediste → cómo quedó», y lo que no pasó algún control.

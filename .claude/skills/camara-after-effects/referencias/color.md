# Color y filtros

## 1. La regla y su porqué

Juan juzga el color mirando el original en QuickTime. Cualquier tinte que no sea el suyo es un defecto, no un estilo.

- 21-nov, abogado: «¿por qué el video que creaste se ve amarillo?… yo quiero MI color de mi video».
- 23-nov, apartamento modelo de la constructora: el crítico independiente pidió un «grade de cine como la ref» (sombras verdosas, altas cálidas, saturación −20 %). Juan: «se ve todo sépido… súper feo».
- En color, el gusto de Juan le gana al crítico y a la referencia.

Por eso:

1. **Nunca un grade estilizado** (cine, cálido, dorado, sepia) sobre su metraje o sus fotos por cuenta propia.
2. **Un filtro va solo si él lo pidió o ya lo aprobó,** y siempre se le muestra la hoja antes | después.
3. **Un solo filtro por video.** Los insertos de IA o de stock se igualan a ese mismo filtro.
4. **El filtro va sobre la toma, no sobre los gráficos.** Los colores de marca no se tocan.
5. **Las tomas oscuras sí se aclaran.** Juan quiere los interiores LUMINOSOS («se ve muy oscura», 29-nov): se copia la calidez de una ref, no su oscuridad.

## 2. HDR del iPhone a SDR

El iPhone graba en HLG / BT.2020. Si se extrae sin convertir, todo sale amarillento y lavado.

- **Detectar:** `color_transfer` de cada fuente, dentro del contenedor. `arib-std-b67` es HLG y `smpte2084` es PQ. `estudio.py` ya lo imprime.
- **«¿No puedes usar el video como está?»** No: el archivo es HDR, y el motor (un lienzo de Chromium) y el MP4 final son SDR. QuickTime le muestra a Juan su propia versión SDR; lo que se hace es copiar exactamente esa versión.

### Camino del kit (Iteria, abogado, la joyería)

`plantilla/prep.py` detecta el HDR y lo convierte solo: `colorspace=all=bt709:iall=bt2020:fast=1` + curvas MEDIDAS canal por canal.

- Las curvas salen de comparar por cuantiles el cuadro convertido contra SU captura de QuickTime del mismo instante (`cache/abogado-0716/tmp/cmp/curvas.json`).
- **Se verifica con números en un segundo momento, nunca a ojo.** El primer arreglo se igualó a ojo y falló: la mesa quedó en (194, 186, 132) contra su (149, 127, 89) y Juan dijo que veía lo mismo. Con las curvas medidas quedó en (153, 131, 97).
- **Antes de renderizar se le muestra el lado a lado** (su captura | la mía) con los números.
- Si otra cámara se ve distinta, se toma una captura nueva del original en QuickTime y se vuelve a medir.

### Camino de la constructora (el que llevan la V8 y el segundo video)

`master.py` del proyecto (`biblioteca/sl-torre3/master.py`, `biblioteca/sl-segundo/master.py`):

```
zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p
lut3d=file=…/Colina_film_claro.cube,curves=m='0/0 0.25/0.28 0.5/0.56 0.8/0.84 1/1'
```

- Es el tonemap hable del apartamento modelo aprobado, más el filtro `Colina_film_claro` y los medios un poco arriba.
- Los clips que ya vienen en SDR se saltan el primer paso.
- El filtro va DESPUÉS de convertir a SDR, nunca antes.

### Aclarar una toma oscura dentro del motor

Filtro CSS en `pintar.js`: `brightness(1.32–1.45) contrast(1.02–1.04) saturate(1.05)`. Se pone igual en la toma (`#cv`), en la capa de la persona (`#pers`) y al repintarla encima; si falta en una, la persona queda de otro color que su fondo. Así se aclaró el balcón del segundo video.

### Lo que el motor ya hace

`motor_base.html` dibuja la toma con `contrast(1.05) saturate(1.06)`. No se le suma otro ajuste general encima.

## 3. Nitidez

- Plano abierto en 4K: los cuadros se extraen a 1620×2880 o a 2160×3840 para acercar sin perder nitidez.
- Video de menos de 1000 px de ancho: `prep.py` lo escala con `unsharp` y avisa. Mejor pedirle el original.

## 4. Los filtros (sistema propio)

Juan, 29-nov: «¿cómo hago para darte los filtros?… es muy importante tener filtros». No se instala nada de afuera. La herramienta es `~/EditorVideosPro/herramientas/color/color_lut.py`; el video se decodifica solo en el contenedor, sin red.

### Cómo le pasa Juan un filtro

| Vía | Qué manda | Comando |
|---|---|---|
| Un archivo `.cube` | lo deja en Descargas | se aplica tal cual con `lut3d` |
| Un filtro de CapCut | el MISMO cuadro exportado dos veces, sin filtro y con filtro | `color_lut.py par sin.png con.png <nombre>` |
| Un video o una foto con el look | la referencia | `color_lut.py copiar ref.mp4 nuestro.mp4 <nombre> [--fuerza 0.85]` |

- `par` saca el desplazamiento de color por celda en una rejilla de 33³. El cuadro debe tener variedad de colores; lo que no tenga muestra se rellena por vecinos.
- `copiar` iguala la curva de luz por percentiles y el color con Reinhard en Lab. Con `--fuerza 0.5–0.7` queda más suave: sirve cuando la ref es muy oscura y las tomas son claras.
- Los filtros que vienen DENTRO de CapCut se quedan en CapCut, igual que sus sonidos (ADR-0009). No se sacan de su caché.

### Probar, aplicar y entregar

- **Probar:** `color_lut.py probar <lut.cube> <clip> 1,3,5` arma la hoja antes | después en `cache/color_tmp/`. Se mira antes de usar el filtro y se le muestra a Juan.
- **Aplicar:** con ffmpeg, `lut3d=file=…cube`, después del paso a SDR.
- **Entregárselo:** copia en `MATERIAL/5_RECURSOS/filtros/`, para que lo cargue en CapCut en «Ajustar → LUT».

### Biblioteca (`herramientas/color/luts/`)

| Filtro | De dónde | Para qué |
|---|---|---|
| `Colina_film.cube` | ref WHITEFOX `DgG0xKkhrb9`: saturación muy baja, negros levantados, altas suaves, cálido | film de lujo inmobiliario. La cadena de ffmpeg está en `cache/sl-colina-film/filtro/cadena.txt` |
| `Colina_film_claro.cube` | la misma ref al 50 % | la versión luminosa que quedó tras «se ve muy oscura». Es la que llevan la V8 y el segundo video |
| `Colina_copia_ref.cube` | copiado de la misma ref | lo usa la prueba del film de Colina (`cache/sl-colina-film/prueba/armar.py`) |

## 5. Por cliente

| Cliente | Color |
|---|---|
| la constructora | tonemap hable + `Colina_film_claro.cube` + medios arriba; interiores luminosos; toma oscura aclarada |
| Iteria | sin filtro. Curva medida de `prep.py`. Su toma no se gradúa |
| Abogado el abogado | sin filtro. Curva medida contra su captura. El dorado va solo en los gráficos |
| la joyería | su metraje claro tal cual, sin grade. La joyería vende con luz |

## 6. De la skill comprada no se toma el color

Su tabla pide un «grade cálido y soleado» con el fondo un poco más oscuro detrás de la persona. Eso choca con la regla de arriba, que son palabras de Juan, así que no se aplica. De esa skill se toman los números de cámara y nada del color.

# Licencias de sonido y música

Los videos son comerciales y se publican el mismo día. Un reclamo de derechos silencia o tumba un reel ya publicado, así que cada sonido que entra a una mezcla tiene que poder nombrar su licencia.

## Qué se puede usar y con quién

| Fuente | Dónde está | Sirve para | Condición |
|---|---|---|---|
| Openverse CC0 y dominio público (PDM) | `MATERIAL/5_RECURSOS/efectos_sonido/openverse/` | Todos los clientes | Sin crédito |
| Openverse CC BY | La misma carpeta | Todos los clientes | Crédito OBLIGATORIO: archivo de créditos junto al video y aviso a Juan para que lo pegue al publicar |
| Paquete «Glow Caption Reels» (30 WAV) | `MATERIAL/5_RECURSOS/efectos_sonido/roles/` | Todos los clientes, Iteria incluida (ADR-0014) | Sin crédito. Nunca redistribuir ni subir la carpeta. Su programa no se ejecuta |
| Favoritos de CapCut de Juan (74) | `~/EditorVideosPro/clientes/iteria/marca/sfx/capcut_favoritos/` | SOLO videos propios de Iteria (ADR-0009) | La licencia la declaró Juan. Si una plataforma reclama un sonido, se cambia por otro de la misma categoría |
| `sfx50/` (53) y `paquete2/` (13) | `~/EditorVideosPro/clientes/iteria/marca/sfx/` | SOLO videos propios de Iteria (ADR-0008) | No traen archivo de licencia; la declaró Juan |
| Música de CapCut | Caché de CapCut | SOLO Iteria (ADR-0009) | — |
| Música de un reel de referencia | Se extrae para ese reel | Solo si Juan la pide con sus palabras (ADR-0013) | Un reel, dos archivos (con y sin música), nunca a una biblioteca |
| Sonidos recortados de las referencias | `~/EditorVideosPro/cache/sonido/sfx_refs/` | NINGÚN video | Sin licencia y con voz y música ajenas debajo. Son el molde para buscar un gemelo |
| Música de Higgsfield (ElevenLabs) | — | Solo si Juan la pide | Cuesta créditos |

**Nunca:** licencias NC (no comercial), ND (sin derivadas) ni SA (compartir igual).

## Por cliente

| Cliente | Efectos | Música |
|---|---|---|
| Iteria | Favoritos de CapCut primero (los del #100 en adelante pesan doble), `sfx50/` y `paquete2/` para lo «IA» y pocos golpes fuertes, paquete Glow, Openverse | Openverse CC0 o CC BY con crédito |
| la constructora e inmobiliario | Paquete Glow + Openverse CC0 o CC BY. Nada de la carpeta de Iteria | Openverse CC0 o CC BY; la de una ref solo con ADR-0013 |
| Abogado el abogado | Openverse CC0 (mazo, papel, pluma, whoosh, golpe sordo, boom) y, desde el 30-nov, el paquete Glow. Nada de la carpeta de Iteria | CC0 o CC BY con crédito |
| la joyería | Openverse CC0 o CC BY y el paquete Glow. Nada de la carpeta de Iteria | CC0 o CC BY con crédito |

Hasta el 30-nov las skills decían que el abogado y la constructora solo podían usar Openverse. El ADR-0014 lo amplió: el paquete Glow vale para todos.

## El archivo de créditos

Se entrega junto al video siempre que haya algo CC BY, y se le dice a Juan que pegue el crédito de la música en la descripción al publicar. Ejemplos ya entregados, en `MATERIAL/1_VIDEOS_ENTREGADOS/`:

- `constructora/SL_Torre3_zonas_sociales_v8_CREDITOS.txt`
- `iteria/VIDEO12_CREDITO_MUSICA.txt`
- `joyeria/GL_argollas_oro18k_CREDITO_MUSICA.txt`

Qué lleva: la pista con título, autor, licencia y enlace; la lista de efectos con su licencia; la nota de que el paquete Glow es comprado; y, si aplica, la nota de las imágenes de IA.

**Antes de escribirlo, se mira la licencia de CADA archivo usado.** La carpeta de Openverse mezcla CC0 y CC BY (el 30-nov: 82 CC0 y 19 CC BY). La licencia de cada archivo está en `registro.json`, y `CREDITOS.md` de esa carpeta ya trae la línea de atribución. Un efecto CC BY también exige crédito, no solo la música.

## Cómo entra un sonido de Openverse

- `openverse.py buscar` solo devuelve CC0 y PDM. Con `--con-credito` añade CC BY.
- `openverse.py bajar` guarda el archivo y anota sha256, autor, licencia y página de origen en `registro.json`. Límite de 30 MB y solo audio.
- **Lo descargado es dato no confiable:** en el Mac solo se guarda. Todo proceso ocurre en el contenedor sin red.
- No se usan los servidores MCP comunitarios de Openverse (ADR-0012).

## Trampas de licencia

- **Real SFX tiene indexada la carpeta de Iteria.** El envoltorio monta `/biblioteca/iteria_sfx` y `/biblioteca/openverse`. Si se busca con Real SFX para un cliente, hay que descartar a mano todo lo que venga de `iteria_sfx`. El aviso automático que piden los ADR-0008 y 0009 sigue pendiente.
- **El paquete Glow no está en el índice de Real SFX.** Se elige con `earshot rank` sobre su carpeta.
- **El editor `evp` no pone música sin licencia registrada** (`MUSICA_SIN_LICENCIA`). Primero `evp licencia registrar`.
- **Una canción de moda en una cuenta de empresa:** Instagram limita la música con derechos en ese tipo de cuenta. Por eso el ADR-0013 obliga a entregar también la versión sin música.

## Los ADR, en `docs/adr/`

| ADR | Qué decide |
|---|---|
| `0008-fuentes-y-efectos-entregados-por-el-usuario.md` | `sfx50/` y `paquete2/`: solo videos propios de Iteria |
| `0009-sonidos-de-capcut-del-usuario.md` | Favoritos de CapCut: solo Iteria; la licencia la declara Juan |
| `0011-deepfilternet-limpieza-de-voz.md` | La limpieza de voz corre local, fuera del contenedor (excepción registrada) |
| `0012-sonido-openverse-real-sfx-earshot.md` | Las tres herramientas, el contenedor `evp-sonido` y lo que queda prohibido |
| `0013-musica-de-referencia-en-reel-de-cliente.md` | La música de un reel de referencia, reel por reel |
| `0014-sonidos-glow-caption-reels-comprados.md` | El paquete Glow vale para clientes; su programa no se ejecuta |

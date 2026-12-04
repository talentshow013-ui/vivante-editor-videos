# ADR-0016 · Paquete del agente para Vivante: qué va y qué no

- **Estado:** aceptado (4-dic-2026)
- **Contexto:** el dueño del proyecto instala este agente en el computador de un cliente, Vivante Medicina Estética, que usa Windows o Mac Intel. El original tenía material de otros clientes, archivos con licencia de un solo usuario y rutas de un Mac concreto.

## Decisión

### Qué va
- el código del editor (`src/`, pruebas, contenedores, locks);
- la constitución, los specs y las reglas de oficio;
- las skills del sistema más la receta aprobada de Vivante (`reel-impacto`) y su ficha;
- el kit de motion graphics;
- el arsenal (sin los clips de las referencias);
- el código, sin media, de los dos videos de Vivante y el estudio en texto de sus referencias;
- sonidos y música CC0 / CC BY con sus créditos.

### Qué NO va y cómo se reemplaza

| No va | Por qué | Reemplazo |
|---|---|---|
| Material de otros clientes (fichas, skills, proyectos, nombres) | Privacidad de terceros | Las lecciones se quedan, con el nicho en lugar del nombre («la constructora», «el abogado») |
| Videos y fotos de la doctora y de los pacientes | Datos de salud y privacidad | Viven en `MATERIAL/`, fuera de git |
| Sonidos de un paquete comprado | Licencia «one buyer»: prohíbe compartir sus archivos y scripts | 22 sonidos CC0 de Openverse con los mismos nombres de archivo, en `MATERIAL/5_RECURSOS/efectos_sonido/roles/`, cada uno con su crédito |
| Las piezas de cámara de ese paquete (port a JS de sus scripts) | Misma licencia | `recetas_camara.js`: código propio escrito desde cero, mismos nombres de función. Probado sobre el video DuoAge, da el mismo resultado visual |
| SF Pro | Licencia de Apple: no se puede repartir | Inter Display (SIL OFL 1.1), que baja `letras.sh` con huella anotada en `deps/LETRAS.lock`; o SF Pro del Mac si ya está instalada |
| Clips de referencias de Instagram, tiras de estudio | Contenido de terceros | Solo el texto: receta, segundo y enlace a la ref |
| Claves (`.env`) | Seguridad | Cada usuario crea las suyas |
| Sonidos de CapCut y bancos de origen dudoso | Licencia no verificada | No se usan |

### Cómo corre fuera de un Mac con chip Apple
Con Docker y las mismas garantías: `--network none`, entradas de solo lectura y el digest verificado. Ver ADR-0015.

### Letras: verificación en la primera instalación
Desde el Mac de origen no se puede fijar la huella de las letras, porque el proyecto prohíbe bajar con `curl`. Por eso `letras.sh` anota el sha256 en `deps/LETRAS.lock` la primera vez y desde ahí rechaza cualquier archivo distinto. Conviene subir ese `LETRAS.lock` al repo después de la primera instalación.

## Consecuencias
- El estilo se ve casi igual. La diferencia más notoria es la letra si no hay SF Pro: Inter Display es un poco más ancha, y `FIT` ajusta el tamaño solo.
- Los sonidos CC0 suenan distinto a los del paquete comprado. Earshot los eligió por parecido; conviene escucharlos en el primer video.
- **Antes de cada publicación** se corre la revisión del paquete en el Mac de origen (`paquete/scripts/revisar_paquete.py`). Busca nombres de otros clientes, rutas de ese Mac, claves y archivos con licencia restringida.

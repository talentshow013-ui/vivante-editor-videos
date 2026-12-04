# ADR-0007 — SF Pro (San Francisco) en los subtítulos de los videos propios de Iteria

- **Estado**: Aceptado por el usuario (2026-10-04), con el riesgo asumido por él.
- **Fecha**: 2026-10-04
- **Alcance**: solo el cliente `iteria` (la empresa del usuario) y solo sus videos propios. **Nunca** se usa en
  videos de clientes de Iteria.

## Contexto

El editor bloquea SF Pro, SF Compact, New York y la fuente del sistema (`proyecto/perfil.py`, `PROHIBIDAS`). La
licencia de Apple de estas fuentes solo permite usarlas para maquetas de interfaces de apps para sus sistemas, no para
videos comerciales ni publicidad.

Para los subtítulos de Iteria el usuario pidió SF Medium con el espaciado cerrado. Se le explicó el riesgo dos veces
(2026-10-04) y vio la comparación lado a lado con Inter (`cache/tablero/sf-vs-inter.html`). Sus palabras:

> «Sí, yo te dije a ti que utilizaras SF, no te preocupes, o sea, SF es la mejor.»

## Decisión

- El perfil de `iteria` puede declarar SF Pro **solo** con:
  - `licencia: "otra"`;
  - `prueba_licencia` que cita esta decisión;
  - `excepcion_adr: "ADR-0007"`.

  Sin esos tres campos, el bloqueo sigue igual para todos.
- El archivo es la copia de la fuente del sistema del propio Mac del usuario (`/System/Library/Fonts/SFNS.ttf`). Va
  en la carpeta de marca del cliente, con su SHA-256 en el perfil. No se descarga nada.
- Se incrusta en la composición como el resto de fuentes (`data:` con CSP); no sale del equipo.

## Consecuencias

- **El riesgo legal frente a Apple lo asume Iteria.**
- Antes de usar este perfil para videos de terceros, la excepción se revisa y se cambia la fuente de esos videos a
  Inter (la alternativa con licencia OFL más parecida).
- Revisar si Apple cambia los términos de la licencia de SF.

## Ampliación (2026-10-31): video de 30 años de la constructora

- El usuario pidió SF Pro Bold con espaciado -1 («siempre usamos SF Pro en negrita y menos un espacio») para el video
  del aniversario de 30 años de la constructora, un cliente de Iteria.
- Se le explicó que la licencia de Apple no cubre videos comerciales de terceros y se le ofreció Inter Bold -1 (OFL).
  Eligió «SF Pro Bold -1, asumo el riesgo».
- **Alcance:** solo esa pieza (`cache/sl30`). Para otros videos de clientes, se vuelve a preguntar.
- **El riesgo legal frente a Apple lo asume el usuario.**

## Enmienda 2026-11-16: la constructora (reels)
Juan pidió explícitamente: «esa empresa la tengo con puro SF Pro y todos esos tipos de SF Pro».
- **Alcance:** desde ahora, los reels de la constructora usan SF Pro Display (Regular, Medium y Bold) de su archivo `MATERIAL/5_RECURSOS/fuentes/sf-pro-display.zip`. El primero es el de Altos de la Colina (`cache/sl-colina`).
- **Riesgo:** la licencia de Apple corre por cuenta de él, igual que en la enmienda de sl30.

## Enmienda 2026-11-28: la joyería Joyería (reels del joyero)
Juan lo pidió explícitamente para la v2 del reel de argollas: «obviamente con él también usaremos puro SF Pro y más tipos de letras chimbas también».
- **Alcance:** los reels de la joyería usan SF Pro Display (Medium y Bold) en los subtítulos y rótulos. El primero es `cache/joyeria-argollas`.
- **La otra letra es libre:** la segunda y la tercera voz son Bodoni Moda cursiva y negra, con licencia SIL OFL 1.1 verificada en la tabla de nombres de la fuente. Viven en `clientes/joyeria/marca/fuentes/`.
- **Riesgo:** la licencia de Apple corre por cuenta de él, igual que en las enmiendas de la constructora.

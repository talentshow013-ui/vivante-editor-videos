# ADR-0013 · Música de un reel de referencia en un reel de cliente (la constructora, apto modelo)

- **Fecha:** 2026-11-23 · **Estado:** aceptado · **Alcance:** solo el reel «Apto modelo» de Altos de la Colina

## Contexto

El usuario mandó el reel de Instagram `DeyTDdHTaGo` como referencia y pidió hacer el video del apartamento modelo «con esa misma música, usa la música por favor». La pista es la del reel: glitch hop de ~111 BPM, de 17 s. No sabemos de quién es ni con qué licencia está. Además, la cuenta de la constructora es de empresa, e Instagram limita la música con derechos en ese tipo de cuentas.

## Decisión

1. Se usa la pista, porque él lo pide explícitamente y así lo permite el principio VII («el humano manda»). El riesgo queda registrado aquí.
2. La pista se extrae dentro del contenedor (`cache/refs_instagram_nov23/audio.wav`) y se trata como dato no confiable. Solo sirve para cortar al ritmo y para mezclarla en este reel.
3. Se entregan **dos archivos**:
   - con la música;
   - sin la música (solo los SFX). Este se sube a Instagram y se le pone el mismo audio desde la app con «Usar audio», que es la vía con licencia. El montaje arranca en el segundo 0 de la canción, así que los cortes quedan sincronizados.
4. La pista no entra a ninguna biblioteca (`MATERIAL/`, `marca/`) ni se reutiliza en otros videos.

## Consecuencias

- Si Instagram silencia o bloquea el reel, se sube la versión sin música y se agrega el audio desde la app.
- Para otros clientes sigue vigente la regla: música con licencia o música que pone él.

## Ampliación (2026-11-23, tarde)

A la clienta no le gustó la canción. Juan pidió «solo el audio» de otro reel (`Df-XF0pOhUP`, de Connor Newell: indie pop/house de 125,75 BPM y 20,4 s) para ponérselo él mismo en CapCut al reel aprobado.

- Se le entrega en `MATERIAL/1_VIDEOS_ENTREGADOS/constructora/AUDIO_apto_modelo_v2_nueva_musica.m4a` y `.wav`.
- Rigen los mismos términos: sirve solo para este reel, no entra a bibliotecas y, si Instagram lo silencia, se pone el audio desde la app.

## Ampliación (2026-11-29): film de Altos de la Colina como el reel de WHITEFOX
Juan pidió hacer el video de Altos de la Colina «así como este que está aquí, con la misma música y todo». La referencia es `DgG0xKkhrb9` (WHITEFOX Melbourne): funk/disco con voz, ~111 BPM y 40 s.
- Rigen los mismos términos de la decisión original:
  - la pista se extrae en el contenedor (`cache/refs_instagram_nov29/ref_audio.wav`) y es dato no confiable;
  - se usa solo en este reel y no entra a ninguna biblioteca;
  - se entregan dos archivos, con música y sin música (solo SFX). El segundo es para subirlo y ponerle el audio desde la app («Usar audio»), que es la vía con licencia.
- El riesgo lo asume el usuario (principio VII).

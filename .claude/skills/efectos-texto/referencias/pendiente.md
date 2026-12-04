# Pendiente: lo que todavía NO está en el código, y las dudas abiertas

Regla de esta skill: en el menú solo va lo que existe en `motion_kit/componentes/`. Todo lo demás vive aquí hasta que se construya, se valide contra su referencia y pase al menú.

## 1. De la skill comprada

| Pieza | Qué es | Números que da su motor |
|---|---|---|
| **«Front composition»** | la línea fina con rayitas a los dos lados; la palabra gruesa, más pequeña, DELANTE de la persona; entra rellena y luego queda solo su contorno con resplandor | de rellena a contorno en 0,35 s |
| **«Un texto a la vez»** | el par nuevo espera a que el anterior termine de salir | hoy `t0` y `t1` se cuadran a mano |

## 2. De las referencias de Juan (medidas el 28-nov, sin construir)

| Pieza | Números medidos | Ref @s | Para qué |
|---|---|---|---|
| Filas desfasadas detrás de la persona | desenfoque 25–30 → 0 en 6 c; 2–3 filas iguales, cada una 3 c después; la persona tapa el centro de la fila 2 | R4 @6,0 · @31,5 | la palabra que se vuelve muro |
| Cascada que sube | por línea, 5 c (opacidad 0,3 → 1, y +3 % → 0, desenfoque 10 → 0), 2 c entre líneas; sale en 6 c con la de abajo primero | Dfzl @3,87 | bloques de 3 líneas |
| Sube volando a la cara | y 72 → 30 % en 15 c; el fondo pasa a B/N en el c6 | Daw @18,57 | persona sentada |
| Se escurre y despega | sale en 3 c por franjas hacia los pies; la nueva entra desde abajo con desenfoque vertical 40 → 3 | Df0C @1,73 | salida que ilustra el verbo |
| Acordeón | los espacios entre palabras crecen de 1 a 35 % en 12 c | R3 @32,53 | salida de una frase |
| Estallido o rayo | 2 mitades que giran −20° y +12° con astillas; el fondo pasa de B/N a color en el c0 | R1 @12,17 · R2 @1,53 | una salida explosiva |
| Conector a superíndice · anexo que recentra | el conector sube 4 %; la fila se corre 13 % en 11 c, 3 c después del anexo | R2 @0,73 · @11,0 | reacción de lo ya puesto |
| Tragamonedas u odómetro | columnas con desenfoque vertical de 25 px que frenan escalonadas; doble imagen por dígito | Ddew @0,10 · Ddco @1,93 | cifras (es también Dfmt·C05) |
| Material que cambia dentro de la letra | la palabra cambia en el mismo sitio cada 4–5 c, con otro material | DdHg @1,33 | WORK → ALL → DAY. Hoy existen `ddhDestello` y `DDH_VIDRIO`; el relevo se arma a mano |
| Fantasma de contorno | donde la persona tapa la palabra queda su contorno (trazo de 1,5–2 px y relleno al 5–8 %) | DdZw @0,03 | palabra detrás del cuerpo |
| «El foco se pasa» completo | el bloque viejo se desenfoca 0 → 10 px en 8 c y queda al 70 %; el nuevo, nítido y con resplandor | 1086 @6,37 | relevo elegante |
| Textura que madura | de relleno plano a foto en 10 c | DgK9 @39,07 | palabra con escena |
| Tachón con pincel | — | DaLd @21,07 | negar una palabra |
| Teletransporte con estela y silueta blanca | — | V13 | — |
| Onda expansiva con la palabra en arco | — | V14 | ubicación |

**Ojo:** «cascada que sube» mide 3 % de viaje: tal como está medida sería una entrada quieta.

**Ya construidas** (las skills viejas las daban por pendientes): `dfmCaeMuta`, `ddhCascada`, `dgp3ZoomPop`, `dfmDesarma`, `enPlano`, `df5Pixeles` y `cintaLateral`.

## 3. De la librería

Los códigos de texto sin programar están en `biblioteca_uso.md` («Códigos de texto que faltan por programar»): DgP3 C07 y C08, Dc_Eq C06 y C10, Dfmt C05, DfIP1 C06 y la curva del arco de C03.

## 4. Nombres que se usan pero NO están en `componentes/`

No van en el menú. Si un día hacen falta en todos los videos, se pasan al kit.

| Nombre | Dónde vive | Qué es |
|---|---|---|
| `personaEncima` | `piezas/extra.js` de cada proyecto | pinta a la persona encima de lo ya pintado (lo que queda detrás de ella). En el kit, lo equivalente es `_encima113` |
| `ORO2`, `SOMBRA_GL`, `destelloJoya`, `hojuelas` | `~/EditorVideosPro/cache/joyeria-argollas/piezas/extra.js` | el oro, la sombra y los destellos de la joyería |
| `vidrioLiquido`, `capsulaComentario`, `notiLiquida` | `~/EditorVideosPro/cache/iteria-v19/piezas/extra.js` | vidrio de cápsulas de Iteria (de `motion-graficos`) |
| `tira_ref.py`, `tira_prueba.py` | `~/EditorVideosPro/cache/sl-segundo/tmp/` | tiras de una ref y de nuestros cuadros de prueba |
| La guardia de quietos | `motion_kit/plantilla/ensamblar.py` (todo proyecto `sl-`) y `cache/sl-segundo/ensamblar.py` | ya está en la plantilla (30-nov); falta extenderla a otros clientes cuando Juan lo decida |

## 5. Lo que le falta a la guardia

Hoy la guardia atrapa 8 nombres escritos. Para que haga cumplir la regla central completa le falta:
- ~~vivir en `motion_kit/plantilla/ensamblar.py`~~ (hecho el 30-nov);
- ver los `animaTexto` con `t1` y sin `salida` (salen con `desenfoque`);
- ver `palabraGlow` y `letras3D` sin `ent`, y `palabraGlow` y `cifraImponente` sin `sal`;
- ver las piezas con quietos por defecto: `bloqueEscalera`, `pilaPegada`, `dgp3Pila`, `relevoLetras`, `fraseReservada`;
- decidir con Juan qué se hace con las otras quietas (`entradas_salidas.md` §2 y §4).

Ninguno de estos cambios está hecho: son código fuera de esta skill.

## 6. Dudas que solo Juan puede resolver

1. **El subtítulo chico.** La regla dice «todo texto llega y se va con viaje», pero el subtítulo chico de la V8 (`subFijo`) cambia en seco y la guardia lo exige. ¿Sigue en seco, o también debe llegar con viaje?
2. **Las que se mueven de otra forma.** ¿Cuentan como llegada las que crecen desde el fondo (`desdeFondo`, `dgp3ZoomPop`), las que giran 3D (`dfiPuerta`, `dsbGiroY`) y las que se arman letra por letra (`ddhTeclea`, `df5Letra`)? El segundo video de SL (v7) usa `dklRespira` en «agenda tu / visita» y `ddhTeclea` en «sobre planos».
3. **Los otros clientes.** ¿La regla central vale para todos (Iteria; el abogado, con su «texto que se escribe al lado»), o solo para la constructora?
4. **Metal y 3D.** Está decidido «metal dorado e infladas, no». Pero en el lote 3 marcó como favoritos un «SOLD» en letras 3D DORADAS y unas letras de piedra dentro de la escena (estas ya están construidas: `letras3D`), y la joyería lleva oro por marca. ¿Qué queda prohibido exactamente: el dorado siempre, o solo fuera de la joyería? ¿Y el metal rojo o plata (`DCE_METAL_ROJO`, `DCE_METAL_BLANCO`)?
5. **La letra de vidrio gigante.** `letrasVidrio` se materializa en el sitio; así la aprobó en Iteria y así está en la V8. ¿Se rehace con una llegada de viaje?
6. **El brillo.** La skill comprada dice 0,7 s. En el segundo video hay dos de 0,3 s. ¿Se respeta siempre el 0,7?
7. **La V8.** Tiene 12 salidas `persiana` y 5 entradas `kicker`. Al partir de ella se cambian por viaje. ¿También habría que rehacer la propia V8?

# Referencias de Pinterest · 2026-11-11 (46 videos)

Juan las mandó como «a donde quiero llegar».
- La lista 1 tiene **19 referencias** de edición (`refs.txt`).
- La lista 2 tiene **27 «puro código»** (`codigo.txt`).

La síntesis y las reglas están en [`../06-efectos-after-effects.md` §10](../06-efectos-after-effects.md). El código está en el kit, en `~/EditorVideosPro/herramientas/motion_kit/componentes/recetas_pinterest.js`.

| Archivo | Qué tiene |
|---|---|
| [`refs_A.md`](refs_A.md) | 10 referencias: antes/después, chat con karaoke, manifiesto con objetos, galería «El grito»… |
| [`refs_B.md`](refs_B.md) | 9 referencias: ranking que se revela, numeral con mano, antes/después dorado, serif editorial… |
| [`codigo_C.md`](codigo_C.md) | 14 de «puro código»: péndulo, Flowz, Bleap, stickers, tablero de vidrio, finqube… |
| [`codigo_D.md`](codigo_D.md) | 13 de «puro código»: lista de vidrio 3D, enjambre de íconos, tipo de producto, HUD 01/07, tarjeta-persona… |

**Cómo se hizo** (sirve para cualquier tanda nueva):
1. `uvx --from gallery-dl==1.32.19 --with yt-dlp==2026.10.26 gallery-dl -D <carpeta nueva> -i lista.txt`
2. `uv run python ~/EditorVideosPro/herramientas/pinterest/hojas.py <carpeta> --cada 2 --max 32`. Hace las hojas de cuadros con marca de tiempo; corre en evp-media, sin red.
3. Se reparte el análisis entre agentes en paralelo con este formato fijo:
   - qué pasa, técnicas, letra, color, ritmo;
   - cómo construirlo en el motor;
   - si ya existe, dificultad y utilidad.

Cada análisis es de las hojas, no del video reproducido. Los tiempos finos (curvas, cuadros) son propuesta.

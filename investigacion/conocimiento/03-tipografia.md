# 03 — Tipografía para vídeo profesional (y licencias de fuentes)

> Base de conocimiento para el agente editor. Se usa al diseñar títulos, subtítulos, rótulos, precios, créditos y tipografía cinética en HyperFrames (HTML/CSS + GSAP en Chrome headless, luego ffmpeg).
> Fecha de la investigación: 27-sep-2026. Idioma de los vídeos: español (Colombia por defecto).
>
> **Cómo leer las etiquetas**
> - **[VERIFICADO — URL]**: lo comprobé en la fuente primaria (o en la mejor fuente disponible, y lo digo).
> - **[CRITERIO DE OFICIO]**: es juicio profesional de diseño o motion. Son reglas de trabajo, no normas publicadas.

---

## 0. Resumen ejecutivo (lo que el agente debe saber primero)

1. **SF Pro, SF Compact y New York NO se pueden usar en vídeos comerciales para clientes.** La licencia de Apple solo permite usarlas para maquetas (mock-ups) de interfaces de apps para plataformas Apple. Además prohíbe expresamente usarlas en "artwork" o cualquier otro "work product". Ver §1.1.
2. **Por defecto, usa fuentes OFL** (Google Fonts o repositorios oficiales en GitHub). **Inter** es el sustituto más cercano a SF Pro; **Geist** es la alternativa "Vercel/suiza". Ambas son OFL y sirven para uso comercial en vídeo.
3. **Adobe Fonts permite vídeo y broadcast**, pero no se pueden copiar los archivos ni instalarlas en un servidor. Por eso encajan mal en un pipeline de render reproducible.
4. **En fundiciones comerciales, la licencia "desktop" a menudo NO cubre vídeo para publicidad pagada.** Klim lo prohíbe por escrito. Hay que comprar la licencia de vídeo, publicidad o broadcast.
5. **Nunca uses `system-ui` / `-apple-system` en una composición.** En un Mac se renderizaría SF Pro dentro del vídeo del cliente, y eso es justo el uso que la licencia prohíbe.
6. **Reglas de oficio clave:**
   - tamaños mínimos: 32 px para legales y 56 px para subtítulos en 1080×1920;
   - tracking negativo en títulos grandes y positivo en etiquetas en mayúsculas;
   - interlineado de al menos 1,0 cuando hay mayúsculas acentuadas;
   - como máximo 17 caracteres por segundo;
   - zonas seguras de Meta: 14 % arriba, 35 % abajo y 6 % a los lados;
   - números tabulares en contadores y precios;
   - texto normalizado a NFC;
   - `document.fonts` verificado antes de capturar el primer frame.

---

## 1. Licencias de fuentes

### 1.1 SF Pro / SF Compact / SF Mono / New York (Apple)

**Qué ofrece Apple:** en developer.apple.com/fonts se descargan SF Pro, SF Compact, SF Mono y New York, además de extensiones de script (árabe, armenio, georgiano, hebreo). La licencia viene incrustada en la misma página. [VERIFICADO — https://developer.apple.com/fonts/]

**Cláusula literal** (licencia "APPLE INC. LICENSE AGREEMENT FOR THE APPLE SAN FRANCISCO FONT — For iOS, OS X and tvOS application uses only", código EA1370, 2/24/2016). [VERIFICADO — https://developer.apple.com/fonts/]

> **2.A. Limited License.** "Subject to the terms of this License, you may use the Apple Font solely for creating mock-ups of user interfaces to be used in software products running on Apple's iOS, OS X or tvOS operating systems, as applicable. The foregoing right includes the right to show the Apple Font in screen shots, images, mock-ups or other depictions, digital and/or print, of such software products running solely on iOS, OS X or tvOS.
> You may use this Apple Font only for the purposes described in this License and only if you are a registered Apple Developer, or as otherwise expressly permitted by Apple in writing."
>
> **2.B. Other Use Restrictions.** "(...) You may not embed the Apple Font in any software programs or other products. **Except as expressly provided for herein, you may not use the Apple Font to, create, develop, display or otherwise distribute any documentation, artwork, website content or any other work product.**"

- **SF Compact** tiene una licencia gemela (EA1371, 2/24/2016), limitada a maquetas de apps de watchOS. [VERIFICADO — https://developer.apple.com/fonts/]
- La versión que viene dentro del DMG de SF Pro (citada en el foro oficial de Apple) dice: "THE APPLE SF PRO FONT IS TO BE USED SOLELY FOR CREATING MOCK-UPS OF USER INTERFACES TO BE USED IN SOFTWARE PRODUCTS RUNNING ON APPLE'S iOS, iPadOS, macOS OR tvOS OPERATING SYSTEMS". [VERIFICADO — https://developer.apple.com/forums/thread/727961]
- La licencia de Apple Design Resources (LYL142, 06/21/2023) remite a ese texto: "The Apple San Francisco font is subject to a separate license agreement". [VERIFICADO — https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf]
- **New York**: su licencia va dentro del DMG, que no descargué (regla de seguridad). La transcripción pública de esa licencia dice que es solo para maquetas de UI de sistemas Apple y solo para desarrolladores registrados. [VERIFICADO parcialmente — espejo de terceros: https://github.com/yell0wsuit/New-York-fonts/blob/master/license.md]. Trátala igual que SF Pro.
- En el foro de Apple, un ingeniero de Apple respondió a quien quería usar SF como webfont remitiéndolo a `system-ui`, sin autorizar la conversión. Otro hilo concluye que no se puede usar SF ni para imprimir un libro. [VERIFICADO — https://developer.apple.com/forums/thread/127350 · https://developer.apple.com/forums/thread/727961]

**Veredicto en español claro:**
- **No.** No puedes usar SF Pro, SF Compact ni New York en un anuncio de Instagram de una clínica, un promo inmobiliario ni ningún vídeo de marketing para un cliente, aunque seas desarrollador Apple registrado. Un vídeo publicitario es "artwork / work product" y no es una maqueta de interfaz.
- **Única excepción razonable:** si el vídeo muestra una maqueta o captura de una app de iOS/macOS (por ejemplo, la app de la clínica en un iPhone), el texto SF *dentro de esa UI* entra en "screen shots... or other depictions" de software para Apple. Los títulos, subtítulos y rótulos del vídeo **no** entran. [CRITERIO DE OFICIO sobre la cláusula verificada]
- Una grabación de pantalla real de un iPhone no usa el archivo de la fuente: la dibuja el propio iOS. Riesgo bajo, pero **no** conviertas eso en permiso para rotular con SF. [CRITERIO DE OFICIO]
- **Trampa técnica:** en macOS, `font-family: system-ui, -apple-system, BlinkMacSystemFont` hace que Chrome dibuje **SF Pro** en los frames del vídeo. La licencia de macOS permite usar sus fuentes "to display and print content while running the Apple Software" [VERIFICADO — cita de la licencia de macOS reproducida en https://discussions.apple.com/thread/251569527]. Aun así, la licencia específica de SF prohíbe el "artwork", y además el render dejaría de ser reproducible en Linux. **Prohibido en composiciones.** [CRITERIO DE OFICIO]

**Alternativas legales más cercanas**

| Apple | Sustituto recomendado | Licencia (verificada) | Parecido visual |
|---|---|---|---|
| SF Pro (Text/Display) | **Inter** 4.x (ejes `wght` 100–900 y `opsz` 14–32) | OFL — https://github.com/rsms/inter/blob/master/LICENSE.txt · https://raw.githubusercontent.com/google/fonts/main/ofl/inter/METADATA.pb | El más cercano. Es neo-grotesca, está pensada para pantalla y tiene x-height alta. Su eje `opsz` imita el paso de SF Text a SF Display. Es un poco más ancha y "neutra" que SF. Con tracking −0,02 a −0,03 em en tamaño display se acerca mucho. [CRITERIO] |
| SF Pro (tono Vercel/suizo) | **Geist** (`wght` 100–900) | OFL — https://github.com/vercel/geist-font · METADATA en google/fonts | El propio repositorio cita como influencias a "Inter, Univers, SF Mono, SF Pro, Suisse International…" [VERIFICADO]. Es más geométrica y con más carácter suizo. |
| SF Compact | **Inter Tight** o Inter con tracking negativo | OFL (Google Fonts) | Aproxima el espaciado compacto. [CRITERIO] |
| SF Mono | **Geist Mono**, IBM Plex Mono | OFL | Para datos y código en pantalla. [CRITERIO] |
| New York (serif con tamaños ópticos) | **Source Serif 4** (`opsz`, `wght`), **Newsreader** (`opsz`, `wght`) | OFL — METADATA.pb de ambas en google/fonts | Son serifas transicionales con tamaños ópticos, igual que New York. [CRITERIO] |
| Estilo "SF + moderno" gratis | Instrument Sans (`wdth`, `wght`), Manrope, Figtree | OFL — METADATA.pb en google/fonts | Alternativas con más personalidad. [CRITERIO] |

### 1.2 Google Fonts / OFL (lo que usamos por defecto)

- Las fuentes del repositorio oficial `google/fonts` bajo `ofl/` declaran `license: "OFL"` en su METADATA.pb. Lo comprobé para Inter, Geist, Fraunces, Cormorant, Bodoni Moda, Instrument Serif, Instrument Sans, Jost, Manrope, DM Sans, Source Serif 4, Newsreader, IBM Plex Sans, Atkinson Hyperlegible Next, Public Sans, Figtree, Cinzel, Bebas Neue, Anton, League Gothic, Big Shoulders Display e Italiana. [VERIFICADO — https://github.com/google/fonts/tree/main/ofl]
- **OFL FAQ 1.1** (¿se puede usar para libros, logos, gráficos…?): "Yes. You are very welcome to do so. Authors of fonts released under the OFL allow you to use their font software as such for any kind of design work." Entre los ejemplos cita expresamente *video titling*. [VERIFICADO — https://openfontlicense.org/ofl-faq/]
- **OFL FAQ 1.1.1** (¿eso restringe la obra?): "No. You remain the author and copyright holder of that newly derived graphic or object." El vídeo del cliente **no** hereda la OFL. [VERIFICADO — misma URL]
- Límites de la OFL: no se puede vender la fuente sola. Si se redistribuye (por ejemplo, en un repo o en un paquete de proyecto que se entrega al cliente), hay que incluir el texto de la licencia. Tampoco se puede usar el "Reserved Font Name" en versiones modificadas. [VERIFICADO — https://github.com/rsms/inter/blob/master/LICENSE.txt]

### 1.3 Adobe Fonts (incluida en Creative Cloud)

Citas literales del FAQ de licencias de Adobe. [VERIFICADO — https://helpx.adobe.com/fonts/using/font-licensing.html]
- Vídeo: "Yes. You can use the fonts to produce film or video content for in-house, commercial exhibition, or broadcast use, using tools like Adobe Premiere or Adobe After Effects. The fonts may also be used in video content which will be distributed online through services such as YouTube or Vimeo."
- Clientes: "your client does not need a separate font license if you provide them with graphics or documents that contain rasterized or properly embedded font data".
- Servidor: "No. The font licensing isn't compatible with server installation."
- Archivos: "The Terms of Use don't permit the fonts to be transferred to another user or computer, so they cannot be packaged with the file".
- Fin de la suscripción: "any text that has been rasterized or outlined will continue to display correctly. These types of files may be reproduced and distributed independent of your subscription status."

**Qué significa para nuestro pipeline** [CRITERIO DE OFICIO]:
- Un MP4 ya renderizado con una fuente de Adobe está bien y sigue siendo válido aunque canceles la suscripción.
- **No** se puede copiar el `.otf` de Adobe a `assets/fonts/` ni a un VPS o servidor de render.
- Solo funcionaría en el Mac del suscriptor, con la fuente activada por Creative Cloud y visible para Chrome. Eso no es reproducible y se rompe al re-renderizar si la suscripción caduca.
- **Uso:** únicamente para Trajan u otra fuente que el cliente exija por su manual de marca, renderizando en la máquina licenciada. Para todo lo demás, OFL.

### 1.4 Fontshare (Indian Type Foundry)

- Fontshare distribuye dos tipos de licencia. Las fuentes "Closed Source" van con la ITF **Free Font License (FFL)** y las "Open Source" con la OFL. [VERIFICADO — https://www.fontshare.com/licenses/itf-ffl · https://fontshare.com/licenses/sil-ofl]
- Texto de la FFL, tomado del índice del buscador porque la página se renderiza con JavaScript y no pude leerla completa: "You may use the Font Software in any media, including Print, Websites, Mobile or Desktop Applications, Digital Images, Digital Advertising, Social Media, ePublishing, **Video, Broadcasting** and Games, at any scale and in any location worldwide." Concede además una licencia "non-exclusive, non-assignable, non-transferable and terminable (...) for personal or commercial purposes, free of charge". [VERIFICADO vía índice de búsqueda de https://www.fontshare.com/licenses/itf-ffl — **acción:** guarda el `FFL.txt` que viene dentro del ZIP oficial junto a la fuente, como prueba]
- Restricciones: no revender ni redistribuir los archivos, ni crear fuentes derivadas. Sirve para vídeo comercial, pero **no** subas los archivos de Fontshare a un repo público ni los entregues sueltos al cliente. [VERIFICADO parcialmente (misma fuente) + CRITERIO]
- Fuentes útiles: Satoshi, General Sans, Switzer, Gambetta, Zodiak, Erode, Sentient, Clash Display, Boska. [VERIFICADO — existen en https://www.fontshare.com/fonts/ ; revisa la licencia de cada una en su ficha]

### 1.5 Fundiciones comerciales: la licencia desktop NO siempre cubre el vídeo

- **Klim** (Söhne, Tiempos, Founders Grotesk…). Su licencia Desktop (actualizada el 9-dic-2024) solo cubre vídeo no-broadcast para tu propio negocio o tus propias redes, y dice literal: "You are not entitled to use the Fonts for any form of video content for paid advertising (e.g. a commercial), whether on social media platforms, online channels, TV networks, streaming services or otherwise." Para eso existen licencias aparte de **Advertising** y **Broadcasting**. Si una agencia compra para un cliente, debe informar al usuario final de la licencia. [VERIFICADO — https://klim.co.nz/licences/desktop-fonts/ · https://klim.co.nz/licences/broadcasting-fonts/]
- **Pangram Pangram** (Neue Montreal, Editorial New…). Sus fuentes son "free to try for personal use as long as they are not used in a commercial project". El trial **no sirve** para clientes, y venden licencias específicas de broadcast y redes sociales. [VERIFICADO vía resultado de búsqueda de https://pangrampangram.com/pages/faq]
- **Regla general** [CRITERIO DE OFICIO]: antes de usar una fuente comercial, registra estos datos:
  - quién es el licenciatario (tú o el cliente);
  - el tipo de licencia: desktop, web, app, **social/advertising**, **broadcast**;
  - si cubre **anuncios pagados** (pauta en Meta o TikTok = publicidad pagada);
  - el número de usuarios o equipos.

  Si no está claro, usa una OFL.

### 1.6 Seguridad: "descarga fuentes gratis" = riesgo legal y de malware

- En mis búsquedas aparecieron sitios espejo que ofrecen New York de Apple o fuentes de Klim etiquetadas "Not Licensed for Desktop Use" como "free download". Son fuentes pirateadas y ponen en riesgo legal al cliente. [VERIFICADO — p. ej. resultados font.download / onlinewebfonts en las búsquedas de esta investigación]
- **Las fuentes son código que se parsea.** CVE-2011-3402 fue un fallo del motor TrueType de Windows (win32k.sys) explotado por el malware Duqu "via crafted font data in a Word document or web page". [VERIFICADO — https://www.cvedetails.com/cve/CVE-2011-3402/]
- Chrome pasa las webfonts por **OpenType Sanitizer (OTS)**. OTS reconstruye la fuente y descarta las tablas que no puede validar. [VERIFICADO — https://chromium.googlesource.com/external/github.com/khaledhosny/ots/+/HEAD/docs/DesignDoc.md · https://developer.chrome.com/blog/memory-safety-fonts]
- También hay repos "nulled / unlocked" de plugins de GSAP. No hacen falta: GSAP es 100 % gratis desde abril de 2025, incluido SplitText. [VERIFICADO — https://css-tricks.com/gsap-is-now-completely-free-even-for-commercial-use/ · https://webflow.com/blog/gsap-becomes-free]

**Checklist de seguridad** [CRITERIO DE OFICIO]:
1. Fuentes permitidas: fonts.google.com, `github.com/google/fonts`, el repo oficial del diseñador (`rsms/inter`, `vercel/geist-font`), fontshare.com o la web de la fundición.
2. Acepta solo `.woff2`, `.ttf` u `.otf`. Rechaza `.exe`, `.pkg`, `.dmg` de "instaladores", `.zip` con scripts y macros.
3. **No las instales en el sistema** (Font Book). Cárgalas únicamente por `@font-face` en Chrome, que va en sandbox y pasa por OTS.
4. Guarda el SHA-256 y el archivo `LICENSE`/`OFL.txt` junto a cada familia.
5. Las fuentes comerciales y de Fontshare van en `.gitignore`. Nunca en repos públicos.

### Cómo lo aplica nuestro agente (licencias)

`assets/fonts/registry.json` (una entrada por familia; el render falla si falta algún campo):

```json
{
  "Inter": {
    "files": ["Inter-Variable.woff2", "Inter-Italic-Variable.woff2"],
    "license": "OFL-1.1", "license_file": "OFL.txt",
    "source": "https://github.com/rsms/inter/releases",
    "sha256": "<hash>", "commercial_video": true, "paid_ads": true,
    "redistributable_in_project": true
  },
  "Satoshi": {
    "license": "ITF-FFL", "license_file": "FFL.txt", "source": "https://www.fontshare.com/fonts/satoshi",
    "commercial_video": true, "paid_ads": true, "redistributable_in_project": false
  }
}
```

**Reglas duras del linter de composición:**
- `BLOCK` si `font-family` contiene `system-ui`, `-apple-system`, `BlinkMacSystemFont`, `SF Pro`, `San Francisco`, `New York` o `SF Compact`.
- `BLOCK` si una familia no está en `registry.json` o tiene `paid_ads:false` y el encargo es pauta.
- `BLOCK` ante cualquier `@import`/`<link>` a fonts.googleapis.com o a otro CDN, porque el render no tiene red.
- `WARN` si la familia está en la lista de "sobreusadas" (§6.6).

---

## 2. Tipografía para pantalla y vídeo

### 2.1 De píxeles del vídeo a tamaño percibido

- Apple HIG: el texto "body" por defecto mide 17 pt y el mínimo absoluto es 11 pt. [VERIFICADO vía resultado de búsqueda de https://developer.apple.com/design/human-interface-guidelines/typography]
- Un Reel de 1080 px de ancho en un iPhone de ~393 pt de ancho se ve a **≈0,36 pt por px de vídeo**. Por tanto 32 px ≈ 11,6 pt (el mínimo legal) y 48 px ≈ 17 pt (el tamaño de lectura cómoda). [CRITERIO DE OFICIO — cálculo]
- Un vídeo 16:9 de 1920 px se ve a ≈0,20 pt/px en el reproductor en vertical del móvil, a ≈0,44 a pantalla completa en horizontal y a ≈0,67 en un reproductor de escritorio de 1280 px. **El 16:9 necesita proporcionalmente más tamaño**, porque mucha gente lo ve pequeño en el feed. [CRITERIO DE OFICIO]
- BBC: el cuerpo de subtítulo debe caber en un interlineado del **8 % de la altura** del vídeo en 16:9 y del **4,5 %** en 9:16, de modo que se vea igual de grande en ambos (≈86 px en 1080p y en 1080×1920). Recomienda como máximo 37 caracteres por línea. [VERIFICADO vía resumen indexado de https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/ (Subtitle Guidelines v1.2.x)]

### 2.2 Escala tipográfica 9:16 (1080×1920)

La escala sale de una "cuarta justa" (×1,333) sobre una base de 44 px, redondeada. [CRITERIO DE OFICIO]

| Token | px | ≈pt en el móvil | Peso sans (Inter) | Tracking | Interlineado | Máx. caracteres/línea | Uso |
|---|---|---|---|---|---|---|---|
| `hero` | 168–200 | 61–72 | 600–800 | −0,035 em | 0,95–1,0 | 8–12 | 1–3 palabras de impacto |
| `h1` | 104–128 | 38–46 | 600–700 | −0,025 em | 1,0–1,08 | 14–18 | Titular |
| `h2` | 72–84 | 26–30 | 500–600 | −0,015 em | 1,08–1,15 | 20–24 | Subtítulo del titular |
| `caption` | 56–68 | 20–25 | 600–700 | −0,005 em | 1,15–1,22 | 22–30 (máx. 2 líneas) | Subtítulos |
| `body` | 44–52 | 16–19 | 400–500 | 0 | 1,3–1,4 | 28–34 | Listas, bullets |
| `label` (MAYÚSC.) | 30–38 | 11–14 | 500–600 | +0,10 a +0,14 em | 1,2 | 24–30 | Kicker, categoría, "DESDE" |
| `legal` | **32 mín.** (ideal 34–36) | 11,6–13 | 500 | +0,01 em | 1,3 | 40–44 | Disclaimers, condiciones |

### 2.3 Escala tipográfica 16:9 (1920×1080)

La base es 36 px con el mismo ×1,333. [CRITERIO DE OFICIO]

| Token | px | Peso | Tracking | Interlineado | Máx. caracteres/línea | Uso |
|---|---|---|---|---|---|---|
| `hero` | 160–220 | 600–800 | −0,035 em | 0,95–1,0 | 12–18 | Title card |
| `h1` | 96–120 | 600–700 | −0,025 em | 1,0–1,08 | 22–30 | Titular |
| `h2` | 60–72 | 500–600 | −0,015 em | 1,1 | 30–40 | Subtítulo del titular |
| `caption` | 54–64 | 500–600 | 0 | 1,2 | **≤42** (Netflix), 2 líneas | Subtítulos |
| `lower3-name` | 48–56 | 600 | −0,01 em | 1,1 | 28 | Nombre en rótulo |
| `lower3-role` | 32–36 | 400–500 | +0,02 em | 1,2 | 40 | Cargo |
| `label` | 26–32 | 500–600 | +0,12 em | 1,2 | 40 | Kicker |
| `legal` | **30 mín.** | 500 | +0,01 em | 1,3 | 70 | Disclaimers |

### 2.4 Peso, tracking e interlineado (reglas)

- **Tracking según el tamaño.** Inter publicó una fórmula de "dynamic metrics" para Inter 3: `tracking = a + b·e^(c·z)` con a = −0,0223, b = 0,185, c = −0,1745, donde z es el tamaño de la fuente. [VERIFICADO — https://d.rsms.me/inter-website/v3/dynmetrics/]
  - En vídeo, **z debe ser el tamaño percibido** (px × 0,36 en 9:16), no el tamaño en px del lienzo. [CRITERIO DE OFICIO]
  - Con Inter 4 el eje `opsz` ya ajusta parte del espaciado, así que usa la fórmula solo como tope.
- **Mayúsculas y versalitas:** siempre con tracking positivo (+0,06 a +0,14 em). En los "billing blocks" de tráiler, +0,15 a +0,25 em. [CRITERIO DE OFICIO]
- **Pesos:** sobre footage, nada por debajo de 400 si el texto mide menos de 96 px. Un peso 300 o menor solo por encima de 120 px y sobre fondo limpio. [CRITERIO DE OFICIO]
- **Trazos finos y compresión:** Instagram, TikTok y YouTube recomprimen en 4:2:0, lo que reduce a la mitad la resolución de color. Los trazos finos de Bodoni o de pesos Light parpadean, y el texto de color saturado (sobre todo rojo) pierde nitidez en el borde. Pon un trazo mínimo de ~3 px a 1080 y evita texto `#FF0000`. [CRITERIO DE OFICIO]
- **`font-synthesis: none`** siempre. Si falta un peso o la cursiva, Chrome "fabrica" negritas o itálicas falsas, y eso delata el trabajo barato. [CRITERIO DE OFICIO]

### 2.5 Tiempo en pantalla (velocidad de lectura)

- **Netflix (general):**
  - duración mínima de "5/6 (five-sixths) of a second per subtitle event (e.g. 20 frames for 24fps)" y máxima de "7 seconds";
  - como máximo 2 líneas;
  - saltos de línea después de un signo de puntuación y antes de conjunciones o preposiciones, sin separar artículo y sustantivo.

  [VERIFICADO — https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements]
- **Netflix, español (España y Latinoamérica):** 42 caracteres por línea; hasta 17 caracteres por segundo (CPS) en adultos y 13 CPS en infantil. [VERIFICADO — https://partnerhelp.netflixstudios.com/hc/en-us/articles/217349997-Spanish-Latin-America-Spain-Timed-Text-Style-Guide]
- Una palabra española media ocupa ~6 caracteres con el espacio, así que 17 CPS ≈ **2,8 palabras/s**. [CRITERIO DE OFICIO]
- **Rótulos (no subtítulos):** `t_visible ≥ max(1,2 s ; 0,5 s + caracteres/15)`, contado **desde que la animación de entrada termina**. En legales, `caracteres/12 + 1 s`. Un titular de 3–5 palabras necesita al menos 1,5 s ya quieto. [CRITERIO DE OFICIO]

### 2.6 Contraste y legibilidad sobre footage

- **WCAG 1.4.3:** contraste de 4,5:1, o de 3:1 para texto grande (≥18 pt, o ≥14 pt en negrita). La norma se aplica también a las "images of text". [VERIFICADO — https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html]
  - Nuestros rótulos son texto que se lee, así que aplicamos 4,5:1 **contra la zona más clara del fondo durante toda la duración del rótulo** (medido por frame). [CRITERIO DE OFICIO]
- **Técnicas por orden de elegancia** [CRITERIO DE OFICIO]:
  1. Elegir el encuadre y el hueco negativo antes de poner el texto.
  2. Un velo con degradado suave donde vive el texto, por ejemplo `linear-gradient(to top, rgba(0,0,0,.55), transparent 40%)`.
  3. Una sombra difusa sutil: `0 2px 16px rgba(0,0,0,.35)`.
  4. Una caja semitransparente (subtítulo limpio).
  5. Bajar la exposición o desenfocar la placa de fondo bajo el texto.
  6. **Evitar** trazos gruesos (stroke), sombras duras desplazadas y resplandores de color.
- Mejor blanco cálido (`#F5F1EA`) que `#FFFFFF` puro en nichos de lujo y estética. El blanco puro "quema" y se ve más barato. [CRITERIO DE OFICIO]

### 2.7 Zonas seguras

**Broadcast 16:9 (EBU R95 / SMPTE ST 2046-1):** el área de acción es el 93 % del cuadro y el área de gráficos o títulos el 90 %, ambas centradas. [VERIFICADO — https://tech.ebu.ch/publications/r095 · https://en.wikipedia.org/wiki/Safe_area_(television)]

| 1920×1080 | Margen X | Margen Y | Caja útil |
|---|---|---|---|
| Action-safe 93 % | 67 px | 38 px | 1786×1004 |
| Title/graphics-safe 90 % | 96 px | 54 px | 1728×972 |
| YouTube (controles y barra al pasar el cursor) | — | deja libres los ~110 px inferiores para texto clave | [CRITERIO] |

**Plataformas verticales (1080×1920):**

| Plataforma | Arriba | Abajo | Izq. | Der. | Estado de la fuente |
|---|---|---|---|---|---|
| **Meta Reels (anuncios)** | 14 % = 269 px | 35 % = 672 px | 6 % = 65 px | 6 % = 65 px | [VERIFICADO — https://web.facebook.com/business/ads-guide/update/video/instagram-reels : "Dejar al menos el 14% de la parte superior, el 35% de la parte inferior y el 6% de cada lado del activo libre de texto, logotipos u otros elementos"] |
| **TikTok In-Feed** | 130 px | 484 px | 44 px | 140 px | TikTok no publica cifras: remite a plantillas descargables y dice que la zona segura se encoge con captions largos [VERIFICADO — https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads?lang=en]. Las cifras en px son una medición de terceros [https://cadenus.io/resources/blog/tiktok-safe-zone/] |
| **YouTube Shorts** | ~120–290 px | ~300–380 px | ~48–60 px | ~96–120 px | Google ofrece PNG de referencia y avisa de que los overlays y CTA varían según formato y pantalla [VERIFICADO — https://support.google.com/google-ads/answer/9128498]. Las cifras son de terceros y **varían**: usa el PNG oficial |
| **Nuestra caja universal "ADS"** | 270 | 672 | 72 | 140 | [CRITERIO] Cumple Meta, TikTok y Shorts a la vez: caja útil x 72–940, y 270–1248 |
| **Nuestra caja "ORGÁNICO"** | 220 | 480 | 64 | 140 | [CRITERIO] Para Reels y TikTok orgánicos con caption corto |

### 2.8 Tamaños ópticos y fuentes variables

- Inter tiene los ejes `opsz` 14–32 y `wght` 100–900. Fraunces tiene `opsz` 9–144, `wght`, `SOFT` 0–100 y `WONK` 0–1. Bodoni Moda, Source Serif 4, Newsreader y DM Sans también tienen `opsz`. IBM Plex Sans e Instrument Sans tienen `wdth`, y League Gothic también `wdth`. [VERIFICADO — METADATA.pb de cada familia en https://github.com/google/fonts]
- **Trampa del vídeo:** `font-optical-sizing: auto` asigna `opsz` según los px CSS. En un lienzo de 1080, un legal de 32 px recibiría `opsz` de "display" (el más fino), cuando se percibe a 11 pt y necesita "text". **Fija el `opsz` a mano con el tamaño percibido.** [CRITERIO DE OFICIO]

### 2.9 Números, ligaduras y funciones OpenType

- Inter trae `tnum` (cifras tabulares), `case` (formas para mayúsculas), `zero`, `frac`, `ss01`–`ss08`, `cv01`–`cv13` y `dlig`. [VERIFICADO — https://rsms.me/inter/]
- **Contadores y precios:** `font-variant-numeric: tabular-nums lining-nums;`. Sin esto, un contador animado "baila" de ancho en cada frame. [CRITERIO DE OFICIO]
- **Mayúsculas:** activa `case` para que ¿ ¡ « » ( ) y los guiones suban a la altura de las mayúsculas. [CRITERIO DE OFICIO, usando la función verificada]
- **Tracking y ligaduras:** con `letter-spacing` distinto de 0 las ligaduras opcionales se desactivan (así lo indica CSS Text). No fuerces `liga` en texto espaciado. [CRITERIO DE OFICIO]

### 2.10 Jerarquía

- Como máximo **3 niveles visibles a la vez**: titular, apoyo y etiqueta, y **un solo acento de color**. El contraste de jerarquía se consigue con tamaño (×1,5 o más entre niveles) antes que con color. [CRITERIO DE OFICIO]

### Cómo lo aplica nuestro agente (tokens)

```css
:root[data-aspect="9x16"]{
  --fs-hero:184px; --fs-h1:112px; --fs-h2:76px; --fs-caption:60px;
  --fs-body:46px; --fs-label:34px; --fs-legal:34px;
  --lh-display:1.0; --lh-head:1.06; --lh-caption:1.18; --lh-body:1.35;
  --tr-hero:-0.035em; --tr-h1:-0.025em; --tr-h2:-0.015em; --tr-label:0.12em;
  --safe-t:270px; --safe-b:672px; --safe-l:72px; --safe-r:140px;   /* ADS */
  --view-scale:0.364;                                              /* pt por px */
}
:root[data-aspect="16x9"]{
  --fs-hero:196px; --fs-h1:108px; --fs-h2:66px; --fs-caption:58px;
  --fs-l3name:52px; --fs-l3role:34px; --fs-label:30px; --fs-legal:30px;
  --safe-t:54px; --safe-b:54px; --safe-l:96px; --safe-r:96px;       /* 90 % */
  --view-scale:0.44;
}
.t{ font-synthesis:none; font-kerning:normal; text-wrap:balance; }
.t--num{ font-variant-numeric:tabular-nums lining-nums; }
.t--caps{ text-transform:uppercase; letter-spacing:var(--tr-label); font-feature-settings:"case" 1; }
/* opsz manual: tamaño percibido = px × view-scale, limitado al rango de la fuente */
.t--legal{ font-size:var(--fs-legal); font-variation-settings:"opsz" 14; }
.t--hero { font-size:var(--fs-hero);  font-variation-settings:"opsz" 32; letter-spacing:var(--tr-hero); }
```

- `text-wrap: balance` existe desde Chrome 114 y solo balancea bloques de hasta 6 líneas. [VERIFICADO — https://developer.chrome.com/docs/css-ui/css-text-wrap-balance]
- **QA automática** (HyperFrames trae `contrast-report.mjs`): el QA falla si hay un contraste menor de 4,5:1, un texto fuera de la caja segura, un tamaño por debajo del mínimo del token o una duración por debajo de la fórmula de §2.5. [CRITERIO DE OFICIO]

---

## 3. Tipografía específica del español

### 3.1 Tildes en mayúsculas y choques de interlineado

- "Las mayúsculas se escriben obligatoriamente con tilde si les corresponde llevarla": ATENCIÓN, LEÓN. Solo se exceptúan las siglas en mayúsculas (CIA, OTAN). [VERIFICADO — https://www.rae.es/espanol-al-dia/tilde-en-las-mayusculas · https://www.rae.es/duda-linguistica/las-mayusculas-se-tildan]
- **Truco de producción:** escribe el texto en caja normal con sus tildes ("Clínica") y pon las mayúsculas con `text-transform: uppercase` y `lang="es"`. Así nunca se pierde una tilde. [CRITERIO DE OFICIO]
- **Geometría del choque:** en una grotesca típica la tilde sobre la mayúscula llega a ~0,9 em sobre la línea base y los descendentes (g, j, p, q, y) bajan ~0,22 em. Con interlineado 1,0 se tocan cuando hay un descendente justo encima de una Á, É, Í, Ó, Ú o Ñ. [CRITERIO DE OFICIO — medir por fuente]
  - **Todo en MAYÚSCULAS:** interlineado ≥ 0,95–1,0.
  - **Caja mixta con tildes:** interlineado ≥ 1,1.
  - **Medición:** usa `measureText()` → `actualBoundingBoxAscent` de "ÁÉÍÓÚÑ" y `actualBoundingBoxDescent` de "gjpqy" para calcular el mínimo real de cada fuente. [CRITERIO DE OFICIO]
- La Ñ y la Ü también llevan diacrítico. Revisa "AÑO", "PEQUEÑA" y "PINGÜINO" en los tamaños hero.

### 3.2 ¿ ¡ y comillas

- Los signos de apertura ¿ ¡ son obligatorios y no se combinan ?! con ¡? (así lo exige la guía de Netflix en español). [VERIFICADO — https://partnerhelp.netflixstudios.com/hc/en-us/articles/217349997]
- **Maquetación:** en titulares alineados a la izquierda, "cuelga" el ¿, el ¡ o la « fuera del margen (sangría negativa igual a su ancho) para que la letra quede alineada ópticamente. Esto hay que hacerlo a mano, porque `hanging-punctuation` solo existe en Safari. [CRITERIO DE OFICIO]
- **Comillas:** la RAE recomienda en textos impresos usar primero las angulares « », luego las inglesas “ ” y al final las simples ‘ ’. [VERIFICADO — https://www.rae.es/ortograf%C3%ADa/las-comillas · https://www.rae.es/dpd/comillas]
  - La guía de Netflix en español usa comillas dobles. [VERIFICADO — misma URL de Netflix]
  - **Nuestro estándar:** « » en lujo, editorial y cine; “ ” aceptables en social; **nunca** comillas rectas `"` ni `'` en rótulos. El punto va después de la comilla de cierre: «… mañana». [CRITERIO DE OFICIO + RAE]

### 3.3 Números y moneda (Colombia primero)

| Tema | Regla | Estado |
|---|---|---|
| Separador de millares | La RAE solo admite hoy un **pequeño espacio** (ni punto ni coma) y no separa los números de 4 cifras: "10 000 personas", "4514 páginas" | [VERIFICADO — https://www.rae.es/ortograf%C3%ADa/los-n%C3%BAmeros-enteros-y-el-separador-de-millares] |
| Separador decimal | La RAE acepta punto o coma | [VERIFICADO — https://x.com/RAEinforma/status/1849478800263856136] |
| Posición del símbolo | En España va pospuesto con espacio ("20 $"). "En América, por influjo anglosajón, los símbolos monetarios aparecen antepuestos y sin espacio: «$20»" | [VERIFICADO — https://x.com/RAEinforma/status/1801506017995366633] |
| Códigos ISO | Siempre con espacio: "63 EUR", "USD 45" | [VERIFICADO — https://www.rae.es/dpd/s%C3%ADmbolo] |
| Netflix (es) | 4 cifras sin separador (2000); 5 o más con espacio duro (50 000); decimal con coma en España (2,50) y con punto en Latinoamérica (2.50) | [VERIFICADO — guía Netflix español] |
| CLDR / `Intl` | `es` usa `minimumGroupingDigits = 2`, así que 1000 sale como "1000" y 10000 como "10.000" | [VERIFICADO — https://github.com/formatjs/formatjs/discussions/2546] |

**Uso publicitario por país** [CRITERIO DE OFICIO, basado en el uso local y CLDR]:

| País / moneda | Rótulo recomendado | Evitar |
|---|---|---|
| **Colombia (COP)** | `$1.850.000` · lujo: `$2.350 millones` · internacional: `COP 1.850.000` o `$1.850.000 COP` · decimales: nunca en precios COP | `$1,850,000` (formato EE. UU.), `$1.850.000,00`, `$ 1850000` |
| México (MXN) | `$1,850,000 MXN` (coma para millares, punto para decimales) | `$1.850.000` |
| España (EUR) | `1850 €` · `18 500 €` (RAE) o `18.500 €` (uso comercial y CLDR). Elige uno por marca | `€1850` |
| USD para público colombiano | `US$450.000` o `USD 450.000` (con separadores colombianos) | `$450.000` a secas (se confunde con COP) |
| Porcentajes | Norma RAE: `20 %` con espacio duro. La publicidad colombiana suele escribir `20%`: elige uno y sé coherente | Mezclar ambos |
| Superficie | `180 m²` con el carácter ² | `180 m2`, `180mts` |
| Ordinales | `1.º`, `1.ª`, `3.er` con el indicador º | `1ro`, `1°` (el ° es el símbolo de grados) |
| Horas | `10:30 a. m.` | `10:30am`, `10:30 AM` |

### 3.4 Cortes de línea y separación silábica

- **No uses guiones de corte en rótulos.** Además, `hyphens:auto` en Chrome headless puede fallar en silencio: los diccionarios se descargan como componente, y los frameworks de automatización suelen desactivar esa descarga con `--disable-component-update`. [VERIFICADO — https://issues.chromium.org/issues/353304848 · https://chromestatus.com/feature/5672891947417600]
- Pon espacio duro (U+00A0):
  - después de las palabras de una letra (y, o, a, e, u);
  - entre número y unidad o moneda (150 m², $ 1.850.000 si usas espacio);
  - en "Dra. Pérez".

  No separes el artículo del sustantivo, la preposición de su término ni el verbo de su pronombre (regla de corte de Netflix). [CRITERIO DE OFICIO + VERIFICADO Netflix §2.5]

### 3.5 Mayúsculas: en español no hay Title Case

- En títulos de obras y de piezas, en español solo va con mayúscula la primera palabra (y los nombres propios). [VERIFICADO — norma recogida en https://www.rae.es/dpd/may%C3%BAsculas]
  - **Correcto:** "Cómo cuidar tu piel después del láser".
  - **Incorrecto:** "Cómo Cuidar Tu Piel Después Del Láser". Es un calco del inglés y una de las señales más claras de "plantilla/IA".
- Los meses y los días van en minúscula ("27 de septiembre"). Los cargos también: "la doctora Gómez". Las abreviaturas llevan punto: "Dra.". [CRITERIO DE OFICIO + norma RAE]

### 3.6 Errores frecuentes que el agente debe detectar

- ATENCION, CLINICA, TECNOLOGIA sin tilde; "Tu" en lugar de "Tú" cuando es pronombre; "mas" en lugar de "más"; "por que" en lugar de "por qué" o "porque".
- "90's" (debe ser "los noventa" o "años 90"); comillas rectas; "!" o "?" sin su signo de apertura.
- Espacio antes de los signos de puntuación (": ", " ?"); tres puntos en lugar del carácter "…" (Netflix pide U+2026 [VERIFICADO — guía Netflix es]).
- Precios con formato de EE. UU. en piezas colombianas.

### Cómo lo aplica nuestro agente (español)

```js
// 1) Normalizar SIEMPRE (el texto de la ASR o del portapapeles de macOS puede venir descompuesto, NFD)
const clean = s => s.normalize('NFC').replace(/\.\.\./g, '…')
  .replace(/ ([?!:;%])/g, ' $1')                // no dejar la puntuación sola a principio de línea
  .replace(/\b([yoaeu])\s/gi, '$1 ')           // palabra de una letra + espacio duro
  .replace(/(\d)\s?m2\b/g, '$1 m²');

// 2) COP (salida esperada según CLDR es-CO; comprobar en el test del pipeline)
const cop = new Intl.NumberFormat('es-CO', { style:'currency', currency:'COP',
  maximumFractionDigits:0, useGrouping:'always' });
const precioCO = n => cop.format(n).replace(/ |\s/g, '');   // "$1.850.000" (antepuesto y sin espacio, uso americano RAE)
const millonesCO = n => `$${new Intl.NumberFormat('es-CO',{maximumFractionDigits:1, useGrouping:'always'}).format(n/1e6)} millones`; // "$2.350 millones"
```

**Linter de copy** (`WARN` o `BLOCK`):
- `BLOCK`: Title Case, que se detecta cuando hay 3 o más palabras seguidas con inicial mayúscula que no son nombres propios.
- `BLOCK`: comillas rectas en rótulos.
- `BLOCK`: "?" o "!" sin su "¿" o "¡".
- `BLOCK`: una palabra en mayúsculas que exista en el diccionario con tilde.
- `WARN`: dos formatos de precio distintos en el mismo vídeo.

---

## 4. Subtítulos y captions

### 4.1 Estilos

| Estilo | Cuándo | Especificación | Estado |
|---|---|---|---|
| **Limpio pro (tipo Netflix)** | Médico, testimonios, entrevistas, YouTube | Blanco, centrado, abajo (o arriba si choca con otro texto); máx. 2 líneas; máx. 42 caracteres/línea (16:9); 17 CPS; 0,83–7 s. Netflix usa "Arial as a generic placeholder" y blanco | [VERIFICADO — https://partnerhelp.netflixstudios.com/hc/en-us/articles/219375728-Timed-Text-Style-Guide-Subtitle-Templates] |
| **Editorial** | Lujo, estética, marca | Sans a 500–600 + **una** palabra por frase en serifa itálica (Cormorant o Fraunces). Alineado a la izquierda dentro de una columna; 2–4 palabras por grupo; entradas por opacidad y desplazamiento de 8–12 px | [CRITERIO] |
| **Karaoke / resaltado por palabra** | Social con voz a cámara, energía alta | Grupo de 2–4 palabras; las palabras inactivas al 55–65 % de opacidad y la activa al 100 % (o cambio de peso de 500 a 700); **un** color de acento de marca solo en palabras clave; escala de la palabra activa ≤ 1,04 | [CRITERIO] |
| **Karaoke "spam" (evitar)** | — | Cada palabra de un color, rebote o elástico, escala 1,3, emoji en cada frase, trazo de 8 px, amarillo y verde neón, todo en mayúsculas con Montserrat o The Bold Font | [CRITERIO] |
| **Carril + "embed"** | Picos narrativos | Subtítulo normal casi siempre, y **muy de vez en cuando** una palabra grande detrás del sujeto (con matte) en los picos. Este patrón ya aparece en los candidatos estudiados (ver `03-candidatos-externos.md`) | [CRITERIO] |

### 4.2 Agrupación y corte

- **Social:** 2–5 palabras por grupo, cortando por unidad sintáctica. Nunca termines un grupo en artículo, preposición o conjunción ("de", "la", "y"). [CRITERIO DE OFICIO + regla de corte Netflix VERIFICADA]
- **Tiempos** [CRITERIO DE OFICIO]:
  - el grupo entra en el timestamp de su primera palabra (WhisperX) y sale en el de la última + 0,1 s;
  - nunca menos de 0,35 s en pantalla;
  - nunca dos grupos a la vez;
  - si un grupo dura menos de 0,5 s, se fusiona con el siguiente.
- Forma en pirámide (línea de arriba más corta o igual) cuando la sintaxis lo permita. [VERIFICADO — guía Netflix es: "Pyramid structure preferred when syntax allows"]

### 4.3 Posición respecto a caras y zonas seguras

- **9:16** [CRITERIO DE OFICIO]:
  - el bloque de subtítulos se centra en torno a y ≈ 1180 px en anuncios (la línea base nunca pasa de 1248) y en y ≈ 1250–1350 en orgánico;
  - si la barbilla del sujeto (detección de cara) queda por debajo de y = 1050, el subtítulo sube a la zona y 300–440 o se reduce a 1 línea;
  - nunca tapa la boca ni los ojos.
- **16:9:** la línea base del subtítulo va en y ≈ 960–1000, dentro del 90 %. Sube cuando haya un rótulo inferior (lower third). [CRITERIO DE OFICIO + EBU R95 VERIFICADO]

### 4.4 Énfasis que parece diseñado

- **Sí** [CRITERIO DE OFICIO]:
  - cambio de peso (400→700) o de familia (sans → serifa itálica) en **una** palabra;
  - subrayado que se dibuja (`scaleX` 0→1, 0,35 s);
  - acento de color de marca con un contraste de al menos 4,5:1;
  - cambio de tamaño ×1,4 como máximo, en una sola palabra por frase.
- **No:** emoji como puntuación, 3D o extrusiones, gradiente arcoíris, vibración o shake, mayúsculas en todo y más de un color de acento.

### Cómo lo aplica nuestro agente (captions)

```css
.cap{ position:absolute; left:var(--safe-l); right:var(--safe-r); bottom:calc(var(--safe-b) + 24px);
  font:600 var(--fs-caption)/var(--lh-caption) "Inter"; font-variation-settings:"opsz" 22;
  color:#F7F4EE; text-align:center; text-wrap:balance; text-shadow:0 2px 14px rgba(0,0,0,.38); }
.cap .w{ opacity:.6; } .cap .w.is-on{ opacity:1; }             /* karaoke con buen gusto */
.cap .em{ font-family:"Cormorant"; font-style:italic; font-weight:500; letter-spacing:-.01em; }
.cap--box{ background:rgba(10,10,10,.62); padding:.18em .45em; border-radius:.18em; } /* limpio pro */
```

- **Regla del plan:** `maxWordsPerGroup` es 4 en social, 5 en médico y 3 en tráiler; `maxLines` es 2; `minHold` es 0,35 s. Además hay un validador que rechaza un grupo acabado en una palabra de la lista `["de","la","el","y","en","a","con","por","para","que"]`. [CRITERIO DE OFICIO]

---

## 5. Tipografía cinética

### 5.1 Técnicas y parámetros de partida

| Técnica | Receta GSAP (valores de partida) | Nota |
|---|---|---|
| **Revelado con máscara por línea** | `SplitText(el,{type:"lines,words",mask:"lines"})` → `from(lines,{yPercent:110,duration:.8,ease:"expo.out",stagger:.08})` | `mask` envuelve cada línea en un elemento con recorte para hacer revelados [VERIFICADO — https://gsap.com/docs/v3/Plugins/SplitText/] |
| Stagger por palabra | 0,04–0,08 s por palabra; duración 0,5–0,7 s; `power3.out` | Pausado en lujo y rápido en social [CRITERIO] |
| Stagger por carácter | 0,015–0,03 s; **solo** en 1–3 palabras hero | Dividir solo por caracteres rompe los cortes: usa también "words" o `smartWrap` [VERIFICADO — docs SplitText] |
| **Tracking-in de tráiler** | `letterSpacing` de 0,35 em a 0,08 em + opacidad 0→1, 2,5–4 s, `power2.out` | Una sola línea con `white-space:nowrap`. Compensa el tracking sobrante al final del texto centrado (ver §7) [CRITERIO] |
| **Blur a nítido** | `filter: blur(14px)→0`, opacidad 0→1, y 12 px→0, 0,8 s, stagger 0,06 por palabra | Elegante en estética y lujo. No lo uses en todas las escenas [CRITERIO] |
| **Morph de peso** | Tween de la variable CSS `--wght` 250→700 en la palabra clave, sincronizado con el beat | El ancho cambia con el peso: centra el ancla o divide en caracteres con posición fija [CRITERIO] |
| **Split-flap / contador** | Número interpolado → formateado con `precioCO()` en cada frame; `tabular-nums`; cada dígito en una máscara con `yPercent` | Precios, m², años de experiencia [CRITERIO] |
| **Texto detrás del sujeto** | Capas: placa → texto → sujeto recortado (placa × matte de segmentación) | El sujeto no debe tapar más del ~30 % de la palabra, ni la primera letra, ni la palabra clave [CRITERIO] |
| Layouts editoriales | Retícula de 6 columnas (9:16) o 12 (16:9), composición asimétrica, **mucho espacio negativo**, alineación a la izquierda, etiqueta pequeña en mayúsculas + titular grande | [CRITERIO] |

### 5.2 Lo que delata "plantilla / IA" frente a lo que parece diseñado

| Delata IA / plantilla | Diseñado |
|---|---|
| Montserrat o Poppins en todo; Playfair + Montserrat | 1–2 familias elegidas por nicho (§6) con tokens |
| Palabras que rebotan (`elastic`, `bounce`), pop de escala 1,3 | Easing `expo.out` o `power3.out`, desplazamientos cortos (8–40 px) |
| Degradados arcoíris y dorados metalizados en el texto | Color plano de marca y un acento |
| Trazo grueso + sombra dura + resplandor a la vez | Velo con degradado o sombra difusa sutil |
| Todo centrado y todo en mayúsculas, a cada segundo | Jerarquía: etiqueta pequeña + titular + silencio |
| Title Case en español | Caja de frase con tildes |
| Cada escena con la misma entrada | 2–3 "gestos" de movimiento por pieza, repetidos con intención |
| Texto que entra y sale en el mismo frame que el corte | Entradas 2–4 frames después del corte y salidas antes del siguiente |

Todo lo de esta tabla es [CRITERIO DE OFICIO].

### Cómo lo aplica nuestro agente (cinética)

```js
// Esperar a las fuentes ANTES de dividir el texto (SplitText lo exige o pide usar autoSplit + onSplit)
await document.fonts.ready;
const split = SplitText.create(".h1", { type:"lines,words", mask:"lines", aria:"auto" });
tl.from(split.lines, { yPercent:110, duration:.8, ease:"expo.out", stagger:.08 }, 0.1);

// Morph de peso con una variable CSS (fuente variable)
// CSS: .kw{ font-variation-settings:"wght" var(--wght,400), "opsz" 32; }
tl.fromTo(".kw", { "--wght":300 }, { "--wght":700, duration:.5, ease:"power2.out" }, beatTime);

// Contador de precio COP con cifras tabulares
const o = { v:0 };
tl.to(o, { v:1850000000, duration:1.6, ease:"power2.out",
  onUpdate:()=> el.textContent = precioCO(Math.round(o.v/1e6)*1e6) }, 0.4);
```

- SplitText recomienda "document.fonts.ready.then(...)" o `autoSplit: true` con las animaciones dentro de `onSplit()`. [VERIFICADO — https://gsap.com/docs/v3/Plugins/SplitText/]
- GSAP es gratis también para uso comercial desde abril de 2025. [VERIFICADO — ver §1.6]

---

## 6. Presets por nicho (con licencias)

**Leyenda de licencias:** OFL = Google Fonts o GitHub (METADATA verificado, §1.2). FFL = Fontshare (§1.4). Adobe = Adobe Fonts (§1.3). COM = fundición comercial, que exige comprar la licencia de vídeo o publicidad (§1.5).

### 6.1 Lujo inmobiliario

| Opción | Display | Texto / UI | Licencia |
|---|---|---|---|
| **A (default)** | **Cormorant** 400–600 (Christian Thalmann) | **Manrope** 400–600 | OFL + OFL |
| B | Bodoni Moda (`opsz`), solo ≥96 px | Jost 400–500 | OFL + OFL |
| C | Instrument Serif (un solo peso, display) | Inter | OFL + OFL (Instrument Serif empieza a verse mucho: úsala con moderación) |
| D | Gambetta o Zodiak | Satoshi o General Sans | FFL |
| Premium | Canela, GT Super, Ogg, Saol Display | Söhne, Neue Haas Grotesk | COM (comprobar la cobertura de publicidad pagada) |

- **Escala 9:16:** hero serifa 168 px, tracking −0,01 em; etiqueta en mayúsculas (Manrope 500) 32 px, +0,16 em; precio en sans 600 a 64 px con `tnum`, "Desde $2.350 millones".
- **Hacer:** mucho aire, texto pequeño y seguro de sí mismo, blanco cálido, entradas lentas (0,9–1,2 s), m² con superíndice.
- **No hacer:** texto con degradado dorado, script (Great Vibes), relieve o bisel, Playfair + Montserrat, precios en formato de EE. UU.

[CRITERIO DE OFICIO sobre licencias verificadas]

### 6.2 Clínica estética

| Opción | Display | Texto / UI | Licencia |
|---|---|---|---|
| **A (default)** | **Fraunces** (`SOFT` 50–100, `WONK` 0, `opsz` alto), 300–500 + itálica para el acento | **DM Sans** (`opsz`) 400–600 | OFL + OFL |
| B | Cormorant itálica (solo palabras de acento) | Jost 400 | OFL + OFL |
| C | Italiana (solo 1–3 palabras, ≥120 px) | Figtree 400–600 | OFL + OFL |
| D | Boska o Gambetta | Switzer o Satoshi | FFL |
| Premium | Canela, Saol, Editorial New (**licencia comprada, no el trial**) | Graphik, Neue Montreal | COM |

- **Escala:** titular de 104 px a peso 400 en serifa (no 700); subtítulos DM Sans 600 a 60 px; legal 34 px a peso 500 sobre velo (en procedimientos médico-estéticos suele ser obligatorio: tiene que poder leerse).
- **Hacer:** caja de frase, paleta crema o nude con un acento, tono suave y femenino-neutro, blur a nítido.
- **No hacer:** "¡¡RESULTADOS INCREÍBLES!!", flechas rojas de antes y después, fuentes redondas y burbujeantes (Poppins, Quicksand), neón, pesos de 200 en tamaño de subtítulo.

[CRITERIO DE OFICIO]

### 6.3 Clínica médica

| Opción | Display | Texto / UI | Licencia |
|---|---|---|---|
| **A (default)** | **Inter** 600–700 (`opsz` 32) | Inter 400–600 (`opsz` 14–20) + **Source Serif 4** para citas | OFL + OFL |
| B | **Atkinson Hyperlegible Next** 600–700 (Braille Institute; pensada para alta legibilidad) | Public Sans | OFL + OFL |
| C | IBM Plex Sans (`wdth`) 600 | IBM Plex Sans 400 + Plex Serif | OFL |
| D | General Sans | Switzer | FFL |
| Premium | Frutiger (señalética hospitalaria clásica), Graphik, Neue Haas Unica | — | COM |

- **Escala:** los subtítulos suben a 64 px y peso 600; datos con unidad ("98 %", "15 años"); cifras tabulares; nada de cursiva en datos.
- **Hacer:** contraste de al menos 7:1 si se puede, azul, verde o petróleo sobrios, iconos de trazo uniforme, frases cortas.
- **No hacer:** condensadas, pesos finos, párrafos en mayúsculas, todo en rojo, cursivas en instrucciones.

[CRITERIO DE OFICIO]

### 6.4 Cine / Hollywood (tráiler)

| Opción | Display | Apoyo | Licencia |
|---|---|---|---|
| **A (épico / prestigio)** | **Cinzel** 400–700 (capitales romanas del siglo I, en la línea de Trajan) con +0,08 a +0,15 em | Cormorant 500 | OFL + OFL |
| **B (acción / thriller)** | **League Gothic** (`wdth`) o **Big Shoulders Display**, con +0,02 a +0,06 em | Inter 500 | OFL |
| C (impacto) | Anton o **Bebas Neue** (muy vista: solo con dirección de arte fuerte) | Inter | OFL |
| D | Trajan (Adobe Fonts): vídeo y broadcast permitidos, pero sin copiar archivos ni usar servidor | — | Adobe |
| Premium | Trajan Pro 3, Druk, Knockout, Gotham | — | COM |

- **Escala 16:9:**
  - title card de 140–200 px en Cinzel 500 centrado, con compensación del tracking final;
  - tagline de 44–56 px en mayúsculas a +0,2 em;
  - bloque de créditos (billing block) en League Gothic estrecho a 28–34 px.
- **Movimiento:** empuje de escala 1→1,04 en 3–4 s, tracking-in y fundido a negro entre tarjetas.
- **No hacer:** texturas metálicas generadas, destellos en cada tarjeta, Bebas en todo.

[CRITERIO DE OFICIO]

### 6.5 Tech / minimal tipo Apple

| Opción | Display | Texto | Licencia |
|---|---|---|---|
| **A (default)** | **Inter** 600–700, `opsz` 32, −0,03 em | Inter 400–500, `opsz` 14–20 | OFL |
| B | **Geist** 600–700 | Geist 400 + Geist Mono para datos | OFL |
| C | Instrument Sans (`wdth` estrecho para titulares) | Manrope o Figtree | OFL |
| D | Satoshi, General Sans, Switzer | — | FFL |
| Premium | Söhne (Klim: **exige** licencia Advertising para pauta), Aeonik, Suisse Int'l, Neue Montreal | — | COM |

- **Escala:** hero de 184 px (9:16) a peso 700 y −0,035 em; como máximo 2 niveles en pantalla; fondo negro o blanco y un acento.
- **Movimiento:** revelado con máscara por línea, contadores tabulares, cortes limpios.
- **No hacer:** degradados de colores en el texto, glassmorphism en cada rótulo, más de 6 palabras por pantalla.

[CRITERIO DE OFICIO]

### 6.6 Fuentes "sobreusadas / con cara de IA" (bloqueadas por defecto; solo con justificación)

- **Lista:** Montserrat, Poppins, Roboto / Open Sans / Lato (las por defecto), Raleway, Oswald, Playfair Display en combinación con Montserrat, Bebas Neue sin dirección de arte, The Bold Font o Komika Axis (subtítulos estilo "Hormozi"), Lobster, Pacifico, Great Vibes y Dancing Script, y las fuentes por defecto de CapCut o Canva. En 2025–26 se suma la combinación Instrument Serif itálica + Inter en todo (estética de "startup de IA").
- **Por qué:** no son malas fuentes. El problema es que la audiencia las asocia a plantillas. Si el manual de marca del cliente las exige, se usan bien: con tracking, jerarquía y espacio negativo.

[CRITERIO DE OFICIO]

### Cómo lo aplica nuestro agente (presets)

```json
{
  "lujo-inmobiliario": { "display":"Cormorant", "text":"Manrope", "fallback":["Bodoni Moda","Jost"],
    "tokens":{"hero":{"w":500,"tr":"-0.01em"},"label":{"w":500,"tr":"0.16em","caps":true}},
    "motion":{"ease":"power2.out","enter":1.0,"stagger":0.08}, "accentColor":"brand", "bannedFx":["gold-gradient","script"] },
  "clinica-estetica": { "display":"Fraunces", "axes":{"SOFT":80,"WONK":0}, "text":"DM Sans", "fallback":["Cormorant","Jost"] },
  "clinica-medica":   { "display":"Inter", "text":"Inter", "quote":"Source Serif 4", "fallback":["Atkinson Hyperlegible Next","Public Sans"], "minContrast":7 },
  "cine-trailer":     { "display":"Cinzel", "condensed":"League Gothic", "text":"Inter", "fallback":["Big Shoulders Display","Anton"] },
  "tech-minimal":     { "display":"Inter", "text":"Inter", "mono":"Geist Mono", "fallback":["Geist","Instrument Sans"] }
}
```

---

## 7. Render técnico en Chrome headless

### 7.1 Fuentes locales, sin red

- La investigación previa (`01-video-pizarra.md`, `02-hyperframes-student-kit.md`) detectó que "Google Fonts se descarga por red al renderizar" y que "GSAP y Fonts se cargan desde CDN". **Eso se elimina.** Todo va en `assets/fonts/*.woff2`, servido desde el mismo origen local. [VERIFICADO — notas internas del proyecto]
- La web de Inter (rsms.me/inter) confirma que la familia completa es variable y que dedica diseños a los pesos 100, 400 y 900. [VERIFICADO — https://rsms.me/inter/]

```css
@font-face{
  font-family:"Inter"; font-style:normal; font-weight:100 900;
  font-display:block;                                   /* nunca pintar con la fuente de reserva */
  src:url("./assets/fonts/inter/Inter-Variable.woff2") format("woff2") tech(variations),
      url("./assets/fonts/inter/Inter-Variable.woff2") format("woff2");
}
html{ -webkit-text-size-adjust:100%; }  /* y <html lang="es-CO"> */
```

- **CSP** para que ninguna plantilla de terceros cargue nada externo: `<meta http-equiv="Content-Security-Policy" content="default-src 'self'; font-src 'self'; img-src 'self' data: blob:; script-src 'self'">`. Además, en Puppeteer o Playwright hay que interceptar y abortar cualquier petición que no sea local. [CRITERIO DE OFICIO / seguridad]
- Si subsetea, incluye como mínimo `ÁÉÍÓÚÜÑáéíóúüñ¿¡«»“”‘’–—…€$%º ª ² · ` y U+00A0. [CRITERIO DE OFICIO]
- **Emoji:** en Linux headless no hay fuente de emoji y aparecen cuadros vacíos. Si hacen falta, usa Noto Color Emoji (OFL) en local. [CRITERIO DE OFICIO]

### 7.2 Esperar a las fuentes antes del frame 0

- `document.fonts.ready` resuelve cuando el documento terminó de cargar fuentes, el layout está hecho y no hacen falta más cargas. [VERIFICADO — https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/ready]
- `ready` no pide fuentes que el layout todavía no usó. Por eso hay que forzarlas con `document.fonts.load()`. Además, `check()` puede devolver `true` para una familia que no existe en el set (la resuelve con la fuente del sistema), así que hay que verificar también el `status` de cada `FontFace`. [CRITERIO DE OFICIO basado en la especificación CSS Font Loading]

```js
const FACES = ['400 60px "Inter"','600 60px "Inter"','500 160px "Cormorant"'];
const PROBE = 'ÁÉÍÓÚÑÜáéíóúñü¿¡«»“”$1.850.000 m² —…';
await Promise.all(FACES.map(f => document.fonts.load(f, PROBE)));
await document.fonts.ready;
const loaded = new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g,'')));
const missing = ['Inter','Cormorant'].filter(f => !loaded.has(f));
if (missing.length) throw new Error('FUENTES NO CARGADAS: ' + missing.join(', ')); // el render ABORTA, nunca usa la de reserva
```

### 7.3 Medir y ajustar (auto-fit)

- Mide **después** de cargar las fuentes, con `Range.getBoundingClientRect()` o con `canvas.measureText()`, y busca por bisección el tamaño de fuente entre `max` (el token) y `min` (el mínimo de §2.2 o §2.3). [CRITERIO DE OFICIO]
- **Si no cabe en el mínimo, no encojas: reescribe el texto más corto** o pásalo a 2 pantallas. HyperFrames ya trae `fitTextFontSize`: úsalo con piso. [CRITERIO DE OFICIO + nota interna del kit]

```js
function fit(el, {max, min, w, h}) {
  let lo = min, hi = max, best = null;
  while (hi - lo > 1) { const m = (lo + hi) / 2; el.style.fontSize = m + 'px';
    const r = el.getBoundingClientRect(); (r.width <= w && r.height <= h) ? (best = m, lo = m) : (hi = m); }
  if (!best) return { overflow:true };      // → el agente acorta el copy
  el.style.fontSize = best + 'px'; return { size:best };
}
```

### 7.4 Hinting, antialiasing y consistencia entre máquinas

- El render de fuentes en headless cambia entre plataformas: en Linux el kerning sale distinto. Se corrige con `--font-render-hinting=none` (o con `--disable-font-subpixel-positioning`). [VERIFICADO — https://github.com/gotenberg/gotenberg/pull/163 · https://github.com/puppeteer/puppeteer/issues/2410]
- **Antialiasing en gris, no LCD de subpíxel:** el vídeo se escala y se comprime, y el subpíxel deja halos de color. `-webkit-font-smoothing` solo actúa en macOS. En Linux, lanza Chrome con `--disable-lcd-text`. [CRITERIO DE OFICIO]
- **Renderiza siempre en la misma imagen** (Docker con la versión de Chrome fijada y las mismas fuentes). Un cambio de versión de Chrome puede mover los cortes de línea. [CRITERIO DE OFICIO]

### 7.5 Animación sin temblores

- Anima `transform` y `opacity`, no `top` ni `left`. El layout por frame redondea a píxel y hace que el texto "tiemble". [CRITERIO DE OFICIO]
- `will-change: transform` rasteriza la capa con la escala inicial. Si luego escalas el texto hacia arriba, se ve borroso. **Parte del tamaño final y escala hacia abajo, o quita `will-change` en las animaciones de escala.** [CRITERIO DE OFICIO]
- **Tracking que anima:** fija `white-space:nowrap` y un ancho, para que el texto no cambie de línea a mitad de la animación. [CRITERIO DE OFICIO]
- **Compensación del tracking:** `letter-spacing` añade espacio después de la última letra, así que el texto centrado queda desplazado. Compensa con `margin-right: calc(-1 * var(--tr))` o un `padding-left` equivalente. [CRITERIO DE OFICIO]
- **Determinismo:** la timeline de GSAP va en pausa y se hace `seek(t)` por frame. Nada de `Math.random()` sin semilla ni de animaciones CSS "vivas". [CRITERIO DE OFICIO, alineado con el kit de HyperFrames]

### 7.6 Shaping del español

- Chrome compone el texto con HarfBuzz. Si el texto llega **descompuesto (NFD: "a" + U+0301)**, algunas fuentes colocan mal la tilde. Además, SplitText por caracteres **separa la letra de su tilde** en dos `span`, y la tilde se queda flotando en la animación. **Regla:** `normalize('NFC')` antes de pintar o dividir el texto (§3). [CRITERIO DE OFICIO]
- Los signos ¿ y ¡ deben quedarse dentro de la palabra al dividirla. Usa `type:"words,chars"` para que nunca haya un corte entre "¿" y "Qué". [CRITERIO DE OFICIO + docs SplitText VERIFICADAS]

### Cómo lo aplica nuestro agente (render)

```js
// Lanzamiento (Puppeteer/Playwright)
args: ['--font-render-hinting=none','--disable-lcd-text','--force-color-profile=srgb','--hide-scrollbars'];
// Interceptación de red: aborta todo lo que no sea http://127.0.0.1:<puerto>/ o data:/blob:
```

**Checklist previo al frame 0** (si falla una sola condición, el render se aborta):
1. Familias y `FontFace` en `status: 'loaded'`.
2. Cero peticiones externas.
3. Texto normalizado a NFC.
4. Ninguna familia prohibida (§1).
5. Auto-fit sin overflow.
6. Contraste, zona segura y duración según la QA de §2.

---

## 8. Fuentes consultadas

- Apple, licencia de SF y SF Compact: https://developer.apple.com/fonts/
- Apple Design Resources License (LYL142): https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf
- Foros de Apple: https://developer.apple.com/forums/thread/727961 · https://developer.apple.com/forums/thread/127350
- Licencia de macOS (fuentes del sistema, cita reproducida): https://discussions.apple.com/thread/251569527
- Licencia de New York (espejo): https://github.com/yell0wsuit/New-York-fonts/blob/master/license.md
- Inter: https://rsms.me/inter/ · https://github.com/rsms/inter/blob/master/LICENSE.txt · https://d.rsms.me/inter-website/v3/dynmetrics/
- Geist: https://github.com/vercel/geist-font
- METADATA de Google Fonts: https://github.com/google/fonts/tree/main/ofl
- OFL FAQ: https://openfontlicense.org/ofl-faq/
- Licencias de Adobe Fonts: https://helpx.adobe.com/fonts/using/font-licensing.html
- Fontshare FFL: https://www.fontshare.com/licenses/itf-ffl
- Klim: https://klim.co.nz/licences/desktop-fonts/ · https://klim.co.nz/licences/broadcasting-fonts/
- FAQ de Pangram Pangram: https://pangrampangram.com/pages/faq
- Netflix TTSG: https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617 · https://partnerhelp.netflixstudios.com/hc/en-us/articles/217349997 · https://partnerhelp.netflixstudios.com/hc/en-us/articles/219375728
- Subtitle Guidelines de la BBC: https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/
- EBU R95: https://tech.ebu.ch/publications/r095
- WCAG 1.4.3: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- Meta Reels: https://web.facebook.com/business/ads-guide/update/video/instagram-reels · https://www.facebook.com/business/help/980593475366490/
- TikTok: https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads?lang=en · medición de terceros: https://cadenus.io/resources/blog/tiktok-safe-zone/
- Google Ads (vídeo vertical): https://support.google.com/google-ads/answer/9128498 · https://support.google.com/google-ads/answer/16041697
- RAE: https://www.rae.es/espanol-al-dia/tilde-en-las-mayusculas · https://www.rae.es/ortograf%C3%ADa/las-comillas · https://www.rae.es/ortograf%C3%ADa/los-n%C3%BAmeros-enteros-y-el-separador-de-millares · https://www.rae.es/dpd/s%C3%ADmbolo · https://www.rae.es/dpd/may%C3%BAsculas · https://x.com/RAEinforma/status/1801506017995366633
- CLDR y minimumGroupingDigits: https://github.com/formatjs/formatjs/discussions/2546
- Chrome: https://developer.chrome.com/docs/css-ui/css-text-wrap-balance · https://chromestatus.com/feature/5672891947417600 · https://issues.chromium.org/issues/353304848
- MDN, FontFaceSet.ready: https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/ready
- GSAP SplitText: https://gsap.com/docs/v3/Plugins/SplitText/ · GSAP gratis: https://webflow.com/blog/gsap-becomes-free
- Hinting en headless: https://github.com/gotenberg/gotenberg/pull/163 · https://github.com/puppeteer/puppeteer/issues/2410
- Seguridad: https://www.cvedetails.com/cve/CVE-2011-3402/ · https://chromium.googlesource.com/external/github.com/khaledhosny/ots/+/HEAD/docs/DesignDoc.md · https://developer.chrome.com/blog/memory-safety-fonts

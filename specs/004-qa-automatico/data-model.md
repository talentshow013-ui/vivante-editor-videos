# Data model — Fase 4

- **Línea de tiempo 1.3.0**:
  - `Grafico.tipo` suma `legal`;
  - `Grafico.fuente` (texto, obligatorio en cifras) y `Grafico.detras_de_persona` (bool);
  - `LineaTiempo.privacidad = {difuminar: ["<medio_sha>:tNN"], consentidas: [...]}`.
- **`<proyecto>/legal.json`**: `{confirmaciones: {item: {huella, nota, acepta_riesgo, fecha, por: "usuario"}}}`. La confirmación vale mientras `huella` coincida con la del contenido actual (medios + textos de los gráficos).
- **`<proyecto>/privacidad/<medio>.json`**: `{version, medio_id, fps_muestreo, muestras, pistas: [{id, muestras: [[t, x, y, w, h, conf]] (0–1), presencia_s, area_media, desde_s, hasta_s}], principal}`.
- **`renders/rNNNN/revisor/`**: `hoja_contactos.png`, `tiras/corte_XX.png`, `indice.json`, `INSTRUCCIONES.md` y `veredicto.json` (`{tipo, render_id, veredicto, modalidad, hallazgos: [{cuadro, severidad, regla, descripcion}], resumen, registrado}`).
- **Registro de render**: `privacidad` (pistas difuminadas y cuadros) y `detras_de_persona`. `graficos.cajas` (auditadas) y `graficos.color_texto` sirven para el contraste.
- **Informe de verificación**: `legal`, `imagen` (`destellos`, `cuadros_negros`, `cuadros_fantasma`, `tramos_cortos`, `contraste[]`).

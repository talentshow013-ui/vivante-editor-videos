"""Arranca un video nuevo de Iteria con TODO lo aprendido (kit + plantilla).
Uso: python3 nuevo_video.py "VIDEO 2" iteria-v10 VIDEO2_tema
Crea ~/EditorVideosPro/cache/<carpeta>/ con los scripts, el proyecto.json y las piezas de EJEMPLO (reescribirlas)."""
import json, shutil, sys
from pathlib import Path
K = Path(__file__).resolve().parent
drive, carpeta, imagenes = sys.argv[1], sys.argv[2], sys.argv[3]
D = Path.home() / "EditorVideosPro/cache" / carpeta
if D.exists(): sys.exit(f"ya existe {D}: no se pisa nada")
shutil.copytree(K / "plantilla", D); (D / "tmp").mkdir(exist_ok=True)
(D / "proyecto.json").write_text(json.dumps({"video_drive": drive, "mp4": carpeta.replace("-", "_") + ".mp4", "imagenes": imagenes, "inicio": 0, "quitar": [],
    "cierre": "Agentes que se sienten humanos."}, ensure_ascii=False, indent=1))
(Path(str(Path.home()) + "/EditorVideosPro/MATERIAL/2_IMAGENES_IA") / imagenes).mkdir(parents=True, exist_ok=True)
print(f"""Proyecto listo en {D}
Siguiente (ver {K / 'PLAYBOOK.md'}):
  1. uv run python {D}/estudio.py   → transcripción, palabras numeradas y hoja de cuadros
  2. editar proyecto.json: inicio (palabra tras un silencio real) y quitar (muletillas / tomas repetidas)
  3. proponer la idea + generar 5 imágenes B/N → MATERIAL/2_IMAGENES_IA/{imagenes} → uv run python {D}/imgs.py
  4. uv run python {D}/prep.py → caras.py → mates.py (tramos con texto detrás de la cabeza)
  5. reescribir piezas/ (esc.js, fr.js, ui.html, pintar.js) → python3 {D}/ensamblar.py → renderizar.py prueba …
  6. sonido.py → {D}/barrido_y_render.sh → entregar en MATERIAL/1_VIDEOS_ENTREGADOS""")

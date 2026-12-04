"""Guarda el CÓDIGO y los datos chicos de cada proyecto del caché en motion_kit/biblioteca/<proyecto>/ (27-nov: Juan pidió liberar el caché
sin perder nada de lo aprendido). Se copian piezas, scripts, configuración y análisis; NO los cuadros, siluetas, renders ni copias de video
(regenerables desde Drive/MATERIAL). Uso: python3 archivar.py [proyecto …] (sin argumentos: todos)."""
import shutil, sys
from pathlib import Path
C = Path.home() / "EditorVideosPro/cache"; D = Path(__file__).resolve().parent
EXT = {".py", ".js", ".json", ".html", ".md", ".mjs", ".sh", ".txt", ".css", ".srt", ".ass", ".csv", ".swift"}
FUERA = {"vivo", "mate", "salida", "salida_prueba", "salida_parcial", "trozos", "fuente", "broll", "cuadros", "cuadros_tmp", "hojas", "densas", "videos", "higgsfield_bruto", "node_modules", "orig", "snd", "al", "m", "oir"}
TOPE = 3 * 1024 * 1024
proys = sys.argv[1:] or sorted(p.name for p in C.iterdir() if p.is_dir() and not p.name.startswith("refs_"))
total = 0
for nom in proys:
    src = C / nom; n = 0
    for f in src.rglob("*"):
        rel = f.relative_to(src)
        if not f.is_file() or any(part in FUERA or part.startswith("salida") for part in rel.parts[:-1]): continue
        if f.suffix.lower() not in EXT or f.stat().st_size > TOPE: continue
        dst = D / nom / rel; dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, dst); n += 1; total += f.stat().st_size
    print(f"{nom}: {n} archivos")
print(f"total {total / 1e6:.1f} MB → {D}")

#!/bin/sh
# barrido (cada 0,25 s; el revisor mide cada frase apenas aparece) → si no hay errores, render completo
set -e
cd "$HOME/EditorVideosPro"
R="$(cd "$(dirname "$0")" && pwd)"
T=$(python3 -c "import os;n=len(os.listdir('$R/comp/vivo'));print(','.join(str(round(x/4,2)) for x in range(0,int(n*4/30)+6)))")
uv run python $R/renderizar.py prueba "$T" > $R/tmp/barrido.log 2>&1 || { echo "BARRIDO CON ERRORES:"; cat $R/tmp/errores.json; exit 1; }
echo "barrido limpio"
uv run python $R/renderizar.py todo 2>&1 | tail -2

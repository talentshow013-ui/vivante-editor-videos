#!/usr/bin/env bash
# Instalador del Editor de Videos Pro (paquete Vivante Medicina Estética).
# Funciona en: Windows 10/11 con WSL2 (Ubuntu) + Docker Desktop · Mac Intel con Docker Desktop · Mac con chip Apple (apple/container o Docker).
# El repo tiene que estar clonado EXACTAMENTE en ~/EditorVideosPro (las skills y herramientas lo buscan ahí).
# Uso:  cd ~/EditorVideosPro && ./instalar.sh          (en un Mac con SF Pro ya instalada:  LETRAS_SF=1 ./instalar.sh)
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"; EVP="$HOME/EditorVideosPro"
echo "== Editor de Videos Pro · instalación"
[ "$REPO" = "$EVP" ] || { echo "✗ El repo debe estar en ~/EditorVideosPro. Haz:  git clone <url-del-repo> ~/EditorVideosPro"; exit 1; }
cd "$REPO"

# 1 · lo que tiene que estar instalado antes
falta=0
pide() { command -v "$1" >/dev/null 2>&1 || { echo "✗ falta «$1»: $2"; falta=1; }; }
pide git   "Mac: xcode-select --install · Ubuntu/WSL: sudo apt install git"
pide curl  "Ubuntu/WSL: sudo apt install curl"
pide unzip "Ubuntu/WSL: sudo apt install unzip"
pide uv    "https://docs.astral.sh/uv/getting-started/installation/  (curl -LsSf https://astral.sh/uv/install.sh | sh)"
if [ -x /usr/local/bin/container ] && /usr/local/bin/container system status >/dev/null 2>&1; then MOTOR=apple/container
elif command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then MOTOR=docker
else echo "✗ falta un motor de contenedores encendido: Docker Desktop (en Windows con la integración WSL activada) o apple/container (Mac con chip Apple)"; falta=1; fi
[ "$falta" = 0 ] || { echo "Instala lo que falta y vuelve a correr ./instalar.sh"; exit 1; }
echo "✓ motor de contenedores: $MOTOR (todo el video y el audio se procesan ahí, SIN red)"

# 2 · carpetas de trabajo (no van a git)
mkdir -p "$EVP/cache" "$EVP/tmp"
[ -e "$EVP/cache/musica" ] || ln -s "$EVP/MATERIAL/5_RECURSOS/musica" "$EVP/cache/musica"   # sonido.py <música> toma la ruta dentro de cache/

# 3 · Python con las versiones EXACTAS de uv.lock
uv sync --frozen

# 4 · letras (Inter Display libre por defecto; SF Pro del sistema si LETRAS_SF=1)
chmod +x herramientas/motion_kit/letras.sh
if [ "${LETRAS_SF:-}" = "1" ]; then herramientas/motion_kit/letras.sh --sf; else herramientas/motion_kit/letras.sh; fi

# 5 · modelos (whisper, etc.) y recursos gráficos: cada archivo se verifica con su huella fijada (MODELOS.lock / RECURSOS.lock)
uv run evp modelos descargar --confirmo
uv run evp recursos descargar --confirmo

# 6 · imágenes de contenedor (la primera vez tarda: compila ffmpeg y whisper.cpp)
uv run evp entorno construir-imagenes --confirmo
uv run evp entorno verificar

# 7 · prueba rápida
uv run pytest tests/unit tests/contract -q

echo
echo "✓ Listo. Abre Claude Code en ~/EditorVideosPro y escribe:  vamos a editar un video de Vivante"

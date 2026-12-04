#!/bin/sh
# Punto de entrada de evp-sonido (ADR-0012). Solo dos órdenes: earshot … | real-sfx <script> …
set -eu
mkdir -p /salida/.earshot /salida/.real-sfx /tmp/mpl /tmp/numba
# modelos de earshot: solo lectura desde /modelos (revisiones fijadas)
[ -e /salida/.earshot/hf ] || ln -s /modelos/earshot/hf /salida/.earshot/hf
# config de real-sfx: bibliotecas montadas en /biblioteca/* (solo lectura) + uisfx CC0 del propio skill
if [ ! -f /salida/.real-sfx/config.json ]; then
  libs=""; for d in /biblioteca/*; do [ -d "$d" ] && libs="$libs{\"name\": \"$(basename "$d")\", \"path\": \"$d\"},"; done
  printf '{"libraries": [%s], "uisfx": {"path": "/opt/terceros/real-sfx/vendor/node_modules/uisfx", "default_pack": "studio"}, "skip_dir_names": [], "index_path": "/salida/.real-sfx/library_index.json"}\n' "${libs%,}" > /salida/.real-sfx/config.json
fi
orden="${1:-}"; [ $# -gt 0 ] && shift
case "$orden" in
  earshot) exec python -m earshot "$@" ;;
  real-sfx)
    s="${1:-}"; [ $# -gt 0 ] && shift
    case "$s" in ''|*[!a-z_]*) echo "script inválido: $s" >&2; exit 2 ;; esac
    [ -f "/opt/terceros/real-sfx/scripts/$s.py" ] || { echo "no existe el script $s" >&2; exit 2; }
    exec python "/opt/terceros/real-sfx/scripts/$s.py" "$@" ;;
  versiones) cat /opt/terceros/versiones.txt; ffmpeg -hide_banner -version | head -1 ;;
  *) echo "uso: sonido earshot … | sonido real-sfx <script> … | sonido versiones" >&2; exit 2 ;;
esac

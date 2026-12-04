#!/usr/bin/env bash
# Letras del motor de motion. El kit pide 10 archivos con nombres fijos (sl_bold.otf, SFMedium.otf…) + InstrumentSerif-Italic.ttf.
# SF Pro (la letra del estilo aprobado) NO viene en el paquete: su licencia es de Apple y no deja repartirla.
#   · Por defecto se usa INTER DISPLAY (SIL OFL 1.1, libre), la más parecida a SF Pro, con los mismos nombres de archivo.
#   · En un Mac que YA tenga SF Pro instalada (bajada de developer.apple.com/fonts, bajo la licencia de Apple): ./letras.sh --sf
# Seguridad: solo baja de las fuentes oficiales; la PRIMERA vez anota la huella sha256 en deps/LETRAS.lock y desde ahí rechaza
# cualquier archivo distinto. Funciona con el bash 3.2 del Mac y con el de Linux/WSL. Uso: ./letras.sh [--sf]
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$AQUI/../.." && pwd)"; DEST="$AQUI/plantilla/comp"; LOCK="$REPO/deps/LETRAS.lock"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
INTER_URL="https://github.com/rsms/inter/releases/download/v4.1/Inter-4.1.zip"
ISERIF_URL="https://github.com/google/fonts/raw/main/ofl/instrumentserif/InstrumentSerif-Italic.ttf"
huella() { if command -v sha256sum >/dev/null 2>&1; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi; }
verifica() {   # verifica <nombre> <archivo>: compara con deps/LETRAS.lock o la anota la primera vez
  local n="$1" f="$2" h; h="$(huella "$f")"
  if [ -f "$LOCK" ] && grep -q "^$n " "$LOCK"; then
    grep -q "^$n $h\$" "$LOCK" || { echo "✗ $n: la huella no coincide con deps/LETRAS.lock — NO se instala"; exit 1; }
    echo "✓ $n verificado"
  else echo "$n $h" >> "$LOCK"; echo "• $n: primera instalación, huella anotada en deps/LETRAS.lock ($h)"; fi; }
# nombre que pide el kit → archivo de Inter Display → archivo de SF Pro (del sistema)
MAPA="SFBold.otf InterDisplay-Bold.otf SF-Pro-Display-Bold.otf
SFMedium.otf InterDisplay-Medium.otf SF-Pro-Display-Medium.otf
sl_bold.otf InterDisplay-Bold.otf SF-Pro-Display-Bold.otf
sl_medium.otf InterDisplay-Medium.otf SF-Pro-Display-Medium.otf
sl_regular.otf InterDisplay-Regular.otf SF-Pro-Display-Regular.otf
sl_semibold_italic.otf InterDisplay-SemiBoldItalic.otf SF-Pro-Display-SemiboldItalic.otf
sl_heavy_italic.otf InterDisplay-BlackItalic.otf SF-Pro-Display-HeavyItalic.otf
sl_light_italic.otf InterDisplay-LightItalic.otf SF-Pro-Display-LightItalic.otf
sl_thin_italic.otf InterDisplay-ThinItalic.otf SF-Pro-Display-ThinItalic.otf
sl_ultralight_italic.otf InterDisplay-ExtraLightItalic.otf SF-Pro-Display-UltralightItalic.otf"
mkdir -p "$DEST"
# ---- la serif de la palabra-promesa (OFL)
curl -fsSL --retry 3 -o "$TMP/iserif.ttf" "$ISERIF_URL"
verifica "InstrumentSerif-Italic.ttf" "$TMP/iserif.ttf"; cp "$TMP/iserif.ttf" "$DEST/InstrumentSerif-Italic.ttf"
# ---- la sans
if [ "${1:-}" = "--sf" ]; then
  echo "$MAPA" | while read -r dst inter sf; do src="/Library/Fonts/$sf"
    [ -f "$src" ] || { echo "✗ no está $src: instala SF Pro desde developer.apple.com/fonts o usa ./letras.sh (Inter)"; exit 1; }
    cp "$src" "$DEST/$dst"; done
  echo "✓ SF Pro del sistema copiada (licencia de Apple: úsala solo en este Mac)"
else
  curl -fsSL --retry 3 -o "$TMP/inter.zip" "$INTER_URL"
  verifica "Inter-4.1.zip" "$TMP/inter.zip"
  (cd "$TMP" && unzip -q inter.zip)
  echo "$MAPA" | while read -r dst inter sf; do src="$(find "$TMP" -name "$inter" | head -1)"
    [ -n "$src" ] || { echo "✗ no encontré $inter en el zip de Inter"; exit 1; }
    cp "$src" "$DEST/$dst"; done
  lic="$(find "$TMP" -iname "LICENSE*" | head -1)"; [ -n "$lic" ] && cp "$lic" "$DEST/Inter-LICENSE.txt"
  echo "✓ Inter Display instalada con los nombres que pide el kit (SIL OFL 1.1)"
fi
echo "Letras listas en $DEST"

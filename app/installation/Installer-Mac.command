#!/bin/bash
# Creates a desktop shortcut for the inventory app on a Mac.
cd "$(dirname "$0")"
echo ""
echo "  1 = Français    2 = English    3 = Español"
read -r -p "  Langue / Language / Idioma [1] : " C
case "$C" in 2) L=en;; 3) L=es;; *) L=fr;; esac
case "$L" in
  en) NAME="Gardo"; ASK="App address (e.g. https://my-inventory.netlify.app): "; BAD="Invalid address: it must start with https://"; DONE="Shortcut created on the desktop:"; FIRST="The first time it opens, a short tour guides you."; VID="Opening the intro video…";;
  es) NAME="Gardo"; ASK="Dirección de la aplicación (ej. https://mi-inventario.netlify.app): "; BAD="Dirección no válida: debe empezar por https://"; DONE="Acceso directo creado en el escritorio:"; FIRST="La primera vez que se abre, una breve presentación le guía."; VID="Se abre el video de presentación…";;
  *)  NAME="Gardo"; ASK="Adresse de l'application (ex. https://mon-inventaire.netlify.app) : "; BAD="Adresse invalide : elle doit commencer par https://"; DONE="Raccourci créé sur le bureau :"; FIRST="À la première ouverture, une courte présentation vous guide."; VID="La vidéo de présentation s'ouvre…";;
esac
VIDF="gardo-$L.mp4"; VSHOWN=0
for V in "videos/$VIDF" "../videos/$VIDF"; do
  if [ $VSHOWN = 0 ] && [ -f "$V" ]; then open "$V" && VSHOWN=1 && echo "" && echo "  $VID"; fi
done
URL="__ADRESSE__"
if [[ "$URL" == *__ADRESSE__* ]] && [ -f adresse.txt ]; then URL="$(head -n1 adresse.txt | tr -d '\r\n ')"; fi
if [[ "$URL" != https://* ]] || [[ "$URL" == *mon-inventaire.netlify.app* ]]; then read -r -p "  $ASK" URL; fi
if [[ "$URL" != https://* ]]; then echo "$BAD"; exit 1; fi
URL="${URL%%\?*}"; URL="${URL%/}/"
START="${URL}?lang=$L&vu=1"
if [ $VSHOWN = 0 ]; then open "${URL}videos/$VIDF" && VSHOWN=1 && echo "" && echo "  $VID"; fi
APP="$HOME/Desktop/$NAME.app"
if [ -d "$APP" ]; then rm -r "$APP"; fi
if [ -d "/Applications/Google Chrome.app" ]; then
  osacompile -o "$APP" -e "do shell script \"open -na 'Google Chrome' --args '--app=$START'\""
else
  osacompile -o "$APP" -e "open location \"$START\""
fi
TMP="$(mktemp -d)"
curl -fsSL "${URL}icons/icon-512.png" -o "$TMP/i.png" 2>/dev/null || cp icon-512.png "$TMP/i.png" 2>/dev/null
if [ -f "$TMP/i.png" ]; then
  mkdir "$TMP/i.iconset"
  for s in 16 32 128 256 512; do
    sips -z $s $s "$TMP/i.png" --out "$TMP/i.iconset/icon_${s}x${s}.png" >/dev/null
    d=$((s*2)); sips -z $d $d "$TMP/i.png" --out "$TMP/i.iconset/icon_${s}x${s}@2x.png" >/dev/null
  done
  iconutil -c icns "$TMP/i.iconset" -o "$APP/Contents/Resources/applet.icns" && touch "$APP"
fi
echo ""
echo "$DONE $NAME"
echo "$URL"
echo "$FIRST"

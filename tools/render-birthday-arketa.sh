#!/bin/sh
# Renders tools/birthday-arketa.html, the Arketa image for the "Happy Birthday Guest Pass",
# with headless Chrome at 2x (1560x876) so it stays sharp, plus a 780x438 copy.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
mkdir -p img/arketa
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
  --window-size=780,438 --virtual-time-budget=6000 \
  --screenshot="$OUT/shot.png" "file://$PWD/tools/birthday-arketa.html" >/dev/null 2>&1
sips -s format jpeg -s formatOptions 88 "$OUT/shot.png" --out img/arketa/happy-birthday-free-class.jpg >/dev/null
sips -z 438 780 -s format jpeg -s formatOptions 88 "$OUT/shot.png" --out img/arketa/happy-birthday-free-class-780x438.jpg >/dev/null
rm -rf "$OUT"
echo "Wrote img/arketa/happy-birthday-free-class.jpg (1560x876) and img/arketa/happy-birthday-free-class-780x438.jpg"

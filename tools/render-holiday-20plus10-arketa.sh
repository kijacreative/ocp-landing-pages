#!/bin/sh
# Renders tools/holiday-20plus10-arketa.html, the Arketa image for the holiday 20 + 10 bundle,
# with headless Chrome at 2x (1560x876) so it stays sharp, plus a 780x438 copy.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
mkdir -p img/arketa
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 \
  --window-size=780,438 --virtual-time-budget=6000 \
  --screenshot="$OUT/shot.png" "file://$PWD/tools/holiday-20plus10-arketa.html" >/dev/null 2>&1
sips -s format jpeg -s formatOptions 90 "$OUT/shot.png" --out img/arketa/holiday-20-plus-10-bundle.jpg >/dev/null
sips -z 438 780 -s format jpeg -s formatOptions 88 "$OUT/shot.png" --out img/arketa/holiday-20-plus-10-bundle-780x438.jpg >/dev/null
rm -rf "$OUT"
echo "Wrote img/arketa/holiday-20-plus-10-bundle.jpg (1560x876) and img/arketa/holiday-20-plus-10-bundle-780x438.jpg"

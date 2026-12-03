#!/bin/sh
# Renders tools/freeclass-image.html with headless Chrome at three sizes:
#   freeclass/img/free-class-1200x1200.jpg  square, for social and the landing page
#   freeclass/img/og.jpg                    1200x630 link preview
#   emails/img/free-class-1200x600.jpg      email banner (emails load images from /emails/img)
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
render() { # width height destination
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --window-size="$1,$2" --virtual-time-budget=6000 \
    --screenshot="$OUT/shot.png" "file://$PWD/tools/freeclass-image.html" >/dev/null 2>&1
  sips -s format jpeg -s formatOptions 86 "$OUT/shot.png" --out "$3" >/dev/null
  echo "Wrote $3"
}
render 1200 1200 freeclass/img/free-class-1200x1200.jpg
render 1200 630 freeclass/img/og.jpg
render 1200 600 emails/img/free-class-1200x600.jpg
rm -rf "$OUT"

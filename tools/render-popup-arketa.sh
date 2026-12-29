#!/bin/sh
# Renders tools/popup-arketa.html to popups/arketa/{studio,spotlight,general}-1200x540.jpg with headless Chrome.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
for v in studio spotlight general; do
  (
    "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 --user-data-dir="$OUT/$v" \
      --window-size=1200,540 --virtual-time-budget=5000 --screenshot="$OUT/$v.png" \
      "file://$PWD/tools/popup-arketa.html#$v" >/dev/null 2>&1
    sips -s format jpeg -s formatOptions 90 "$OUT/$v.png" --out "popups/arketa/$v-1200x540.jpg" >/dev/null
  ) &
done
wait
rm -rf "$OUT"

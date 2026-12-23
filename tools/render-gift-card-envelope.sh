#!/bin/sh
# Renders tools/gift-card-envelope.html to emails/img/gift-card-envelope-{pink,gold}.jpg (1200x800, shown at 600x400).
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
for bg in pink gold; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 \
    --window-size=600,400 --virtual-time-budget=6000 \
    --screenshot="$OUT/$bg.png" "file://$PWD/tools/gift-card-envelope.html?bg=$bg" >/dev/null 2>&1
  sips -s format jpeg -s formatOptions 92 "$OUT/$bg.png" --out "emails/img/gift-card-envelope-$bg.jpg" >/dev/null
done
rm -rf "$OUT"
ls -l emails/img/gift-card-envelope-*.jpg

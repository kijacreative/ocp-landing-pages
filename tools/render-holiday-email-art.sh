#!/bin/sh
# Renders tools/holiday-email-art.html into the two launch email graphics (1040x600, shown at 520x300).
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
for art in gift pack; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=2 \
    --window-size=520,300 --virtual-time-budget=6000 \
    --screenshot="$OUT/$art.png" "file://$PWD/tools/holiday-email-art.html?art=$art" >/dev/null 2>&1
done
sips -s format jpeg -s formatOptions 86 "$OUT/gift.png" --out emails/img/holiday-gift-card-mock.jpg >/dev/null
sips -s format jpeg -s formatOptions 86 "$OUT/pack.png" --out emails/img/holiday-20-plus-10-graphic.jpg >/dev/null
rm -rf "$OUT"
echo "Wrote emails/img/holiday-gift-card-mock.jpg and emails/img/holiday-20-plus-10-graphic.jpg"

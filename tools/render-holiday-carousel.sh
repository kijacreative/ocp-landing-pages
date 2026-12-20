#!/bin/sh
# Renders tools/holiday-carousel.html into five 1080x1350 Instagram carousel slides in holiday/social/carousel/.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="$(mktemp -d)"
mkdir -p holiday/social/carousel
for s in 1 2 3 4 5; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files \
    --window-size=1080,1350 --virtual-time-budget=6000 \
    --screenshot="$OUT/$s.png" "file://$PWD/tools/holiday-carousel.html?s=$s" >/dev/null 2>&1
done
sips -s format jpeg -s formatOptions 90 "$OUT/1.png" --out holiday/social/carousel/01-cover.jpg >/dev/null
sips -s format jpeg -s formatOptions 90 "$OUT/2.png" --out holiday/social/carousel/02-gift-card.jpg >/dev/null
sips -s format jpeg -s formatOptions 90 "$OUT/3.png" --out holiday/social/carousel/03-20-plus-10.jpg >/dev/null
sips -s format jpeg -s formatOptions 90 "$OUT/4.png" --out holiday/social/carousel/04-how-it-works.jpg >/dev/null
sips -s format jpeg -s formatOptions 90 "$OUT/5.png" --out holiday/social/carousel/05-ends-dec-24.jpg >/dev/null
rm -rf "$OUT"
echo "Wrote 5 slides to holiday/social/carousel/"

#!/bin/sh
# Renders the rate lock countdown frames to emails/img/countdown/rl-NN.png (1200x440, shown at 600x220).
# rlg-NN are the gold versions for the intro offer emails. rl-00 is "ended", rl-01 is the last day, rl-02..rl-31 are days left. api/countdown picks one per request.
set -e
cd "$(dirname "$0")/.."
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for n in $(seq 0 31); do
  for style in "rl:" "rlg:g"; do
    f=$(printf "emails/img/countdown/%s-%02d.png" "${style%%:*}" "$n")
    "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=600,220 \
      --virtual-time-budget=4000 --screenshot="$PWD/$f" "file://$PWD/tools/ratelock-countdown.html#$n${style#*:}" 2>/dev/null
  done
done
echo "Rendered $(ls emails/img/countdown | wc -l | tr -d ' ') frames"

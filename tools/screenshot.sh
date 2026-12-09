#!/usr/bin/env bash
# Render the landing page to PNGs for visual review.
# Usage: bash tools/screenshot.sh [output-dir]   (default: shots)
#
# Notes:
# - headless Chrome clamps its viewport to >=500px wide, so true-mobile
#   captures go through an iframe wrapper sized 390px.
# - each Chrome launch gets a fresh --user-data-dir and up to 3 attempts;
#   headless Chrome on macOS aborts occasionally (SIGABRT) under load.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/shots}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"   # absolute: the file:// URLs below require it
URL="file://$ROOT/index.html"

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
if [ ! -x "$CHROME" ]; then
  CHROME="$(command -v google-chrome || command -v chromium || command -v chromium-browser || true)"
fi
[ -n "${CHROME:-}" ] && [ -x "$CHROME" ] || { echo "no Chrome/Chromium found" >&2; exit 1; }

shoot() { # <window-size> <png-path> <url>
  local win="$1" png="$2" url="$3" profile attempt=1
  while :; do
    profile="$(mktemp -d)"
    if "$CHROME" --headless=new --disable-gpu --hide-scrollbars \
        --user-data-dir="$profile" --virtual-time-budget=9000 \
        --window-size="$win" --screenshot="$png" "$url" >/dev/null 2>&1; then
      rm -rf "$profile"
      return 0
    fi
    rm -rf "$profile"
    attempt=$((attempt + 1))
    if [ "$attempt" -gt 3 ]; then
      echo "chrome failed after 3 attempts: $png" >&2
      return 1
    fi
    sleep 2
  done
}

shoot "1440,900"   "$OUT/desktop-hero.png" "$URL"
shoot "1440,5900"  "$OUT/desktop-full.png" "$URL"

cat > "$OUT/.mobile-wrap.html" <<EOF
<!DOCTYPE html><html><head><style>html,body{margin:0}
iframe{display:block;width:390px;height:3400px;border:0}</style></head>
<body><iframe src="$URL"></iframe></body></html>
EOF

shoot "400,3400" "$OUT/mobile-390.png" "file://$OUT/.mobile-wrap.html"

rm -f "$OUT/.mobile-wrap.html"
echo "wrote $OUT/{desktop-hero,desktop-full,mobile-390}.png"
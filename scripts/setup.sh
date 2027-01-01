#!/bin/sh
set -eu
D="${CHALK_HOME:-$HOME/.cache/xiangyang-chalk-lab}"
mkdir -p "$D"
for x in python3 node npm ffmpeg ffprobe; do command -v "$x" >/dev/null || { echo "Missing: $x"; exit 1; }; done
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install -q --disable-pip-version-check edge-tts==7.4.3
npm install --prefix "$D" --ignore-scripts --no-audit --no-fund playwright@1.58.2
if [ ! -d "/Applications/Google Chrome.app" ] && [ -z "${CHALK_CHROME:-}" ]; then "$D/node_modules/.bin/playwright" install chromium; fi

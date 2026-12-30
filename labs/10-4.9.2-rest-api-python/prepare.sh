#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
STUDENT=/home/devasc

bash "$REPO/tools/shots/setup.sh"
python3 -c "import requests" || apt-get install -y -qq python3-requests >/dev/null
install -m 0600 /dev/null "$STUDENT/.graphhopper"
printf 'export GRAPHHOPPER_KEY=%q\n' "$(printf %s "$GRAPHHOPPER_KEY" | tr -d '[:space:]')" > "$STUDENT/.graphhopper"
echo 'source ~/.graphhopper' >> "$STUDENT/.bashrc"
chown -R devasc:devasc "$STUDENT"

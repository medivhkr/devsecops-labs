#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"

bash "$REPO/tools/shots/setup.sh"
sudo -u devasc env HOME=/home/devasc pip3 install -q --break-system-packages pyang

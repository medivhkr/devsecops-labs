#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"

install -o devasc -g devasc -m 0644 "$HERE/src/restconf.postman_collection.json" /home/devasc/
python3 "$HERE/src/restconf_off.py"

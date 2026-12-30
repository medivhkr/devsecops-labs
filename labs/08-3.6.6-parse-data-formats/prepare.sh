#!/usr/bin/env bash
set -euo pipefail
LAB_DIR="$(cd "$(dirname "$0")" && pwd)"
SRC="$LAB_DIR/src/parsing"
D=/home/devasc/labs/devnet-src/parsing

mkdir -p "$D"
for f in myfile.xml myfile.json myfile.yaml parsexml.py parsejson.py parseyaml.py; do
  install -m 0644 "$SRC/$f" "$D/$f"
done
chown -R devasc:devasc /home/devasc/labs

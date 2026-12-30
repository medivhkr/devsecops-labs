#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive

if ! dpkg -s python3-venv >/dev/null 2>&1; then
  apt-get install -y -qq python3-venv >/dev/null
fi

D=/home/devasc/labs/devnet-src/python
mkdir -p "$D"
rm -rf "$D/devfun" "$D/devnew" "$D/requirements.txt" /home/devasc/.cache/pip
chown -R devasc:devasc /home/devasc/labs

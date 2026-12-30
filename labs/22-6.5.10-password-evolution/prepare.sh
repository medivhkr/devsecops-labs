#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
DIR=/home/devasc/labs/devnet-src/security

apt-get install -y -qq sqlite3 sqlitebrowser python3-openssl >/dev/null
bash "$REPO/tools/shots/setup.sh"
sudo -u devasc mkdir -p "$DIR"
sudo -u devasc touch "$DIR/password-evolution.py"

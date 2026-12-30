#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"

install -d -o devasc -g devasc -m 0755 /home/devasc/lab-env
install -o devasc -g devasc -m 0755 "$REPO/lab-env/setup-labvm.sh" /home/devasc/lab-env/setup-labvm.sh

mkdir -p /home/devasc/labs/devnet-src
chown -R devasc:devasc /home/devasc/labs

grep -qw labvm /etc/hosts || echo "127.0.1.1 labvm" >> /etc/hosts || true

grep -qs '^Set disable_coredump false' /etc/sudo.conf || echo 'Set disable_coredump false' >> /etc/sudo.conf

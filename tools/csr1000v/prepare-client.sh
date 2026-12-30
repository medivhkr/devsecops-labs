#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
USER_DIR=/home/devasc/.local/share/code-server/User

bash "$REPO/lab-env/setup-labvm.sh" --vm
apt-get install -y -qq iputils-ping libxml2-utils nodejs npm >/dev/null
npm install -g --silent newman
curl -fsSL https://code-server.dev/install.sh | sh >/dev/null
sudo -u devasc -H pip3 install -q --break-system-packages ncclient requests

install -m 0755 "$REPO/tools/csr1000v/shot" /usr/local/bin/shot
install -d -o devasc -g devasc /var/lib/shots
install -d -o devasc -g devasc /home/devasc/labs /home/devasc/labs/devnet-src
sudo -u devasc mkdir -p "$USER_DIR"
install -o devasc -g devasc -m 0644 "$REPO/tools/shots/settings.json" "$USER_DIR/settings.json"
cd /home/devasc
sudo -u devasc -H env -u XDG_CONFIG_HOME setsid -f code-server --auth none --bind-addr 0.0.0.0:18080 \
  --disable-telemetry --disable-update-check --disable-workspace-trust \
  --disable-getting-started-override >/tmp/code-server.log 2>&1

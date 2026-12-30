#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
HERE="$(cd "$(dirname "$0")" && pwd)"
USER_DIR=/home/devasc/.local/share/code-server/User

apt-get install -y -qq xvfb xdotool imagemagick fonts-dejavu fonts-liberation >/dev/null
curl -fsSL https://code-server.dev/install.sh | sh >/dev/null
pip3 install -q --break-system-packages playwright

install -d -m 0777 /var/lib/shots
install -d /etc/opt/chrome/policies/managed
printf '{"PasswordManagerEnabled": false, "LoopbackNetworkBlockedForUrls": ["https://github.com"]}\n' > /etc/opt/chrome/policies/managed/shots.json
install -m 0755 "$HERE/shot.py" /usr/local/bin/shot
install -m 0644 "$HERE/shot.py" /usr/lib/python3/dist-packages/shot.py
sudo -u devasc mkdir -p "$USER_DIR"
install -o devasc -g devasc -m 0644 "$HERE/settings.json" "$USER_DIR/settings.json"

setsid -f Xvfb :99 -screen 0 1920x1200x24 >/dev/null 2>&1
cd /home/devasc
sudo -u devasc -H env -u XDG_CONFIG_HOME setsid -f code-server --auth none --bind-addr 127.0.0.1:18080 \
  --disable-telemetry --disable-update-check --disable-workspace-trust \
  --disable-getting-started-override >/tmp/code-server.log 2>&1
for _ in $(seq 1 30); do
  curl -fs http://127.0.0.1:18080/healthz >/dev/null && break
  sleep 1
done
curl -fs http://127.0.0.1:18080/healthz || { cat /tmp/code-server.log; exit 1; }
shot web about:blank warmup --wait 5
rm -f /var/lib/shots/warmup.png

#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
SETTINGS=/home/devasc/.local/share/code-server/User/settings.json

fallocate -l 2G /swapfile
chmod 600 /swapfile
mkswap /swapfile >/dev/null
swapon /swapfile
sysctl -q -w fs.inotify.max_user_watches=524288
apt-get install -y -qq docker.io >/dev/null
docker run -d --name devasc --hostname labvm --network host -v /home/devasc/labs:/home/devasc/labs \
  -v "$REPO:$REPO" -v /var/lib/shots:/var/lib/shots -v /usr/local/bin/shot:/usr/local/bin/shot \
  ubuntu:20.04 sleep infinity
docker exec devasc useradd -u "$(id -u devasc)" -s /bin/bash devasc
docker exec devasc sh -c 'cp -r /etc/skel/. /home/devasc && chown -R devasc:devasc /home/devasc'
docker exec devasc bash "$REPO/lab-env/setup-labvm.sh"

cat > /usr/local/bin/labvm-shell <<'SHELL'
#!/bin/sh
exec sudo docker exec -it -e TERM -u devasc -w "$PWD" devasc bash
SHELL
chmod 0755 /usr/local/bin/labvm-shell
jq '. + {"terminal.integrated.profiles.linux": {"labvm": {"path": "/usr/local/bin/labvm-shell"}},
  "terminal.integrated.defaultProfile.linux": "labvm"}' "$REPO/tools/shots/settings.json" > "$SETTINGS"

#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
LAB="$(cd "$(dirname "$0")" && pwd)"
APP=/home/devasc/labs/devnet-src/jenkins/sample-app

bash "$REPO/tools/shots/setup.sh"
install -m 0755 "$LAB/src/jenkins_ui.py" /usr/local/bin/jenkins-ui
usermod -aG docker devasc
mkdir -p /etc/docker
printf '{"features": {"containerd-snapshotter": false}}\n' > /etc/docker/daemon.json
systemctl restart docker
docker image prune -af >/dev/null

mkdir -p "$APP/templates" "$APP/static"
install -m 0644 "$LAB/src/index.html" "$APP/templates/"
printf 'body {background: lightsteelblue;}\n' > "$APP/static/style.css"
install -m 0644 "$LAB/src/sample_app.py" "$LAB/src/sample-app.sh" "$APP/"

install -d -m 0700 /home/devasc/.ssh
printf '%s\n' "$SAMPLE_APP_KEY" > /home/devasc/.ssh/id_ed25519
chmod 0600 /home/devasc/.ssh/id_ed25519
ssh-keyscan -t ed25519 github.com > /home/devasc/.ssh/known_hosts 2>/dev/null
install -m 0600 /dev/null /run/github-token
printf '%s' "$READ_TOKEN" > /run/github-token
chown devasc /run/github-token
chown -R devasc:devasc /home/devasc
cd /home/devasc
if sudo -u devasc -H git ls-remote --exit-code git@github.com:medivhkr/sample-app.git refs/heads/master; then
  sudo -u devasc -H git init -q /tmp/reset
  sudo -u devasc -H git -C /tmp/reset push -q --delete git@github.com:medivhkr/sample-app.git master
fi

#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
APP=/home/devasc/labs/devnet-src/sample-app

bash "$REPO/tools/shots/setup.sh"
usermod -aG docker devasc
mkdir -p /etc/docker
printf '{"features": {"containerd-snapshotter": false}}\n' > /etc/docker/daemon.json
systemctl restart docker
docker image prune -af >/dev/null

mkdir -p "$APP/templates" "$APP/static"
printf '<html>\n<head>\n    <title>Sample app</title>\n    <link rel="stylesheet" href="/static/style.css" />\n</head>\n<body>\n    <h1>You are calling me from {{request.remote_addr}}</h1>\n</body>\n</html>\n' > "$APP/templates/index.html"
printf 'body {background: lightsteelblue;}\n' > "$APP/static/style.css"
touch "$APP/sample_app.py" "$APP/sample-app.sh"
chown -R devasc:devasc /home/devasc/labs

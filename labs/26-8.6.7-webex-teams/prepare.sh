#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
LAB="$(cd "$(dirname "$0")" && pwd)"
STUDENT=/home/devasc
APP=$STUDENT/labs/devnet-src/webex-teams

TOKEN="$(printf %s "$WEBEX_TOKEN" | tr -d '[:space:]')"
TOKEN="${TOKEN#Bearer}"
PERSON="$(printf %s "$WEBEX_PERSON" | tr -d '[:space:]' | tr '[:upper:]' '[:lower:]')"
EMAIL="$(curl -fsS -H "Authorization: Bearer $TOKEN" https://webexapis.com/v1/people/me | jq -r '.emails[0]')" \
  || { echo "WEBEX_TOKEN не принят"; exit 1; }
[ "$PERSON" != "$EMAIL" ] || { echo "WEBEX_PERSON совпадает с владельцем токена"; exit 1; }

bash "$REPO/tools/shots/setup.sh"
mkdir -p "$APP" "$STUDENT/.local/bin"
touch "$APP"/{authentication,create-markdown-message,create-membership,create-rooms,get-room-details,list-memberships,list-people,list-rooms}.py
install -m 0755 "$LAB/src/python3" "$STUDENT/.local/bin/python3"
install -m 0644 "$LAB/src/mask.py" "$STUDENT/.local/mask.py"
install -m 0600 /dev/null "$STUDENT/.webex"
printf 'export WEBEX_TOKEN=%q WEBEX_EMAIL=%q WEBEX_PERSON=%q\n' "$TOKEN" "$EMAIL" "$PERSON" > "$STUDENT/.webex"
echo 'source ~/.webex' >> "$STUDENT/.bashrc"
chown -R devasc:devasc "$STUDENT"

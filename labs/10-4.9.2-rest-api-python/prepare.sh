#!/usr/bin/env bash
set -euo pipefail

need=""
python3 -c "import requests" 2>/dev/null || need="$need python3-requests"
command -v curl >/dev/null 2>&1 || need="$need curl"
command -v jq >/dev/null 2>&1 || need="$need jq"
if [ -n "$need" ]; then
  export DEBIAN_FRONTEND=noninteractive
  apt-get update -qq
  apt-get install -y -qq $need >/dev/null
fi
python3 -c "import requests; print('requests', requests.__version__)"

mkdir -p /home/devasc/labs/devnet-src/mapquest
chown -R devasc:devasc /home/devasc/labs

ENV_FILE=/home/devasc/.mapquest_env
KEY="$(printf '%s' "${MAPQUEST_KEY:-}" | tr -d '[:space:]')"
case "$KEY" in
  "")
    echo "ВНИМАНИЕ: MAPQUEST_KEY не задан (секрет репозитория), запросы к MapQuest API завершатся ошибкой" >&2
    ;;
  *\'*)
    echo "ВНИМАНИЕ: MAPQUEST_KEY содержит одинарную кавычку (это не ключ MapQuest), файл не записан" >&2
    ;;
  *)
    ( umask 077 && printf "export MAPQUEST_KEY='%s'\n" "$KEY" > "$ENV_FILE" )
    chown devasc:devasc "$ENV_FILE"
    chmod 600 "$ENV_FILE"
    echo "MAPQUEST_KEY записан в $ENV_FILE (владелец devasc, права 600)"
    ;;
esac
unset KEY

curl -s -o /dev/null --max-time 20 -w 'www.mapquestapi.com: HTTP %{http_code}\n' \
  https://www.mapquestapi.com/directions/v2/route || echo "ВНИМАНИЕ: www.mapquestapi.com недоступен" >&2

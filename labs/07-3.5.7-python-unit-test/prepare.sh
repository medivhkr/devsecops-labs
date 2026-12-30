#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
D=/home/devasc/labs/devnet-src/unittest

mkdir -p "$D"
install -m 0644 "$HERE/src/test_data.py" "$D/test_data.py"
printf '# Fill the Python code in this file\n' > "$D/recursive_json_search.py"
printf '# Fill the Python code in this file\n' > "$D/test_json_search.py"
chmod 0644 "$D/recursive_json_search.py" "$D/test_json_search.py"
rm -rf "$D/__pycache__"
chown -R devasc:devasc /home/devasc/labs

python3 --version
ls -l "$D"

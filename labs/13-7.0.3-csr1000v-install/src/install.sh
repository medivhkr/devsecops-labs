#!/usr/bin/env bash
set -euo pipefail
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
OUT="$(realpath -m "$2")"
export PATH="/c/Program Files/qemu:$PATH"
cd "$1"
mkdir -p "$OUT/steps"

step() {
  { printf '$ %s\n' "$2"; bash -c "$2" 2>&1; } | tee "$OUT/steps/$1.txt"
}

step 01_files 'ls -gG csr1000v-universalk9.17.03.08a.iso "VirtualBox ETW-CSR1000v.ova"'
step 02_sha256 'sha256sum csr1000v-universalk9.17.03.08a.iso'
step 03_unpack 'tar -xvf "VirtualBox ETW-CSR1000v.ova"'
step 04_settings "grep -oE '<(vssd:VirtualSystemType|rasd:ElementName)>[^<]+' ETW-CSR1000v.ovf"
step 05_config '/c/Windows/System32/tar.exe -xOf ETW-CSR1000v-disk002.iso IOSXE_CONFIG.TXT'
step 06_disk 'qemu-img create -f qcow2 csr.qcow2 8G'
cat "$OUT"/steps/*.txt > "$OUT/transcript.txt"

python "$REPO/labs/13-7.0.3-csr1000v-install/src/screens.py" "$OUT/screens" 900 &
bash "$REPO/tools/csr1000v/router.sh" .

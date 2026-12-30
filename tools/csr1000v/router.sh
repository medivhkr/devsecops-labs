#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "$1"
exec python "$HERE/launch.py" "C:/Program Files/qemu/qemu-system-x86_64.exe" -name csr1kv -machine pc \
  -accel tcg,thread=multi,tb-size=512 -cpu max -smp 4 -m 4096 -display none -boot order=cd \
  -drive file=csr.qcow2,if=virtio,cache=unsafe \
  -drive file=csr1000v-universalk9.17.03.08a.iso,if=ide,index=1,media=cdrom,readonly=on \
  -drive file=ETW-CSR1000v-disk002.iso,if=ide,index=2,media=cdrom,readonly=on \
  -netdev user,id=lan,net=192.168.56.0/24,host=192.168.56.1,dhcpstart=192.168.56.101,restrict=on,hostfwd=tcp:127.0.0.1:5443-192.168.56.101:443 \
  -netdev socket,id=link,listen=127.0.0.1:6100 \
  -netdev hubport,id=p0,hubid=0,netdev=lan -netdev hubport,id=p1,hubid=0,netdev=link \
  -netdev hubport,id=p2,hubid=0 -device virtio-net-pci,netdev=p2,mac=08:00:27:73:d6:a2 \
  -monitor tcp:127.0.0.1:5001,server=on,wait=off

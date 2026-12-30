#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
bash "$HERE/../../tools/sdn_controller/stand.sh"

ip netns add PT-Controller
ip link add Gi0 netns PT-Controller type veth peer name Gi1-0-2 netns SWL1
ip -n SWL1 link set Gi1-0-2 alias GigabitEthernet1/0/2 master vlan1 up
ip -n PT-Controller link set Gi0 alias GigabitEthernet0 up
ip -n PT-Controller address add 192.168.101.254/24 dev Gi0
ip -n PT-Controller route add default via 192.168.101.1
systemctl start pt-controller pt-controller-access
ip netns exec Admin curl -s -o /dev/null --retry 30 --retry-delay 1 --retry-all-errors http://192.168.101.254/setup
sdn-gui setup login credentials discovery
rm -f /var/lib/shots/*.png

curl -fsSL https://dl.pstmn.io/download/latest/linux_64 | tar xz -C /opt
install -m 0755 "$HERE/src/postman.py" /opt/labnet/postman.py

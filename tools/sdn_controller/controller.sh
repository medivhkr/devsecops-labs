#!/bin/sh
sysctl -qw net.ipv6.conf.all.disable_ipv6=1 net.ipv6.conf.default.disable_ipv6=1
ip link set lo up
cat > /etc/labnet/PT-Controller.lldpd <<'CONF'
configure system hostname "NetworkController"
configure system description "Network Controller"
configure lldp tx-interval 5
configure lldp tx-hold 36
CONF
lldpd -u /run/labnet/PT-Controller.lldp -p /run/labnet/PT-Controller.pid \
  -O /etc/labnet/PT-Controller.lldpd -m '*' -H 0
exec /opt/labnet/venv/bin/python /opt/labnet/controller.py 192.168.101.254 80

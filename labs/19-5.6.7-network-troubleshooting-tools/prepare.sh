#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
REPO="$(cd "$(dirname "$0")/../.." && pwd)"

apt-get install -y -qq inetutils-traceroute net-tools dnsutils xterm >/dev/null
bash "$REPO/tools/shots/setup.sh"

link() {
  ip link add "$2" netns "$1" type veth peer name "$4" netns "$3"
  ip -n "$1" addr add "$5" dev "$2"
  ip -n "$3" addr add "$6" dev "$4"
  ip -n "$1" link set "$2" up
  ip -n "$3" link set "$4" up
}

for ns in R1 R2 R3 WEB; do
  ip netns add "$ns"
  ip -n "$ns" link set lo up
  ip netns exec "$ns" sysctl -qw net.ipv4.ip_forward=1 net.ipv4.icmp_ratelimit=0
done

ip link add lab0 type veth peer name eth0 netns R1
ip addr add 10.10.1.2/24 dev lab0
ip link set lab0 up
ip -n R1 addr add 10.10.1.1/24 dev eth0
ip -n R1 link set eth0 up
link R1 eth1 R2 eth0 10.10.2.1/24 10.10.2.2/24
link R2 eth1 R3 eth0 10.10.3.1/24 10.10.3.2/24
link R3 eth1 WEB eth0 10.10.4.1/24 10.10.4.10/24

ip route add 10.10.0.0/16 via 10.10.1.1
ip -n R1 route add default via 10.10.2.2
ip -n R2 route add 10.10.1.0/24 via 10.10.2.1
ip -n R2 route add default via 10.10.3.2
ip -n R3 route add default via 10.10.3.1
ip -n WEB route add default via 10.10.4.1

printf '10.10.1.1 r1.lab\n10.10.2.2 r2.lab\n10.10.3.2 r3.lab\n10.10.4.10 web.lab\n' >> /etc/hosts
ping -c 1 -W 2 web.lab

cat > /usr/local/bin/terminal-shot <<'EOS'
#!/usr/bin/env bash
cd /home/devasc
exec shot app "xterm -tn xterm-256color -fa 'DejaVu Sans Mono' -fs 20 -geometry 96x$3 -bg #300a24 -fg #eeeeec" "$1" --wait 3 \
  --pointer "mousemove 200 100 type --delay 15 --args 1 '$2
' sleep $4"
EOS
chmod +x /usr/local/bin/terminal-shot

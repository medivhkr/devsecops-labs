#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
REPO="$(cd "$(dirname "$0")/../.." && pwd)"

apt-get install -y -qq dnsmasq-base nginx busybox-static iptables openssl dnsutils traceroute >/dev/null
systemctl disable --now nginx >/dev/null 2>&1 || true
bash "$REPO/tools/shots/setup.sh"
id dnsmasq >/dev/null 2>&1 || useradd --system --no-create-home --shell /usr/sbin/nologin dnsmasq

for ns in Internet R1 R3 FIREWALL S3 PC-B DEVASC-Server Example-Server cables; do
  ip netns add "$ns"
  ip netns exec "$ns" sysctl -qw net.ipv6.conf.all.disable_ipv6=1 net.ipv6.conf.default.disable_ipv6=1
  ip -n "$ns" link set lo up
done

link() {
  ip link add "$2" netns "$1" type veth peer name "$4" netns "$3"
  ip -n "$1" link set "$2" up
  ip -n "$3" link set "$4" up
}
link Internet to-R1      R1 Gi0-0-1
link Internet to-R3      R3 Gi0-0-0
link Internet to-Example Example-Server eth0
link FIREWALL vlan3      DEVASC-Server eth0
link R3 Gi0-0-1          S3 to-R3
link S3 to-PC-B          PC-B eth0
link R1 Gi0-0-0          cables R1-Gi0-0-0
link FIREWALL Et0-0      cables FIREWALL-Et0-0
link FIREWALL Et0-5      cables FIREWALL-Et0-5

ip -n S3 link add vlan1 type bridge
ip -n S3 link set vlan1 up
ip -n S3 link set to-R3 master vlan1
ip -n S3 link set to-PC-B master vlan1

ip -n FIREWALL link add vlan2 type bridge
ip -n FIREWALL link set vlan2 up
ip -n FIREWALL link set Et0-0 master vlan2

ip -n cables link add copper type bridge
ip -n cables link set copper up
ip -n cables link set R1-Gi0-0-0 master copper
ip -n cables link set FIREWALL-Et0-5 master copper

ip -n Internet addr add 10.1.1.1/30 dev to-R1
ip -n Internet addr add 10.2.2.1/30 dev to-R3
ip -n Internet addr add 64.100.0.1/24 dev to-Example
ip -n Internet route add 209.165.200.224/29 via 10.1.1.2
ip -n Internet route add 172.16.3.0/24 via 10.2.2.2
ip -n R1 addr add 209.165.200.225/29 dev Gi0-0-0
ip -n R1 addr add 10.1.1.2/30 dev Gi0-0-1
ip -n R1 route add default via 10.1.1.1
ip -n R3 addr add 10.2.2.2/30 dev Gi0-0-0
ip -n R3 addr add 172.16.33.1/24 dev Gi0-0-1
ip -n R3 route add default via 10.2.2.1
ip -n FIREWALL addr add 209.165.200.226/29 dev vlan2
ip -n FIREWALL addr add 209.165.200.227/29 dev vlan2
ip -n FIREWALL addr add 192.168.2.1/24 dev vlan3
ip -n FIREWALL route add default via 209.165.200.225
ip -n DEVASC-Server addr add 192.168.2.3/24 dev eth0
ip -n DEVASC-Server route add default via 192.168.2.1
ip -n Example-Server addr add 64.100.0.10/24 dev eth0
ip -n Example-Server route add default via 64.100.0.1
for ns in Internet R1 R3 FIREWALL; do ip netns exec "$ns" sysctl -qw net.ipv4.ip_forward=1; done

fw() { ip netns exec FIREWALL iptables "$@"; }
fw -P FORWARD DROP
fw -A FORWARD -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
fw -A FORWARD -i vlan3 -o vlan2 -j ACCEPT
fw -N OUTSIDE-DMZ
fw -A OUTSIDE-DMZ -p icmp -d 192.168.2.3 -j ACCEPT
fw -A OUTSIDE-DMZ -p tcp -d 192.168.2.3 --dport 443 -j ACCEPT
fw -A FORWARD -i vlan2 -j OUTSIDE-DMZ
fw -t nat -A PREROUTING -i vlan2 -d 209.165.200.227 -j DNAT --to-destination 192.168.2.3
fw -t nat -A POSTROUTING -o vlan2 -s 192.168.2.3 -j SNAT --to-source 209.165.200.227

mkdir -p /etc/labnet /etc/netns/PC-B /srv/labnet/DEVASC-Server
openssl req -x509 -newkey rsa:2048 -nodes -days 30 -subj "/CN=www.devasc-netacad.pka" \
  -keyout /etc/labnet/devasc.key -out /etc/labnet/devasc.crt 2>/dev/null
cat > /srv/labnet/DEVASC-Server/index.html <<'HTML'
<!DOCTYPE html>
<html>
<head><title>DevNet Associate</title></head>
<body>
<h1>DevNet Associate</h1>
<p>www.devasc-netacad.pka</p>
</body>
</html>
HTML
cat > /etc/labnet/DEVASC-Server.conf <<'CONF'
user www-data;
pid /run/nginx-DEVASC-Server.pid;
error_log /var/log/nginx/DEVASC-Server.error.log;
events {}
http {
    server {
        listen 192.168.2.3:443 ssl;
        server_name www.devasc-netacad.pka;
        ssl_certificate /etc/labnet/devasc.crt;
        ssl_certificate_key /etc/labnet/devasc.key;
        root /srv/labnet/DEVASC-Server;
    }
}
CONF
chmod -R a+rX /srv/labnet
ip netns exec DEVASC-Server nginx -c /etc/labnet/DEVASC-Server.conf

printf 'port=53\nlisten-address=64.100.0.10\nbind-interfaces\nno-resolv\nno-hosts\npid-file=/run/dnsmasq-Example-Server.pid\n' > /etc/labnet/Example-Server-dns.conf
printf 'hosts: files dns\n' > /etc/netns/PC-B/nsswitch.conf
printf '127.0.0.1 localhost\n' > /etc/netns/PC-B/hosts
: > /etc/netns/PC-B/resolv.conf
ip -n PC-B link set eth0 down
mkdir -p /var/lib/shots

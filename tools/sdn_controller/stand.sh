#!/usr/bin/env bash
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
PT="$REPO/labs/12-5.5.7-pt-network-protocols/src"

ROUTER="Cisco IOS Software, ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 15.5(3)S5, RELEASE SOFTWARE (fc2)"
SWITCH="Cisco IOS Software [Denali], Catalyst L3 Switch Software (CAT3K_CAA-UNIVERSALK9-M), Version 16.3.2, RELEASE SOFTWARE (fc4)"
ROUTERS="R1 R2 R3"
SWITCHES="SWL1 SWL2 SWR1 SWR2 SWR3 SWR4"
HOSTS="Admin PC1 PC2 PC3 PC4 Example-Server"

declare -A MAC=(
  [R1]=00:d0:ba:1c:64:00 [R2]=00:01:97:5e:20:00 [R3]=00:05:5e:71:a8:00
  [SWL1]=00:0c:cf:42:2b:11 [SWL2]=00:09:7c:b3:18:20 [SWR1]=00:0b:be:4d:90:40
  [SWR2]=00:0a:f3:d1:66:50 [SWR3]=00:07:ec:2a:7f:30 [SWR4]=00:06:2a:c8:35:60
  [Admin]=00:50:0f:ce:b0:95 [PC1]=00:e0:a3:30:33:59 [PC2]=00:60:47:c1:a4:db
  [PC3]=00:04:9a:42:c2:45 [PC4]=00:e0:f9:6c:15:5b [Example-Server]=00:0a:41:3d:d7:93)
declare -A SERIAL=(
  [R1]=FDO1302V00A [R2]=FDO1302V00B [R3]=FDO1302V00C [SWL1]=CAT1010BT47 [SWL2]=CAT1010C2LM
  [SWR1]=CAT1010D9XQ [SWR2]=CAT1010F0RS [SWR3]=CAT1010H7TV [SWR4]=CAT1010K4WZ)
declare -A ADDRESS=(
  [R1]=192.168.101.1 [R2]=192.168.102.1 [R3]=10.0.1.1 [SWL1]=192.168.101.2 [SWL2]=192.168.102.2
  [SWR1]=10.0.1.2 [SWR2]=10.0.1.3 [SWR3]=10.0.1.4 [SWR4]=10.0.1.5)

bash "$REPO/tools/shots/setup.sh"
apt-get install -y -qq frr lldpd dnsmasq-base chrony rsyslog busybox-static socat traceroute tcpdump >/dev/null
systemctl disable --now frr lldpd >/dev/null 2>&1 || true
apparmor_parser -R /etc/apparmor.d/usr.sbin.lldpd /etc/apparmor.d/usr.sbin.rsyslogd 2>/dev/null || true
id dnsmasq >/dev/null 2>&1 || useradd --system --no-create-home --shell /usr/sbin/nologin dnsmasq
install -d /opt/labnet /etc/labnet /run/labnet /var/log/labnet /var/lib/labnet
python3 -m venv /opt/labnet/venv
/opt/labnet/venv/bin/pip install -q flask netmiko
cp -r "$HERE"/*.py "$HERE"/*.sh "$HERE/api.json" "$HERE/templates" "$HERE/static" /opt/labnet/
cp "$PT/s2_switch.py" "$REPO/tools/csr1kv_emulator/csr1kv_emulator.py" /opt/labnet/
install -m 0755 "$PT/dhcp.sh" /opt/labnet/dhcp.sh
install -m 0755 "$PT/pt_console.py" /usr/local/bin/pt-console
install -m 0755 "$HERE/sdn-gui" /usr/local/bin/sdn-gui
install -m 0755 "$HERE/cli.py" /usr/local/bin/sdn-cli
cp "$HERE"/*.service /etc/systemd/system/
systemctl daemon-reload

port_mac() {
  local number=0
  case $2 in
    Gi*-*) number=${2##*-} ;;
    Se*) number=$((16 + ${2##*-})) ;;
  esac
  printf '%012x' $((0x${MAC[$1]//:/} + number)) | sed 's/../&:/g; s/:$//'
}

plug() {
  local name=${2//-/\/}
  name=${name/#Gi/GigabitEthernet}
  name=${name/#Se/Serial}
  ip -n "$1" link set "$2" alias "${name/#Fa/FastEthernet}"
  if [[ $1 == SW* ]]; then
    ip -n "$1" link set "$2" master vlan1
    bridge -n "$1" link set dev "$2" mcast_flood off
  fi
  ip -n "$1" link set "$2" up
}

cable() {
  ip link add "$2" netns "$1" address "$(port_mac "$1" "$2")" type veth \
    peer name "$4" netns "$3" address "$(port_mac "$3" "$4")"
  plug "$1" "$2"
  plug "$3" "$4"
}

announce() {
  local device=$1 name=$2 platform=$3 about=$4
  shift 4
  {
    echo "configure system hostname \"$name\""
    echo "configure system description \"$about\""
    echo "configure system platform \"$platform\""
    echo "configure lldp tx-interval 5"
    echo "configure lldp tx-hold 36"
  } > "/etc/labnet/$device.lldpd"
  ip netns exec "$device" lldpd -u "/run/labnet/$device.lldp" -p "/run/labnet/$device.pid" \
    -O "/etc/labnet/$device.lldpd" -m '*' -H 0 "$@"
}

wait_for() {
  local what=$1
  shift
  for _ in $(seq 1 60); do
    if "$@" >/dev/null 2>&1; then
      echo "ok: $what"
      return
    fi
    sleep 1
  done
  echo "ERROR: $what" >&2
  exit 1
}

for device in $ROUTERS $SWITCHES $HOSTS; do
  ip netns add "$device"
  ip netns exec "$device" sysctl -qw net.ipv4.ip_forward=0 net.ipv6.conf.all.disable_ipv6=1 net.ipv6.conf.default.disable_ipv6=1
  ip -n "$device" link set lo up
  install -d "/etc/netns/$device"
  echo "hosts: files dns" > "/etc/netns/$device/nsswitch.conf"
  echo "127.0.0.1 localhost" > "/etc/netns/$device/hosts"
  : > "/etc/netns/$device/resolv.conf"
done
for device in $ROUTERS; do ip netns exec "$device" sysctl -qw net.ipv4.ip_forward=1; done
for scope in all default; do
  ip netns exec R3 sysctl -qw net.ipv4.conf.$scope.rp_filter=0 net.ipv4.conf.$scope.arp_ignore=1 \
    net.ipv4.conf.$scope.arp_announce=2
done
for device in $SWITCHES; do
  ip -n "$device" link add vlan1 address "${MAC[$device]}" type bridge \
    stp_state 1 forward_delay 200 hello_time 100 max_age 600
  ip -n "$device" address add "${ADDRESS[$device]}/24" dev vlan1
  ip -n "$device" link set vlan1 up
done
ip -n SWR1 link set vlan1 type bridge priority 4096

cable SWL1 Gi1-0-1 R1 Gi0-0-0
cable SWL1 Gi1-0-3 Example-Server Fa0
cable SWL2 Gi1-0-1 R2 Gi0-0-0
cable SWL2 Gi1-0-24 PC4 Fa0
cable SWR1 Gi1-0-1 R3 Gi0-0-0
cable SWR2 Gi1-0-1 R3 Gi0-0-1
cable R1 Se0-1-0 R3 Se0-1-0
cable R2 Se0-1-1 R3 Se0-1-1
cable SWR1 Gi1-0-3 SWR3 Gi1-0-1
cable SWR1 Gi1-0-4 SWR4 Gi1-0-1
cable SWR3 Gi1-0-21 Admin Fa0
cable SWR3 Gi1-0-22 PC1 Fa0
cable SWR4 Gi1-0-23 PC2 Fa0
cable SWR4 Gi1-0-24 PC3 Fa0

root_of() { ip netns exec "$1" cat /sys/class/net/vlan1/bridge/root_id; }
same_root() {
  [ "$(root_of SWR3)" = "$(root_of SWR1)" ] && [ "$(root_of SWR4)" = "$(root_of SWR1)" ]
}
wait_for "SWR1 is the spanning tree root" same_root
cable SWR2 Gi1-0-3 SWR3 Gi1-0-2
cable SWR2 Gi1-0-4 SWR4 Gi1-0-2

ip -n R1 address add 192.168.101.1/24 dev Gi0-0-0
ip -n R1 address add 192.168.1.2/24 dev Se0-1-0
ip -n R2 address add 192.168.102.1/24 dev Gi0-0-0
ip -n R2 address add 192.168.2.2/24 dev Se0-1-1
ip -n R3 address add 10.0.1.1/24 dev Gi0-0-0
ip -n R3 address add 10.0.2.1/24 dev Gi0-0-1
ip -n R3 address add 192.168.1.1/24 dev Se0-1-0
ip -n R3 address add 192.168.2.1/24 dev Se0-1-1
ip -n SWL1 route add default via 192.168.101.1
ip -n SWL2 route add default via 192.168.102.1
for device in SWR1 SWR2 SWR3 SWR4; do ip -n "$device" route add default via 10.0.1.1; done
ip -n Example-Server address add 192.168.101.100/24 dev Fa0
ip -n Example-Server route add default via 192.168.101.1
ip -n PC4 address add 192.168.102.3/24 dev Fa0
ip -n PC4 route add default via 192.168.102.1
echo "nameserver 192.168.101.100" > /etc/netns/PC4/resolv.conf

for device in $ROUTERS; do announce "$device" "$device" "cisco ISR4331/K9" "$ROUTER" -ccccc -ll; done
for device in $SWITCHES; do announce "$device" "$device" "cisco WS-C3650-24PS" "$SWITCH" -ccccc; done
for device in Admin PC1 PC2 PC3 PC4; do announce "$device" "$device" PC-PT PC-PT; done
announce Example-Server "Example Server" Server-PT Server-PT

ospf() {
  local device=$1 id=$2 port
  shift 2
  install -d -o frr -g frr "/etc/frr/$device" "/run/frr/$device"
  : > "/etc/frr/$device/vtysh.conf"
  {
    echo "log file /run/frr/$device/ospfd.log"
    for port in "$@"; do
      echo "interface $port"
      echo " ip ospf area 0"
      case $port in
        Gi*) printf ' ip ospf cost 1\n ip ospf passive\n' ;;
        Se*) printf ' ip ospf cost 64\n ip ospf network point-to-point\n' ;;
      esac
    done
    printf 'router ospf\n ospf router-id %s\n log-adjacency-changes\n' "$id"
  } > "/etc/frr/$device/ospfd.conf"
  ip netns exec "$device" /usr/lib/frr/zebra -d -N "$device" -P 0
  ip netns exec "$device" /usr/lib/frr/ospfd -d -N "$device" -P 0 -f "/etc/frr/$device/ospfd.conf"
}
ospf R1 192.168.101.1 Gi0-0-0 Se0-1-0
ospf R2 192.168.102.1 Gi0-0-0 Se0-1-1
ospf R3 192.168.2.1 Gi0-0-0 Gi0-0-1 Se0-1-0 Se0-1-1

for device in $ROUTERS $SWITCHES; do
  model=WS-C3650-24PS software=$SWITCH
  [[ $device == SW* ]] || model=ISR4331/K9 software=$ROUTER
  ip netns exec "$device" setsid -f /opt/labnet/venv/bin/python /opt/labnet/device.py --name "$device" --model "$model" \
    --serial "${SERIAL[$device]}" --software "$software" --address "${ADDRESS[$device]}" \
    --username cisco --password 'cisco123!' >"/var/log/labnet/$device.log" 2>&1
done

pool() {
  local port=$1 net=$2 file=/etc/labnet/R3-$1.conf
  shift 2
  cat > "$file" <<CONF
port=0
interface=$port
bind-interfaces
dhcp-range=$net.129,$net.254,255.255.255.0,24h
dhcp-option=option:dns-server,192.168.101.100
dhcp-ignore=tag:!known
dhcp-leasefile=/var/lib/labnet/R3-$port.leases
pid-file=/run/labnet/R3-$port.pid
CONF
  for host in "$@"; do echo "dhcp-host=${MAC[${host%:*}]},$net.${host#*:}" >> "$file"; done
  ip netns exec R3 dnsmasq -C "$file"
}
pool Gi0-0-0 10.0.1 Admin:129 PC1:130
pool Gi0-0-1 10.0.2 PC2:129 PC3:130

cat > /etc/labnet/dns.conf <<'CONF'
port=53
listen-address=192.168.101.100
bind-interfaces
no-resolv
no-hosts
host-record=www.example.com,192.168.101.100
pid-file=/run/labnet/dns.pid
CONF
cat > /etc/chrony/Example-Server.conf <<'CONF'
local stratum 1
allow
bindaddress 192.168.101.100
bindcmdaddress /run/chrony/Example-Server.sock
pidfile /run/chrony/Example-Server.pid
CONF
cat > /etc/labnet/syslog.conf <<'CONF'
module(load="imudp")
input(type="imudp" address="192.168.101.100" port="514")
global(net.enableDNS="off")
template(name="line" type="string"
  string="%timegenerated:::date-rfc3339% %fromhost-ip% %rawmsg-after-pri%\n")
*.* action(type="omfile" file="/var/log/labnet/syslog.log" template="line")
CONF
ip netns exec Example-Server dnsmasq -C /etc/labnet/dns.conf
ip netns exec Example-Server chronyd -4 -x -f /etc/chrony/Example-Server.conf
ip netns exec Example-Server rsyslogd -f /etc/labnet/syslog.conf -i /run/labnet/syslog.pid

lease() { ip netns exec "$1" busybox udhcpc -i Fa0 -n -q -t 3 -s /opt/labnet/dhcp.sh -x "hostname:$1"; }
for device in Admin PC1 PC2 PC3; do wait_for "DHCP lease of $device" lease "$device"; done

neighbors() {
  local count
  count=$(lldpcli -u "/run/labnet/$1.lldp" -f json0 show neighbors | jq '[.lldp[0].interface[]?.name] | unique | length')
  [ "$count" -ge "$2" ]
}
wait_for "OSPF neighbors of R3" bash -c "[ \$(vtysh -N R3 -c 'show ip ospf neighbor' | grep -c Full) = 2 ]"
wait_for "PC1 reaches PC4" ip netns exec PC1 ping -c 1 -W 1 192.168.102.3
wait_for "PC2 reaches Example Server" ip netns exec PC2 ping -c 1 -W 1 192.168.101.100
wait_for "SWR3 neighbors" neighbors SWR3 4
wait_for "SWR4 neighbors" neighbors SWR4 4
wait_for "SWL2 neighbors" neighbors SWL2 2
for device in $ROUTERS $SWITCHES; do
  wait_for "SSH on $device" ip netns exec PC1 bash -c "exec 3<>/dev/tcp/${ADDRESS[$device]}/22"
done

#!/usr/bin/env bash
set -euo pipefail

modprobe dummy 2>/dev/null || true
ip link add dummy0 type dummy 2>/dev/null || true
ip link set dummy0 up
for i in 1 2 3 4 5; do ip addr add "192.0.2.${i}/32" dev dummy0 2>/dev/null || true; done

echo 'devasc:Cisco123!' | chpasswd

mkdir -p /etc/ssh/sshd_config.d
printf 'PasswordAuthentication yes\nKbdInteractiveAuthentication yes\n' > /etc/ssh/sshd_config.d/00-devasc-lab.conf
systemctl stop ssh.socket ssh.service 2>/dev/null || true

systemctl stop nginx apache2 2>/dev/null || true
systemctl disable nginx 2>/dev/null || true
apt-get purge -y -qq 'apache2*' >/dev/null 2>&1 || true
rm -rf /etc/apache2 /var/www/html/index.html

D=/home/devasc/labs/devnet-src/ansible/ansible-apache
mkdir -p "$D"
: > "$D/hosts"
echo "# Add to this file for the Ansible lab" > "$D/ansible.cfg"
chown -R devasc:devasc /home/devasc/labs

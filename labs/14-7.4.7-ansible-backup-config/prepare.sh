#!/usr/bin/env bash
set -euo pipefail

D=/home/devasc/labs/devnet-src/ansible
mkdir -p "$D/ansible-csr1000v" "$D/ansible-apache"
: > "$D/ansible-csr1000v/hosts"
echo "# Add to this file for the Ansible lab" > "$D/ansible-csr1000v/ansible.cfg"
: > "$D/ansible-apache/hosts"
echo "# Add to this file for the Ansible lab" > "$D/ansible-apache/ansible.cfg"
chown -R devasc:devasc /home/devasc/labs

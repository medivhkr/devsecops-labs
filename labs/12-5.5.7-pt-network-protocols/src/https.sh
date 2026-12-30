#!/bin/sh
set -e
D=/home/devasc/labs/devnet-src/pt-protocols/DEVASC-Server
openssl req -new -x509 -newkey rsa:2048 -nodes -keyout "$D/devasc.key" -out "$D/devasc.crt" -subj /CN=www.devasc-netacad.pka
cp labs/12-5.5.7-pt-network-protocols/materials/DEVASC-Server.conf /etc/nginx/DEVASC-Server.conf
ip netns exec DEVASC-Server nginx -s reload -c /etc/nginx/DEVASC-Server.conf

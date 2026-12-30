#!/usr/bin/env python3
import argparse
import datetime
import ipaddress
import json
import logging
import os
import re
import select
import socket
import subprocess
import threading
import time

import paramiko

import csr1kv_emulator as ios
import s2_switch

LOG = logging.getLogger("device")
KINDS = ["GigabitEthernet", "Serial", "Vlan"]
PORTS = {
    "router": ["GigabitEthernet0/0/{}".format(n) for n in range(3)] + ["Serial0/1/0", "Serial0/1/1", "Vlan1"],
    "switch": ["GigabitEthernet1/0/{}".format(n) for n in range(1, 25)]
              + ["GigabitEthernet1/1/{}".format(n) for n in range(1, 5)] + ["Vlan1"],
}
ROUTER_VERSION = """Cisco IOS XE Software, Version 03.16.05.S - Extended Support Release
{software}
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2017 by Cisco Systems, Inc.
Compiled Thu 19-Jan-17 11:24 by mcpre

ROM: IOS-XE ROMMON

{name} uptime is {uptime}
Uptime for this control processor is {uptime}
System returned to ROM by power-on
System image file is "bootflash:/isr4300-universalk9.03.16.05.S.155-3.S5-ext.SPA.bin"
Last reload reason: PowerOn

cisco {model} (1RU) processor with 1795999K/6147K bytes of memory.
Processor board ID {serial}
3 Gigabit Ethernet interfaces
2 Serial interfaces
32768K bytes of non-volatile configuration memory.
4194304K bytes of physical memory.
3207167K bytes of flash memory at bootflash:.

Configuration register is 0x2102"""
SWITCH_VERSION = """{software}
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2016 by Cisco Systems, Inc.
Compiled Tue 08-Nov-16 17:31 by mcpre

ROM: IOS-XE ROMMON
BOOTLDR: CAT3K_CAA Boot Loader (CAT3K_CAA-HBOOT-M) Version 4.26, RELEASE SOFTWARE (P)

{name} uptime is {uptime}
Uptime for this control processor is {uptime}
System returned to ROM by reload
System image file is "flash:packages.conf"
Last reload reason: reload

cisco {model} (MIPS) processor (revision N0) with 865815K/6147K bytes of memory.
Processor board ID {serial}
1 Virtual Ethernet interface
28 Gigabit Ethernet interfaces
2048K bytes of non-volatile configuration memory.
4194304K bytes of physical memory.

Base Ethernet MAC Address          : {mac}
Model Number                       : {model}
System Serial Number               : {serial}

Switch Ports Model              SW Version        SW Image              Mode
------ ----- -----              ----------        ----------            ----
*    1 28    {model:<18} 16.3.2            CAT3K_CAA-UNIVERSALK9 BUNDLE

Configuration register is 0x102"""
ROUTE_CODES = """Codes: L - local, C - connected, S - static, R - RIP, M - mobile, B - BGP
       D - EIGRP, EX - EIGRP external, O - OSPF, IA - OSPF inter area
       N1 - OSPF NSSA external type 1, N2 - OSPF NSSA external type 2
       E1 - OSPF external type 1, E2 - OSPF external type 2, E - EGP
       i - IS-IS, L1 - IS-IS level-1, L2 - IS-IS level-2, ia - IS-IS inter area
       * - candidate default, U - per-user static route, o - ODR
       P - periodic downloaded static route

Gateway of last resort is not set
"""
CDP_CODES = """Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone

Device ID        Local Intrfce     Holdtme    Capability  Platform    Port ID"""


def run(*command):
    return subprocess.run(command, capture_output=True, text=True).stdout


def linux(name):
    return "vlan1" if name == "Vlan1" else name[:2] + re.search(r"\d.*", name).group().replace("/", "-")


def cisco(name):
    if name == "vlan1":
        return "Vlan1"
    return next(kind for kind in KINDS if kind.startswith(name[:2])) + name[2:].replace("-", "/")


def short(name):
    return name[:2] + re.search(r"\d.*", name).group()


def dotted(mac):
    digits = mac.replace(":", "")
    return ".".join(digits[i:i + 4] for i in (0, 4, 8))


def find(tokens, phrases):
    hits = [phrase for phrase in phrases if len(phrase.split()) == len(tokens)
            and all(word.startswith(token.lower()) for token, word in zip(tokens, phrase.split()))]
    return hits[0] if len(hits) == 1 else None


def classful(network):
    first = network.network_address.packed[0]
    size = 8 if first < 128 else 16 if first < 192 else 24
    return network.supernet(new_prefix=size) if network.prefixlen > size else network


class Node(s2_switch.Switch):
    def __init__(self, args):
        super().__init__(args.name, args.username, args.password, None, args.address)
        self.kind = "switch" if args.model.startswith("WS-") else "router"
        self.model, self.serial, self.software = args.model, args.serial, args.software
        self.domain, self.name_servers, self.log_hosts = "", [], []
        self.consoles, self.messages = [], 0

    def ports(self):
        links = {link["ifname"]: link for link in json.loads(run("ip", "-j", "-s", "address"))}
        base = int(links.get("vlan1", links.get("Gi0-0-0"))["address"].replace(":", ""), 16)
        rows = []
        for number, name in enumerate(PORTS[self.kind]):
            link = links.get(linux(name))
            port = {"name": name, "status": "down", "protocol": "down", "address": None, "rx": {}, "tx": {},
                    "mac": ":".join(re.findall("..", "{:012x}".format(base + number + 1)))}
            if link:
                port["mac"] = link["address"]
                port["address"] = next((ipaddress.ip_interface("{}/{}".format(a["local"], a["prefixlen"]))
                                        for a in link["addr_info"] if a["family"] == "inet"), None)
                port["rx"], port["tx"] = link["stats64"]["rx"], link["stats64"]["tx"]
                if "LOWER_UP" in link["flags"] and "UP" in link["flags"]:
                    port["status"] = port["protocol"] = "up"
            if (link and "UP" not in link["flags"]) or (not link and self.kind == "router"):
                port["status"] = "administratively down"
            rows.append(port)
        return rows

    def port_name(self, text):
        match = re.match(r"([a-z]+)([\d/]+)$", text.lower())
        names = [kind + match[2] for kind in KINDS if kind.lower().startswith(match[1])] if match else []
        return names[0] if names and names[0] in PORTS[self.kind] else None

    def neighbors(self, protocol):
        data = json.loads(run("lldpcli", "-u", "/run/labnet/{}.lldp".format(self.hostname), "-f", "json0",
                              "show", "neighbors", "details"))
        rows = []
        for item in data["lldp"][0].get("interface", []):
            if item["via"].startswith(protocol):
                chassis, port = item["chassis"][0], item["port"][0]
                rows.append({
                    "local": cisco(item["name"]),
                    "name": chassis["name"][0]["value"],
                    "id": chassis["id"][0]["value"],
                    "about": chassis["descr"][0]["value"],
                    "addresses": [entry["value"] for entry in chassis.get("mgmt-ip", [])],
                    "able": [entry["type"] for entry in chassis.get("capability", []) if entry["enabled"]],
                    "port": port["descr"][0]["value"],
                    "port_id": port["id"][0]["value"],
                    "ttl": port["ttl"][0]["value"],
                })
        order = PORTS[self.kind]
        return sorted(rows, key=lambda row: order.index(row["local"]))

    def uptime(self):
        seconds = int(time.time() - self.boot_time)
        parts = [(seconds // 3600, "hour"), (seconds % 3600 // 60, "minute"), (seconds % 60, "second")]
        return ", ".join("{} {}{}".format(value, unit, "" if value == 1 else "s") for value, unit in parts if value)

    def show_version(self):
        text = SWITCH_VERSION if self.kind == "switch" else ROUTER_VERSION
        return text.format(software=self.software, name=self.hostname, uptime=self.uptime(), model=self.model,
                           serial=self.serial, mac=self.ports()[-1]["mac"])

    def show_ip_int_brief(self):
        out = ["Interface              IP-Address      OK? Method Status                Protocol"]
        for port in self.ports():
            address = port["address"].ip if port["address"] else "unassigned"
            out.append("{:<22} {:<15} YES {:<6} {:<21} {}".format(
                port["name"], str(address), "manual" if port["address"] else "unset", port["status"], port["protocol"]))
        return "\n".join(out)

    def show_interfaces(self, only=None):
        out = []
        for port in self.ports():
            if only and port["name"] != only:
                continue
            serial = port["name"].startswith("Serial")
            out.append("{name} is {status}, line protocol is {protocol}".format(**port))
            out.append("  Hardware is HD64570" if serial
                       else "  Hardware is Gigabit Ethernet, address is {0} (bia {0})".format(dotted(port["mac"])))
            if port["address"]:
                out.append("  Internet address is {}".format(port["address"]))
            out.append("  MTU 1500 bytes, BW {} Kbit/sec, DLY {} usec,".format(*((1544, 20000) if serial else (1000000, 10))))
            out.append("  Encapsulation {}, loopback not set".format("HDLC" if serial else "ARPA"))
            out.append("     {} packets input, {} bytes, 0 no buffer".format(
                port["rx"].get("packets", 0), port["rx"].get("bytes", 0)))
            out.append("     {} packets output, {} bytes, 0 underruns".format(
                port["tx"].get("packets", 0), port["tx"].get("bytes", 0)))
        return "\n".join(out)

    def show_cdp(self):
        out = [CDP_CODES]
        for row in self.neighbors("CDP"):
            out.append("{:<16} {:<17} {:<16} {:<5} {:<11} {}".format(
                row["name"], short(row["local"]), row["ttl"], "R" if "Router" in row["able"] else "S",
                row["about"].split(" running on\n")[0].split()[-1][:10], short(row["port"])))
        return "\n".join(out)

    def show_cdp_detail(self):
        rows = self.neighbors("CDP")
        out = []
        for row in rows:
            platform, _, software = row["about"].partition(" running on\n")
            out += ["-------------------------", "Device ID: " + row["name"], "Entry address(es): "]
            out += ["  IP address: " + address for address in row["addresses"]]
            out += [
                "Platform: {},  Capabilities: {}".format(
                    platform, " ".join({"Bridge": "Switch"}.get(word, word) for word in row["able"])),
                "Interface: {},  Port ID (outgoing port): {}".format(row["local"], row["port"]),
                "Holdtime : {} sec".format(row["ttl"]), "", "Version :", software, "",
                "advertisement version: 2", ""]
        return "\n".join(out + ["Total cdp entries displayed : {}".format(len(rows))])

    def show_lldp_detail(self):
        rows = self.neighbors("LLDP")
        out = []
        for row in rows:
            out += [
                "------------------------------------------------",
                "Local Intf: " + short(row["local"]),
                "Chassis id: " + dotted(row["id"]),
                "Port id: " + row["port_id"],
                "Port Description: " + row["port"],
                "System Name: " + row["name"], "",
                "System Description: ", row["about"], "",
                "Time remaining: {} seconds".format(row["ttl"]),
                "System Capabilities: S",
                "Enabled Capabilities: S",
                "Management Addresses:"]
            out += ["    IP: " + address for address in row["addresses"]]
            out += ["Vlan ID: - not advertised", ""]
        return "\n".join(out + ["Total entries displayed: {}".format(len(rows))])

    def show_mac(self):
        rows = [(PORTS["switch"].index(cisco(entry["ifname"])), entry)
                for entry in json.loads(run("bridge", "-j", "fdb", "show", "br", "vlan1"))
                if entry.get("master") == "vlan1" and entry.get("state") not in ("permanent", "static")]
        out = ["          Mac Address Table", "-------------------------------------------", "",
               "Vlan    Mac Address       Type        Ports", "----    -----------       --------    -----"]
        for _, entry in sorted(rows, key=lambda row: (row[0], row[1]["mac"])):
            out.append("   1    {}    DYNAMIC     {}".format(dotted(entry["mac"]), short(cisco(entry["ifname"]))))
        return "\n".join(out + ["Total Mac Addresses for this criterion: {}".format(len(rows))])

    def show_ip_route(self):
        groups = {}
        for port in self.ports():
            if port["address"] and port["protocol"] == "up":
                route = ("L", ipaddress.ip_network(port["address"].ip), "is directly connected, " + port["name"])
                groups.setdefault(classful(route[1]), []).append(route)
        for prefix, entries in json.loads(run("vtysh", "-N", self.hostname, "-c", "show ip route json")).items():
            entry = next((entry for entry in entries if entry.get("selected")), None)
            if entry:
                hop = entry["nexthops"][0]
                text = "is directly connected, " + cisco(hop["interfaceName"])
                if entry["protocol"] == "ospf":
                    text = "[{}/{}] via {}, {}, {}".format(entry["distance"], entry["metric"], hop["ip"],
                                                          entry["uptime"], cisco(hop["interfaceName"]))
                route = ("O" if entry["protocol"] == "ospf" else "C", ipaddress.ip_network(prefix), text)
                groups.setdefault(classful(route[1]), []).append(route)
        out = [ROUTE_CODES]
        for major in sorted(groups):
            routes = sorted(groups[major], key=lambda route: (route[1], route[0]))
            masks = {route[1].prefixlen for route in routes}
            if [route[1] for route in routes] == [major]:
                out.append("{}     {} {}".format(routes[0][0], major, routes[0][2]))
                continue
            if len(masks) == 1:
                out.append("      {}/{} is subnetted, {} subnets".format(major.network_address, *masks, len(routes)))
            else:
                out.append("      {} is variably subnetted, {} subnets, {} masks".format(major, len(routes), len(masks)))
            for code, network, text in routes:
                out.append("{}        {} {}".format(code, network.network_address if len(masks) == 1 else network, text))
        return "\n".join(out)

    def show_ospf(self):
        out = ["Neighbor ID     Pri   State           Dead Time   Address         Interface"]
        data = json.loads(run("vtysh", "-N", self.hostname, "-c", "show ip ospf neighbor json"))
        for router, entries in data["neighbors"].items():
            for entry in entries:
                state, _, role = entry["nbrState"].upper().partition("/")
                dead = datetime.timedelta(seconds=entry["routerDeadIntervalTimerDueMsec"] // 1000)
                out.append("{:<15} {:>3}   {:<15} {:0>8}    {:<15} {}".format(
                    router, entry["nbrPriority"], "{}/  {}".format(state, role), str(dead), entry["ifaceAddress"],
                    cisco(entry["ifaceName"].split(":")[0])))
        return "\n".join(out)

    def running_config_body(self):
        out = ["!", "version {}".format("16.3" if self.kind == "switch" else "15.5"), "!",
               "hostname " + self.hostname, "!",
               "username {} privilege 15 secret 9 {}".format(self.username, self.secret_hash), "!", "ip ssh version 2"]
        if self.domain:
            out.append("ip domain-name " + self.domain)
        out += ["ip name-server " + server for server in self.name_servers] + ["!"]
        networks = []
        for port in self.ports():
            out.append("interface " + port["name"])
            if port["address"]:
                networks.append(port["address"].network)
                out.append(" ip address {} {}".format(port["address"].ip, port["address"].netmask))
            elif self.kind == "router":
                out.append(" no ip address")
            if port["status"] == "administratively down":
                out.append(" shutdown")
            out.append("!")
        if self.kind == "router":
            out.append("router ospf 1")
            out += [" network {} {} area 0".format(net.network_address, net.hostmask) for net in networks] + ["!"]
        out += ["logging " + host for host in self.log_hosts]
        out += ["line con 0", "!", "line vty 0 4", " login local", " transport input ssh", "!"]
        with self.lock:
            out += ["ntp server " + server for server in self.ntp_assocs]
        return out + ["!", "end"]

    def ntp_server(self, server, remove=False):
        super().ntp_server(server, remove)
        if not remove:
            self.ntp_assocs[server].poll = 16

    def show_ntp_associations(self):
        with self.lock:
            for peer in self.ntp_assocs.values():
                if peer.refid.startswith(".\x7f\x7f"):
                    peer.refid = ".".join(str(ord(char)) for char in peer.refid[1:-1])
        return super().show_ntp_associations()

    def set_dns(self):
        with open("/etc/resolv.conf", "w", encoding="utf-8") as file:
            if self.domain:
                file.write("search {}\n".format(self.domain))
            file.writelines("nameserver {}\n".format(server) for server in self.name_servers)

    def log(self, code, text, stamp=False):
        now = datetime.datetime.fromtimestamp(self.now(), datetime.timezone.utc)
        message = "%{}: {}".format(code, text)
        for console in list(self.consoles):
            console.notify("{:%H:%M:%S}: {}".format(now, message) if stamp else message)
        self.messages += 1
        packet = "<189>{}: {:%b} {} {:%H:%M:%S}.{:03d}: {}".format(
            self.messages, now, now.day, now, now.microsecond // 1000, message)
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            for host in self.log_hosts:
                try:
                    sock.sendto(packet.encode(), (host, 514))
                except OSError as error:
                    LOG.info("syslog %s: %s", host, error)

    def states(self):
        return {port["name"]: (port["status"], port["protocol"]) for port in self.ports()}

    def watch_links(self):
        before = self.states()
        monitor = subprocess.Popen(["ip", "monitor", "link"], stdout=subprocess.PIPE, text=True)
        for _ in monitor.stdout:
            after = self.states()
            for name, (status, protocol) in after.items():
                if status != before[name][0]:
                    self.log("LINK-5-CHANGED",
                             "Interface {}, changed state to {}".format(name, status))
                if protocol != before[name][1]:
                    self.log("LINEPROTO-5-UPDOWN", "Line protocol on Interface {}, "
                             "changed state to {}".format(name, protocol))
            before = after

    def watch_ospf(self):
        journal = "/run/frr/{}/ospfd.log".format(self.hostname)
        monitor = subprocess.Popen(["tail", "-n", "0", "-F", journal],
                                   stdout=subprocess.PIPE, text=True)
        for line in monitor.stdout:
            change = re.search(
                r"AdjChg: Nbr ([\d.]+).* on ([\w-]+):\S+ (\S+) -> (\S+) \((\S+)\)", line)
            if change:
                router, port, old, new, event = change.groups()
                state = "DOWN" if new == "Deleted" else new.upper()
                self.log("OSPF-5-ADJCHG", "Process 1, Nbr {} on {} from {} to {}, {}".format(
                    router, cisco(port), old.upper(), state, REASONS.get(event, event)), stamp=True)


REASONS = {
    "LoadingDone": "Loading Done",
    "ExchangeDone": "Exchange Done",
    "InactivityTimer": "Neighbor Down: Dead timer expired",
    "KillNbr": "Neighbor Down: Interface down or detached",
    "LLDown": "Neighbor Down: Interface down or detached",
}
SHOW = {
    "ip interface brief": Node.show_ip_int_brief,
    "ip route": Node.show_ip_route,
    "ip ospf neighbor": Node.show_ospf,
    "interfaces": Node.show_interfaces,
    "cdp neighbors": Node.show_cdp,
    "cdp neighbors detail": Node.show_cdp_detail,
    "lldp neighbors detail": Node.show_lldp_detail,
    "mac address-table": Node.show_mac,
}


class Line(s2_switch.SockChannel):
    def fileno(self):
        return self.sock.fileno()


class Cli(s2_switch.SwitchSession):
    def __init__(self, node, channel, user, peer, console=False):
        super().__init__(node, channel, user, peer, console)
        self.priv = 1 if console else 15

    def run(self):
        if self.console:
            self.dev.consoles.append(self)
        super().run()
        if self.console:
            self.dev.consoles.remove(self)

    def notify(self, text):
        self.send("\r\n{}\r\n{}{}".format(text, self.prompt(), self.buf))

    def execute(self, line):
        words = line.split()
        command = ios.match_kw(words[0], ["ping", "ssh"]) if words and self.mode == "exec" else None
        if command and len(words) > 1:
            LOG.info("[%s %s] %s: %s", self.peer, self.user, self.mode, line)
            self.pipe = None
            getattr(self, command)(words[1:])
            return True
        configuring = self.mode != "exec"
        keep = super().execute(line)
        if configuring and self.mode == "exec":
            source = "console" if self.console else "{} on vty0 ({})".format(self.user, self.peer)
            message = ("SYS-5-CONFIG_I", "Configured from console by " + source)
            threading.Timer(0.5, self.dev.log, message).start()
        return keep

    def exec_cmd(self, t, raw, from_config=False):
        if ios.match_kw(t[0], ["enable"]):
            self.priv = 15
            return True
        return super().exec_cmd(t, raw, from_config)

    def show(self, t, raw):
        command = find(t, SHOW)
        port = self.dev.port_name("".join(t[1:])) if t else None
        if command:
            self.out(SHOW[command](self.dev))
        elif port and find(t[:1], ["interfaces"]):
            self.out(self.dev.show_interfaces(port))
        else:
            return super().show(t, raw)
        return True

    def global_cfg(self, t, raw):
        remove, words = t[0] == "no", t[1:] if t[0] == "no" else t
        words = [word for word in words if word != "host"] if words and words[0].startswith("log") else words
        keyword = ios.match_kw(words[0], ["interface", "ip", "logging", "ntp"]) if words else None
        option = ios.match_kw(words[1], ["domain-name", "name-server"]) if keyword == "ip" and len(words) == 3 else None
        port = self.dev.port_name("".join(words[1:])) if keyword == "interface" else None
        if keyword == "ntp":
            return super().global_cfg(t, raw)
        if port:
            self.mode, self.cur_if = "config-if", port
        elif option == "domain-name":
            self.dev.domain = "" if remove else words[2]
            self.dev.set_dns()
        elif option == "name-server" or (keyword == "logging" and len(words) == 2):
            servers = self.dev.name_servers if option else self.dev.log_hosts
            if words[-1] in servers:
                servers.remove(words[-1])
            if not remove:
                servers.append(words[-1])
            if option:
                self.dev.set_dns()
        else:
            self.invalid(raw)
        return True

    def if_cfg(self, t, raw):
        if ios.match_kw(t[-1], ["shutdown"]) and t[:-1] in ([], ["no"]):
            run("ip", "link", "set", linux(self.cur_if), "up" if t[0] == "no" else "down")
            return True
        return None

    def ping(self, words):
        address = words[0]
        if not re.fullmatch(r"[\d.]+", address):
            servers = self.dev.name_servers or ["255.255.255.255"]
            text = 'Translating "{}"...domain server ({})'.format(address, servers[0])
            try:
                address = socket.gethostbyname(address)
            except OSError:
                self.out(text + "\n% Unrecognized host or address, or protocol not running.")
                return
            self.out(text + " [OK]")
        self.out("Type escape sequence to abort.\n"
                 "Sending 5, 100-byte ICMP Echos to {}, timeout is 2 seconds:".format(address))
        text = run("ping", "-n", "-c", "5", "-i", "0.2", "-W", "2", "-s", "72", address)
        good = {int(number) for number in re.findall(r"icmp_seq=(\d+) ttl", text)}
        times = re.search(r"= ([\d.]+)/([\d.]+)/([\d.]+)/", text)
        self.out("".join("!" if number in good else "." for number in range(1, 6)))
        self.out("Success rate is {} percent ({}/5){}".format(
            len(good) * 20, len(good),
            ", round-trip min/avg/max = {}/{}/{} ms".format(*(round(float(value)) for value in times.groups()))
            if times else ""))

    def read_line(self):
        text = b""
        while not text.endswith((b"\r", b"\n")):
            data = self.chan.recv(1)
            if not data:
                break
            text += data
        self.send("\r\n")
        return text.decode().strip()

    def ssh(self, words):
        user = words[words.index("-l") + 1] if "-l" in words[:-1] else self.user
        self.send("Password: ")
        password = self.read_line()
        try:
            transport = paramiko.Transport((words[-1], 22))
            transport.connect(username=user, password=password)
            remote = transport.open_session()
            remote.get_pty(width=511)
            remote.invoke_shell()
        except (paramiko.SSHException, OSError) as error:
            LOG.info("ssh %s: %s", words[-1], error)
            self.out("% Connection to {} failed".format(words[-1]))
            return
        while True:
            source = select.select([self.chan, remote], [], [])[0][0]
            data = source.recv(4096)
            if not data:
                break
            (remote if source is self.chan else self.chan).sendall(data)
        transport.close()
        self.out("\n[Connection to {} closed by foreign host]".format(words[-1]))


def serve_console(node, path):
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind(path)
    server.listen()
    while True:
        line = Line(server.accept()[0])
        threading.Thread(target=Cli(node, line, "console", "con0", True).run, daemon=True).start()


def serve_ssh(node, sock, peer, key):
    transport = paramiko.Transport(sock)
    transport.local_version = "SSH-2.0-Cisco-1.25"
    transport.add_server_key(key)
    server = ios.SshServer(node)
    try:
        transport.start_server(server=server)
        channel = transport.accept(60)
    except (paramiko.SSHException, EOFError, OSError) as error:
        LOG.info("ssh from %s: %s", peer, error)
        return
    if channel:
        server.shell_event.wait(15)
        session = Cli(node, channel, server.user, peer)
        command = getattr(server, "exec_command", None)
        if command:
            session.execute(command)
            session.finish()
        else:
            session.run()
        time.sleep(0.2)
    transport.close()


def main():
    parser = argparse.ArgumentParser()
    for option in ("name", "model", "serial", "software", "address", "username", "password"):
        parser.add_argument("--" + option, required=True)
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    logging.getLogger("paramiko").setLevel(logging.CRITICAL)
    node = Node(args)
    key = paramiko.RSAKey.generate(2048)
    console = "/run/labnet/{}-console.sock".format(args.name)
    if os.path.exists(console):
        os.unlink(console)
    threading.Thread(target=serve_console, args=(node, console), daemon=True).start()
    threading.Thread(target=node.watch_links, daemon=True).start()
    if node.kind == "router":
        threading.Thread(target=node.watch_ospf, daemon=True).start()
    server = socket.create_server(("", 22))
    LOG.info("%s ready", args.name)
    while True:
        sock, peer = server.accept()
        threading.Thread(target=serve_ssh, args=(node, sock, peer[0], key), daemon=True).start()


if __name__ == "__main__":
    main()

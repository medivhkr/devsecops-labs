#!/usr/bin/env python3
import concurrent.futures
import datetime
import ipaddress
import json
import logging
import re
import secrets
import subprocess
import sys
import threading
import time

from flask import Flask, Response, abort, redirect, render_template, request, session, url_for
from netmiko import ConnectHandler
from ntc_templates.parse import parse_output
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.serving import run_simple

IDLE, LIFETIME = 900, 3600
POLL = 30
INVENTORY = ["show version", "show interfaces", "show cdp neighbors detail", "show lldp neighbors detail"]
KINDS = {"Gi": "GigabitEthernet", "Fa": "FastEthernet", "Se": "Serial"}
SECTIONS = {
    "Provisioning": {"network_devices": "NETWORK DEVICE", "discovery": "DISCOVERY", "credential_list": "CREDENTIALS"},
    "Assurance": {"host_list": "HOSTS", "topology": "TOPOLOGY", "path_list": "PATH TRACE"},
    "Policy": {"qos": "QOS", "network_settings": "NETWORK SETTINGS"},
}
PARENTS = {"network_device": "network_devices", "host": "host_list", "path_report": "path_list"}
FIELDS = {"dns": ["domain", "address"], "ntp": ["address"], "syslog": ["address"]}
LABELS = {"domain": "Domain Name", "address": "IP Address"}

app = Flask(__name__)
app.secret_key = secrets.token_bytes(32)
app.permanent_session_lifetime = LIFETIME
app.jinja_env.policies["json.dumps_kwargs"] = {}
log = logging.getLogger("controller")
users, tickets, credentials, devices, hosts = {}, {}, {}, {}, {}
discoveries, paths, scopes, policies = [], [], [], []
settings = {kind: dict.fromkeys(fields, "") for kind, fields in FIELDS.items()}


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def identifier():
    return "-".join("{:0{}d}".format(secrets.randbelow(10 ** size), size) for size in (8, 4, 4, 4, 12))


def full(name):
    return KINDS[name[:2]] + name[2:]


def connect(address, credential):
    log.info("ssh %s@%s", credential["username"], address)
    return ConnectHandler(device_type="cisco_ios", host=address, username=credential["username"],
                          password=credential["password"], secret=credential["enable"], conn_timeout=5)


def ask(link, command):
    log.info("%s: %s", link.host, command)
    return parse_output(platform="cisco_ios", command=command, data=link.send_command(command))


def reachable(address):
    return subprocess.run(["ping", "-c", "1", "-W", "1", address], capture_output=True).returncode == 0


def collect(address, credential):
    with connect(address, credentials[credential]) as link:
        version, ports, network, ends = [ask(link, command) for command in INVENTORY]
    model, serial = version[0]["hardware"][0], version[0]["serial"][0]
    switch = re.match(r"WS-C((\d+)-\S+)", model)
    addressed = [port for port in ports if port["ip_address"]]
    mac = version[0]["mac_address"][0].replace(":", "") if switch else ports[0]["mac_address"].replace(".", "")
    neighbors = [{"local": row["local_interface"], "name": row["neighbor_name"], "address": row["mgmt_address"],
                  "port": row["neighbor_interface"], "kind": "device"} for row in network]
    neighbors += [{"local": full(row["local_interface"]), "name": row["neighbor_name"], "address": row["mgmt_address"],
                   "port": row["neighbor_interface"], "kind": row["neighbor_description"],
                   "mac": row["chassis_id"].upper()} for row in ends
                  if full(row["local_interface"]) not in [near["local"] for near in neighbors]]
    neighbors.sort(key=lambda row: [int(part) for part in re.findall(r"\d+", row["local"])])
    return {
        "address": address, "credential": credential, "ports": ports, "neighbors": neighbors, "time": time.time(),
        "data": {
            "collectionStatus": "Managed",
            "connectedInterfaceName": [row["port"] for row in neighbors],
            "connectedNetworkDeviceIpAddress": [row["address"] for row in neighbors],
            "connectedNetworkDeviceName": [row["name"] for row in neighbors],
            "errorDescription": "",
            "globalCredentialId": credential,
            "hostname": version[0]["hostname"],
            "id": serial + "-uuid",
            "interfaceCount": str(len(ports)),
            "inventoryStatusDetail": "Managed",
            "lastUpdated": now(),
            "macAddress": ".".join(re.findall("....", mac.upper())),
            "managementIpAddress": addressed[-1]["ip_address"],
            "platformId": switch[2] if switch else model[:5] + "00",
            "productId": switch[1] if switch else model.split("/")[0],
            "reachabilityFailureReason": "",
            "reachabilityStatus": "Reachable",
            "serialNumber": serial,
            "softwareVersion": version[0]["version"],
            "type": "MultiLayerSwitch" if switch else "Router",
            "upTime": version[0]["uptime"],
        },
    }


def update(name):
    device = devices[name]
    try:
        devices[name] = collect(device["address"], device["credential"])
    except Exception as error:
        log.info("%s: %s", name, str(error).splitlines()[0])
        device["data"].update(collectionStatus="Unreachable", inventoryStatusDetail="Unreachable",
                              reachabilityStatus="Unreachable", reachabilityFailureReason=type(error).__name__)


def find_hosts():
    for name, device in list(devices.items()):
        for row in device["neighbors"]:
            kind = row["kind"].partition("-")[0].capitalize()
            if kind in ("Pc", "Server"):
                hosts[row["name"]] = {
                    "connectedAPMacAddress": "", "connectedAPName": "",
                    "connectedInterfaceName": row["local"],
                    "connectedNetworkDeviceIpAddress": device["data"]["managementIpAddress"],
                    "connectedNetworkDeviceName": name,
                    "hostIp": row["address"], "hostMac": row["mac"],
                    "hostName": row["name"], "hostType": kind,
                    "id": row["mac"].replace(".", "") + "-uuid", "lastUpdated": now(),
                    "pingStatus": "SUCCESS" if reachable(row["address"]) else "FAILURE",
                }


def poll():
    while True:
        time.sleep(POLL)
        with concurrent.futures.ThreadPoolExecutor(5) as pool:
            list(pool.map(update, list(devices)))
        find_hosts()


def discover(job):
    queue, seen = [job["address"]], {None}
    while queue:
        address = queue.pop(0)
        try:
            device = collect(address, job["credential"])
        except Exception as error:
            log.info("discovery %s: %s", address, str(error).splitlines()[0])
            continue
        devices[device["data"]["hostname"]] = device
        seen.add(device["data"]["hostname"])
        job["count"] += 1
        for row in device["neighbors"]:
            if row["kind"] == "device" and row["name"] not in seen:
                seen.add(row["name"])
                queue.append(row["address"])
    find_hosts()
    job["status"] = "Completed" if job["count"] else "Failed"
    log.info("discovery %s: %s, %d devices, %d hosts",
             job["name"], job["status"], job["count"], len(hosts))


def look(name, command):
    with connect(devices[name]["address"], credentials[devices[name]["credential"]]) as link:
        return ask(link, command)


def switched(name, port, mac):
    hops = []
    while name in devices and devices[name]["data"]["type"] != "Router":
        table = look(name, "show mac address-table")
        out = next(full(row["destination_port"][0]) for row in table
                   if row["destination_address"].upper() == mac)
        hops.append({"device": "UNKNOWN", "address": "UNKNOWN", "in": port, "out": out,
                     "kind": "switch"})
        name, port = next((row["name"], row["port"]) for row in devices[name]["neighbors"]
                          if row["local"] == out)
    return hops


def endpoint(address):
    host = next(host for host in hosts.values() if host["hostIp"] == address)
    neighbors = devices[host["connectedNetworkDeviceName"]]["neighbors"]
    port = next(row["port"] for row in neighbors if row["name"] == host["hostName"])
    return host, {"device": host["hostName"], "address": address, "in": "", "out": port,
                  "kind": host["hostType"].lower()}


def trace(source, target):
    first, start = endpoint(source)
    last, finish = endpoint(target)
    finish["in"], finish["out"] = finish["out"], ""
    reachable(source)
    reachable(target)
    gates = {ipaddress.ip_interface("{ip_address}/{prefix_length}".format(**port)): (name, port)
             for name, device in devices.items() if device["data"]["type"] == "Router"
             for port in device["ports"] if port["ip_address"]}
    gate = next(gate for gate in gates if ipaddress.ip_address(source) in gate.network)
    router, port = gates[gate]
    local = ipaddress.ip_address(target) in gate.network
    hops = [start] + switched(first["connectedNetworkDeviceName"], first["connectedInterfaceName"],
                              last["hostMac"] if local else port["mac_address"].upper())
    while not local:
        routes = [route for route in look(router, "show ip route") if ipaddress.ip_address(target)
                  in ipaddress.ip_network("{network}/{prefix_length}".format(**route))]
        best = max(routes, key=lambda route: int(route["prefix_length"]))
        hops.append({"device": router, "address": str(gate.ip), "in": port["interface"],
                     "out": best["nexthop_if"], "kind": "router"})
        if not best["nexthop_ip"]:
            near = next(row for row in devices[router]["neighbors"]
                        if row["local"] == best["nexthop_if"])
            hops += switched(near["name"], near["port"], last["hostMac"])
            break
        gate = next(gate for gate in gates if str(gate.ip) == best["nexthop_ip"])
        router, port = gates[gate]
    return hops + [finish]


def commands():
    return [line for line, value in [
        ("ip domain-name " + settings["dns"]["domain"], settings["dns"]["domain"]),
        ("ip name-server " + settings["dns"]["address"], settings["dns"]["address"]),
        ("ntp server " + settings["ntp"]["address"], settings["ntp"]["address"]),
        ("logging " + settings["syslog"]["address"], settings["syslog"]["address"])] if value]


def push(name):
    with connect(devices[name]["address"], credentials[devices[name]["credential"]]) as link:
        log.info("%s: %s", name, "; ".join(commands()))
        link.send_config_set(commands())


def valid(name, password):
    return name in users and check_password_hash(users[name], str(password))


def answer(content, status=200):
    text = json.dumps({"response": content, "version": "1.0"}, indent=4, sort_keys=True)
    return Response(text + "\n", status, mimetype="application/json")


def refuse(message, status=401):
    return answer({"detail": "Security Authentication Failure",
                   "errorCode": "REST_API_EXTERNAL_ACCESS", "message": message}, status)


@app.before_request
def guard():
    if request.path.startswith("/api/"):
        ticket = tickets.get(request.headers.get("X-Auth-Token"))
        if request.endpoint == "add_ticket":
            return None
        if not request.headers.get("X-Auth-Token"):
            return refuse("Ticket-based authorization: empty ticket.")
        moment = time.time()
        if not ticket or moment - ticket["created"] > LIFETIME or moment - ticket["used"] > IDLE:
            return refuse("Ticket-based authorization: invalid ticket.")
        ticket["used"] = moment
        return None
    if request.endpoint in ("static", "setup", "login"):
        return None
    if not users:
        return redirect(url_for("setup"))
    return None if session.get("user") in users else redirect(url_for("login"))


@app.context_processor
def layout():
    page = PARENTS.get(request.endpoint, request.endpoint)
    section = next((name for name, tabs in SECTIONS.items() if page in tabs), "")
    return {"sections": SECTIONS, "section": section, "page": page,
            "message": session.pop("message", "")}


@app.post("/api/v1/ticket")
def add_ticket():
    body = request.get_json(silent=True) or {}
    if not valid(body.get("username"), body.get("password")):
        return refuse("Ticket-based authorization: invalid username or password.")
    ticket = "{:020d}".format(secrets.randbelow(10 ** 20))
    tickets[ticket] = {"created": time.time(), "used": time.time()}
    return answer({"idleTimeout": IDLE, "serviceTicket": ticket, "sessionTimeout": LIFETIME}, 201)


@app.delete("/api/v1/ticket/<ticket>")
def delete_ticket(ticket):
    return answer("Ticket deleted" if tickets.pop(ticket, None) else "Ticket not found")


def published(kind):
    if kind == "host":
        return list(hosts.values())
    return [dict(device["data"], lastUpdateTime=str(int(time.time() - device["time"])))
            for device in devices.values()]


@app.get("/api/v1/<any('host', 'network-device'):kind>")
def get_list(kind):
    return answer(published(kind))


@app.get("/api/v1/<any('host', 'network-device'):kind>/<number>")
def get_one(kind, number):
    if number == "count":
        return answer(len(published(kind)))
    found = [row for row in published(kind) if row["id"] == number]
    if not found:
        return answer({"errorCode": "NOT_FOUND", "message": "No item with this id."}, 404)
    return answer(found[0])


@app.route("/setup", methods=["GET", "POST"])
def setup():
    if users:
        return redirect(url_for("login"))
    form, error = request.form, ""
    if request.method == "POST":
        if form["username"] and form["password"] and form["password"] == form["confirm"]:
            users[form["username"]] = generate_password_hash(form["password"])
            return redirect(url_for("login"))
        error = "Passwords do not match"
    return render_template("access.html", first=True, error=error)


@app.route("/login", methods=["GET", "POST"])
def login():
    if not users:
        return redirect(url_for("setup"))
    form, error = request.form, ""
    if request.method == "POST":
        if valid(form["username"], form["password"]):
            session.permanent = True
            session["user"] = form["username"]
            return redirect(url_for("dashboard"))
        error = "Wrong username or password"
    return render_template("access.html", first=False, error=error)


@app.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.get("/")
def dashboard():
    managed = sum(device["data"]["reachabilityStatus"] == "Reachable" for device in devices.values())
    alive = sum(host["pingStatus"] == "SUCCESS" for host in hosts.values())
    return render_template("dashboard.html", charts=[("Host Reachability", "reachable via ping", alive, len(hosts)),
                                                     ("Network Devices", "managed", managed, len(devices))],
                           devices=devices, hosts=hosts, policies=policies)


@app.get("/provisioning/network-device")
def network_devices():
    return render_template("network_devices.html", devices=devices)


@app.get("/provisioning/network-device/<name>")
def network_device(name):
    return render_template("details.html", title=name, data=published_device(name), neighbors=devices[name]["neighbors"])


def published_device(name):
    if name not in devices:
        abort(404)
    skip = ("connectedInterfaceName", "connectedNetworkDeviceIpAddress", "connectedNetworkDeviceName")
    return {key: value for key, value in devices[name]["data"].items() if key not in skip}


@app.route("/provisioning/discovery", methods=["GET", "POST"])
def discovery():
    if request.method == "POST":
        job = dict(request.form, status="In Progress", count=0)
        discoveries.append(job)
        threading.Thread(target=discover, args=(job,), daemon=True).start()
        return redirect(url_for("discovery"))
    return render_template("discovery.html", discoveries=discoveries, credentials=credentials,
                           waiting=any(job["status"] == "In Progress" for job in discoveries))


@app.route("/provisioning/credentials", methods=["GET", "POST"])
def credential_list():
    if request.method == "POST":
        credentials[identifier()] = dict(request.form)
        return redirect(url_for("credential_list"))
    return render_template("credentials.html", credentials=credentials)


@app.get("/assurance/hosts")
def host_list():
    return render_template("hosts.html", hosts=hosts)


@app.get("/assurance/hosts/<name>")
def host(name):
    if name not in hosts:
        abort(404)
    return render_template("details.html", title=name, data=hosts[name], neighbors=[])


@app.get("/assurance/topology")
def topology():
    nodes = {name: {"name": name, "kind": "router" if device["data"]["type"] == "Router" else "switch",
                    "address": device["data"]["managementIpAddress"], "data": published_device(name)}
             for name, device in devices.items()}
    links = []
    for name, device in devices.items():
        for row in device["neighbors"]:
            if row["name"] not in nodes:
                data = hosts.get(row["name"], {"managementIpAddress": row["address"], "macAddress": row.get("mac")})
                nodes[row["name"]] = {"name": row["name"], "kind": data.get("hostType", "controller").lower(),
                                      "address": row["address"], "data": data}
            link = sorted([(name, row["local"]), (row["name"], row["port"])])
            if link not in links:
                links.append(link)
    return render_template("topology.html", graph={"nodes": list(nodes.values()), "links": links})


@app.route("/assurance/path-trace", methods=["GET", "POST"])
def path_list():
    if request.method == "POST":
        paths.append(dict(request.form, created=now()))
        return redirect(url_for("path_list"))
    return render_template("paths.html", paths=paths, report=None)


@app.get("/assurance/path-trace/<int:number>")
def path_report(number):
    path = paths[number]
    try:
        hops, error = trace(path["source"], path["target"]), ""
    except (KeyError, StopIteration, ValueError):
        hops, error = [], "Path was not found"
    return render_template("paths.html", paths=paths, report=path, hops=hops, error=error)


@app.route("/policy/qos", methods=["GET", "POST"])
def qos():
    if request.method == "POST":
        form = request.form
        if form["form"] == "scope":
            scopes.append({"name": form["name"], "devices": form.getlist("devices")})
        else:
            policies.append({"name": form["name"], "scope": form["scope"], "relevance": form["relevance"]})
        return redirect(url_for("qos"))
    return render_template("qos.html", scopes=scopes, policies=policies, devices=devices)


@app.route("/policy/network-settings", methods=["GET", "POST"])
@app.route("/policy/network-settings/<any('dns', 'ntp', 'syslog'):kind>", methods=["GET", "POST"])
def network_settings(kind="dns"):
    if request.method == "POST":
        settings[kind].update(request.form)
        session["message"] = "Saved Successfully"
        return redirect(url_for("network_settings", kind=kind))
    return render_template("settings.html", settings=settings, kind=kind, labels=LABELS)


@app.post("/policy/push")
def push_config():
    routers = [name for name, device in devices.items() if device["data"]["type"] == "Router"]
    with concurrent.futures.ThreadPoolExecutor() as pool:
        list(pool.map(push, routers))
    session["message"] = "Saved Successfully"
    return redirect(url_for("network_settings", kind=request.form["kind"]))


@app.get("/api-docs")
@app.get("/api-docs/<name>")
def api_docs(name=""):
    with app.open_resource("api.json") as file:
        methods = json.load(file)
    return render_template("docs.html", methods=methods, chosen=next((m for m in methods if m["name"] == name), None))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    logging.getLogger("paramiko").setLevel(logging.WARNING)
    logging.getLogger("werkzeug").setLevel(logging.WARNING)
    threading.Thread(target=poll, daemon=True).start()
    run_simple(sys.argv[1], int(sys.argv[2]), app, threaded=True)

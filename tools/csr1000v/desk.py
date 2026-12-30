import contextlib
import json
import os
import socket
import sys
import tempfile
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from playwright.sync_api import Error, sync_playwright

os.environ.setdefault("SHOT_CHANNEL", "msedge")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "shots"))
import shot

shot.OUT = tempfile.mkdtemp().replace("\\", "/")
KEYS = {" ": "spc", "-": "minus", "/": "slash", ".": "dot", "|": "shift-backslash", "\n": "ret"}
ROUTES = {
    "webui_devasc": ["--lang=en-US", "--proxy-server=socks5://127.0.0.1:1080"],
    "webui_computer": ["--host-resolver-rules=MAP 192.168.56.101:443 127.0.0.1:5443"],
}


def monitor(*lines):
    with socket.create_connection(("127.0.0.1", 5001), 10) as link:
        link.settimeout(0.12)
        for line in lines:
            link.sendall((line + "\n").encode())
            try:
                while link.recv(65536):
                    pass
            except socket.timeout:
                pass


def console(name, *commands):
    for command in commands:
        monitor(*["sendkey " + KEYS.get(letter, "shift-" + letter.lower() if letter.isupper() else letter)
                  for letter in command + "\n"])
        time.sleep(8)
    monitor("screendump {}/{}.png -f png".format(shot.OUT, name))
    time.sleep(2)


def webui(name):
    monitor("set_link lan " + ("on" if name == "webui_computer" else "off"))
    with sync_playwright() as play:
        edge = play.chromium.launch(channel="msedge", args=ROUTES[name])
        page = edge.new_page(viewport={"width": 1280, "height": 800}, device_scale_factor=1.5)
        page.set_default_timeout(300000)
        with contextlib.suppress(Error):
            page.goto("https://192.168.56.101")
        page.locator("#details-button").click()
        page.wait_for_timeout(1000)
        page.screenshot(path="{}/{}_warning.png".format(shot.OUT, name))
        page.locator("#proceed-link").click()
        page.locator("#username").wait_for()
        page.locator("#loginPageSpinner").wait_for(state="hidden")
        page.locator("#username").fill("cisco")
        page.locator("#password").fill("cisco123!")
        page.wait_for_timeout(1000)
        page.screenshot(path="{}/{}_login.png".format(shot.OUT, name))
        page.locator("#login").click()
        page.set_viewport_size({"width": 1280, "height": 1000})
        page.get_by_role("tabpanel").get_by_text("System Information").wait_for()
        page.wait_for_function("!document.body.innerText.includes('Loading...')")
        page.wait_for_timeout(5000)
        page.screenshot(path="{}/{}.png".format(shot.OUT, name))
        edge.close()
    monitor("set_link lan off")


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        argv = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        name = argv[2] if argv[0] == "code" else argv[1]
        try:
            if argv[0] == "console":
                console(*argv[1:])
            elif argv[0] == "webui":
                webui(name)
            elif argv[0] == "code":
                args = shot.parse(argv)
                args.action(args)
            status, body = 200, Path(shot.OUT, name + ".png").read_bytes()
        except Exception as error:
            status, body = 500, str(error).encode()
        self.send_response(status)
        self.send_header("X-Name", name)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


HTTPServer(("127.0.0.1", 8098), Handler).serve_forever()

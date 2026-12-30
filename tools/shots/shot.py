#!/usr/bin/env python3
import argparse
import os
import posixpath
import shlex
import subprocess
import sys
import time

OUT = "/var/lib/shots"
PROFILE = "/home/devasc/.shots-chrome"
EDITOR = "http://127.0.0.1:18080"
CHANNEL = os.environ.get("SHOT_CHANNEL", "chrome")
PROMPT_READY = """ends => {
  const rows = [...document.querySelectorAll('.terminal-wrapper .xterm-rows > div')];
  const last = rows.map(row => row.textContent.trimEnd()).filter(Boolean).pop();
  return Boolean(last) && ends.includes(last.at(-1));
}"""
COMMAND_SHOWN = """command => {
  const rows = [...document.querySelectorAll('.terminal-wrapper .xterm-rows > div')];
  const text = rows.map(row => row.textContent).join('').replace(/\\s/g, '');
  return text.includes(command.replace(/\\s/g, ''));
}"""
HIDE = "nodes => nodes.forEach(node => node.style.setProperty('display', 'none', 'important'))"


def target(name):
    return os.path.join(OUT, name + ".png")


def capture(name, height=800):
    subprocess.check_call(["import", "-window", "root", "-crop", "1917x{}+0+0".format(int(height * 1.5) - 3),
                           "+repage", target(name)])


def pointer(*args):
    subprocess.check_call(["xdotool"] + [str(arg) for arg in args])


def as_devasc():
    import pwd
    if pwd.getpwuid(os.geteuid()).pw_name != "devasc":
        os.execvp("sudo", ["sudo", "-u", "devasc", "-H", "env", "-u", "XDG_CONFIG_HOME", "DISPLAY=:99"] + sys.argv)


def browser(play):
    return play.chromium.launch_persistent_context(
        PROFILE, channel="chrome", headless=False, no_viewport=True, ignore_https_errors=True,
        ignore_default_args=["--enable-automation"],
        args=["--window-position=0,0", "--window-size=1280,800", "--force-device-scale-factor=1.5",
              "--test-type", "--no-first-run"])


def edit(page, args):
    path = os.path.expanduser(args.file)
    folder = args.folder or posixpath.dirname(path)
    page.goto("{}/?folder={}".format(EDITOR, folder))
    page.wait_for_selector(".explorer-folders-view .monaco-list-row")
    page.wait_for_timeout(1500)
    page.keyboard.press("Control+P")
    page.wait_for_selector(".quick-input-widget input")
    page.keyboard.type(posixpath.relpath(path, folder), delay=20)
    page.locator(".quick-input-list .monaco-list-row").filter(has_text=posixpath.basename(path)).first.wait_for()
    page.wait_for_timeout(1500)
    page.keyboard.press("Enter")
    page.wait_for_selector(".editor-instance .view-line")
    if args.line:
        page.keyboard.press("Control+G")
        page.keyboard.type("{}\n".format(args.line), delay=30)
        page.wait_for_timeout(500)
    if args.start:
        page.keyboard.press("Control+F5")
        page.locator(".quick-input-list .monaco-list-row").filter(has_text="Python Debugger").first.click()
        page.wait_for_function(COMMAND_SHOWN, arg=path)
        page.wait_for_function(PROMPT_READY, arg="$")
        page.locator(".terminal-wrapper.active").click()
    elif args.run:
        page.keyboard.press("Control+Backquote")
        page.wait_for_function(PROMPT_READY, arg="$")
    for command in args.run:
        page.keyboard.type(command, delay=10)
        page.wait_for_function(COMMAND_SHOWN, arg=command)
        page.keyboard.press("Enter")
        for answer in args.answer:
            page.wait_for_timeout(1500)
            page.wait_for_function(PROMPT_READY, arg=":?")
            page.keyboard.type(answer + "\n", delay=10)
        page.wait_for_timeout(int(args.wait * 1000))
        page.wait_for_function(PROMPT_READY, arg="$")
    if args.top:
        page.locator(".terminal-wrapper").hover()
        page.mouse.wheel(0, -100000)
    page.wait_for_timeout(1500)


def code(args):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as play:
        chrome = play.chromium.launch(channel=CHANNEL)
        page = chrome.new_page(viewport={"width": 1280, "height": args.height}, device_scale_factor=1.5)
        page.set_default_timeout(180000)
        try:
            edit(page, args)
        except Exception:
            page.screenshot(path=target("error_" + args.name))
            raise
        page.screenshot(path=target(args.name))
        chrome.close()


def web(args):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as play:
        context = browser(play)
        page = context.pages[0]
        try:
            page.goto(args.url, timeout=60000)
        except Exception as error:
            print(str(error).splitlines()[0])
        page.wait_for_timeout(int(args.wait * 1000))
        if args.hide:
            page.locator(args.hide).evaluate_all(HIDE)
        if args.scroll:
            page.get_by_text(args.scroll).first.scroll_into_view_if_needed()
            page.wait_for_timeout(500)
        pointer("mousemove", 1880, 1180, "click", 1)
        page.wait_for_timeout(300)
        capture(args.name, args.height)
        context.close()


def app(args):
    process = subprocess.Popen(shlex.split(args.command), env=dict(os.environ, QT_SCALE_FACTOR="1.5"))
    time.sleep(args.wait)
    if args.pointer:
        pointer(*shlex.split(args.pointer))
        time.sleep(1)
    capture(args.name)
    process.terminate()
    subprocess.check_call(["mogrify", "-trim", "+repage", target(args.name)])


def parse(argv=None):
    parser = argparse.ArgumentParser(prog="shot")
    modes = parser.add_subparsers(dest="mode", required=True)
    one = modes.add_parser("code")
    one.add_argument("file")
    one.add_argument("name")
    one.add_argument("--folder")
    one.add_argument("--line", type=int)
    one.add_argument("--start", action="store_true")
    one.add_argument("--run", action="append", default=[])
    one.add_argument("--answer", action="append", default=[])
    one.add_argument("--top", action="store_true")
    one.add_argument("--wait", type=float, default=3)
    one.add_argument("--height", type=int, default=800)
    one.set_defaults(action=code)
    two = modes.add_parser("web")
    two.add_argument("url")
    two.add_argument("name")
    two.add_argument("--wait", type=float, default=2)
    two.add_argument("--scroll")
    two.add_argument("--hide")
    two.add_argument("--height", type=int, default=800)
    two.set_defaults(action=web)
    three = modes.add_parser("app")
    three.add_argument("command")
    three.add_argument("name")
    three.add_argument("--wait", type=float, default=5)
    three.add_argument("--pointer")
    three.set_defaults(action=app)
    return parser.parse_args(argv)


def main():
    args = parse()
    as_devasc()
    args.action(args)


if __name__ == "__main__":
    main()

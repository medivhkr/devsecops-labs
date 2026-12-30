import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from playwright.sync_api import sync_playwright

SITE = "https://developer.cisco.com"
OUT = Path(sys.argv[1])
VIDEO_SECTIONS = (
    "Start here",
    "Data formats",
    "APIs",
    "REST APIs",
    "Tools and programming languages",
    "Infrastructure as Code",
)
PAGE_TEXT = """() => {
  const parts = [];
  const walk = node => {
    for (const child of node.childNodes) {
      if (child.nodeType === 3 && child.textContent.trim()) parts.push(child.textContent.trim());
      if (child.nodeType === 1 && !["SCRIPT", "STYLE", "NOSCRIPT"].includes(child.tagName)) {
        if (child.shadowRoot) walk(child.shadowRoot);
        walk(child);
      }
    }
  };
  walk(document.body);
  return parts;
}"""
MENU_POINT = """name => {
  let found = null;
  const walk = root => root.querySelectorAll("*").forEach(item => {
    if (item.shadowRoot) walk(item.shadowRoot);
    const box = item.getBoundingClientRect();
    if (item.textContent.trim() === name && box.width && box.top < 60) found = [box.x + box.width / 2, box.y + box.height / 2];
  });
  walk(document);
  return found;
}"""


def page_text(page):
    return " ".join(" ".join(page.evaluate(PAGE_TEXT)).split())


def open_page(page, path):
    page.goto(SITE + path, wait_until="domcontentloaded")
    page.wait_for_timeout(5000)
    page.add_style_tag(content="#onetrust-consent-sdk { display: none !important }")


def scroll_to(target, offset=130):
    target.evaluate("(item, offset) => scrollTo(0, scrollY + item.getBoundingClientRect().y - offset)", offset)
    target.page.wait_for_timeout(1500)


def menus(page, shot):
    for name in ("Learn", "Technologies"):
        open_page(page, "/")
        page.mouse.click(*page.evaluate(MENU_POINT, name))
        page.wait_for_timeout(1500)
        shot(f"menu_{name.lower()}")


def start_now(page, shot):
    open_page(page, "/startnow/")
    scroll_to(page.get_by_text("Data formats", exact=True).first)
    shot("start_now")
    seconds, section = {}, None
    for part in page.evaluate(PAGE_TEXT):
        section = part if part in VIDEO_SECTIONS else section
        if re.fullmatch(r"\d+:\d\d", part):
            minutes, rest = part.split(":")
            seconds.setdefault(section, []).append(int(minutes) * 60 + int(rest))
    total = sum(map(sum, seconds.values()))
    return {
        "videos": {name: len(items) for name, items in seconds.items()},
        "videos_total": sum(map(len, seconds.values())),
        "length": f"{total // 3600}:{total % 3600 // 60:02}:{total % 60:02}",
    }


def networking_modules(page, shot):
    found = []
    for number in (1, 2):
        open_page(page, f"/learning/search/?categories=Networking&contentType=module&page={number}")
        if number == 1:
            shot("library_networking")
        found += re.findall(r"(\d+) hr (?:s )?\| (\d+) Start Module", page_text(page))
    return {"modules": len(found), "labs": sum(int(labs) for _, labs in found), "hours": sum(int(hours) for hours, _ in found)}


def sandbox(page, shot):
    open_page(page, "/sandbox")
    page.get_by_role("button", name="Get help").click()
    page.wait_for_timeout(1000)
    shot("sandbox_help")
    open_page(page, "/docs/sandbox/")
    scroll_to(page.get_by_text("Environment", exact=True).first, 220)
    shot("sandbox_types")


def data_center(page, shot):
    open_page(page, "/sandbox/search?categories=Data+Center")
    shot("sandbox_data_center")
    open_page(page, "/sandbox/detail/aci-simulator-always-on")
    page.locator("li", has_text="password:").evaluate("item => item.style.filter = 'blur(6px)'")
    scroll_to(page.get_by_role("heading", name="About this environment"), 100)
    shot("aci_access")
    text = page_text(page)
    return {"aci_url": re.search(r"url: (https://\S+)", text).group(1), "rules": re.search(r"This ACI Server resource is shared.*?instance of ACI\.", text).group()}


def code_exchange(page, shot):
    open_page(page, "/codeexchange/search/")
    page.locator("label", has_text="Webex").locator("input").first.check(force=True)
    page.wait_for_timeout(3000)
    page.evaluate("scrollTo(0, 0)")
    page.wait_for_timeout(500)
    shot("code_exchange_webex")
    return {"webex_repositories": int(re.search(r"Showing (\d+)", page_text(page)).group(1))}


def repository(page, shot):
    open_page(page, "/codeexchange/github/repo/hpreston/webexteamsbot/")
    shot("repository")
    scroll_to(page.get_by_text("Code Exchange Community", exact=True).first, 200)
    shot("repository_support")
    text = page.evaluate(PAGE_TEXT)
    fields = ("Categories", "Products", "Programming Languages", "License")
    return {name: text[len(text) - text[::-1].index(name)] for name in fields}


def platform(page, shot):
    open_page(page, "/catalyst-center/")
    shot("catalyst_center")


def run(step):
    with sync_playwright() as play:
        browser = play.chromium.launch(channel="msedge")
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1.5, locale="en-US")
        result = step(page, lambda name: page.screenshot(path=OUT / f"{name}.png"))
        browser.close()
    return step.__name__, result


OUT.mkdir(parents=True, exist_ok=True)
steps = (menus, start_now, networking_modules, sandbox, data_center, code_exchange, repository, platform)
with ThreadPoolExecutor(4) as pool:
    results = {name: result for name, result in pool.map(run, steps) if result}
Path(OUT, "summary.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(results, ensure_ascii=False, indent=2))

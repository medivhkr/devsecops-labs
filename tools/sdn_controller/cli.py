#!/usr/bin/env python3
import sys

import shot
from playwright.sync_api import sync_playwright

FOLDER = "/home/devasc/labs/devnet-src/ptna"
ROWS = "[...document.querySelectorAll('.terminal-wrapper .xterm-rows > div')].filter(row => row.textContent.trim())"
READY = ROWS + ".slice(-1).some(row => /([$#>:]|started\\.)$/.test(row.textContent.trim()))"
BOTTOM = ROWS + ".pop().getBoundingClientRect().bottom"


def session(page, lines):
    page.goto("{}/?folder={}".format(shot.EDITOR, FOLDER))
    page.wait_for_selector(".explorer-folders-view")
    page.wait_for_timeout(3000)
    page.keyboard.press("Control+B")
    page.keyboard.press("Control+Backquote")
    page.wait_for_function(READY)
    page.keyboard.press("F1")
    page.wait_for_selector(".quick-input-widget input")
    page.keyboard.type("Toggle Maximized Panel", delay=20)
    page.locator(".quick-input-list .monaco-list-row").filter(has_text="Toggle Maximized Panel").first.wait_for()
    page.keyboard.press("Enter")
    page.wait_for_timeout(1000)
    page.locator(".terminal-wrapper .xterm-screen").click()
    for line in lines:
        if line.startswith("@"):
            page.wait_for_function(shot.COMMAND_SHOWN, arg=line[1:])
            continue
        page.wait_for_function(READY)
        page.keyboard.type(line, delay=10)
        page.keyboard.press("Enter")
        page.wait_for_timeout(1500)
    page.wait_for_function(READY)


shot.as_devasc()
with sync_playwright() as play:
    chrome = play.chromium.launch(channel="chrome")
    window = chrome.new_page(viewport={"width": 1280, "height": 1000}, device_scale_factor=1.5)
    window.set_default_timeout(120000)
    session(window, sys.argv[2:])
    window.screenshot(path=shot.target(sys.argv[1]),
                      clip={"x": 0, "y": 0, "width": 1280, "height": window.evaluate(BOTTOM) + 16})
    chrome.close()

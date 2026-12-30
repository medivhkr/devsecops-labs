#!/usr/bin/env python3
import pathlib
import re
import subprocess
import time

import shot
from playwright.sync_api import sync_playwright

API = "http://localhost:58000/api/v1/"
ACCOUNT = '{\n"username": "cisco",\n"password": "cisco123!"'
PORT = pathlib.Path.home() / ".config/Postman/DevToolsActivePort"
TICKET = pathlib.Path.home() / "labs/devnet-src/ptna/ticket.txt"


def snap(page, name):
    page.wait_for_timeout(1000)
    shot.capture("postman_" + name)


def opened(page, number):
    request = page.locator(".requester-tab-content-container").nth(number)
    request.wait_for()
    return request


def tab(request, name):
    request.get_by_test_id("request-editor-tab--" + name).click()


def address(request, path):
    request.get_by_test_id("http-request-url-bar").click()
    request.page.keyboard.press("Control+A")
    request.page.keyboard.insert_text(API + path)
    tab(request, "params")


def send(request, code):
    request.get_by_test_id("send-request-button").get_by_text("Send").click()
    request.get_by_test_id("response-code").filter(has_text=code).wait_for()


def header(request, column, text):
    cell = request.locator(f".headers-editor .reference__0-{column}")
    cell.click()
    cell.locator("[contenteditable]").press_sequentially(text, delay=50)


def switch_layout(page):
    page.locator(".plugin__layout .sb__item__icon").click()
    page.mouse.move(640, 700)


def request_ticket(page):
    request = opened(page, 0)
    request.locator(".request-method-editor").click()
    snap(page, "method")
    page.locator(".request-methods-editor-dropdown-menu").get_by_text("POST", exact=True).click()
    address(request, "ticket")
    tab(request, "body")
    request.locator("label").filter(has_text=re.compile("^raw$")).click()
    request.locator(".request-body-raw-language-selector-dropdown .dropdown-button").click()
    snap(page, "body_type")
    page.locator(".request-body-raw-language-selector-dropdown").get_by_text("JSON", exact=True).click()
    request.locator(".request-body-raw-editor .monaco-editor").click()
    page.keyboard.insert_text(ACCOUNT)
    snap(page, "body")
    tab(request, "headers")
    request.locator(".headers-editor__preview-toggle").click()
    page.wait_for_timeout(1000)
    page.mouse.wheel(0, -1000)
    page.mouse.move(640, 700)
    snap(page, "content_type")
    request.locator(".headers-editor__preview-toggle").click()
    tab(request, "body")
    send(request, "201")
    snap(page, "ticket")
    return re.search(r'"serviceTicket":\s*"(\d+)"', request.locator(".response-viewer").inner_text())[1]


def request_devices(page, ticket):
    page.locator(".requester-tab-create").click()
    request = opened(page, 1)
    address(request, "network-device")
    tab(request, "headers")
    header(request, 0, "X-Auth-Token")
    header(request, 1, ticket)
    request.locator(".headers-editor__title").click()
    snap(page, "token")
    send(request, "200")
    snap(page, "network_device")
    switch_layout(page)
    snap(page, "network_device_full")
    switch_layout(page)


def request_hosts(page):
    box = page.locator(".requester-tab.is-active").bounding_box()
    menu_bar = page.evaluate("outerHeight - innerHeight")
    shot.pointer("mousemove", int((box["x"] + 60) * 1.5), int((box["y"] + 20 + menu_bar) * 1.5), "click", 3)
    page.wait_for_timeout(1000)
    shot.pointer("key", "Down", "Down")
    snap(page, "duplicate")
    shot.pointer("key", "Return")
    request = opened(page, 2)
    address(request, "host")
    tab(request, "headers")
    send(request, "200")
    switch_layout(page)
    snap(page, "host")


postman = subprocess.Popen(["/opt/Postman/app/postman", "--no-sandbox", "--force-device-scale-factor=1.5"],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
while not (PORT.exists() and PORT.read_text()):
    time.sleep(1)
with sync_playwright() as play:
    context = play.chromium.connect_over_cdp("http://127.0.0.1:" + PORT.read_text().split()[0]).contexts[0]
    window = context.pages[0] if context.pages else context.wait_for_event("page")
    window.set_default_timeout(20000)
    try:
        window.get_by_test_id("continue-with-lac").wait_for(timeout=60000)
        snap(window, "start")
        window.get_by_test_id("continue-with-lac").click()
        window.get_by_test_id("open-lac").click()
        window.locator("[class*=LightweightAPIClientBanner] button").click()
        snap(window, "new_request")
        number = request_ticket(window)
        TICKET.write_text(number + "\n")
        request_devices(window, number)
        request_hosts(window)
    except Exception:
        snap(window, "error")
        raise
postman.terminate()

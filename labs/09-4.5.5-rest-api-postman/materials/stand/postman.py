#!/usr/bin/env python3
import pathlib
import re
import subprocess
import time

import shot
from playwright.sync_api import sync_playwright

API = "http://library.demo.local/api/v1/"
BOOK = '{\n"id": 4,\n"title": "IPv6 Fundamentals",\n"author": "Rick Graziani",\n"isbn": "978 158144778"'
PORT = pathlib.Path.home() / ".config/Postman/DevToolsActivePort"


def snap(page, name):
    page.wait_for_timeout(1000)
    shot.capture("postman_" + name)


def tab(request, name):
    request.get_by_test_id("request-editor-tab--" + name).click()


def new_request(page, number, method, path):
    if number:
        page.locator(".requester-tab-create").click()
    request = page.locator(".requester-tab-content-container").nth(number)
    request.wait_for()
    request.locator(".request-method-editor").click()
    choice = page.locator(".request-methods-editor-dropdown-menu").get_by_text(method, exact=True).last
    choice.wait_for()
    if not number:
        snap(page, "methods")
    choice.click()
    request.get_by_test_id("http-request-url-bar").click()
    page.keyboard.press("Control+A")
    page.keyboard.insert_text(API + path)
    tab(request, "params")
    return request


def send(request, text):
    request.get_by_test_id("send-request-button").get_by_text("Send").click()
    request.get_by_test_id("response-code").filter(has_text="200").wait_for()
    request.locator(".response-viewer").filter(has_text=text).wait_for()


def fill(field, text):
    field.click()
    field.press_sequentially(text, delay=30)


def authorize(request, kind, *values):
    tab(request, "auth")
    request.locator(".auth-type-selector .dropdown-button").click()
    request.page.locator(".dropdown-menu-item--" + kind).click()
    for number, value in enumerate(values):
        fill(request.locator(".auth-input-group [contenteditable]").nth(number), value)
    request.locator(".auth-type-selector__label").click()


def parameter(request, row, *values):
    for column, value in enumerate(values):
        cell = request.locator(".urlparams-editor__params .reference__{}-{}".format(row, column))
        cell.click()
        cell.locator("[contenteditable]").press_sequentially(value, delay=50)


def get_token(page):
    request = new_request(page, 1, "POST", "loginViaBasic")
    authorize(request, "basic", "cisco", "Cisco123!")
    send(request, "token")
    snap(page, "basic_auth")
    return re.search(r'"token":\s*"([^"]+)"', request.locator(".response-viewer").inner_text())[1]


def add_book(page, token):
    request = new_request(page, 2, "POST", "books")
    authorize(request, "apikey", "X-API-KEY", token)
    snap(page, "api_key")
    tab(request, "body")
    request.locator("label").filter(has_text=re.compile("^raw$")).click()
    request.locator(".request-body-raw-language-selector-dropdown .dropdown-button").click()
    page.locator(".request-body-raw-language-selector-dropdown").get_by_text("JSON", exact=True).click()
    request.locator(".request-body-raw-editor .monaco-editor").click()
    page.keyboard.insert_text(BOOK)
    send(request, "IPv6 Fundamentals")
    snap(page, "post_book")


def list_again(page, request):
    page.locator(".requester-tab").first.click()
    page.locator(".plugin__layout .sb__item__icon").click()
    page.mouse.move(640, 700)
    send(request, "IPv6 Fundamentals")
    snap(page, "books_added")
    parameter(request, 0, "includeISBN", "true")
    parameter(request, 1, "sortBy", "author")
    request.locator(".urlparams-editor__title").first.click()
    send(request, "Allan Johnson")
    page.wait_for_timeout(3000)
    hint = page.get_by_text("Got it", exact=True)
    if hint.count():
        hint.click()
    snap(page, "params")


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
        window.get_by_test_id("continue-with-lac").click()
        window.get_by_test_id("open-lac").click()
        window.locator("[class*=LightweightAPIClientBanner] button").click()
        books = new_request(window, 0, "GET", "books")
        send(books, "IP Routing Fundamentals")
        snap(window, "get_books")
        add_book(window, get_token(window))
        list_again(window, books)
    except Exception:
        snap(window, "error")
        raise
postman.terminate()

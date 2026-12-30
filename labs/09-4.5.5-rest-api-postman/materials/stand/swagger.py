#!/usr/bin/env python3
import json

import shot
from playwright.sync_api import sync_playwright

SITE = "http://library.demo.local/"
BOOKS = (
    '{\n  "id": 4,\n  "title": "IPv6 Fundamentals",\n  "author": "Rick Graziani"\n}',
    '{\n  "id": 5,\n  "title": "31 Days Before Your CCNA Exam",\n  "author": "Allan Johnson"\n}',
)


def snap(page, name):
    page.mouse.move(1270, 700)
    page.wait_for_timeout(1000)
    shot.capture("swagger_" + name)


def show(page, method, path):
    block = page.locator(".opblock-" + method).filter(has=page.locator('[data-path="{}"]'.format(path)))
    block.locator(".opblock-summary").click()
    block.locator(".try-out__btn").click()
    return block


def execute(block):
    block.locator(".execute").click()
    block.locator(".live-responses-table .response-col_status").filter(has_text="200").wait_for()
    block.locator(".responses-wrapper").evaluate("node => node.scrollIntoView()")


def close(block):
    block.locator(".opblock-summary").click()


def add_book(block, book):
    block.locator("textarea.body-param__text").fill(book)
    execute(block)


def library(page, name):
    page.goto(SITE)
    page.wait_for_selector("#book-rows tr")
    snap(page, name)


def sign_in(block, page):
    block.locator(".execute").click()
    snap(page, "sign_in")
    shot.pointer("type", "cisco")
    shot.pointer("key", "Tab")
    shot.pointer("type", "Cisco123!")
    shot.pointer("key", "Return")
    answer = block.locator(".live-responses-table .microlight").first
    answer.wait_for()
    block.evaluate("node => node.scrollIntoView()")
    snap(page, "token")
    return json.loads(answer.inner_text())["token"]


def authorize(page, token):
    page.locator(".btn.authorize").click()
    window = page.locator(".modal-ux")
    window.locator("input").fill(token)
    snap(page, "authorize")
    window.locator(".auth-btn-wrapper .authorize").click()
    window.locator(".auth-btn-wrapper .btn-done").click()


with sync_playwright() as play:
    context = shot.browser(play)
    site = context.pages[0]
    site.set_default_timeout(30000)
    library(site, "library")
    with context.expect_page() as opened:
        site.get_by_role("link", name="here").click()
    docs = opened.value
    docs.set_default_timeout(30000)
    docs.wait_for_selector(".opblock-summary")
    snap(docs, "docs")

    books = show(docs, "get", "/books")
    execute(books)
    snap(docs, "get_books")
    books.locator('tr[data-param-name="includeISBN"] select').select_option("true")
    execute(books)
    snap(docs, "include_isbn")
    close(books)

    login = show(docs, "post", "/loginViaBasic")
    key = sign_in(login, docs)
    close(login)
    authorize(docs, key)

    post = show(docs, "post", "/books")
    add_book(post, BOOKS[0])
    snap(docs, "post_book")
    add_book(post, BOOKS[1])
    close(post)

    site.bring_to_front()
    library(site, "library_added")
    docs.bring_to_front()
    for method in ("get", "delete"):
        book = show(docs, method, "/books/{id}")
        book.locator('tr[data-param-name="id"] input').fill("4")
        execute(book)
        snap(docs, method + "_book")
        close(book)
    context.close()

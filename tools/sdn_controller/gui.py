#!/usr/bin/env python3
import sys

import shot
from playwright.sync_api import sync_playwright

ADDRESS = "http://192.168.101.254"
USER, PASSWORD = "cisco", "cisco123!"


def snap(page, name):
    shot.pointer("mousemove", 1910, 1190)
    page.wait_for_timeout(700)
    bottom = page.evaluate("""outerHeight - innerHeight + Math.max(...[...document.querySelectorAll("main > *, dialog[open]")]
        .map(item => item.getBoundingClientRect().bottom))""")
    shot.capture(name, min(800, bottom + 24))


def fill(page, fields):
    for label, value in fields.items():
        page.get_by_label(label, exact=True).fill(value)


def press(page, name):
    page.get_by_role("button", name=name, exact=True).click()


def follow(page, name):
    page.get_by_role("link", name=name, exact=True).click()


def menu(page, name):
    press(page, "Menu")
    follow(page, name)


def wait(page, text):
    page.locator("main, .toast").get_by_text(text, exact=True).first.wait_for(timeout=180000)


def icon(page, name):
    return page.locator("#map g").filter(has=page.get_by_text(name, exact=True)).locator("use")


def drag(page, name, x, y):
    box = icon(page, name).bounding_box()
    page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
    page.mouse.down()
    page.mouse.move(box["x"] + box["width"] / 2 + x, box["y"] + box["height"] / 2 + y, steps=15)
    page.mouse.up()


def setup(page):
    fill(page, {"Username": USER, "Password": PASSWORD, "Confirm Password": PASSWORD})
    snap(page, "user_setup")
    press(page, "SETUP")
    wait(page, "User Login")


def login(page):
    page.goto(ADDRESS + "/logout")
    fill(page, {"Username": USER, "Password": PASSWORD})
    snap(page, "user_login")
    press(page, "LOG IN")
    wait(page, "Dashboard")


def first_dashboard(page):
    snap(page, "dashboard_empty")
    press(page, "Menu")
    snap(page, "menu")


def credentials(page):
    menu(page, "Provisioning")
    follow(page, "CREDENTIALS")
    press(page, "+ CREDENTIAL")
    fill(page, {"Username": USER, "Password": PASSWORD, "Description": "admin credentials"})
    snap(page, "credentials_new")
    press(page, "OKAY")
    snap(page, "credentials")


def discovery(page):
    menu(page, "Provisioning")
    follow(page, "DISCOVERY")
    press(page, "+ DISCOVERY")
    fill(page, {"Name": "SWL1", "IP Address": "192.168.101.2"})
    page.get_by_label("CLI Credential List").select_option(label="cisco - admin credentials")
    snap(page, "discovery_new")
    press(page, "ADD")
    wait(page, "In Progress")
    snap(page, "discovery_progress")
    wait(page, "Completed")
    snap(page, "discovery_completed")


def devices(page):
    menu(page, "Provisioning")
    snap(page, "network_devices")
    follow(page, "SWL1")
    snap(page, "network_device_switch")
    follow(page, "NETWORK DEVICE")
    follow(page, "R3")
    snap(page, "network_device_router")


def hosts(page):
    menu(page, "Dashboard")
    snap(page, "dashboard")
    follow(page, "Host")
    snap(page, "hosts")
    follow(page, "PC1")
    snap(page, "host_details")


def topology(page):
    menu(page, "Assurance")
    follow(page, "TOPOLOGY")
    snap(page, "topology")
    icon(page, "R3").click()
    snap(page, "topology_device")
    drag(page, "SWR3", 60, -30)
    drag(page, "SWR4", -60, -30)
    drag(page, "NetworkController", 0, -90)
    snap(page, "topology_moved")


def path(page):
    menu(page, "Assurance")
    follow(page, "PATH TRACE")
    press(page, "+ PATH")
    fill(page, {"Source": "10.0.1.130", "Destination": "192.168.102.3"})
    snap(page, "path_new")
    press(page, "OKAY")
    snap(page, "path_list")
    page.get_by_role("row", name="192.168.102.3").click()
    wait(page, "Hop")
    page.get_by_role("row").last.scroll_into_view_if_needed()
    snap(page, "path_result")


def policy(page):
    menu(page, "Policy")
    snap(page, "qos")
    follow(page, "NETWORK SETTINGS")
    for name, fields in {"DNS": {"Domain Name": "example.com", "IP Address": "192.168.101.100"},
                         "NTP": {"IP Address": "192.168.101.100"}, "SYSLOG": {"IP Address": "192.168.101.100"}}.items():
        follow(page, name)
        fill(page, fields)
        press(page, "SAVE")
        wait(page, "Saved Successfully")
        snap(page, "settings_" + name.lower())


def push(page):
    menu(page, "Policy")
    follow(page, "NETWORK SETTINGS")
    press(page, "PUSH CONFIG")
    snap(page, "push_dialog")
    press(page, "OKAY")
    wait(page, "Saved Successfully")
    snap(page, "push_saved")


def docs(page):
    press(page, "Menu")
    snap(page, "docs_menu")
    follow(page, "API Docs")
    snap(page, "docs_methods")
    page.get_by_role("link", name="addTicket").click()
    snap(page, "docs_add_ticket")


STEPS = {step.__name__: step for step in (setup, login, first_dashboard, credentials, discovery, devices, hosts, topology,
                                          path, policy, push, docs)}

with sync_playwright() as play:
    window = shot.browser(play)
    page = window.pages[0]
    for name in sys.argv[1:]:
        try:
            page.goto(ADDRESS)
            shot.pointer("mousemove", 1880, 1180, "click", 1)
            STEPS[name](page)
        except Exception:
            shot.capture("error_" + name)
            raise
    window.close()

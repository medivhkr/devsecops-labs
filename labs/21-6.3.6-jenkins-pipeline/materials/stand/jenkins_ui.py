#!/usr/bin/env python3
import re
import subprocess
import sys

from playwright.sync_api import sync_playwright

import shot

BASE = "http://localhost:8080"
REPO = "https://github.com/medivhkr/sample-app.git"
TEST = """if curl http://172.17.0.1:5050/ | grep "You are calling me from 172.17.0.1"; then
   exit 0
else
   exit 1
fi"""
PIPELINE = """node {
   stage('Preparation') {
       catchError(buildResult: 'SUCCESS') {
          sh 'docker stop samplerunning'
          sh 'docker rm samplerunning'
       }
   }
   stage('Build') {
       build 'BuildAppJob'
   }
   stage('Results') {
       build 'TestAppJob'
   }
}"""


def snap(page, name, wait=1500):
    shot.pointer("mousemove", 1910, 1190)
    page.wait_for_timeout(wait)
    shot.capture(name)


def password():
    return subprocess.check_output(["docker", "exec", "jenkins_server", "cat", "/var/jenkins_home/secrets/initialAdminPassword"], text=True).strip()


def login(page):
    page.goto(BASE + "/login")
    page.click("input[name='j_username']")
    page.fill("input[name='j_username']", "admin")
    page.fill("input[name='j_password']", password())
    page.click("button[name='Submit']")
    page.wait_for_selector("text=New Item")


def setup(page):
    page.goto(BASE)
    page.wait_for_selector("#security-token", timeout=120000)
    page.click("#security-token")
    page.fill("#security-token", password())
    snap(page, "jenkins_unlock")
    page.click(".set-security-key")
    page.wait_for_selector(".install-recommended", timeout=120000)
    snap(page, "jenkins_plugins")
    page.click(".install-recommended")
    snap(page, "jenkins_installing", 8000)
    skip = page.locator(".skip-first-user")
    retry = page.locator(".retry")
    for _ in range(120):
        if skip.is_visible():
            break
        if retry.count() and retry.first.is_visible():
            retry.first.click()
        page.wait_for_timeout(5000)
    snap(page, "jenkins_first_user")
    skip.click()
    page.wait_for_selector(".save-configure-instance")
    snap(page, "jenkins_instance")
    page.click(".save-configure-instance")
    page.wait_for_selector(".install-done")
    snap(page, "jenkins_ready")
    page.click(".install-done")
    page.wait_for_selector("text=Welcome to Jenkins!")
    snap(page, "jenkins_dashboard")


def new_item(page, name, kind, picture):
    page.goto(BASE + "/view/all/newJob")
    page.click("input#name")
    page.fill("input#name", name)
    page.click("." + kind)
    snap(page, picture)
    page.click("#ok-button")
    page.wait_for_selector("textarea[name='description']", timeout=60000)


def type_into(page, selector, text):
    page.locator(selector).last.click()
    page.keyboard.press("Control+A")
    page.keyboard.insert_text(text)


def shell(page, text):
    page.get_by_role("button", name="Add build step").click()
    page.locator(".jenkins-dropdown__item").filter(has_text="Execute shell").click()
    page.wait_for_selector("textarea[name='command']", state="attached")
    page.wait_for_timeout(1500)
    rich = page.locator(".CodeMirror").count()
    type_into(page, ".CodeMirror" if rich else "textarea[name='command']", text)


def save(page):
    page.click("button[name='Submit']")
    page.wait_for_url("**/job/*/", timeout=60000)


def build_job(page, token):
    new_item(page, "BuildAppJob", "hudson_model_FreeStyleProject", "jenkins_new_build")
    page.fill("textarea[name='description']", "My first Jenkins job.")
    page.locator("label.jenkins-radio__label").filter(has_text=re.compile(r"^\s*Git\s*$")).click()
    page.wait_for_selector("input[name='_.url']")
    page.fill("input[name='_.url']", REPO)
    page.keyboard.press("Tab")
    page.locator(".credentials-add-menu").first.click()
    page.locator("[data-type='credentials-add-store-item']").first.click()
    page.locator(".jenkins-dialog .jenkins-choice-list__item").filter(has_text="Username with password").click()
    snap(page, "jenkins_credentials_type")
    page.click("#cr-dialog-next")
    page.wait_for_selector("#credentials-dialog-form input[name='_.username']")
    page.wait_for_timeout(1500)
    page.fill("#credentials-dialog-form input[name='_.username']", "medivhkr")
    page.fill("#credentials-dialog-form input[name='_.password']", token)
    page.fill("#credentials-dialog-form input[name='_.description']", "GitHub")
    snap(page, "jenkins_credentials")
    page.click("#cr-dialog-submit")
    page.wait_for_selector("select[name='_.credentialsId'] option:has-text('medivhkr')", state="attached")
    select = page.locator("select[name='_.credentialsId']").first
    select.select_option(index=select.locator("option").count() - 1)
    page.wait_for_timeout(4000)
    page.locator("input[name='_.url']").scroll_into_view_if_needed()
    snap(page, "jenkins_build_scm")
    shell(page, "bash ./sample-app.sh")
    page.locator("textarea[name='command']").locator("xpath=..").scroll_into_view_if_needed()
    snap(page, "jenkins_build_step")
    save(page)


def test_job(page):
    new_item(page, "TestAppJob", "hudson_model_FreeStyleProject", "jenkins_new_test")
    page.fill("textarea[name='description']", "My first Jenkins test.")
    page.locator("label").filter(has_text="Build after other projects are built").first.click()
    page.wait_for_selector("input[name='_.upstreamProjects']")
    page.fill("input[name='_.upstreamProjects']", "BuildAppJob")
    page.keyboard.press("Tab")
    page.locator("input[name='_.upstreamProjects']").scroll_into_view_if_needed()
    snap(page, "jenkins_test_trigger")
    shell(page, TEST)
    page.locator("textarea[name='command']").locator("xpath=..").scroll_into_view_if_needed()
    snap(page, "jenkins_test_step")
    save(page)


def pipeline_job(page):
    new_item(page, "SamplePipeline", "org_jenkinsci_plugins_workflow_job_WorkflowJob", "jenkins_new_pipeline")
    page.wait_for_selector(".ace_content")
    type_into(page, ".ace_content", PIPELINE)
    page.locator(".ace_editor").scroll_into_view_if_needed()
    snap(page, "jenkins_pipeline_script")
    save(page)


def finished(page, job):
    reply = page.request.get("{}/job/{}/lastBuild/api/json?tree=number,building,result".format(BASE, job))
    return reply.json() if reply.ok else {"building": True, "number": 0}


def run(page, job, picture, watch):
    before = finished(page, watch)["number"]
    page.goto("{}/job/{}/".format(BASE, job))
    page.get_by_text("Build Now", exact=True).first.click()
    for _ in range(180):
        page.wait_for_timeout(2000)
        state = finished(page, watch)
        if state["number"] > before and not state["building"]:
            break
    print(watch, state)
    page.goto("{}/job/{}/".format(BASE, job))
    snap(page, picture, 3000)
    page.goto("{}/job/{}/lastBuild/console".format(BASE, watch))
    page.wait_for_timeout(1500)
    page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    snap(page, picture + "_console")
    page.goto(BASE)
    snap(page, picture + "_dashboard")


def main():
    shot.as_devasc()
    action, args = sys.argv[1], sys.argv[2:]
    with sync_playwright() as play:
        context = shot.browser(play)
        page = context.pages[0]
        page.set_default_timeout(45000)
        try:
            if action != "setup":
                login(page)
            {"setup": setup, "build": build_job, "test": test_job, "pipeline": pipeline_job, "run": run}[action](page, *args)
        except Exception:
            shot.capture("error_" + action)
            open("/var/lib/shots/error_{}.html".format(action), "w").write(page.content())
            raise
        finally:
            context.close()


if __name__ == "__main__":
    main()

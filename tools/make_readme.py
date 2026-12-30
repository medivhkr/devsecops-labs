#!/usr/bin/env python3
import json
import os
import re

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SLUG = "medivhkr/devsecops-labs"
GH = "https://github.com/" + SLUG

MODULES = [
    ("1", "Модуль 1. Введение в курс"),
    ("2", "Модуль 2. Среда разработки DevNet"),
    ("3", "Модуль 3. Разработка и проектирование программного обеспечения"),
    ("4", "Модуль 4. Понимание и использование API"),
    ("5", "Модуль 5. Основы сетей"),
    ("6", "Модуль 6. Развёртывание приложений и безопасность"),
    ("7", "Модуль 7. Инфраструктура и автоматизация"),
    ("8", "Модуль 8. Платформы Cisco и разработка"),
]

PROTOCOLS = {
    "outputs-install": "установка",
    "outputs": "протокол",
    "outputs-vi": "редактор vi",
    "outputs-osm": "протокол",
}


def lab_rows():
    rows = []
    for folder in sorted(os.listdir(os.path.join(REPO, "labs"))):
        m = re.match(r"\d+-([\d.]+)-", folder)
        if not m:
            continue
        lab = m.group(1)
        rep = os.path.join(REPO, "labs", folder, "report", "report.json")
        title = ""
        if os.path.exists(rep):
            spec = json.load(open(rep, encoding="utf-8"))
            title = " ".join(spec.get("title_ru_lines", []))
        pdf = "reports/lab-{}.pdf".format(lab)
        docx = "reports/lab-{}.docx".format(lab)
        has_pdf = os.path.exists(os.path.join(REPO, pdf))
        wfdir = os.path.join(REPO, ".github", "workflows")
        wfs = sorted(f for f in os.listdir(wfdir) if "lab: {}\n".format(folder) in open(os.path.join(wfdir, f), encoding="utf-8").read())
        def badge(wf):
            text = open(os.path.join(wfdir, wf), encoding="utf-8").read()
            if "push:" not in text:
                return "[запуск вручную]({}/actions/workflows/{})".format(GH, wf)
            return "[![{0}]({1}/actions/workflows/{2}/badge.svg)]({1}/actions/workflows/{2})".format(lab, GH, wf)
        badges = " ".join(badge(wf) for wf in wfs)
        protos = []
        for out, label in PROTOCOLS.items():
            if os.path.exists(os.path.join(REPO, "labs", folder, out, "transcript.txt")):
                protos.append("[{}](labs/{}/{}/transcript.txt)".format(label, folder, out))
        page = os.path.join(REPO, "labs", folder)
        links = []
        if os.path.isdir(os.path.join(page, "materials")):
            links.append("[материалы](labs/{}/materials)".format(folder))
        if any(os.path.isdir(os.path.join(page, out, "files", "shots")) for out in os.listdir(page) if out.startswith("outputs")):
            links.append("[снимки](labs/{}#снимки-экрана)".format(folder))
        rows.append({
            "lab": "[{}](labs/{})".format(lab, folder), "title": title, "module": lab.split(".")[0],
            "report": "[PDF]({}) · [DOCX]({})".format(pdf, docx) if has_pdf else "в работе",
            "materials": " · ".join(links) or "—",
            "protocol": "<br>".join(protos) if protos else "—",
            "badge": badges or ("[локальный стенд](tools/csr1000v)" if protos else "—"),
        })
    return rows


def main():
    rows = lab_rows()
    out = []
    out.append("# Developer Security Operations: лабораторные работы\n")
    out.append("Кыргызский государственный технический университет им. И. Раззакова, Институт информационных технологий,")
    out.append("кафедра «Обеспечение безопасности информационных систем».\n")
    out.append("Выполнил: студент группы БИС-2-23 **Азаматов Адис**. Курс: Cisco DevNet Associate v1.0. Бишкек, 2026.\n")
    out.append("[![Проверки безопасности]({0}/actions/workflows/security.yml/badge.svg)]({0}/actions/workflows/security.yml)\n".format(GH))
    out.append("## Работы\n")
    for mod, name in MODULES:
        mrows = [r for r in rows if r["module"] == mod]
        if not mrows:
            continue
        out.append("### {}\n".format(name))
        out.append("| № | Тема | Отчёт | Материалы и снимки | Протокол выполнения | Прогон в CI |")
        out.append("|---|------|-------|------------------|---------------------|-------------|")
        for r in mrows:
            out.append("| {lab} | {title} | {report} | {materials} | {protocol} | {badge} |".format(**r))
        out.append("")
    out.append(open(os.path.join(REPO, "tools", "README_body.md"), encoding="utf-8").read())
    open(os.path.join(REPO, "README.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("README.md written,", len(rows), "labs")


if __name__ == "__main__":
    main()

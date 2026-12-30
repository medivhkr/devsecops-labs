#!/usr/bin/env python3
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SLUG = "medivhkr/devsecops-labs"
GH = shutil.which("gh") or r"C:\Program Files\GitHub CLI\gh.exe"
IGNORED = ("raw.log", "*.key", "*.pem", "id_rsa*", "id_ecdsa*", "id_ed25519*", "*.p12", "*.pfx", "error_*")
RUN = """# Протокол выполнения

Файлы в этом каталоге получены при реальном выполнении сценария `{scenario}` {place}.

{link}- Дата записи протокола (UTC): {date}

{content}
"""
TERMINAL = "`transcript.txt` содержит сессию терминала целиком, `steps/` - вывод по шагам, `files/` - файлы, созданные в работе."
SHOTS = "`files/shots/` содержит снимки экрана, сделанные в этом прогоне."


def gh(*args):
    return subprocess.check_output([GH, *args], encoding="utf-8")


def download(folder, branch, target, suffix):
    workflow = [p.name for p in sorted((REPO / ".github" / "workflows").glob("lab-*.yml"))
                if "lab: {}\n".format(folder) in p.read_text(encoding="utf-8")][-1]
    run = json.loads(gh("run", "list", "-R", SLUG, "--workflow", workflow, "--branch", branch,
                        "--status", "success", "--limit", "1", "--json", "databaseId"))[0]["databaseId"]
    gh("run", "download", str(run), "-R", SLUG, "-D", target)
    print(folder, "run", run)
    return Path(target, folder + suffix), workflow


def store(folder, suffix, source, workflow):
    outputs = REPO / "labs" / folder / ("outputs" + suffix)
    shutil.rmtree(outputs, ignore_errors=True)
    shutil.copytree(source, outputs, ignore=shutil.ignore_patterns(*IGNORED))
    date = json.loads((outputs / "steps.json").read_text(encoding="utf-8"))["finished"][:19] + "Z"
    if workflow:
        place = "в GitHub Actions"
        link = "- Прогоны сценария: https://github.com/{}/actions/workflows/{}\n".format(SLUG, workflow)
    else:
        place = "на локальном стенде с маршрутизатором Cisco CSR1000v"
        link = "- Стенд: [tools/csr1000v](../../../tools/csr1000v)\n"
    transcript = outputs / "transcript.txt"
    content = TERMINAL
    if not transcript.stat().st_size:
        transcript.unlink()
        content = SHOTS
    (outputs / "RUN.md").write_text(RUN.format(scenario="scenario{}.yml".format(suffix), place=place, link=link, date=date, content=content), encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folders", nargs="+")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--source", type=Path)
    parser.add_argument("--variant")
    args = parser.parse_args()
    suffix = "-" + args.variant if args.variant else ""
    for folder in args.folders:
        if args.source:
            store(folder, suffix, args.source / folder, None)
            continue
        with tempfile.TemporaryDirectory() as target:
            store(folder, suffix, *download(folder, args.branch, target, suffix))


if __name__ == "__main__":
    main()

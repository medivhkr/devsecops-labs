# 3.3.11 Software Version Control with Git: заметки к сценарию

## Среда

Основной сценарий идёт в `env: container`: контейнер ubuntu:20.04, как ВМ DEVASC (bash 5.0, Git 2.25.1,
пользователь devasc, имя хоста labvm). Службы и systemd не нужны: работа идёт в терминале, с GitHub связь по SSH.
Снимки VS Code и страниц GitHub делает второй сценарий, `scenario-gui.yml`, в `env: vm` (Ubuntu 24.04).
Запуск в CI: workflow `.github/workflows/lab-3.3.11.yml` (`lab: 05-3.3.11-git-version-control`), только вручную
(`workflow_dispatch`). Задание `lab` с основным сценарием включается флажком, задание `gui` со снимками выполняется
всегда. Секрет `DEVASC_STUDY_TEAM_KEY` передаёт в `prepare.sh` общий `_run-lab.yml`.

## Соответствие методичке

Шаги идут в порядке методички, `title` каждого шага начинается с «Part N Step M». Part 1 (запуск ВМ)
заменён контейнером CI, снимки сделаны на ВМ Ubuntu 24.04. Part 2 Step 1: терминал открывает labrun,
в нём выводятся ОС, имя хоста и версия Git. Part 7 Steps 1–3 (учётная запись, вход, создание
репозитория) выполнены заранее в веб-интерфейсе GitHub: к началу основного прогона репозиторий
`medivhkr/devasc-study-team` создан и пуст. В протокол эти шаги не входят.

## Снимки VS Code и GitHub (`scenario-gui.yml`)

Прогон 30.12.2026, снимки лежат в `outputs-gui/files/shots/`. `vscode_conflict` относится к Part 6 Step 11–12:
файл с конфликтом открыт в VS Code (code-server), в его терминале выполнены `git merge test` и `git status`.
Репозиторий до слияния на ВМ создаёт `src/branches.sh`: те же пять фиксаций, но без ветки feature и с другими
хешами (90cb191 в master, fd554e1 в test). `github_repository` относится к Part 7 Step 12a, `github_file` к Step 12b,
обе страницы открыты в Google Chrome.

## Отличия от методички

1. Идентичность Git: `user.name "Adis Azamatov"` и `user.email 147084862+medivhkr@users.noreply.github.com`
   (noreply-адрес GitHub) вместо `SampleUser` / `sample@example.com`. Методичка разрешает сразу указать
   данные GitHub, а в Part 7 Step 7c требует записать в `user.name` имя пользователя GitHub (`medivhkr`).
   На стенде команды шага 7c повторяют прежние значения, имя студента оставлено: по нему виден автор
   фиксации, а GitHub связывает её с учётной записью по адресу почты.
   С noreply-адресом push не отклоняется ошибкой GH007.
2. `ls` в домашнем каталоге показывает только `labs`: в контейнере нет рабочего стола.
   `git config --list` дополнительно показывает `init.defaultbranch=master` (его задаёт
   `lab-env/setup-labvm.sh`; Git 2.25 этот параметр не читает, ветка по умолчанию и так master).
3. В `shell_init` задано `GIT_PAGER=cat`: `git log`, `git diff`, `git branch` выводят всё сразу,
   нажимать `q` не нужно. `GIT_EDITOR=true` только страхует: все фиксации идут с `-m`.
4. Part 4 Step 5b: `git diff HEAD~1 HEAD` вместо `git diff <ID первой> <ID второй>`, потому что
   идентификаторы фиксаций до прогона неизвестны. HEAD~1 здесь первая фиксация, HEAD вторая.
5. Part 6 Step 13: vim не входит в набор пакетов стенда (`lab-env/setup-labvm.sh`), поэтому вместо
   правки в нём (dd на четырёх строках, `:wq`) файл записывается шагом `write_file` с тем же
   результатом: строка DevNet и две общие строки. Затем `git add` и `git commit -a -m` (Step 15).
   В VS Code файл с конфликтом только открыт, правки в нём не было.
6. Part 7 Step 3b: репозиторий публичный (Public), а не закрытый (Private), чтобы преподаватель мог
   открыть его по ссылке из `README.md` репозитория devsecops-labs.
7. Part 7 Steps 8a и 11: в методичке адрес `https://github.com/...`, а вместо пароля вводится персональный
   токен (Personal Access Token) с полным набором прав `repo`. Такой токен открывает все репозитории
   учётной записи, поэтому используются SSH-адрес `git@github.com:medivhkr/devasc-study-team.git` и ключ
   развёртывания (deploy key) с правом записи только в этот репозиторий. Ключ приходит из секрета
   `DEVASC_STUDY_TEAM_KEY`: `prepare.sh` пишет его в `/home/devasc/.ssh/id_ed25519` (600) и добавляет
   ключи github.com через `ssh-keyscan`. Ключ в протокол и журнал CI не выводится.
8. Part 7 Step 8b: `git remote --verbose`, как в методичке (то же, что `git remote -v`).
9. Part 7 Step 11: добавлена проверка `ssh -T git@github.com` (код возврата 1 — норма, GitHub не даёт
   оболочку). `git push -u origin master` вместо `git push origin master`: `-u` связывает master
   с origin/master. Запросов имени и пароля, на которые в методичке отвечают именем и токеном, нет.
10. Part 7 Step 12: страницы репозитория и файла открыты по прямым адресам без входа в учётную запись,
    а не через список Repositories. В основном сценарии содержимое репозитория проверяют `git ls-remote origin`,
    `git clone` в `/tmp`, `ls` и `cat`, этих команд в методичке нет.
11. Ожидаемые ненулевые коды возврата: `git merge test` (1, конфликт), `git log` в пустом
    репозитории (128), `ssh -T` (1). Хеши, даты и права файлов (umask 022) отличаются от примеров.

## Проверка протокола и повторный прогон

- Журнал шага «Подготовка стенда»: `Ключ установлен: 256 SHA256:... (ED25519)` и
  `OK: репозиторий доступен по ключу и пуст`. Без ключа шаги ssh/push/ls-remote/clone
  завершатся с `Permission denied (publickey)`.
- Шаг `push`: строка `* [new branch]      master -> master`; шаг `cat_clone`: три строки файла.
- `outputs-gui`: 5 шагов, все с кодом 0. На `vscode_conflict` те же семь строк файла, что в шаге `cat_conflict`,
  на `github_file` те же три строки, что в шаге `cat_clone`.
- Повторный прогон: в репозитории уже будет master от прошлого прогона, и push будет отклонён
  (другая история). Перед повтором репозиторий нужно пересоздать пустым и снова добавить
  в него deploy key, потому что ключ привязан к репозиторию. Заданию `gui` пустой репозиторий не нужен.

# 6.3.6 Lab - Build a CI/CD Pipeline Using Jenkins: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04). Скрипт `lab-env/setup-labvm.sh --vm` создаёт на ней пользователя
devasc и каталог `~/labs/devnet-src`, имя хоста меняет на labvm. Docker работает на самой ВМ, Jenkins
и приложение запускаются в контейнерах.

До начала записи протокола `prepare.sh`:

- запускает `tools/shots/setup.sh` (code-server и виртуальный экран Xvfb) и копирует `src/jenkins_ui.py`
  в `/usr/local/bin/jenkins-ui`;
- добавляет devasc в группу `docker`, записывает в `/etc/docker/daemon.json` параметр
  `containerd-snapshotter: false`, перезапускает Docker и удаляет образы, которые уже были на ВМ;
- кладёт файлы приложения с портом 8080 в `~/labs/devnet-src/jenkins/sample-app`;
- записывает ключ развёртывания из секрета `SAMPLE_APP_KEY` в `~/.ssh/id_ed25519`, а временный токен задания
  GitHub Actions в `/run/github-token`;
- удаляет в репозитории `medivhkr/sample-app` ветку master, если она осталась от прошлого прогона.

С веб-интерфейсом Jenkins работает сценарий Playwright `src/jenkins_ui.py` в Google Chrome. Он проходит мастер
установки, создаёт три задания, нажимает Build Now и сохраняет снимки страниц. Пароль администратора
сценарий читает из контейнера командой `docker exec`.

## Расположение контейнеров

```
ВМ labvm (GitHub Actions, Ubuntu 24.04)
|
+-- демон Docker, сокет /var/run/docker.sock <------------+
    |                                                     |
    +-- контейнер jenkins_server, порт 8080               |
    |     Jenkins 2.580.3 и рабочие каталоги заданий      |
    |     BuildAppJob: docker build, docker run ----------+
    |     SamplePipeline: docker stop, docker rm ---------+
    |
    +-- контейнер samplerunning, порт 5050
          приложение Flask из образа sampleapp
```

В контейнер Jenkins передаются с ВМ программа `docker` и сокет, поэтому `samplerunning` появляется рядом
с `jenkins_server`. Задания Jenkins при этом управляют Docker всей ВМ.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | `lab-env/setup-labvm.sh`, `prepare.sh` |
| Part 2 Step 1 | репозиторий создан до прогона |
| Part 2 Step 2 | `git_name`, `git_email` |
| Part 2 Step 3 | `cd`, `init` |
| Part 2 Step 4 | `remote` |
| Part 2 Step 5 | `add_1`, `status_1`, `commit_1`, `push_1`, снимок `github_first` |
| Part 3 Steps 1-2 | `port_py`, `port_sh`, снимки `vscode_sample_app`, `vscode_sample_sh` |
| Part 3 Step 3 | `build_local`, `wait_local`, `curl_local`, снимок `web_app_5050`, `stop_local` |
| Part 3 Step 4 | `add_2`, `status_2`, `commit_2`, `push_2`, снимок `github_commits` |
| Part 4 Step 1 | `pull` |
| Part 4 Step 2 | `run_jenkins` |
| Part 4 Step 3 | `wait_jenkins`, `jenkins_log`, `exec_password` |
| Part 4 Step 4 | команд нет, схема приведена выше |
| Part 5 | `ui_setup` |
| Part 6 Steps 1-2 | `ui_build` |
| Part 6 Steps 3-5 | `ui_run_build`, `pass_var`, `console_build`, `ps_two` |
| Part 6 Step 6 | снимок `web_app_jenkins` |
| Part 7, остановка контейнера | `stop_7`, `rm_7` |
| Part 7 Steps 1-3 | `ui_test` |
| Part 7 Steps 4-5 | `ui_run_test`, `console_test` |
| Part 8 Steps 1-2 | `ui_pipeline` |
| Part 8 Steps 3-4 | `ui_run_pipeline`, `console_pipeline` |
| сверх методички | `ps_end`, `git_log` |

## Отличия от методички

- Репозиторий `medivhkr/sample-app` открытый, в методичке он Private. Преподаватель может посмотреть его
  по ссылке, секретов в коде нет.
- В репозитории заранее есть ветка main с `README.md`. Поэтому на снимке `github_first` две ветки и строка
  «1 commit ahead of and 1 commit behind main».
- `git push` идёт по SSH с ключом развёртывания, который может писать только в этот репозиторий. В методичке
  адрес HTTPS, имя пользователя и личный токен. С 13 августа 2021 года GitHub не принимает пароль
  учётной записи при операциях Git.
- В форму учётных данных Jenkins вместо личного токена введён `GITHUB_TOKEN`. Он даёт только чтение
  и действует до конца задания GitHub Actions.
- Порт меняет `sed`, в code-server файлы открываются только для снимков.
- После проверки на порту 5050 контейнер останавливается командой `docker stop` и удаляется командой
  `docker rm`. Ctrl+C из методички на него не действует, потому что скрипт запускает его с ключом `-d`.
- Jenkins запущен в фоне, его вывод записан в `~/jenkins.log`. Из этого файла шаг `jenkins_log` берёт пароль.
- Задание BuildAppJob второй раз запущено кнопкой Build Now на его странице, в методичке кнопкой на главной.
- Интерфейс Jenkins 2.580.3 не совпадает с описанием в методичке. На странице Configure вместо вкладок меню
  слева, разделы называются Triggers и Build Steps, окно Add Credentials состоит из двух шагов.
- Страница 172.17.0.1:5050 в конце Part 7 в браузере не открывалась, в методичке этот шаг необязательный.
- Таблицы Stage View нет, вместо неё в Jenkins установлен плагин Pipeline Graph View. Страница Stages
  не открывалась, этапы видны в журнале `44_console_pipeline.txt`.
- На ВМ образ собирает BuildKit (шаги от `[1/5]` до `[5/5]`). В контейнере Jenkins нет дополнения buildx,
  и там работает старый сборщик с шагами `Step N/14`.
- Параметр `containerd-snapshotter: false` включает классическое хранилище образов. До версии Docker Engine 29.0
  оно использовалось по умолчанию, в том числе в 2020–2022 годах, которыми датирована методичка.
- В фиксациях 45 и 32 добавленные строки, в образцах методички 46 и 33. Текста `index.html` и `style.css`
  в методичке нет, лишняя строка, вероятно, в одном из них.

Шагов сборки в Jenkins 14 вместо 7, потому что после `git add *` в репозиторий попал каталог `tempdir`,
а `sample-app.sh` дописывает строки в готовый Dockerfile оператором `>>`. Для исправления нужно записывать первую
строку через `>`, внести `tempdir` в `.gitignore` и убрать его из репозитория командой
`git rm -r --cached tempdir`. В работе эти правки не вносились, в `sample-app.sh` изменён только порт.

## Повторный прогон

Workflow `.github/workflows/lab-6.3.6.yml` запускается вручную (`workflow_dispatch`). После работы веткой
по умолчанию в `medivhkr/sample-app` назначена master, а такую ветку GitHub удалить не даёт. Перед новым прогоном
веткой по умолчанию нужно выбрать main, иначе `prepare.sh` остановится с ошибкой. После прогона
снова выбирается master.

## Проверка протокола

- Выполнено 46 шагов, код возврата у всех 0. Прогон 29.12.2026 с 19:16:18 до 19:20:38 UTC.
- Фиксации 3a54e5b и 62931e0, образ sampleapp из Jenkins b8f279902382.
- BuildAppJob выполнено три раза, TestAppJob два, SamplePipeline один, все со статусом SUCCESS.
- `stop_local` длился 10,19 с, `stop_7` 10,18 с. Приложение не завершается по SIGTERM, и Docker ждёт 10 с.

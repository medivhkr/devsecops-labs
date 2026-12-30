# 6.2.7 Lab - Build a Sample Web App in a Docker Container: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04), Docker работает на самой ВМ. Под DEVASC её настраивает
`lab-env/setup-labvm.sh --vm` (пользователь devasc, имя хоста labvm, каталог `~/labs/devnet-src`).

До записи протокола `prepare.sh` делает следующее:

- запускает `tools/shots/setup.sh`, который готовит code-server и виртуальный экран Xvfb для снимков;
- добавляет devasc в группу `docker`, чтобы команды `docker` работали без `sudo`;
- записывает в `/etc/docker/daemon.json` параметр `containerd-snapshotter: false` и перезапускает Docker;
- командой `docker image prune -af` удаляет образы, не занятые контейнерами, поэтому шаг `images`
  показывает только `sampleapp`;
- создаёт `templates/index.html` и `static/style.css` с текстом из методички (в курсе они уже лежат
  в `sample-app`), а также пустые `sample_app.py` и `sample-app.sh`.

Переменная `PIP_BREAK_SYSTEM_PACKAGES=1` из `shell_init` разрешает pip менять системную установку Python.
Без неё pip в Ubuntu 24.04 останавливается с ошибкой `externally-managed-environment`.
В протоколе этой ошибки нет, потому что переменная задана до первого шага.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | `lab-env/setup-labvm.sh`, `prepare.sh` |
| Part 2 Step 1 | `cd_app`, `touch` |
| Part 2 Steps 2-5 | `user_input`, снимок `vscode_user_input` |
| Part 2 Step 6 | `run_user_input` |
| Part 2 Step 7 | `ls_before`, `chmod`, `ls_after` |
| Part 2 Steps 8-9 | `mv`, `run_direct` |
| Part 2 Step 10 | команд нет, самостоятельный поиск примеров |
| Part 3 Step 1 | `pip_flask` |
| Part 3 Steps 2-6 | `app_v1`, снимок `vscode_app_v1` |
| Part 3 Steps 7-9 | `run_app_v1`, `wait_v1`, `curl_v1`, снимок `web_v1`, `stop_v1` |
| Part 4 Step 1 | `cat_html`, `cat_css`, снимок `vscode_index` |
| Part 4 Step 2 | `app_v2`, снимок `vscode_app_v2` |
| Part 4 Steps 3-5 | `run_app_v2`, `wait_v2`, `curl_v2`, снимок `web_v2`, `stop_v2` |
| Part 5 Steps 1-6 | `build_script`, снимок `vscode_build_script` |
| Part 6 Step 1 | `run_build` |
| Part 6 Step 2a-c | `ls_tempdir`, `cat_dockerfile`, снимок `vscode_dockerfile`, `ps_file` |
| Part 6 Step 2d-e | `curl_docker`, снимок `web_docker`, `ip_address` |
| Part 6 Step 3 | `exec` |
| Part 6 Step 4a | `stop`, `ps_stopped`, снимок `web_stopped` |
| Part 6 Step 4b | `start` |
| Part 6 Step 4c | `stop_again`, `rm`, `ps_empty` |
| сверх методички | `ps_started`, `images` |

## Отличия от методички

- Файлы с кодом записывает сценарий (`write_file`), в nano и VS Code они не набирались. В code-server
  готовые файлы открываются для снимков.
- Терминал один, второго окна для `curl` нет. Сервер запускается в фоне (`&`), затем возвращается командой
  `fg` и останавливается Ctrl+C. Поэтому в `16_curl_v1.txt`, `18_stop_v1.txt`, `26_curl_v2.txt` и
  `28_stop_v2.txt` строки журнала стоят между приглашением и командой.
- Первый `GET /` в журнале обеих версий оставляют шаги `wait_v1` и `wait_v2`, которые ждут, пока сервер
  ответит на порту 8080.
- После `</html>` в ответе `curl` приглашение в методичке остаётся на той же строке. В протоколе вывод
  каждого шага сохраняется отдельно, поэтому приглашение начинается с новой строки.
- Страницы открываются в Google Chrome вместо Chromium, на вопрос скрипта вводится Adis вместо Bob.
- Версии не закреплены. На ВМ поставлен Flask 3.1.3, в образце вывода методички 1.1.2. Версия Flask внутри
  образа не видна, сообщений pip в выводе BuildKit нет.
- Сборку выполняет BuildKit, поэтому в протоколе шаги от `[1/5]` до `[5/5]`, а не от `Step 1/7` до
  `Step 7/7`. Отдельных шагов для `EXPOSE` и `CMD` он не показывает.
- `CMD` записан так же, как в методичке, и сборщик выводит предупреждение `JSONArgsRecommended`. Каждый
  `docker stop` длится 10 с, после первого контейнер остаётся с кодом 137. Такой же код в образце методички.
- Docker переключён на классическое хранилище образов, с которым работали версии времён методички.
- Межсетевой экран ВМ не настраивается. Открытие порта упомянуто только в заголовке Part 3 Step 1,
  команды для него в методичке нет.
- В выводе `ls -l` после прав стоит `+` (записи ACL), в методичке его нет. Сценарий и `prepare.sh` ACL
  не задают, источник этих записей по протоколу не виден.
- Файл `running.txt` выведен командой `cat` в тот же терминал, и строки в `35_ps_file.txt` перенесены.
  Без переносов он лежит в `outputs/files/sample-app/running.txt`.
- Сообщения `echo` о создании каталогов в `sample-app.sh` не добавлены, каталоги `/etc` и `/bin` внутри
  контейнера не просматривались. В методичке оба действия необязательны.

В отчёте исправлены неточности методички: смысл `host="0.0.0.0"` (сервер слушает все адреса ВМ, а не только
локальный), порядок портов в `-p` (первым идёт порт хоста), назначение `docker ps -a` (выводит
и остановленные контейнеры), роль `CMD` при сборке (программа в этот момент не запускается) и причина
паузы при `docker stop`.

## Проверка протокола

- Выполнено 48 шагов, четыре из них записывают файлы. У остальных 44 код возврата 0, тайм-аутов нет.
- `run_build` длился 17,34 с, `stop` 10,16 с, `stop_again` 10,15 с.
- Адрес клиента в ответе приложения 127.0.0.1 при запуске на ВМ (`curl_v1`, `curl_v2`) и 172.17.0.1
  в контейнере (`curl_docker`).

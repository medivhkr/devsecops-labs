# 1.1.2 Install the Virtual Machine Lab Environment: заметки к сценарию

Среда: `container` (ubuntu:20.04, имя хоста `labvm`, пользователь `devasc`). ВМ DEVASC построена на
Ubuntu 20.04 с Python 3.8 и Ansible 2.9.6 из apt, контейнер совпадает с ней по ОС и инструментам.
Службы systemd в этой работе не нужны.

Программы с окнами открывает второй сценарий, `scenario-gui.yml`, в среде `vm` (Ubuntu 24.04), его результат
лежит в `outputs-gui/`. Оба протокола записаны 29.12.2026.

Работа почти целиком графическая: установка VirtualBox, импорт ВМ DEVASC, рабочий стол MATE,
Packet Tracer, регистрация в DevNet, GitHub и Webex через браузер, Webex Teams. Из программ с окнами в CI открыты
VS Code, браузер и Postman, остальное не выполняется и не имитируется. Лабораторную ВМ вместо импорта образа
собирает сценарий `lab-env/setup-labvm.sh`, а запись проверяет, что эта среда соответствует ВМ DEVASC и что
учётная запись GitHub студента существует.

## Соответствие методичке

| Методичка | Шаги сценария | Что сделано |
|---|---|---|
| Part 1 Step 1: установка VirtualBox | `host_platform`, `host_resources` | VirtualBox не ставился. Показано, на чём работает стенд (ядро хоста, контейнер Docker), и ресурсы хоста рядом с требованиями методички (4 ГБ RAM, 15 ГБ диска) |
| Part 1 Step 2: импорт ВМ DEVASC | `setup_script` | Образ не импортировался. Показан сценарий сборки среды `lab-env/setup-labvm.sh` (его копия в `~/lab-env/`) |
| Part 2 a: запуск ВМ | `os_release`, `user_host` | Версия ОС, пользователь `devasc`, имя хоста `labvm` |
| Part 2 b, c: EULA Packet Tracer, всплывающие окна | нет | Не выполнялось: нет рабочего стола и Packet Tracer |
| Part 2 d: терминал, VS Code, Packet Tracer, Chromium, Postman | `tool_versions`, `venv_*`; в `scenario-gui.yml` `versions`, `shot_vscode`, `shot_browser`, `shot_postman` | Терминал: версии python3, pip3, git, ansible; создание, активация и выход из venv. На ВМ Ubuntu 24.04 открыты VS Code (code-server), Postman и Google Chrome (вместо Chromium). Packet Tracer не запускался |
| Part 2 e: меню Places, System, All applications | `home_layout` | Только домашний каталог и `~/labs/devnet-src` в терминале |
| Part 3 Step 1: учётная запись DevNet | нет | Не выполнялось: для регистрации нужны личный адрес почты и пароль, сценариям они не передаются. Открыта только главная страница developer.cisco.com (`shot_browser`) |
| Part 3 Step 2: учётная запись GitHub | `github_site`, `github_api`, `github_profile` | Регистрация идёт в браузере, в CI она не выполнялась. Проверено, что github.com доступен и учётная запись `medivhkr` существует (API и страница профиля) |
| Part 3 Step 3: учётная запись Webex | нет | Создана в обычном браузере вне стенда: нужны личный адрес почты и пароль, сценариям они не передаются. Токен этой записи использован в работе 8.6.7 |
| Part 3 Step 4: выключение ВМ | `sudo_list`, `sudo_whoami` | `sudo shutdown -h now` и `sudo reboot` не выполнялись: PID 1 в контейнере не systemd, выключение стенда соответствует концу задания CI, после которого контейнер удаляется. Проверены права sudo, нужные этим командам |
| Part 4: Webex Teams | нет | Приложение на стенд не ставилось: для входа нужен пароль учётной записи. Комнату и сообщение создают программы работы 8.6.7 через API |

В Части 2 методички нет нумерованных шагов, только пункты a–e, поэтому заголовки имеют вид `Part 2 Step a`.

## prepare.sh

- копирует `lab-env/setup-labvm.sh` в `/home/devasc/lab-env/` для шага `setup_script` (в настоящей ВМ DEVASC
  этого каталога нет, он виден в выводе `tree ~`);
- создаёт `~/labs/devnet-src`, если его нет;
- добавляет `labvm` в `/etc/hosts`, если Docker этого не сделал;
- пишет `Set disable_coredump false` в `/etc/sudo.conf`: sudo 1.8.31 в контейнере без CAP_SYS_RESOURCE
  печатает `setrlimit(RLIMIT_CORE): Operation not permitted`. Права sudo от этого не меняются.

## scenario-gui.yml

- `stand`: `tools/shots/setup.sh` ставит code-server и виртуальный экран Xvfb, архив Postman для Linux скачивается
  с dl.pstmn.io и распаковывается в `/opt`. Google Chrome входит в образ раннера;
- `versions`: code-server 4.151.0 (VS Code 1.151.0) и Google Chrome 158.0.8127.88. Версия Postman 12.42.3 есть
  только в журнале запуска, шаг `shot_postman` в `outputs-gui/steps.json`;
- `shot_vscode`: в code-server открыт `~/lab-env/setup-labvm.sh`, в терминале выведены версии Python 3.12.3 и Git 2.56.1;
- `shot_browser`: главная страница developer.cisco.com без входа, баннер согласия на cookie скрыт стилем;
- `shot_postman`: экран входа Postman, вход не выполнялся.

В остальных работах VS Code открывается через code-server, вместо Chromium используется Google Chrome. Если основной
протокол записан в среде `container`, эти программы запускает второй сценарий `scenario-gui.yml` на ВМ Ubuntu 24.04.
Запросы в 4.5.5 и 8.8.3 отправляет Postman, в 8.3.7 их выполняет Newman. Packet Tracer заменён пространствами имён
Linux (упражнения 5.4.6, 5.5.7, 5.6.6, 8.8.2, 8.8.3).

## Проверка протокола

- `host_platform`: файл `/.dockerenv` есть, шаг завершается с кодом 0.
- `sudo_list`, `sudo_whoami`: нет предупреждений sudo и запроса пароля.
- `github_api`: выведены строки `"login"` и `"html_url"`. Без токена API GitHub принимает 60 запросов
  в час с одного IP, при превышении лимита прогон повторяется; `github_profile` показывает `HTTP/2 200`.
- `host_resources`: показаны фактические RAM и диск раннера (в прогоне 15 ГБ RAM и 145 ГБ диска, свободно 84 ГБ), это больше требований методички.

# 7.6.3 Lab - Automated Testing Using pyATS and Genie: заметки к стенду

## Среда

Стенд локальный, он описан в `tools/csr1000v`. На персональном компьютере с Windows 11 в QEMU 11.2.0 запущены
две ВМ: маршрутизатор Cisco CSR1000v (IOS XE 17.03.08a, 192.168.56.101) и клиент с Ubuntu 24.04 (192.168.56.102).
Образ маршрутизатора закрыт лицензией Cisco, выложить его нельзя, и повторить работу в GitHub Actions
не получится.

Команды методички выполняются в контейнере Ubuntu 20.04 с Python 3.8.10. В ВМ DEVASC та же система и Python 3.8,
а в клиентской ВМ версия Python другая. Контейнер создаёт `tools/csr1000v/container.sh`, пакеты в него ставит
`lab-env/setup-labvm.sh`. Своей сети у контейнера нет (`--network host`), каталог `~/labs` подключён из ВМ.
VS Code (code-server) запущен в самой ВМ, а оболочку для его терминала открывает `sudo docker exec`, поэтому вкладка
терминала на снимках называется sudo.

Каталог `~/labs/devnet-src` в DEVASC есть заранее, на стенде его создаёт `lab-env/setup-labvm.sh`. Скрипт
`prepare.sh` перед работой создаёт его, если каталога нет, и передаёт `~/labs` пользователю devasc.

Из-за программной эмуляции процессора (TCG) установка pyATS длится почти 19 минут, для этого шага задано
`timeout: 7200`. Команда `pyats run job` выполняется 2 мин 11 с, `genie parse` от 33 до 56 с. Время каждого шага
записано в `outputs/steps.json`.

Маршрутизатор восстановлен из сохранённого состояния ВМ, и его часы отстают примерно на 8 ч 32 мин. Шаг
`router_show_ip` начат 30 декабря в 03:44:04 UTC, а на снимке `router_ip` вход этого шага записан 29 декабря
в 19:12:19.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | запуск обеих ВМ по `tools/csr1000v/README.md`, `container.sh`, `prepare.sh` |
| Part 2 Step 1 | терминал открывает `tools/labrun`, команды берутся из `scenario.yml` |
| Part 2 Step 2 | `mkdir_pyats`, `venv` |
| Part 2 Step 3 | `cd_venv`, `ls_venv`, `pyvenv_cfg`, `ls_usr_bin_python`, `ls_bin`, `activate` |
| Part 3 Step 1 | `pip_install_pyats` |
| Part 3 Step 2 | `pyats_help` |
| Part 3 Step 3 | `git_clone`, `ls_after_clone`, `ls_examples`, `ls_basic` |
| Part 3 Step 4 | `cat_script`, `cat_job`, снимок `vscode_script` |
| Part 3 Step 5 | `pyats_run_job` |
| Part 4 Step 1 | `genie_help`, `genie_create_help`, `genie_create_testbed`, `cat_testbed`, снимок `vscode_testbed` |
| Part 4 Step 2 | `router_show_ip`, снимок `router_ip`, `genie_parse_ip` |
| Part 4 Step 3 | `genie_parse_version` |
| Part 5 Step 1 | `router_add_ipv6` |
| Part 5 Step 2 | `genie_parse_v6_1`, `ls_v6_1`, `cat_v6_1_console`, `cat_v6_1_parsed` |
| Part 5 Step 3 | `router_link_local`, снимок `router_ipv6` |
| Part 5 Step 4 | `genie_parse_v6_2`, `ls_v6_2`, `cat_v6_2_console`, `cat_v6_2_parsed` |
| Part 5 Step 5 | `genie_diff`, `cat_diff`, снимок `vscode_diff` |
| Part 6 Step 1 | `deactivate` |
| Part 6 Step 2 | только список каталогов в `ls_examples` |
| сверх методички | `pip_upgrade`, `pyats_version`, запуск скрипта командой `python3` на снимке `vscode_script` |

## Отличия от методички

- Вместо VirtualBox или VMware работает QEMU. Описание `VBox` у GigabitEthernet1 задано начальной конфигурацией
  курса, такое же есть в примере методички.
- Перед установкой pyATS обновлён pip, с 20.0.2 до 25.0.1.
- Установлен pyATS 24.9 вместо 20.4. У `pyats` стало 15 команд вместо 11, у `genie` 9 вместо 7, в отчёте Easypy
  появился подсчёт по секциям. Скрипт из репозитория `examples` теперь заканчивается вызовом
  `aetest.exit_cli_code(result)`.
- Все команды `pyats` и `genie` печатают `CryptographyDeprecationWarning`, потому что поддержка Python 3.8 закончилась.
  `genie parse` ещё предупреждает, что пароль закодирован общим ключом. В методичке обоих сообщений нет.
- `pyats_run_job` завершается с кодом 1, это ожидаемо. В `tc_two` намеренно вызван `self.failed`. У остальных шагов
  код 0.
- Скрипт выведен командой `cat` без `| more`.
- Команды на маршрутизаторе введены по SSH, в консоли его ВМ показан результат (`router_ip`, `router_ipv6`). По SSH
  пользователь cisco сразу получает привилегированный режим, в консоли нужна команда `enable`.
- Методичка называет пароль в `testbed.yml` зашифрованным, но `%ENC{...}` без своего ключа это только кодирование.
  Строка совпала с приведённой в методичке. Пароль учебный, поэтому файл оставлен в репозитории.
- `KexAlgorithms=diffie-hellman-group14-sha1` взят из методички. Этому маршрутизатору он не нужен, в работах 8.3.6
  и 8.3.7 вход по SSH выполнен без него.
- С ключом `--output` записываются три файла. Методичка описывает два, третий (`connection_CSR1kv.txt`, журнал
  подключения) виден только в примере вывода.
- Команды на снимках `vscode_testbed` и `vscode_diff` запущены повторно во время прогона. Снимок `vscode_script`
  сделан сразу после него, в 03:54 UTC, скрипт на нём запущен командой `python3`.
- Дополнительные примеры из Part 6 не запускались.

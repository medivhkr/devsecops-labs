# 8.3.6 Lab - Use NETCONF to Access an IOS XE Device: заметки к стенду

## Среда

Локальный стенд из `tools/csr1000v`: маршрутизатор Cisco CSR1000v (IOS XE 17.03.08a, адрес 192.168.56.101)
и клиентская ВМ с Ubuntu 24.04 (имя хоста labvm, пользователь devasc, адрес 192.168.56.102). Обе ВМ работают
в QEMU 11.2.0 на персональном компьютере с Windows 11. Образ маршрутизатора защищён лицензией Cisco
и в репозиторий не входит, поэтому прогона в GitHub Actions нет.

Файла `prepare.sh` у работы нет. Строка `netconf-yang` есть в начальной конфигурации курса, а ncclient, xmllint
и code-server ставит `tools/csr1000v/prepare-client.sh`. Перед записью протокола состояние маршрутизатора
восстановлено командой `loadvm ready`, поэтому часы на снимках его консоли отстают примерно на 8 ч 2 мин.

Процессор эмулируется программно (TCG), и каждая программа с ncclient работает от 10 до 26 с. В шаге
`netconf_ssh` перед запросом 103 выдержана пауза 100 с, за это время снят экран маршрутизатора с открытым сеансом.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 Step 1 | ВМ запущены по `tools/csr1000v/README.md` |
| Part 1 Step 2 | `ping`, список интерфейсов выведен в `check_loopback` |
| Part 1 Step 3, Part 2 Step 1 | `ssh_processes` |
| Part 2 Step 2, Step 3a, Step 4a-b, Step 5a | `netconf_ssh` |
| Part 2 Step 3b | снимок `router_session` |
| Part 2 Step 4c-d | `pretty` |
| Part 2 Step 5b | снимок `router_closed` |
| Part 3 Step 1 | `pip` |
| Part 3 Step 2 | `cd`, `code_connect`, `run_connect`, снимок `router_auth` |
| Part 3 Step 3 | `code_capabilities`, `run_capabilities`, снимок `vscode_capabilities` |
| Part 4 Step 1 | `code_config`, `run_config`, `datastores` |
| Part 4 Step 2 | `code_pretty`, `run_pretty` |
| Part 4 Step 3 | `code_filter_lab`, `run_filter_lab`, `code_filter`, `run_filter`, снимок `vscode_filter` |
| Part 5 Step 1a-d | `code_hostname`, `run_hostname`, снимки `vscode_hostname` и `router_hostname` |
| Part 5 Step 1e | `code_hostname_back`, `run_hostname_back` |
| Part 5 Step 2 | `code_loopback`, `run_loopback`, `check_loopback`, снимок `vscode_loopback` |
| Part 5 Step 3 | `code_newloop`, `run_newloop`, `check_newloop`, снимок `vscode_newloop` |
| Part 6 | `code_challenge`, `run_challenge`, `check_challenge`, снимок `vscode_challenge` |

## Отличия от методички

- VirtualBox и VMware заменены на QEMU. Описание VBox у GigabitEthernet1 осталось от начальной конфигурации курса.
- На порту 830 клиент SSH не спрашивает об отпечатке. Ключ маршрутизатора записан в `known_hosts` при входе
  на порт 22, и OpenSSH находит эту запись для того же адреса с другим портом.
- Ответ на запрос 103 форматирует `xmllint --format`, а не сайт из поиска, поэтому конфигурация не покидает стенд.
- Программа не дописывается по частям, сценарий записывает файл `ncclient-netconf.py` заново для каждого шага.
  В нём остаётся только нужный запрос, и номера строк в трассировках меньше, чем в методичке.
- Начиная с шага `code_config` в программах есть строка `m.timeout = 300`. По умолчанию ncclient ждёт ответа 30 с,
  а при программной эмуляции этого времени иногда не хватает.
- Фильтр из методички (`<filter>` без `xmlns`) IOS XE 17.3 отклоняет, этот вариант оставлен в шаге `code_filter_lab`.
  В шаге `code_filter` к нему добавлено пространство имён протокола. В `<config>` оно указано сразу, без него
  запросы не проверялись.
- Два шага завершаются с кодом 1, и так должно быть. В `run_filter_lab` маршрутизатор отклоняет фильтр,
  в `run_newloop` второй интерфейс с адресом 10.1.1.1.
- VS Code открыт через code-server, программы на его снимках запущены повторно. На снимке `vscode_challenge`
  Loopback2 есть уже в первой таблице, потому что в протоколе программа выполнена раньше.
- Снимок `router_session` в отчёт не вставлен, та же таблица сеансов видна на снимке `router_closed`.
- Проверка ключа маршрутизатора отключена (`hostkey_verify=False`), пароль записан в программах, как в методичке.
  Это учебная учётная запись стенда. Что изменить в реальной сети, описано в выводах отчёта.

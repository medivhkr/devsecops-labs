# 4.9.2 Lab - Integrate a REST API in a Python Application: заметки к стенду

## Среда

ВМ GitHub Actions с Ubuntu 24.04 (`env: vm`), пользователь devasc, имя хоста labvm. Программы обращаются
к настоящему сервису `https://graphhopper.com/api/1` на бесплатном тарифе. Нужен секрет репозитория
`GRAPHHOPPER_KEY`: ключ со страницы API Keys в личном кабинете graphhopper.com.

`prepare.sh` записывает ключ в `~/.graphhopper` как переменную `GRAPHHOPPER_KEY`, файл доступен только
пользователю devasc. Программы читают ключ из этой переменной, а в печатаемом адресе заменяют на `***`. Последний
шаг, `key_leak_check`, ищет значение ключа в протоколе и в каталоге с программами и завершается с ошибкой,
если находит.

На бесплатном тарифе в день доступно 500 кредитов. Есть и минутный лимит, поэтому перед каждым маршрутом,
который запрашивает программа, стоит пауза от 25 до 60 с, и прогон занимает около 14 минут.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | `prepare.sh`, `versions` |
| Part 2 | показывает преподаватель, такой же диалог в `run_v7` |
| Part 3 | ключ получен вне стенда, снимки `web_home` и `web_docs` |
| Part 4 Step 1-2 | `folder`, `v1_imports`, `run_imports` |
| Part 4 Step 3-4 | `v1`, `run_v1`, `rome`, снимок `vscode_v1` |
| Part 4 Step 5 | `v2_status`, `run_v2_status` |
| Part 4 Step 6 | `api`, `json_washington`, снимок `vscode_json` |
| Part 4 Step 7-9 | `v2_function`, `run_v2_function`, `v2_names`, `run_v2_names`, снимок `vscode_names` |
| Part 4 Step 10-11 | `v3_input`, `run_ctrl_c` |
| Part 4 Step 12-13 | `v3_quit`, `quit_1` ... `quit_4`, снимок `vscode_quit` |
| Part 4 Step 14 a-c | `v4_again`, `run_empty` |
| Part 4 Step 14 d-g | `json_wrong_key`, `v4_message`, `break_key`, `run_wrong_key`, `fix_key`, снимок `web_wrong_key` |
| Part 4 Step 14 h-l | `json_similar`, `run_index_error`, `json_empty`, `v4_hits`, `run_key_error`, `v4_final`, `run_v4_final`, снимок `vscode_errors` |
| Part 5 Step 1 | `v5_url`, `run_v5_url` |
| Part 5 Step 2-3 | `points`, `json_route`, `json_summary`, `v5_summary`, `run_v5_summary`, `v5_units`, `run_v5_units`, снимок `vscode_v5` |
| Part 5 Step 4 | `json_instructions`, снимок `vscode_route` |
| Part 5 Step 5-6 | `v6_steps`, `run_v6_steps`, снимок `vscode_v6` |
| Part 5 Step 7 | `run_beijing`, `json_beijing`, `v6_error`, `run_v6_error` |
| Part 5 Step 8 | `v7`, снимок `vscode_v7` |
| Part 6 | `run_v7` |

Сверх методички добавлены шаги `limits` (расход кредитов), `profile_param` (параметры `vehicle` и `profile`),
`key_source` и `key_leak_check`.

## Отличия от методички

- Ключ не вписан в код. Из-за строки `import os` и переноса печати адреса на две строки номера строк
  в сообщениях об ошибках не совпадают с методичкой.
- Вместо расширения JSONView ответы получены командой `curl` и отформатированы `jq`. Файлы `washington.json`
  и `route.json` открыты в VS Code.
- Для строки `slkdjf` сервис теперь находит деревню Sakdje в Камеруне, а не возвращает пустой список. Ошибки
  `IndexError` и `KeyError` получены на строке `slkdjfqwxz`.
- По символам `#` и `!` сервис находит местность в Венгрии, ошибки нет.
- В условии `elif len(state) !=0` методичка проверяет регион вместо страны. Ошибка видна на запросе
  `Beijing, China` (`run_beijing`), в шестой версии условие исправлено на `len(country)`.
- Расстояния и время отличаются от методички: карта и координаты мест с тех пор изменились.
- В примере вывода Part 6 методички для Пекина введён `car`, а в адресе стоит `vehicle=scooter`. Здесь
  введён `car`.

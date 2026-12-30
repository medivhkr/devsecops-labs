# 6.5.10 Lab - Explore the Evolution of Password Methods: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04). Скрипт `lab-env/setup-labvm.sh --vm` создаёт пользователя
devasc, имя хоста labvm и каталог `~/labs/devnet-src`.

`prepare.sh` до начала записи протокола ставит sqlite3, sqlitebrowser и python3-openssl, запускает
`tools/shots/setup.sh` для снимков экрана и создаёт пустую заготовку
`~/labs/devnet-src/security/password-evolution.py`. Для `ssl_context='adhoc'` Flask нужна библиотека
cryptography, от неё зависит пакет python3-openssl.

Переменные сеанса заданы в `shell_init`:

- `PIP_BREAK_SYSTEM_PACKAGES=1`, без неё pip в Ubuntu 24.04 отказывается ставить пакеты в системный Python;
- `PYTHONUNBUFFERED=1`, чтобы строки `print` сразу попадали в `nohup.out`;
- `$HOME/.local/bin` в `PATH`, туда pip ставит `bandit`.

После каждого запуска службы шаги `wait_v0`, `wait_v1` и `wait_v2` опрашивают порт 5000, пока служба не
ответит. Первый запрос `GET /` после каждого запуска в `nohup.out` отправлен этими шагами.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | ВМ готовит `lab-env/setup-labvm.sh`, каталог показан шагом `cd` |
| Part 2 | показа нет, в отчёте вместо него таблица маршрутов |
| Part 3 Step 1 | `cd`, `pip_pyotp`, `pip_flask` |
| Part 3 Step 2 и Step 3a-b | `code_v0`, снимок `vscode_v0` |
| Part 3 Step 3c-e | `run_v0`, `nohup_v0` |
| Part 3 Step 3f | `curl_v0` |
| Part 3 Step 3h | `stop_v0` |
| Part 4 Step 1, Step 2 и Step 3a | `code_v1`, снимок `vscode_v1` |
| Part 4 Step 3b-c | `run_v1`, `signup1_alice`, `signup1_bob` |
| Part 4 Step 4 | `login1_alice`, `login1_bob`, `stop_v1` |
| Part 4 Step 5 | `sqlite_plain`, `strings_plain`, снимок `db_plain` |
| Part 5 Step 1, Step 2 и Step 3a | `code_v2`, снимок `vscode_v2` |
| Part 5 Step 3b-c | `run_v2`, `signup2_rick`, `signup2_allan`, `signup2_dave` |
| Part 5 Step 3d-e | `login2_1_rick`, `login2_2_allan`, `login2_3_allan`, `login2_4_dave`, `stop_v2` |
| Part 5 Step 4 | `schema`, `sqlite_hash`, снимок `db_hash` |
| Part 6 | `outputs/files/security/password-evolution.py` |
| сверх методички | `curl_strict`, снимок `web_index`, `sqli`, `nohup_v2`, `salt`, `run_salt`, снимок `vscode_salt`, `pip_bandit`, `bandit`, `ls_end` |

## Отличия от методички

- Код не набирается в VS Code по частям. Сценарий записывает файл целиком в трёх состояниях, после
  частей 3, 4 и 5, поэтому удаление и возврат двух строк запуска сервера отдельными шагами не показаны.
- В файле нет комментариев и строк-разделителей из методички, переносы по ширине страницы убраны.
  Итоговый код совпадает с листингом части 6.
- Команды выполняются в обычном сеансе bash. VS Code открыт через code-server, в нём сделаны снимки кода
  и второй запуск `salt.py`. Соль случайная, поэтому на снимке `vscode_salt` другие значения, чем
  в выводе шага `run_salt`.
- Версии библиотек не закреплены, pip поставил pyotp 2.12.5 и Flask 3.1.3 вместо 2.3.0 и 1.1.2.
- DB Browser for SQLite запускается командой сразу с нужным файлом и таблицей. Вкладка Database
  Structure не открывалась, структуру базы выводит `sqlite3 test.db .schema`.
- Вместо `cat test.db` использована утилита `strings`, она выводит из двоичного файла только текст.
- Chrome для снимка `web_index` запускается с отключённой проверкой сертификатов, в адресной строке
  остаётся пометка Not secure.
- Код методички собирает запросы SQL через `format()` и печатает пароли в `nohup.out`. Он оставлен без
  исправлений, последствия показывают шаги `sqli`, `nohup_v2` и `bandit`, способ исправления описан в отчёте.
- Пароли пользователей взяты из методички, это учебные значения, поэтому в протоколе они не скрыты.
- Ненулевые коды возврата ожидаемы: 60 у `curl_strict` (самоподписанный сертификат) и 1 у `bandit`
  (в программе найдены замечания).

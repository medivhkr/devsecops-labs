# 8.6.7 Lab - Construct a Python Script to Manage Webex Teams: заметки к стенду

## Среда

ВМ GitHub Actions с Ubuntu 24.04 (`env: vm`), пользователь devasc, имя хоста labvm. Программы обращаются
к настоящему сервису `https://webexapis.com/v1` от имени владельца токена. Нужны два секрета репозитория:

- `WEBEX_TOKEN`: личный токен со страницы https://developer.webex.com/docs/getting-started, действует 12 часов;
- `WEBEX_PERSON`: адрес почты второй учётной записи Webex, её сценарий приглашает в комнату.

`prepare.sh` проверяет токен запросом `GET /people/me`, берёт из ответа адрес владельца и останавливается, если
токен не принят или оба адреса совпадают. Значения записываются в `~/.webex` как переменные `WEBEX_TOKEN`,
`WEBEX_EMAIL` и `WEBEX_PERSON`, файл доступен только пользователю devasc.

Каждый запуск создаёт в учётной записи новую комнату, приглашает второго человека и отправляет сообщение, поэтому
работа запускается только вручную (`workflow_dispatch`).

## Вывод программ

Команда `python3` на ВМ вызывает обёртку `src/python3`, которая пропускает вывод через `src/mask.py`. Фильтр
сокращает идентификаторы до `Y2l...xxxx`, заменяет почту владельца токена на `user@example.com`, почту
приглашённого на `new-user@example.com`, его имя на `personDisplayName`. Телефоны, ссылки на фотографии
и данные встреч он тоже сокращает, но в записанном протоколе их нет.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | `prepare.sh` |
| Part 2 Step 1-3 | токен получен вне стенда, снимок `web_token` |
| Part 3 Step 1 | не выполнялся, нужен вход на сайт |
| Part 3 Step 2 | `cd`, `code_auth`, `run_auth`, снимок `vscode_auth` |
| Part 4 Step 1 | снимок `web_people` |
| Part 4 Step 2 | `code_people`, `run_people`, `run_people_other` |
| Part 4 Step 3 | `code_details`, `run_details`, снимок `vscode_people` |
| Part 5 Step 1, 3 | снимок `web_rooms` |
| Part 5 Step 2 | `code_rooms`, `run_rooms` |
| Part 5 Step 4 | `code_create`, `run_create`, `rooms_after`, снимок `vscode_create` |
| Part 5 Step 5 | `code_meeting`, `run_meeting`, снимок `vscode_meeting` |
| Part 6 Step 1, 3 | снимок `web_memberships` |
| Part 6 Step 2 | `code_members`, `run_members` |
| Part 6 Step 4 | `code_invite`, `run_invite`, `members_after`, снимки `vscode_invite` и `vscode_members` |
| Part 7 Step 1 | снимок `web_messages` |
| Part 7 Step 2 | `code_message`, `run_message`, снимок `vscode_message` |

## Отличия от методички

- Токен, адреса и id комнаты не вписаны в код. Токен и адреса программы читают из переменных окружения,
  id комнаты `create-rooms.py` записывает в `~/room_id.txt`.
- `list-people.py` на шаге 3 части 4 берёт id человека из первого ответа, в методичке его копируют вручную.
- Поиск по почте работает только внутри своей организации, поэтому `list-people.py` ищет владельца токена.
  Для адреса из другой организации сервис вернул пустой список (`run_people_other`).
- `GET /rooms/{id}/meetingInfo` вернул `{}`. В документации метод помечен как устаревший, конец поддержки
  назначен на 31.01.2025.
- Приложение Webex не устанавливалось. Комната и участники проверены повторными запросами к API, сообщение
  по ответу на `POST /messages`.

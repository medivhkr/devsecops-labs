# 2.2.7 Explore DevNet Resources: заметки к обходу сайта

## Среда

Персональный компьютер с Windows 11, Microsoft Edge и Python с пакетом `playwright`. ВМ DEVASC методичка
называет необязательной, она не запускалась. Протокола терминала у работы нет, результаты обхода лежат
в `outputs/files`: 12 снимков в `shots` и числа в `summary.json`. Сайт developer.cisco.com просмотрен
30.12.2026 без входа в учётную запись Cisco.

## Как повторить обход

```
python -m pip install playwright
python labs/17-2.2.7-devnet-resources/src/devnet_tour.py <каталог>
```

Отдельный браузер ставить не нужно, сценарий запускает установленный в системе Edge (`channel="msedge"`).
В каталог записываются 12 снимков и `summary.json`, содержимое `summary.json` выводится и на экран.
Обход занимает около 30 с. Повторный запуск 30.12.2026 дал такой же `summary.json`.

## Соответствие шагов методички

| Шаг | Функции сценария | Снимки |
|---|---|---|
| 1. Start Now | `menus`, `start_now`, `networking_modules` | `menu_learn`, `start_now`, `library_networking` |
| 2. Video Courses | `start_now` | `start_now` |
| 3. Sandbox | `sandbox`, `data_center` | `sandbox_types`, `sandbox_help`, `sandbox_data_center`, `aci_access` |
| 4. Code Exchange | `code_exchange`, `repository` | `code_exchange_webex`, `repository`, `repository_support` |
| 5. Платформы | `menus`, `platform` | `menu_technologies`, `catalyst_center` |

## Отличия от методички

Методичка издана в 2020–2023 годах, после этого сайт переделали.

- Раздела Networking 101 нет. Три его лаборатории перечислены в копии трека от 25.11.2022 в Архиве Интернета,
  время 1 ч 20 мин взято из блога Cisco от 13.01.2021. Для сравнения посчитаны модули категории Networking
  в библиотеке Learning Labs.
- Страницы Video Courses и модуля Network Device APIs нет. Состав прежнего курса Network Programmability Basics
  (6 модулей, 28 роликов, из них 5 в Network Device APIs) взят из блога Cisco от 08.01.2018 и репозитория
  `CiscoDevNet/netprog_basics`. Для сравнения посчитаны ролики страницы Start Now.
- На странице Sandbox нет кнопки Learn More, типы песочниц описаны в документации `/docs/sandbox/`.
- Песочница ACI Simulator AlwaysOn V6 называется ACI Simulator Always On. Вход на сервер APIC не выполнялся,
  методичка оставляет его на самостоятельное время.
- На странице песочницы ACI справа вместо структуры ресурсов указаны тип доступа, длительность сеанса,
  категория и продукт.
- Вместо кнопки Explore repos на странице Code Exchange ссылка Search all repos.
- Категория платформ выбрана в меню Technologies, а не на главной странице.

## Особенности сценария

- Меню, карточки роликов и модулей находятся в теневом дереве DOM, поэтому текст собирает функция
  `PAGE_TEXT`, которая заходит в `shadowRoot`.
- Баннер cookie скрыт стилем, кнопки на нём не нажимаются.
- Строка с паролем песочницы ACI размывается перед снимком, в `summary.json` пароль не записывается.
- На странице песочницы ACI содержимое прокручивается внутри `main`, а `scroll_to` прокручивает окно, поэтому
  на `aci_access.png` видна верхняя часть страницы. Адрес сервера берётся из текста страницы.
- Сценарий зависит от текста и вёрстки сайта. Если они изменятся, числа будут другими или шаг завершится ошибкой.

## Проверено отдельно

Этих данных нет в `summary.json`, они получены 30.12.2026 при просмотре страниц в Edge и запросами `curl`.

- Библиотека Learning Labs: 290 материалов (244 лаборатории, 43 модуля, 3 трека). Поиск Networking 101
  находит 23 лаборатории, 0 модулей и 0 треков.
- `/learning/tracks/Networking-101-v0/` отвечает кодом 200, после чего страница сама переходит в библиотеку.
  `/video/` отвечает 404, `/site/sandbox/` и `/dnacenter/` отвечают 301.
- Копия трека Networking 101 в Архиве Интернета открывается пустой, его состав записан в исходном коде страницы
  в разметке JSON-LD. Те же три лаборатории указаны у модуля Networking Basics, копия
  `/learning/modules/networking-basics/networking-101-the-basics/` от 08.12.2023.
- В оглавлении `netprog_basics` 27 уроков (7, 5, 7, 4 и 4 по модулям), вместе с вводным роликом 28.
- Блок Continue your learning journey на странице Start Now: из 9 ссылок свои страницы открывают 4.
- Каталог песочниц: 29, из них 21 on demand и 8 always on, с продуктом Catalyst Center 3.
- Ссылки Learn и Sandbox на странице Catalyst Center ведут на общие страницы, Docs открывает документацию API.
- `webexteamsbot` на GitHub: 55 звёзд, 11 наблюдателей, 32 форка, последний коммит в `master` 16.11.2022,
  7 открытых обращений (Issues) и 5 запросов на слияние.

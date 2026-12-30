# 4.5.5 Explore Rest APIs with API Simulator and Postman: заметки к прогону

## Среда

Основной сценарий `scenario.yml` выполняется в среде `container` (ubuntu:20.04, Python 3.8, как ВМ DEVASC).
Службы systemd не нужны: симулятор API запускается из `prepare.sh` фоновым процессом от root.

Для браузера, Postman и VS Code есть второй сценарий, `scenario-gui.yml`, в среде `vm` (раннер `ubuntu-24.04`,
Python 3.12.3). Подготовка та же: `lab-env/setup-labvm.sh --vm` и `prepare.sh`. Симулятор там запущен заново,
поэтому токены, время ответа и случайные книги на снимках не совпадают с `outputs/`.

## Что на стенде не так, как в ВМ DEVASC

- **Симулятор School Library API переписан.** Оригинальное приложение Cisco (`/opt/API-SIMULATOR`,
  Flask + flask-restplus) не опубликовано. В `src/school_library_sim.py` лежит собственная реализация
  на стандартной библиотеке Python. Она повторяет поведение оригинала по описанию методички и заметкам
  об исходнике: те же URL, четыре начальные книги, вход `loginViaBasic` (cisco / Cisco123!) и
  `loginViaJSON`, токен `cisco|...` в заголовке `X-API-KEY`, параметры `includeISBN`, `sortBy`,
  `author`, `page` (10 книг на страницу, нумерация с 0, заголовок `Link`), коды 200/400/401/404/405/429,
  JSON с отступом 4 пробела, XML/YAML по заголовку Accept, ограничение 6 запросов GET /books за 10 с.
  Описание OpenAPI (Swagger 2.0) отдаётся по `/api/v1/swagger.json`, страница Swagger UI по `/api/v1/docs`.
  В заголовке `Server` ответов стоит `SchoolLibrarySim/1.0`, а не Werkzeug.
- Симулятор слушает `127.0.0.1:80`. В `/etc/hosts` добавлено `127.0.0.1 library.demo.local`
  (в ВМ DEVASC адрес 192.0.2.1).
- **Вместо Chromium открыт Google Chrome** из образа раннера. Кнопки на странице документации нажимает
  и поля заполняет `src/swagger.py` (Playwright), имя и пароль в окно «Sign in» вводит `xdotool`. На странице
  не повторялись Part 2 Steps 3b, 10, 13 и Part 3 Steps 6a-6e, а замки после авторизации (Part 2 Step 8g)
  на снимки не попали.
- В основном протоколе, где окон нет, те же запросы отправляет `curl`. Список API, замки, параметры
  GET /books и схема авторизации X-API-KEY выведены через `jq` по `swagger.json`, то есть по тем же данным,
  которые рисует Swagger UI. Пароль запрашивает `curl -u cisco`, токен сохраняется в `token.json`
  и подставляется в заголовок X-API-KEY.
- **Postman запущен без учётной записи** (Lightweight API Client). Архив скачан по ссылке
  `dl.pstmn.io/download/latest/linux_64`, номер версии в прогоне не выводился; 30.12.2026 по этой ссылке
  отдавалась версия 12.42.3. Окном управляет `src/postman.py`: первая вкладка открывается вместе с окном,
  остальные создаются кнопкой «+», токен из ответа шага 3 вводится в поле Value шага 4. Перед Step 5
  включён вид с двумя панелями.
- **Newman** (официальный CLI-запуск коллекций Postman, Node.js 20 из NodeSource, `newman@6`) повторяет
  те же запросы в основном протоколе. Коллекция `src/library.postman_collection.json` (формат v2.1) содержит
  запросы вкладок Postman из методички: GET /books; POST /loginViaBasic с Basic Auth; POST /books с API Key
  (Key `X-API-KEY`, Add to Header) и телом raw JSON; GET /books с Query Params `includeISBN=true`,
  `sortBy=author`. Каждый «Send» — отдельный запуск `newman run ... --folder <запрос> --verbose`
  (`--verbose` печатает статус и тело ответа).
- В Newman токен из ответа шага 3 записывает в переменную скрипт Tests запроса POST /loginViaBasic
  (`pm.collectionVariables.set("token", ...)`), а POST /books берёт `{{token}}`. Переменная живёт только
  внутри одного запуска, поэтому шаги 3 и 4 выполнены одним запуском newman с двумя `--folder`.
- **VS Code открыт через code-server**, номер его версии не выводился. В основном протоколе программа
  просматривается `cat`, `grep`, `sed`. Файл `add100RandomBooks.py` в ВМ поставляется готовым; здесь
  он набран по фрагментам кода из методички (Part 4 Steps 2-7).
  Отличаются только пробелы и пустые строки, а вызов `addBook(book, apiKey)` в конце цикла добавлен
  по описанию Step 7e.
- Число книг в методичке указано по-разному: в Step 7b цикл проходит id от 4 до 103, в Step 7e
  говорится о 101 вызове `addBook`, пример вывода в Step 8a заканчивается книгой с id 104. Оставлен
  диапазон Step 7b, `range(4, 104)`: добавляется ровно 100 книг, последний id равен 103. Книги 4 и 5
  при этом перезаписываются случайными данными.
- В Step 7d методичка называет обязательными три ключа, id, title и author, а в модели Book симулятора
  (`swagger.json`) обязательны только title и author.
- Необязательная проверка исключения из Step 5b выполнена шагом `p4s5_exception`: `sed` заменяет
  в `LOGIN` имя cisco на student и передаёт текст программы в `python3 -`, файл не меняется. Ответ 401,
  сообщение `Status code 401 and text Unauthorized Access, while trying to Auth.`, код возврата 1.
  Для `addBook` (Step 6b) такая замена не подходит: программа останавливается раньше, на получении токена.
- Faker и requests в ВМ предустановлены, здесь ставятся в `prepare.sh` (на Python 3.8 pip выбирает
  Faker 35.x). Поэтому число методов в списке `fake.` + Tab отличается от 252 в методичке.
- В `~/.inputrc` добавлено `set page-completions off`, чтобы список `fake.` + Tab Tab выводился
  целиком, без пейджера `--More--`. На вопрос «Display all N possibilities? (y or n)» отправляется
  пробел (readline считает его ответом «y»). После списка ввод `fake.` сбрасывается Ctrl+C
  (KeyboardInterrupt).
- Страница сайта после запуска программы (Part 4 Step 8b) открыта в Chrome во втором прогоне. В основном
  протоколе книги считает скрипт `list_all_books.py`: он читает их так же, как JavaScript страницы
  (по `Link: rel="next"`, при 429 ждёт `Retry-After`).
- Перед каждым GET /books в Parts 2-3 основного сценария стоит `pause: 2`: так в одно 10-секундное окно
  попадает не больше 5 запросов и ограничение частоты не срабатывает. Ответ 429 виден только
  в `list_all_books.py`.
- Дополнительно проверен ответ на вопрос методички: копия скрипта с `range(104, 204)`, затем итоговый
  подсчёт книг.

## Соответствие шагов

| Методичка | Шаги сценария |
|-----------|---------------|
| Part 1 | `p1_env`, `p1_simulator` |
| Part 2 Steps 1-4 | `p2s1_hosts` ... `p2s4_get_books_doc` |
| Part 2 Steps 5-7 | `p2s5_try_it_out`, `p2s6_curl_books`, `p2s7_include_isbn` |
| Part 2 Step 8 | `p2s8_login_401`, `p2s8_login`, `p2s8_authorize_scheme`, `p2s8_authorize` |
| Part 2 Steps 9-13 | `p2s9_post_book4` ... `p2s13_list_books` |
| Part 3 Steps 1-6 | `p3s1_newman` ... `p3s6_newman_params` |
| Part 4 Steps 1-7 | `p4s1_cd` ... `p4s7_main`, проверка исключения `p4s5_exception` |
| Part 4 Step 8, Note | `p4s8_run`, `p4s8_list_script`, `p4s8_list_all`, `p4s8_note_page` |
| Вопрос | `pq_more_books_script`, `pq_more_books_run`, `final_count` |

Ожидаемые итоги: 104 книги после Part 4 (id 0..103), 204 после проверки ответа на вопрос.

## Снимки экрана (`scenario-gui.yml`)

Прогон 30.12.2026, 04:46-04:47 UTC, пять шагов, коды возврата 0. Снимки делает `tools/shots/shot.py`, они лежат
в `outputs-gui/files/shots/`.

- `swagger_*` (шаг `swagger`): Part 2 Steps 2, 3, 5, 7, 8, 9, 11 и 12.
- `postman_*` (шаг `postman`): Part 3 Steps 1-6.
- `vscode_add_books` (шаг `shot_program`): Part 4 Steps 1 и 8a.
- `library_after` (шаг `shot_library`): Part 4 Step 8b.

## Проверка протокола

- Прогон 30.12.2026 (`scenario.yml`): выполнено 44 шага, тайм-аутов нет. Коды возврата 0, кроме `p4s5_exception`
  (код 1, так и ожидалось). Версии: Node.js 20.20.2, Newman 6.2.3.
- В `p4s8_list_all` два ответа 429 (страница 3, ожидание 2 с; страница 9, ожидание 10 с), в `final_count` три
  (страницы 5, 11 и 17).
- `p4s2_s3_faker_repl`: на двойной Tab оболочка ответила «Display all 301 possibilities? (y or n)»,
  после списка ввод прерван по Ctrl+C (KeyboardInterrupt).
- Вывод Newman содержит символы Unicode (→ ★ ↑ ↓ ┌ │ └). В шрифте Consolas нет ★, при отрисовке PNG
  этот символ берётся из запасного шрифта.

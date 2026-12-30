# 8.3.7 Lab - Use RESTCONF to Access an IOS XE Device: заметки к стенду

## Среда

Локальный стенд из `tools/csr1000v`: маршрутизатор Cisco CSR1000v (IOS XE 17.03.08a) и клиентская ВМ
Ubuntu 24.04 с пользователем devasc и именем хоста labvm. Обе ВМ запущены в QEMU 11.2.0 на персональном
компьютере с Windows 11 и соединены сетью 192.168.56.0/24. Маршрутизатор получает по DHCP адрес
192.168.56.101, клиент 192.168.56.102. Образ маршрутизатора защищён лицензией Cisco и в репозиторий
не входит, поэтому прогона в GitHub Actions у этой работы нет.

`prepare.sh` до начала записи протокола копирует `src/restconf.postman_collection.json` в `/home/devasc`
и запускает `src/restconf_off.py`. Программа входит на маршрутизатор по SSH и выполняет
`no ip http secure-server`, `no ip http authentication` и `no restconf`. По методичке RESTCONF включён уже
в начальной конфигурации, а после этой подготовки шаги части 2 действительно меняют состояние маршрутизатора.

Процессор эмулируется программно (TCG), отсюда время в протоколе:

- запрос из коллекции занимает от 1,6 до 7,4 с, запуск Newman около 18 с;
- проверка процессов выполняется через 20 с после команды `restconf` и через 60 с после включения HTTPS;
- у шагов с SSH, `newman run` и Python задан `timeout: 300`.

Перед работой ВМ маршрутизатора восстановлена из сохранённого состояния, и её часы отстают от времени
протокола примерно на 1 ч 22 мин. Это видно на снимках `router_address` и `router_interfaces`.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 Step 1 | ВМ запущены по `tools/csr1000v/README.md`, затем `prepare.sh` |
| Part 1 Step 2 | `ping`, список интерфейсов выведен позже, в `brief_dhcp` |
| Part 1 Step 3, Part 2 Step 1 | `ssh_processes` |
| Part 2 Step 2 | `restconf_on` |
| Part 2 Step 3 | `https_on` |
| Part 3 Step 1 | `newman` |
| Part 3 Step 2 | ключ `--insecure` в командах `newman run` |
| Part 4 Step 1-4 | файл коллекции, снимок `vscode_collection` |
| Part 4 Step 5 | `get_root` |
| Part 4 Step 6 | `get_interfaces` |
| Part 4 Step 7a-c | `get_g1` |
| Part 4 Step 7d | `brief_dhcp` |
| Part 4 Step 7e | снимок `router_address` |
| Part 4 Step 7f | `get_g1_manual` |
| Part 5 Step 1 и Step 2a | `put_empty` |
| Part 5 Step 2b-c | `put_loopback` |
| Part 5 Step 2d | `brief_loopback1` |
| Part 6 Step 1, Step 2 и Step 3a-b | `mkdir`, `code_get` |
| Part 6 Step 3c | `run_get` |
| Part 6 Step 4a-c | `code_get_json`, `run_get_json` |
| Part 6 Step 4d-e | `code_get_pretty`, `run_get_pretty`, снимок `vscode_get` |
| Part 7 Step 1, Step 2 и Step 3a-b | `code_put` |
| Part 7 Step 3c | `run_put` |
| Part 7 Step 3d | `brief_loopback2`, снимок `router_interfaces` |
| сверх методички | `show running-config interface GigabitEthernet1` в `brief_dhcp`, `show run \| section interface` в `brief_loopback2`, повторные PUT на снимках `vscode_newman` и `vscode_put` |

## Отличия от методички

- Методичка рассчитана на VirtualBox или VMware, на стенде их заменяет QEMU. Описание VBox у интерфейса
  GigabitEthernet1 осталось от начальной конфигурации, которую курс поставляет для VirtualBox.
- Окно Postman заменено его консольным раннером Newman 6.2.3. Запросы лежат
  в `src/restconf.postman_collection.json`, Basic Auth задан в блоке `auth` на уровне коллекции, заголовки
  `Content-Type` и `Accept` в каждом запросе. Ключ `--insecure` соответствует выключателю
  SSL certificate verification в положении OFF.
- Сеанс SSH не остаётся открытым, каждая проверка на маршрутизаторе открывает новый.
- Процесс ncsshd (NETCONF) работает с самого начала, в примерах методички для шагов 2 и 3 части 2 он остановлен.
  Для RESTCONF он не нужен.
- Адрес GigabitEthernet1 вручную задан в консоли маршрутизатора. Команды вводит `tools/csr1000v/desk.py` через
  монитор QEMU, им же сделан снимок экрана.
- На PUT с пустым телом маршрутизатор отвечает 400 с сообщением `0: end of file`, то есть отказывает ещё
  при разборе JSON. Методичка объясняет этот код отсутствием Loopback1 и нехваткой данных.
- Newman на ответе 400 завершается с кодом 0, потому что в коллекции нет тестов. Ненулевых кодов возврата
  в протоколе нет.
- Программы не набираются в VS Code, их записывает сценарий. Файл `restconf-get.py` записан в трёх вариантах,
  после шагов 3b, 4b и 4d части 6. Код тот же, что в листингах в конце методички, только без строк
  с комментариями и с другой расстановкой пробелов.
- VS Code открыт через code-server. На его снимках показаны повторные запуски, и коды ответов отличаются
  от протокола. Первый PUT вернул 201 (ресурс создан), повтор с теми же данными вернул 204 (ресурс заменён),
  это описано в разделе 4.5 RFC 8040. Вывод на снимке `vscode_get` ограничен командой `head -10`.
- Проверка сертификата отключена, имя и пароль записаны в коллекции и в программах, как в методичке. Это учебная
  учётная запись стенда. Что изменить в реальной сети, описано в выводах отчёта.

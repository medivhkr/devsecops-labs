# 8.8.3 Packet Tracer - Implement REST APIs with an SDN Controller: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04). Packet Tracer в CI не запускается, поэтому сеть упражнения
собирает из сетевых пространств имён Linux скрипт `tools/sdn_controller/stand.sh`, тот же, что в работе
8.8.2. PT-Controller0 заменён программой `tools/sdn_controller/controller.py` на Flask. Она входит на
устройства по SSH, соседние сетевые устройства находит по CDP, узлы по LLDP. Адреса методов, которые
вызываются в работе, и имена полей в ответах такие же, как в методичке.

`prepare.sh` работает до начала записи протокола, потому что методичка начинает с готовой сети:

- запускает `stand.sh` и подключает пространство имён `PT-Controller` к порту `Gi1-0-2` на SWL1;
- запускает службы `pt-controller` и `pt-controller-access`;
- командой `sdn-gui setup login credentials discovery` создаёт на контроллере пользователя cisco, добавляет
  учётную запись для входа на устройства и запускает обнаружение сети с адреса 192.168.101.2;
- распаковывает Postman из архива `latest` в `/opt` и копирует `src/postman.py` в `/opt/labnet`.

Служба `pt-controller-access` (socat) слушает 127.0.0.1:58000 и передаёт запросы контроллеру
192.168.101.254 в его пространство имён.

Postman запускается без учётной записи (Lightweight API Client) на виртуальном экране Xvfb. Сценарий
`src/postman.py` запускает приложение, подключается к его окну через Playwright, нажимает кнопки, дожидается
кодов 201 и 200 и сохраняет билет в `ticket.txt`. Версия Postman в протоколе не выводится. В работе 1.1.2,
записанной в тот же день, приложение скачано по той же ссылке, в журнале его запуска указана версия 12.42.3.

## Топология

```
 Example Server       PT-Controller                    PC4
 192.168.101.100      192.168.101.254                  192.168.102.3
        |                    |                                |
     Gi1/0/3              Gi1/0/2                          Gi1/0/24
        +---- SWL1 192.168.101.2 ----+                SWL2 192.168.102.2
                    Gi1/0/1                                Gi1/0/1
                       |                                      |
            R1 Gi0/0/0 192.168.101.1              R2 Gi0/0/0 192.168.102.1
               S0/1/0  192.168.1.2                   S0/1/1  192.168.2.2
                       |                                      |
          +------------------------------ R3 ------------------------------+
          |    S0/1/0  192.168.1.1                   S0/1/1  192.168.2.1   |
          |    Gi0/0/0 10.0.1.1                      Gi0/0/1 10.0.2.1      |
          +----------------------------------------------------------------+
                       |                                      |
                    Gi1/0/1                                Gi1/0/1
               SWR1 10.0.1.2                          SWR2 10.0.1.3
               Gi1/0/3    Gi1/0/4                     Gi1/0/3    Gi1/0/4
                  |          |                           |          |
                SWR3       SWR4                        SWR3       SWR4

 SWR3 10.0.1.4   Gi1/0/1 к SWR1, Gi1/0/2 к SWR2, Gi1/0/21 к Admin, Gi1/0/22 к PC1
 SWR4 10.0.1.5   Gi1/0/1 к SWR1, Gi1/0/2 к SWR2, Gi1/0/23 к PC2, Gi1/0/24 к PC3
 Admin 10.0.1.129, PC1 10.0.1.130, PC2 10.0.2.129, PC3 10.0.2.130
```

В именах портов Linux вместо косой черты стоит дефис, `Gi1/0/2` на схеме соответствует `Gi1-0-2` в командах.
Схемы сети в методичке нет. Связи между SWR1–SWR4 и места подключения компьютеров восстановлены по номерам
портов и порядку устройств в примерах вывода, в файле .pka они могут быть другими.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | ВМ готовят `lab-env/setup-labvm.sh --vm` и `prepare.sh` |
| Part 2 Step 1 | файл .pka не открывается, сеть собирает `prepare.sh` |
| Part 2 Step 2 | `external_access`, снимок `cli_external_access` |
| Part 2 Step 3 | `empty_ticket`, снимок `empty_ticket` |
| Part 3 Step 1a-d, g | `gui_docs`, снимки `user_login`, `docs_menu`, `docs_methods`, `docs_add_ticket` |
| Part 3 Step 1e-f | не выполняются, справки Packet Tracer на стенде нет |
| Part 3 Step 2 | `postman`, снимки `postman_start`, `postman_new_request`, `postman_method`, `postman_body_type`, `postman_body`, `postman_content_type` |
| Part 3 Step 3 | `postman`, снимок `postman_ticket`, затем `ticket_file` |
| Part 4 Step 1 | `postman`, снимок `postman_token` |
| Part 4 Step 2 | `postman`, снимки `postman_network_device`, `postman_network_device_full` |
| Part 4 Step 3 | `postman`, снимок `postman_duplicate` |
| Part 4 Step 4 | `postman`, снимок `postman_host` |
| Part 4 Step 5 | последняя строка `src/postman.py` |
| Part 5 Step 1a-d | `script_ticket`, `script_network_device`, `script_host` |
| Part 5 Step 1e | `get_ticket`, снимок `vscode_get_ticket` |
| Part 5 Step 1f | `replace_ticket` |
| Part 5 Step 2 | `get_network_device`, снимок `vscode_get_network_device` |
| Part 5 Step 3 | `get_host`, снимок `vscode_get_host` |
| Part 6 Step 1, Step 2a-d | `main_host` |
| Part 6 Step 2e | `run_main_host`, снимок `admin_main_host` |
| Part 6 Step 2f | `main_network_device`, `run_main_network_device`, снимок `admin_main_network_device` |
| сверх методички | команда `ss` в `external_access`, снимки `code_tickets` и `code_api` |

Снимки `postman_method`, `postman_body_type` и `postman_network_device` в отчёт не вошли, те же сведения видны
на соседних снимках.

## Отличия от методички

- Окон Packet Tracer нет. Options > Preferences и вкладку Config контроллера заменяет служба
  `pt-controller-access`, вкладку Programming заменяют каталог `REST-APIs` и запуск `python3` в пространстве
  имён Admin.
- Запрос без билета открыт в Google Chrome вместо Chromium.
- Текста программ `01_get-ticket.py`, `02_get-network-device.py` и `03_get-host.py` в методичке нет. Они
  написаны по описанию и примерам вывода, файлы создаёт сценарий.
- Билет в программы подставляет `sed`, вручную файлы не правились. `01_get-ticket.py` при каждом запуске
  получает новый билет, остальные программы берут билет Postman из `ticket.txt`, поэтому номера на снимках
  разные.
- Адреса Admin, PC1, PC2 и PC3 взяты из таблицы адресации. В примерах вывода методички адреса Admin и PC1
  переставлены, адреса PC2 и PC3 тоже.
- Устройства и узлы перечислены в том порядке, в каком их обнаружил контроллер. В методичке порядок другой.
- Методичка обещает в части 4 три запроса, а описывает два. В шаге 3 исходная вкладка названа запросом узлов,
  хотя в ней запрос сетевых устройств.
- Вывод `main.py` напечатан без скобок кортежа, потому что программу выполняет обычный Python 3. Строк
  о запуске и завершении проекта, которые добавляет Packet Tracer, тоже нет.
- Время в протоколе и в ответах контроллера указано в UTC. MAC-адрес контроллера и `globalCredentialId`
  в каждом прогоне новые.
- Пароль и билет записаны прямо в программах, как в методичке. Учётная запись учебная, а билеты хранились
  в памяти контроллера и после удаления ВМ не действуют.

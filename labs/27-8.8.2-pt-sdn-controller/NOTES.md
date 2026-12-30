# 8.8.2 Packet Tracer - Compare CLI and SDN Controller Network Management: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04). Packet Tracer в CI не запускается, файл .pka не
открывался. Сеть с адресами из методички собирает `tools/sdn_controller/stand.sh`, его вызывает
`prepare.sh` до начала записи протокола. Каждому устройству соответствует сетевое пространство имён с
тем же именем, программы запускаются в нём командой `sudo ip netns exec <УСТРОЙСТВО> <команда>`.

| Что в Packet Tracer | Чем заменено |
|---|---|
| маршрутизаторы R1–R3 | FRR (zebra и ospfd), OSPFv2, область 0 |
| коммутаторы SWL1, SWL2, SWR1–SWR4 | мост `vlan1` с STP |
| кабели | пары veth |
| CDP и LLDP | `lldpd` на каждом устройстве |
| командная строка IOS | `device.py`: SSH на порту 22 и консоль `pt-console <УСТРОЙСТВО>` |
| DHCP на R3 | dnsmasq, отдельный процесс для каждого порта |
| Example Server | dnsmasq (DNS), chronyd (NTP), rsyslogd (syslog) |
| PT-Controller0 | `controller.py`, служба `pt-controller`, пространство имён `PT-Controller` |
| Access Enabled, порт 58000 | служба `pt-controller-access` (socat) |
| Web Browser на Admin | Chrome в пространстве имён Admin, действия выполняет `gui.py` |

Файлы стенда лежат в `tools/sdn_controller`. Тот же стенд нужен работе 8.8.3.

## Топология

```
R1    Se0-1-0  192.168.1.2 ----- 192.168.1.1  Se0-1-0   R3
R2    Se0-1-1  192.168.2.2 ----- 192.168.2.1  Se0-1-1   R3

SWL1  Gi1-0-1  ----- Gi0-0-0  R1              192.168.101.1
SWL1  Gi1-0-2  ----- Gi0      PT-Controller   192.168.101.254   (с части 3)
SWL1  Gi1-0-3  ----- Fa0      Example-Server  192.168.101.100

SWL2  Gi1-0-1  ----- Gi0-0-0  R2              192.168.102.1
SWL2  Gi1-0-24 ----- Fa0      PC4             192.168.102.3

SWR1  Gi1-0-1  ----- Gi0-0-0  R3              10.0.1.1
SWR2  Gi1-0-1  ----- Gi0-0-1  R3              10.0.2.1
SWR1  Gi1-0-3  ----- Gi1-0-1  SWR3
SWR1  Gi1-0-4  ----- Gi1-0-1  SWR4
SWR2  Gi1-0-3  ----- Gi1-0-2  SWR3
SWR2  Gi1-0-4  ----- Gi1-0-2  SWR4
SWR3  Gi1-0-21 ----- Fa0      Admin           10.0.1.129
SWR3  Gi1-0-22 ----- Fa0      PC1             10.0.1.130
SWR4  Gi1-0-23 ----- Fa0      PC2             10.0.2.129
SWR4  Gi1-0-24 ----- Fa0      PC3             10.0.2.130
```

Адреса коммутаторов на интерфейсе `vlan1`: SWL1 192.168.101.2, SWL2 192.168.102.2, SWR1–SWR4
10.0.1.2–10.0.1.5. Знак `/` в именах портов заменён дефисом, полное имя записано в `alias`.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 Step 1 | `addresses`, `r3_ospf`, `dhcp_leases`, снимки `cli_r3`, `code_stand` |
| Part 1 Step 2 | `ping_script`, `ping_all`, снимок `vscode_ping_all` |
| Part 2 Step 1–3 | `ssh_devices`, `software_versions`, снимки `cli_ssh`, `cli_versions` |
| Part 3 Step 1 | `swl1_ports`, `controller_add`, `controller_cable`, `controller_port_switch` |
| Part 3 Step 2 | `controller_port`, `controller_address`, `controller_start`, `controller_status` |
| Part 3 Step 3 | `controller_ping`, снимок `cli_controller` |
| Part 3 Step 4 | `gui_setup`, снимки `user_setup`, `user_login`, `dashboard_empty`, `menu` |
| Part 4 Step 1 | `gui_discovery`, снимки `credentials_new`, `credentials` |
| Part 4 Step 2 | `gui_discovery`, снимки `discovery_new`, `discovery_progress`, `discovery_completed` |
| Part 5 Step 1 | `gui_information`, снимки `network_devices`, `network_device_switch`, `network_device_router` |
| Part 5 Step 2 | `gui_information`, снимки `dashboard`, `hosts`, `host_details` |
| Part 5 Step 3 | `gui_information`, снимки `topology`, `topology_device`, `topology_moved` |
| Part 5 Step 4 | `gui_information`, снимки `path_new`, `path_list`, `path_result` |
| Part 6 Step 1 | `example_services`, `example_config`, снимок `example_server` |
| Part 6 Step 2 | `gui_policy`, снимки `qos`, `settings_dns`, `settings_ntp`, `settings_syslog`, `push_dialog`, `push_saved` |
| Part 6 Step 3 | `r1_console`, `clock`, `syslog`, снимки `r1_settings`, `r1_shutdown`, `syslog_server` |

Сверх методички добавлены шаги `cdp_frame`, `controller_log`, `traceroute`, `r1_before`, `push_log` и
`swl1_after`, снимки `cli_cdp`, `cli_discovery`, `cli_push` и снимки кода `code_*`.

## Отличия от методички

- Контроллер написан для этой работы. Он повторяет страницы и REST API контроллера PT-Controller, но
  сам подключается к устройствам по SSH и разбирает вывод команд. Логотипа Cisco в интерфейсе нет.
- Контроллер добавлен в сеть командами `ip` и `systemctl`, а не перетаскиванием значка. Порт 58000
  слушает только 127.0.0.1.
- Команды в консолях и поля в браузере вводит сценарий, поэтому время ручной работы не измерялось.
- Схемы в методичке нет. Соседи SWL1, порты узлов и порядок обнаружения известны из методички 8.8.3,
  соединения SWR1–SWR4 и места компьютеров подобраны по номерам портов и этому порядку. Первые шесть
  устройств контроллер находит в том же порядке, последние три в другом. На стенде это SWR3, SWR4 и
  SWL2, в методичке SWL2, SWR4 и SWR3.
- Строки с версией IOS и загрузчика коммутаторов взяты из методички. В её тексте загрузчик записан как
  4.2.6, в выводе команды 4.26. Для маршрутизаторов версии в методичке нет, 15.5(3)S5 задана в
  `stand.sh`.
- SWR1–SWR4 соединены без VLAN, поэтому LAN1 и LAN2 находятся в одном широковещательном домене. Адреса
  DHCP закреплены за MAC-адресами, на R3 заданы `rp_filter=0`, `arp_ignore=1` и `arp_announce=2`.
- Таймеры STP уменьшены (`forward_delay` 2 с, `hello_time` 1 с, `max_age` 6 с), корень дерева SWR1.
  `lldpd` отправляет объявления раз в 5 с, срок хранения 180 с.
- При первом входе по SSH клиент спрашивает о ключе хоста, в методичке этого вопроса нет. Вместо
  буфера обмена и текстового редактора использованы `tee` и `grep`.
- Контроллер находит шесть узлов, в тексте методички их пять. Шестой Example Server, в методичке 8.8.3
  узлов тоже шесть.
- Перед записью настроек вкладки DNS, NTP и SYSLOG повторно не открывались (Part 6 Step 2, пункт n).
  Введённые значения сверены в окне Push All Network Settings.
- После обнаружения контроллер сам повторяет опрос устройств с паузой 30 с, поэтому `lastUpdated` на
  страницах позже времени обнаружения.
- `show ntp associations` показывает reach 7 в шаге `r1_console` и 17 на снимке `r1_settings`. До 377
  из методички нужно восемь ответов подряд, при опросе раз в 16 с это около двух минут.
- FRR записывает переход `from EXCHANGE to FULL, Exchange Done`, в методичке
  `from LOADING to FULL, Loading Done`. Порядок сообщений OSPF и LINEPROTO бывает разным.
- Serial0/1/0 выключается дважды, в шаге `r1_console` и для снимка `r1_shutdown`. Сообщения R3 об этом
  до сервера не доходят, потому что маршрут к нему шёл через тот же канал. Ошибки отправки записаны в
  `outputs/files/labnet/R3.log`.
- Время в протоколе UTC. До настройки NTP часы устройств идут с 1 марта 1993 года.
- Предупреждение `libibverbs` в выводе `tcpdump` к работе не относится.

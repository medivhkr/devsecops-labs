# Лабораторная работа 8.8.2: Сравнение управления сетью через CLI и контроллер SDN

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: сравнить управление сетью через командную строку и через контроллер SDN, для чего собрать по SSH версии программного обеспечения девяти устройств, затем подключить контроллер, обнаружить им топологию по CDP и записать через него настройки DNS, NTP и syslog.

## Отчёт

- [PDF](../../reports/lab-8.8.2.pdf) · [DOCX](../../reports/lab-8.8.2.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [labnet/R1.log](materials/labnet/R1.log) (7,3 КБ)
- [labnet/R2.log](materials/labnet/R2.log) (5,1 КБ)
- [labnet/R3.log](materials/labnet/R3.log) (6,1 КБ)
- [labnet/SWL1.log](materials/labnet/SWL1.log) (4,8 КБ)
- [labnet/SWL2.log](materials/labnet/SWL2.log) (4,2 КБ)
- [labnet/SWR1.log](materials/labnet/SWR1.log) (4,0 КБ)
- [labnet/SWR2.log](materials/labnet/SWR2.log) (3,1 КБ)
- [labnet/SWR3.log](materials/labnet/SWR3.log) (4,9 КБ)
- [labnet/SWR4.log](materials/labnet/SWR4.log) (3,6 КБ)
- [labnet/syslog.log](materials/labnet/syslog.log) (2,5 КБ)
- [ptna/ping-all.sh](materials/ptna/ping-all.sh) (533 Б)
- [ptna/session.txt](materials/ptna/session.txt) (2,7 КБ)
- [ptna/software-versions.txt](materials/ptna/software-versions.txt) (1,9 КБ)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/code_stand.png"><img src="outputs/files/shots/code_stand.png"></a><br>Скрипт stand.sh: мосты с STP, кабели и адреса маршрутизаторов</td><td width="50%"><a href="outputs/files/shots/cli_r3.png"><img src="outputs/files/shots/cli_r3.png"></a><br>Соседи OSPF, таблица маршрутов и соседи CDP на R3</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_ping_all.png"><img src="outputs/files/shots/vscode_ping_all.png"></a><br>Скрипт ping-all.sh и результат проверки связи</td><td width="50%"><a href="outputs/files/shots/cli_ssh.png"><img src="outputs/files/shots/cli_ssh.png"></a><br>Сеансы SSH с SWR3 на R1 и SWL2</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/cli_versions.png"><img src="outputs/files/shots/cli_versions.png"></a><br>Версии программного обеспечения девяти устройств в файле software-versions.txt</td><td width="50%"><a href="outputs/files/shots/cli_controller.png"><img src="outputs/files/shots/cli_controller.png"></a><br>Адрес и маршруты контроллера, порт 58000 и ping с Admin</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/user_setup.png"><img src="outputs/files/shots/user_setup.png"></a><br>Создание первого пользователя контроллера</td><td width="50%"><a href="outputs/files/shots/menu.png"><img src="outputs/files/shots/menu.png"></a><br>Меню контроллера и панель Dashboard до обнаружения сети</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/cli_cdp.png"><img src="outputs/files/shots/cli_cdp.png"></a><br>Кадр CDP от R1 на порту GigabitEthernet1/0/1 коммутатора SWL1</td><td width="50%"><a href="outputs/files/shots/credentials_new.png"><img src="outputs/files/shots/credentials_new.png"></a><br>Учётная запись, с которой контроллер подключается к устройствам</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/discovery_new.png"><img src="outputs/files/shots/discovery_new.png"></a><br>Параметры обнаружения SWL1</td><td width="50%"><a href="outputs/files/shots/discovery_completed.png"><img src="outputs/files/shots/discovery_completed.png"></a><br>Завершённое обнаружение с девятью устройствами</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/cli_discovery.png"><img src="outputs/files/shots/cli_discovery.png"></a><br>Журнал контроллера: подключения и команды при обнаружении сети</td><td width="50%"><a href="outputs/files/shots/code_discovery.png"><img src="outputs/files/shots/code_discovery.png"></a><br>Функции find_hosts и discover в файле controller.py</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/network_devices.png"><img src="outputs/files/shots/network_devices.png"></a><br>Девять сетевых устройств на вкладке NETWORK DEVICE</td><td width="50%"><a href="outputs/files/shots/network_device_switch.png"><img src="outputs/files/shots/network_device_switch.png"></a><br>Сведения о коммутаторе SWL1 и его соседях</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/dashboard.png"><img src="outputs/files/shots/dashboard.png"></a><br>Панель Dashboard после обнаружения сети</td><td width="50%"><a href="outputs/files/shots/hosts.png"><img src="outputs/files/shots/hosts.png"></a><br>Узлы сети и порты коммутаторов, к которым они подключены</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/topology_device.png"><img src="outputs/files/shots/topology_device.png"></a><br>Схема сети, построенная контроллером, и сведения о R3</td><td width="50%"><a href="outputs/files/shots/path_result.png"><img src="outputs/files/shots/path_result.png"></a><br>Путь от PC1 до PC4 в отчёте Route</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/code_path_trace.png"><img src="outputs/files/shots/code_path_trace.png"></a><br>Функции switched и trace в файле controller.py</td><td width="50%"><a href="outputs/files/shots/example_server.png"><img src="outputs/files/shots/example_server.png"></a><br>Запись DNS и службы, запущенные на Example Server</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/settings_dns.png"><img src="outputs/files/shots/settings_dns.png"></a><br>Настройка DNS, сохранённая в контроллере</td><td width="50%"><a href="outputs/files/shots/push_dialog.png"><img src="outputs/files/shots/push_dialog.png"></a><br>Окно Push All Network Settings перед записью настроек</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/cli_push.png"><img src="outputs/files/shots/cli_push.png"></a><br>Команды, отправленные контроллером на маршрутизаторы</td><td width="50%"><a href="outputs/files/shots/code_push.png"><img src="outputs/files/shots/code_push.png"></a><br>Функции commands и push в файле controller.py</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/r1_settings.png"><img src="outputs/files/shots/r1_settings.png"></a><br>Проверка DNS, NTP и syslog в консоли R1</td><td width="50%"><a href="outputs/files/shots/r1_shutdown.png"><img src="outputs/files/shots/r1_shutdown.png"></a><br>Выключение и включение Serial0/1/0 на R1</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/syslog_server.png"><img src="outputs/files/shots/syslog_server.png"></a><br>Сообщения маршрутизаторов в журнале Example Server</td><td width="50%"><a href="outputs/files/shots/code_events.png"><img src="outputs/files/shots/code_events.png"></a><br>Отправка сообщений syslog и слежение за портами в файле device.py</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-8.8.2.yml)

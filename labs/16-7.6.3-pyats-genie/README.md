# Лабораторная работа 7.6.3: Автоматизированное тестирование с использованием pyATS и Genie

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: освоить автоматизированное тестирование сетевых устройств с помощью pyATS и Genie: установить их в виртуальное окружение Python, запустить пример теста, разобрать вывод команд маршрутизатора Cisco CSR1000v в структурированный вид и сравнить состояние его интерфейса до и после смены адреса.

## Отчёт

- [PDF](../../reports/lab-7.6.3.pdf) · [DOCX](../../reports/lab-7.6.3.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [diff_CSR1kv_show-ipv6-interface-gig-1_parsed.txt](materials/diff_CSR1kv_show-ipv6-interface-gig-1_parsed.txt) (413 Б)
- [pyvenv.cfg](materials/pyvenv.cfg) (70 Б)
- [verify-ipv6-1/CSR1kv_show-ipv6-interface-gig-1_console.txt](materials/verify-ipv6-1/CSR1kv_show-ipv6-interface-gig-1_console.txt) (760 Б)
- [verify-ipv6-1/CSR1kv_show-ipv6-interface-gig-1_parsed.txt](materials/verify-ipv6-1/CSR1kv_show-ipv6-interface-gig-1_parsed.txt) (877 Б)
- [verify-ipv6-1/connection_CSR1kv.txt](materials/verify-ipv6-1/connection_CSR1kv.txt) (4,9 КБ)
- [verify-ipv6-2/CSR1kv_show-ipv6-interface-gig-1_console.txt](materials/verify-ipv6-2/CSR1kv_show-ipv6-interface-gig-1_console.txt) (743 Б)
- [verify-ipv6-2/CSR1kv_show-ipv6-interface-gig-1_parsed.txt](materials/verify-ipv6-2/CSR1kv_show-ipv6-interface-gig-1_parsed.txt) (846 Б)
- [verify-ipv6-2/connection_CSR1kv.txt](materials/verify-ipv6-2/connection_CSR1kv.txt) (4,9 КБ)
- [yaml/testbed.yml](materials/yaml/testbed.yml) (319 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/vscode_script.png"><img src="outputs/files/shots/vscode_script.png"></a><br>Скрипт basic_example_script.py в VS Code и итоги его прямого запуска</td><td width="50%"><a href="outputs/files/shots/vscode_testbed.png"><img src="outputs/files/shots/vscode_testbed.png"></a><br>Файл testbed.yml и результат genie parse в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/router_ip.png"><img src="outputs/files/shots/router_ip.png"></a><br>Адрес GigabitEthernet1 в консоли маршрутизатора</td><td width="50%"><a href="outputs/files/shots/router_ipv6.png"><img src="outputs/files/shots/router_ipv6.png"></a><br>Новый link-local адрес и группы multicast в консоли маршрутизатора</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_diff.png"><img src="outputs/files/shots/vscode_diff.png"></a><br>Различия двух снимков, найденные командой genie diff</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала

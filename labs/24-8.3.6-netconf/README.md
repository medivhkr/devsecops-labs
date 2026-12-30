# Лабораторная работа 8.3.6: Доступ к устройству IOS XE по протоколу NETCONF

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: подключиться к маршрутизатору Cisco CSR1000v по протоколу NETCONF из клиента SSH и из программы на Python, получить его конфигурацию и изменить её с помощью модуля ncclient.

## Отчёт

- [PDF](../../reports/lab-8.3.6.pdf) · [DOCX](../../reports/lab-8.3.6.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [session.txt](materials/session.txt) (69,6 КБ)
- [netconf/interfaces.py](materials/netconf/interfaces.py) (1,5 КБ)
- [netconf/ncclient-netconf.py](materials/netconf/ncclient-netconf.py) (737 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/router_closed.png"><img src="outputs/files/shots/router_closed.png"></a><br>Сеанс NETCONF в консоли маршрутизатора до и после закрытия</td><td width="50%"><a href="outputs/files/shots/router_auth.png"><img src="outputs/files/shots/router_auth.png"></a><br>Сообщение о подключении ncclient в консоли маршрутизатора</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_capabilities.png"><img src="outputs/files/shots/vscode_capabilities.png"></a><br>Программа, которая печатает возможности, и её вывод</td><td width="50%"><a href="outputs/files/shots/vscode_filter.png"><img src="outputs/files/shots/vscode_filter.png"></a><br>Исправленный фильтр и описание GigabitEthernet1 в модели Cisco-IOS-XE-native</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_hostname.png"><img src="outputs/files/shots/vscode_hostname.png"></a><br>Программа, которая меняет имя маршрутизатора</td><td width="50%"><a href="outputs/files/shots/router_hostname.png"><img src="outputs/files/shots/router_hostname.png"></a><br>Консоль маршрутизатора после смены имени</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_loopback.png"><img src="outputs/files/shots/vscode_loopback.png"></a><br>Программа, которая создаёт Loopback1, и её повторный запуск</td><td width="50%"><a href="outputs/files/shots/vscode_newloop.png"><img src="outputs/files/shots/vscode_newloop.png"></a><br>Попытка создать Loopback2 с занятым адресом 10.1.1.1</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_challenge.png"><img src="outputs/files/shots/vscode_challenge.png"></a><br>Программа interfaces.py и её повторный запуск в VS Code</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала

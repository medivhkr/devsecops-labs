# Лабораторная работа 8.3.7: Доступ к устройству IOS XE по протоколу RESTCONF

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: включить на маршрутизаторе Cisco CSR1000v доступ по RESTCONF, прочитать по этому протоколу настройки интерфейсов и создать два loopback-интерфейса: один запросом из коллекции Postman, другой программой на Python.

## Отчёт

- [PDF](../../reports/lab-8.3.7.pdf) · [DOCX](../../reports/lab-8.3.7.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [restconf.postman_collection.json](materials/restconf.postman_collection.json) (4,5 КБ)
- [restconf/restconf-get.py](materials/restconf/restconf-get.py) (469 Б)
- [restconf/restconf-put.py](materials/restconf/restconf-put.py) (1,1 КБ)
- [stand/restconf.postman_collection.json](materials/stand/restconf.postman_collection.json) (4,5 КБ)
- [stand/restconf_off.py](materials/stand/restconf_off.py) (529 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/vscode_collection.png"><img src="outputs/files/shots/vscode_collection.png"></a><br>Заголовки и адрес первого запроса в коллекции Postman</td><td width="50%"><a href="outputs/files/shots/router_address.png"><img src="outputs/files/shots/router_address.png"></a><br>Ручная настройка адреса в консоли маршрутизатора</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_newman.png"><img src="outputs/files/shots/vscode_newman.png"></a><br>Повторный PUT для Loopback1 в терминале VS Code с ответом 204</td><td width="50%"><a href="outputs/files/shots/vscode_get.png"><img src="outputs/files/shots/vscode_get.png"></a><br>Программа restconf-get.py и начало её вывода в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_put.png"><img src="outputs/files/shots/vscode_put.png"></a><br>Повторный запуск restconf-put.py в VS Code с ответом 204</td><td width="50%"><a href="outputs/files/shots/router_interfaces.png"><img src="outputs/files/shots/router_interfaces.png"></a><br>Системные сообщения и три интерфейса в консоли маршрутизатора</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала

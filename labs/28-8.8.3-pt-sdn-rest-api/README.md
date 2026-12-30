# Лабораторная работа 8.8.3: Использование REST API контроллера SDN

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: изучить REST API контроллера SDN, получить у него билет аутентификации и запросить с этим билетом списки сетевых устройств и узлов из Postman, из программ на Python и с узла внутри сети.

## Отчёт

- [PDF](../../reports/lab-8.8.3.pdf) · [DOCX](../../reports/lab-8.8.3.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [ptna/01_get-ticket.py](materials/ptna/01_get-ticket.py) (295 Б)
- [ptna/02_get-network-device.py](materials/ptna/02_get-network-device.py) (351 Б)
- [ptna/03_get-host.py](materials/ptna/03_get-host.py) (365 Б)
- [ptna/ticket.txt](materials/ptna/ticket.txt) (21 Б)
- [ptna/REST-APIs/main.py](materials/ptna/REST-APIs/main.py) (351 Б)
- [stand/postman.py](materials/stand/postman.py) (4,6 КБ)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/cli_external_access.png"><img src="outputs/files/shots/cli_external_access.png"></a><br>Состояние служб, порт 58000 и запрос списка узлов без билета</td><td width="50%"><a href="outputs/files/shots/empty_ticket.png"><img src="outputs/files/shots/empty_ticket.png"></a><br>Ответ контроллера на запрос без билета в браузере</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/user_login.png"><img src="outputs/files/shots/user_login.png"></a><br>Вход в веб-интерфейс контроллера</td><td width="50%"><a href="outputs/files/shots/docs_menu.png"><img src="outputs/files/shots/docs_menu.png"></a><br>Меню контроллера с пунктом API Docs</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/docs_methods.png"><img src="outputs/files/shots/docs_methods.png"></a><br>Методы REST API в документации контроллера</td><td width="50%"><a href="outputs/files/shots/docs_add_ticket.png"><img src="outputs/files/shots/docs_add_ticket.png"></a><br>Описание метода addTicket</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/postman_start.png"><img src="outputs/files/shots/postman_start.png"></a><br>Стартовое окно Postman</td><td width="50%"><a href="outputs/files/shots/postman_new_request.png"><img src="outputs/files/shots/postman_new_request.png"></a><br>Новый запрос в Postman без учётной записи</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/postman_body.png"><img src="outputs/files/shots/postman_body.png"></a><br>Тело запроса с именем и паролем в формате JSON</td><td width="50%"><a href="outputs/files/shots/postman_content_type.png"><img src="outputs/files/shots/postman_content_type.png"></a><br>Заголовки, созданные Postman для запроса POST</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/postman_ticket.png"><img src="outputs/files/shots/postman_ticket.png"></a><br>Ответ контроллера с кодом 201 и билетом</td><td width="50%"><a href="outputs/files/shots/postman_token.png"><img src="outputs/files/shots/postman_token.png"></a><br>Билет в заголовке X-Auth-Token запроса GET</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/postman_network_device_full.png"><img src="outputs/files/shots/postman_network_device_full.png"></a><br>Описание коммутатора SWL1 в ответе контроллера</td><td width="50%"><a href="outputs/files/shots/postman_duplicate.png"><img src="outputs/files/shots/postman_duplicate.png"></a><br>Копирование запроса командой Duplicate Tab</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/postman_host.png"><img src="outputs/files/shots/postman_host.png"></a><br>Ответ 200 на запрос списка узлов</td><td width="50%"><a href="outputs/files/shots/vscode_get_ticket.png"><img src="outputs/files/shots/vscode_get_ticket.png"></a><br>Программа 01_get-ticket.py и её запуск в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_get_network_device.png"><img src="outputs/files/shots/vscode_get_network_device.png"></a><br>Программа 02_get-network-device.py и список сетевых устройств</td><td width="50%"><a href="outputs/files/shots/vscode_get_host.png"><img src="outputs/files/shots/vscode_get_host.png"></a><br>Программа 03_get-host.py и список узлов</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/admin_main_host.png"><img src="outputs/files/shots/admin_main_host.png"></a><br>Список узлов, полученный программой main.py на Admin</td><td width="50%"><a href="outputs/files/shots/admin_main_network_device.png"><img src="outputs/files/shots/admin_main_network_device.png"></a><br>Список сетевых устройств, полученный программой main.py на Admin</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/code_tickets.png"><img src="outputs/files/shots/code_tickets.png"></a><br>Проверка билета в функции guard</td><td width="50%"><a href="outputs/files/shots/code_api.png"><img src="outputs/files/shots/code_api.png"></a><br>Создание билета в функции add_ticket</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-8.8.3.yml)

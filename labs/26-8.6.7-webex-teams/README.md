# Лабораторная работа 8.6.7: Создание программ на Python для управления Webex Teams

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: написать на Python программы, которые через REST API Webex проверяют личный токен доступа, находят пользователя по адресу почты, создают комнату, добавляют в неё участника и отправляют сообщение.

## Отчёт

- [PDF](../../reports/lab-8.6.7.pdf) · [DOCX](../../reports/lab-8.6.7.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [stand/mask.py](materials/stand/mask.py) (1020 Б)
- [stand/python3](materials/stand/python3) (94 Б)
- [webex-teams/authentication.py](materials/webex-teams/authentication.py) (272 Б)
- [webex-teams/create-markdown-message.py](materials/webex-teams/create-markdown-message.py) (442 Б)
- [webex-teams/create-membership.py](materials/webex-teams/create-membership.py) (453 Б)
- [webex-teams/create-rooms.py](materials/webex-teams/create-rooms.py) (430 Б)
- [webex-teams/get-room-details.py](materials/webex-teams/get-room-details.py) (364 Б)
- [webex-teams/list-memberships.py](materials/webex-teams/list-memberships.py) (383 Б)
- [webex-teams/list-people.py](materials/webex-teams/list-people.py) (668 Б)
- [webex-teams/list-rooms.py](materials/webex-teams/list-rooms.py) (311 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/web_token.png"><img src="outputs/files/shots/web_token.png"></a><br>Страница Access the API с полем личного токена</td><td width="50%"><a href="outputs/files/shots/vscode_auth.png"><img src="outputs/files/shots/vscode_auth.png"></a><br>Программа authentication.py и конец её вывода</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_people.png"><img src="outputs/files/shots/web_people.png"></a><br>Описание метода List People и его параметры</td><td width="50%"><a href="outputs/files/shots/vscode_people.png"><img src="outputs/files/shots/vscode_people.png"></a><br>Программа list-people.py с двумя запросами</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_rooms.png"><img src="outputs/files/shots/web_rooms.png"></a><br>Описание метода Create a Room</td><td width="50%"><a href="outputs/files/shots/vscode_create.png"><img src="outputs/files/shots/vscode_create.png"></a><br>Программа create-rooms.py</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_meeting.png"><img src="outputs/files/shots/vscode_meeting.png"></a><br>Программа get-room-details.py и пустой ответ сервиса</td><td width="50%"><a href="outputs/files/shots/web_memberships.png"><img src="outputs/files/shots/web_memberships.png"></a><br>Описание метода Create a Membership</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_invite.png"><img src="outputs/files/shots/vscode_invite.png"></a><br>Программа create-membership.py</td><td width="50%"><a href="outputs/files/shots/vscode_members.png"><img src="outputs/files/shots/vscode_members.png"></a><br>Программа list-memberships.py и список из двух участников</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_messages.png"><img src="outputs/files/shots/web_messages.png"></a><br>Описание метода Create a Message</td><td width="50%"><a href="outputs/files/shots/vscode_message.png"><img src="outputs/files/shots/vscode_message.png"></a><br>Программа create-markdown-message.py</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-8.6.7.yml)

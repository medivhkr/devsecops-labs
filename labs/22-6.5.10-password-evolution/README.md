# Лабораторная работа 6.5.10: Изучение развития методов хранения паролей

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: создать на Flask веб-службу с регистрацией и входом пользователей, сохранить пароли в базе SQLite сначала открытым текстом, а затем в виде хешей SHA-256 и сравнить, что узнает о паролях тот, кто получит файл базы.

## Отчёт

- [PDF](../../reports/lab-6.5.10.pdf) · [DOCX](../../reports/lab-6.5.10.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [security/nohup.out](materials/security/nohup.out) (2,5 КБ)
- [security/password-evolution.py](materials/security/password-evolution.py) (3,1 КБ)
- [security/salt.py](materials/security/salt.py) (206 Б)
- [security/test.db](materials/security/test.db) (20,0 КБ)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/vscode_v0.png"><img src="outputs/files/shots/vscode_v0.png"></a><br>Первая версия password-evolution.py в VS Code</td><td width="50%"><a href="outputs/files/shots/web_index.png"><img src="outputs/files/shots/web_index.png"></a><br>Главная страница службы в Google Chrome</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_v1.png"><img src="outputs/files/shots/vscode_v1.png"></a><br>Вторая версия password-evolution.py с хранением паролей открытым текстом</td><td width="50%"><a href="outputs/files/shots/db_plain.png"><img src="outputs/files/shots/db_plain.png"></a><br>Таблица USER_PLAIN в DB Browser for SQLite</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_v2.png"><img src="outputs/files/shots/vscode_v2.png"></a><br>Функция signup_v2 и начало verify_hash в третьей версии программы</td><td width="50%"><a href="outputs/files/shots/db_hash.png"><img src="outputs/files/shots/db_hash.png"></a><br>Таблица USER_HASH в DB Browser for SQLite</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_salt.png"><img src="outputs/files/shots/vscode_salt.png"></a><br>Программа salt.py и её второй запуск в терминале VS Code</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-6.5.10.yml)

# Лабораторная работа 4.9.2: Интеграция REST API в приложение на Python

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: написать на Python консольное приложение, которое через REST API сервиса Graphhopper находит координаты двух мест, запрашивает маршрут между ними, разбирает ответ в формате JSON и сообщает пользователю об ошибках ввода и запроса.

## Отчёт

- [PDF](../../reports/lab-4.9.2.pdf) · [DOCX](../../reports/lab-4.9.2.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [graphhopper/graphhopper_parse-json_1.py](materials/graphhopper/graphhopper_parse-json_1.py) (433 Б)
- [graphhopper/graphhopper_parse-json_2.py](materials/graphhopper/graphhopper_parse-json_2.py) (1,5 КБ)
- [graphhopper/graphhopper_parse-json_3.py](materials/graphhopper/graphhopper_parse-json_3.py) (1,6 КБ)
- [graphhopper/graphhopper_parse-json_4.py](materials/graphhopper/graphhopper_parse-json_4.py) (1,9 КБ)
- [graphhopper/graphhopper_parse-json_5.py](materials/graphhopper/graphhopper_parse-json_5.py) (3,2 КБ)
- [graphhopper/graphhopper_parse-json_6.py](materials/graphhopper/graphhopper_parse-json_6.py) (3,7 КБ)
- [graphhopper/graphhopper_parse-json_7.py](materials/graphhopper/graphhopper_parse-json_7.py) (4,3 КБ)
- [graphhopper/route.json](materials/graphhopper/route.json) (6,3 КБ)
- [graphhopper/washington.json](materials/graphhopper/washington.json) (469 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/web_home.png"><img src="outputs/files/shots/web_home.png"></a><br>Главная страница Graphhopper с кнопками регистрации</td><td width="50%"><a href="outputs/files/shots/web_docs.png"><img src="outputs/files/shots/web_docs.png"></a><br>Раздел Geocoding в документации API</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_v1.png"><img src="outputs/files/shots/vscode_v1.png"></a><br>Первая версия программы и ответ сервиса</td><td width="50%"><a href="outputs/files/shots/vscode_json.png"><img src="outputs/files/shots/vscode_json.png"></a><br>Ответ Geocoding API в файле washington.json</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_names.png"><img src="outputs/files/shots/vscode_names.png"></a><br>Сборка полного названия места во второй версии программы</td><td width="50%"><a href="outputs/files/shots/vscode_quit.png"><img src="outputs/files/shots/vscode_quit.png"></a><br>Третья версия программы и выход по команде q</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_wrong_key.png"><img src="outputs/files/shots/web_wrong_key.png"></a><br>Ответ сервиса на неверный ключ</td><td width="50%"><a href="outputs/files/shots/vscode_errors.png"><img src="outputs/files/shots/vscode_errors.png"></a><br>Четвёртая версия программы и ввод неизвестного места</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_v5.png"><img src="outputs/files/shots/vscode_v5.png"></a><br>Перевод единиц в пятой версии программы</td><td width="50%"><a href="outputs/files/shots/vscode_route.png"><img src="outputs/files/shots/vscode_route.png"></a><br>Начало списка instructions в файле route.json</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_v6.png"><img src="outputs/files/shots/vscode_v6.png"></a><br>Вывод указаний в шестой версии программы</td><td width="50%"><a href="outputs/files/shots/vscode_v7.png"><img src="outputs/files/shots/vscode_v7.png"></a><br>Выбор способа передвижения в седьмой версии программы</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-4.9.2.yml)

# Лабораторная работа 3.5.7: Создание модульного теста Python

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: изучить возможности фреймворка модульного тестирования unittest и протестировать с его помощью функцию Python, которая рекурсивно ищет ключ в данных JSON.

## Отчёт

- [PDF](../../reports/lab-3.5.7.pdf) · [DOCX](../../reports/lab-3.5.7.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [stand/test_data.py](materials/stand/test_data.py) (4,2 КБ)
- [unittest/recursive_json_search.py](materials/unittest/recursive_json_search.py) (820 Б)
- [unittest/test_data.py](materials/unittest/test_data.py) (4,2 КБ)
- [unittest/test_json_search.py](materials/unittest/test_json_search.py) (637 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_test_data.png"><img src="outputs-gui/files/shots/vscode_test_data.png"></a><br>Начало файла test_data.py в VS Code</td><td width="50%"><a href="outputs-gui/files/shots/vscode_recursive_json_search.png"><img src="outputs-gui/files/shots/vscode_recursive_json_search.png"></a><br>Файл recursive_json_search.py после второй правки и его запуск в VS Code</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_test_json_search.png"><img src="outputs-gui/files/shots/vscode_test_json_search.png"></a><br>Файл test_json_search.py и подробный прогон тестов в VS Code</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [scenario-gui.yml](scenario-gui.yml): запуск программ с графическим интерфейсом
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-3.5.7.yml)

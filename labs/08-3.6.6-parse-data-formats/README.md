# Лабораторная работа 3.6.6: Анализ различных типов данных с помощью Python

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: научиться разбирать средствами Python данные в форматах XML, JSON и YAML: загружать содержимое файла в структуры данных языка, извлекать из них нужные значения и переводить данные из JSON в YAML и обратно.

## Отчёт

- [PDF](../../reports/lab-3.6.6.pdf) · [DOCX](../../reports/lab-3.6.6.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [parsing/myfile.json](materials/parsing/myfile.json) (230 Б)
- [parsing/myfile.xml](materials/parsing/myfile.xml) (438 Б)
- [parsing/myfile.yaml](materials/parsing/myfile.yaml) (215 Б)
- [parsing/parsejson.py](materials/parsing/parsejson.py) (300 Б)
- [parsing/parsexml.py](materials/parsing/parsexml.py) (416 Б)
- [parsing/parseyaml.py](materials/parsing/parseyaml.py) (312 Б)
- [stand/parsing/myfile.json](materials/stand/parsing/myfile.json) (230 Б)
- [stand/parsing/myfile.xml](materials/stand/parsing/myfile.xml) (438 Б)
- [stand/parsing/myfile.yaml](materials/stand/parsing/myfile.yaml) (215 Б)
- [stand/parsing/parsejson.py](materials/stand/parsing/parsejson.py) (61 Б)
- [stand/parsing/parsexml.py](materials/stand/parsing/parsexml.py) (60 Б)
- [stand/parsing/parseyaml.py](materials/stand/parsing/parseyaml.py) (61 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_parsexml.png"><img src="outputs-gui/files/shots/vscode_parsexml.png"></a><br>Скрипт parsexml.py и результат его запуска в VS Code</td><td width="50%"><a href="outputs-gui/files/shots/vscode_parsejson.png"><img src="outputs-gui/files/shots/vscode_parsejson.png"></a><br>Итоговая версия parsejson.py и конец её вывода в VS Code</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_parseyaml.png"><img src="outputs-gui/files/shots/vscode_parseyaml.png"></a><br>Итоговая версия parseyaml.py и конец её вывода в VS Code</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [scenario-gui.yml](scenario-gui.yml): запуск программ с графическим интерфейсом
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-3.6.6.yml)

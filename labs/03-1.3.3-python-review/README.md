# Лабораторная работа 1.3.3: Обзор программирования на Python

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: повторить основы программирования на Python, которые понадобятся в курсе DevNet Associate: работу в интерактивном интерпретаторе, создание и запуск скриптов, типы данных и переменные, списки и словари, ввод данных пользователем, операторы if, for и while, чтение и запись файлов.

## Отчёт

- [PDF](../../reports/lab-1.3.3.pdf) · [DOCX](../../reports/lab-1.3.3.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [python/devices.txt](materials/python/devices.txt) (419 Б)
- [python/devices.txt.bak](materials/python/devices.txt.bak) (373 Б)
- [python/file-access-input.py](materials/python/file-access-input.py) (198 Б)
- [python/file-access.py](materials/python/file-access.py) (131 Б)
- [python/hello-world.py](materials/python/hello-world.py) (22 Б)
- [python/if-acl.py](materials/python/if-acl.py) (272 Б)
- [python/if-vlan.py](materials/python/if-vlan.py) (184 Б)
- [python/personal-info.py](materials/python/personal-info.py) (264 Б)
- [python/while-loop.py](materials/python/while-loop.py) (205 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_hello_world.png"><img src="outputs-gui/files/shots/vscode_hello_world.png"></a><br>Скрипт hello-world.py в VS Code, запущенный клавишами Ctrl+F5 и командой python3</td><td width="50%"><a href="outputs-gui/files/shots/vscode_personal_info.png"><img src="outputs-gui/files/shots/vscode_personal_info.png"></a><br>Код personal-info.py в VS Code и ответы на его запросы</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_if_vlan.png"><img src="outputs-gui/files/shots/vscode_if_vlan.png"></a><br>Изменённый скрипт if-vlan.py и его запуск в терминале VS Code</td><td width="50%"><a href="outputs-gui/files/shots/vscode_if_acl.png"><img src="outputs-gui/files/shots/vscode_if_acl.png"></a><br>Скрипт if-acl.py в VS Code и его запуск с номером 110</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_while_loop.png"><img src="outputs-gui/files/shots/vscode_while_loop.png"></a><br>Итоговая версия while-loop.py в VS Code, подсчёт до 3 и до 5</td><td width="50%"><a href="outputs-gui/files/shots/vscode_file_access.png"><img src="outputs-gui/files/shots/vscode_file_access.png"></a><br>Итоговая версия file-access.py в VS Code и вывод списка devices</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_file_access_input.png"><img src="outputs-gui/files/shots/vscode_file_access_input.png"></a><br>Скрипт file-access-input.py в VS Code и ввод двух устройств</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [scenario-gui.yml](scenario-gui.yml): запуск программ с графическим интерфейсом
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-1.3.3.yml)

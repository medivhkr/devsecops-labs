# Лабораторная работа 1.1.2: Установка виртуальной лабораторной среды

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: подготовить лабораторную среду курса DevNet Associate: виртуальную машину (ВМ) DEVASC с инструментами для лабораторных работ и учётные записи сервисов, которые используются в курсе; изучить порядок установки ВМ в Oracle VirtualBox и состав её программного обеспечения.

## Отчёт

- [PDF](../../reports/lab-1.1.2.pdf) · [DOCX](../../reports/lab-1.1.2.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [devasc](materials/devasc) (30 Б)
- [os-release](materials/os-release) (382 Б)
- [pyvenv.cfg](materials/pyvenv.cfg) (70 Б)
- [setup-labvm.sh](materials/setup-labvm.sh) (1,4 КБ)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-gui/files/shots/app_vscode.png"><img src="outputs-gui/files/shots/app_vscode.png"></a><br>Сценарий setup-labvm.sh и встроенный терминал в VS Code (code-server)</td><td width="50%"><a href="outputs-gui/files/shots/app_browser.png"><img src="outputs-gui/files/shots/app_browser.png"></a><br>Главная страница Cisco DevNet в Google Chrome</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/app_postman.png"><img src="outputs-gui/files/shots/app_postman.png"></a><br>Экран входа Postman при первом запуске</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [scenario-gui.yml](scenario-gui.yml): запуск программ с графическим интерфейсом
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-1.1.2.yml)
- [outputs-gui/transcript.txt](outputs-gui/transcript.txt): протокол запуска программ, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-1.1.2.yml)

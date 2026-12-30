# Лабораторная работа 8.3.5: Изучение моделей YANG

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: найти в репозитории YangModels/yang модель `ietf-interfaces` для Cisco IOS XE 16.9.3, преобразовать её утилитой pyang в дерево и по дереву определить основные узлы модели.

## Отчёт

- [PDF](../../reports/lab-8.3.5.pdf) · [DOCX](../../reports/lab-8.3.5.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [pyang/ietf-interfaces.yang](materials/pyang/ietf-interfaces.yang) (23,7 КБ)
- [pyang/ietf-yang-types.yang](materials/pyang/ietf-yang-types.yang) (17,5 КБ)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/github_1693.png"><img src="outputs/files/shots/github_1693.png"></a><br>Каталог vendor/cisco/xe/1693 репозитория YangModels/yang на GitHub</td><td width="50%"><a href="outputs/files/shots/github_enabled.png"><img src="outputs/files/shots/github_enabled.png"></a><br>Лист enabled в файле ietf-interfaces.yang на GitHub</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_yang.png"><img src="outputs/files/shots/vscode_yang.png"></a><br>Загруженный файл ietf-interfaces.yang в VS Code, лист enabled</td><td width="50%"><a href="outputs/files/shots/vscode_tree.png"><img src="outputs/files/shots/vscode_tree.png"></a><br>Оператор import в начале модели и конец вывода pyang в терминале VS Code</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-8.3.5.yml)

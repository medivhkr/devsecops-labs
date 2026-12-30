# Лабораторная работа 6.2.7: Сборка веб-приложения в контейнере Docker

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: повторить приёмы написания bash-скриптов, создать на Flask веб-приложение, которое показывает IP-адрес клиента, написать скрипт для сборки образа Docker и запуска контейнера с этим приложением, изучить работающий контейнер, остановить и удалить его.

## Отчёт

- [PDF](../../reports/lab-6.2.7.pdf) · [DOCX](../../reports/lab-6.2.7.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [sample-app/running.txt](materials/sample-app/running.txt) (280 Б)
- [sample-app/sample-app.sh](materials/sample-app/sample-app.sh) (681 Б)
- [sample-app/sample_app.py](materials/sample-app/sample_app.py) (253 Б)
- [sample-app/user-input](materials/sample-app/user-input) (85 Б)
- [sample-app/static/style.css](materials/sample-app/static/style.css) (35 Б)
- [sample-app/tempdir/Dockerfile](materials/sample-app/tempdir/Dockerfile) (193 Б)
- [sample-app/tempdir/sample_app.py](materials/sample-app/tempdir/sample_app.py) (253 Б)
- [sample-app/tempdir/static/style.css](materials/sample-app/tempdir/static/style.css) (35 Б)
- [sample-app/tempdir/templates/index.html](materials/sample-app/tempdir/templates/index.html) (191 Б)
- [sample-app/templates/index.html](materials/sample-app/templates/index.html) (191 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/vscode_user_input.png"><img src="outputs/files/shots/vscode_user_input.png"></a><br>Скрипт user-input.sh в VS Code</td><td width="50%"><a href="outputs/files/shots/vscode_app_v1.png"><img src="outputs/files/shots/vscode_app_v1.png"></a><br>Первая версия sample_app.py в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_v1.png"><img src="outputs/files/shots/web_v1.png"></a><br>Первая версия приложения в браузере</td><td width="50%"><a href="outputs/files/shots/vscode_index.png"><img src="outputs/files/shots/vscode_index.png"></a><br>Шаблон страницы templates/index.html в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_app_v2.png"><img src="outputs/files/shots/vscode_app_v2.png"></a><br>Вторая версия sample_app.py с вызовом render_template</td><td width="50%"><a href="outputs/files/shots/web_v2.png"><img src="outputs/files/shots/web_v2.png"></a><br>Вторая версия приложения в браузере</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_build_script.png"><img src="outputs/files/shots/vscode_build_script.png"></a><br>Скрипт sample-app.sh в VS Code</td><td width="50%"><a href="outputs/files/shots/vscode_dockerfile.png"><img src="outputs/files/shots/vscode_dockerfile.png"></a><br>Файл tempdir/Dockerfile, созданный скриптом</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_docker.png"><img src="outputs/files/shots/web_docker.png"></a><br>Страница приложения, запущенного в контейнере</td><td width="50%"><a href="outputs/files/shots/web_stopped.png"><img src="outputs/files/shots/web_stopped.png"></a><br>Страница приложения после остановки контейнера</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-6.2.7.yml)

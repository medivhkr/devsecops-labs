# Лабораторная работа 6.3.6: Построение конвейера CI/CD в Jenkins

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: разместить учебное веб-приложение в репозитории GitHub, развернуть сервер Jenkins в контейнере Docker, создать в Jenkins задания для сборки и проверки приложения и объединить их в конвейер CI/CD.

## Отчёт

- [PDF](../../reports/lab-6.3.6.pdf) · [DOCX](../../reports/lab-6.3.6.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [sample-app/sample-app.sh](materials/sample-app/sample-app.sh) (682 Б)
- [sample-app/sample_app.py](materials/sample-app/sample_app.py) (253 Б)
- [sample-app/static/style.css](materials/sample-app/static/style.css) (35 Б)
- [sample-app/tempdir/Dockerfile](materials/sample-app/tempdir/Dockerfile) (193 Б)
- [sample-app/tempdir/sample_app.py](materials/sample-app/tempdir/sample_app.py) (253 Б)
- [sample-app/tempdir/static/style.css](materials/sample-app/tempdir/static/style.css) (35 Б)
- [sample-app/tempdir/templates/index.html](materials/sample-app/tempdir/templates/index.html) (191 Б)
- [sample-app/templates/index.html](materials/sample-app/templates/index.html) (191 Б)
- [stand/index.html](materials/stand/index.html) (191 Б)
- [stand/jenkins_ui.py](materials/stand/jenkins_ui.py) (7,5 КБ)
- [stand/sample-app.sh](materials/stand/sample-app.sh) (682 Б)
- [stand/sample_app.py](materials/stand/sample_app.py) (253 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/github_first.png"><img src="outputs/files/shots/github_first.png"></a><br>Репозиторий sample-app на GitHub после первой отправки</td><td width="50%"><a href="outputs/files/shots/vscode_sample_app.png"><img src="outputs/files/shots/vscode_sample_app.png"></a><br>Файл sample_app.py с портом 5050 в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_sample_sh.png"><img src="outputs/files/shots/vscode_sample_sh.png"></a><br>Скрипт sample-app.sh с портом 5050 в VS Code</td><td width="50%"><a href="outputs/files/shots/web_app_5050.png"><img src="outputs/files/shots/web_app_5050.png"></a><br>Страница приложения на порту 5050</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/github_commits.png"><img src="outputs/files/shots/github_commits.png"></a><br>История ветки master на GitHub</td><td width="50%"><a href="outputs/files/shots/jenkins_unlock.png"><img src="outputs/files/shots/jenkins_unlock.png"></a><br>Ввод пароля администратора на странице Unlock Jenkins</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_plugins.png"><img src="outputs/files/shots/jenkins_plugins.png"></a><br>Выбор рекомендованных плагинов</td><td width="50%"><a href="outputs/files/shots/jenkins_installing.png"><img src="outputs/files/shots/jenkins_installing.png"></a><br>Установка рекомендованных плагинов Jenkins</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_first_user.png"><img src="outputs/files/shots/jenkins_first_user.png"></a><br>Окно создания первого пользователя Jenkins</td><td width="50%"><a href="outputs/files/shots/jenkins_instance.png"><img src="outputs/files/shots/jenkins_instance.png"></a><br>Адрес сервера в окне Instance Configuration</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_dashboard.png"><img src="outputs/files/shots/jenkins_dashboard.png"></a><br>Главная страница Jenkins после настройки</td><td width="50%"><a href="outputs/files/shots/jenkins_new_build.png"><img src="outputs/files/shots/jenkins_new_build.png"></a><br>Создание задания BuildAppJob</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_credentials_type.png"><img src="outputs/files/shots/jenkins_credentials_type.png"></a><br>Выбор типа учётных данных</td><td width="50%"><a href="outputs/files/shots/jenkins_credentials.png"><img src="outputs/files/shots/jenkins_credentials.png"></a><br>Учётные данные GitHub с временным токеном вместо пароля</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_build_scm.png"><img src="outputs/files/shots/jenkins_build_scm.png"></a><br>Адрес репозитория и учётные данные в настройках BuildAppJob</td><td width="50%"><a href="outputs/files/shots/jenkins_build_step.png"><img src="outputs/files/shots/jenkins_build_step.png"></a><br>Шаг сборки BuildAppJob, который запускает sample-app.sh</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_run_build_console.png"><img src="outputs/files/shots/jenkins_run_build_console.png"></a><br>Последние шаги сборки и список контейнеров в журнале BuildAppJob</td><td width="50%"><a href="outputs/files/shots/jenkins_test_trigger.png"><img src="outputs/files/shots/jenkins_test_trigger.png"></a><br>Настройка запуска TestAppJob после BuildAppJob в разделе Triggers</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_test_step.png"><img src="outputs/files/shots/jenkins_test_step.png"></a><br>Сценарий проверки в задании TestAppJob</td><td width="50%"><a href="outputs/files/shots/jenkins_run_test.png"><img src="outputs/files/shots/jenkins_run_test.png"></a><br>Страница BuildAppJob со ссылкой на зависимое задание TestAppJob</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_run_test_dashboard.png"><img src="outputs/files/shots/jenkins_run_test_dashboard.png"></a><br>Результаты BuildAppJob и TestAppJob на главной странице Jenkins</td><td width="50%"><a href="outputs/files/shots/jenkins_run_test_console.png"><img src="outputs/files/shots/jenkins_run_test_console.png"></a><br>Журнал первой сборки TestAppJob</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_new_pipeline.png"><img src="outputs/files/shots/jenkins_new_pipeline.png"></a><br>Создание задания SamplePipeline с типом Pipeline</td><td width="50%"><a href="outputs/files/shots/jenkins_pipeline_script.png"><img src="outputs/files/shots/jenkins_pipeline_script.png"></a><br>Сценарий конвейера из трёх этапов</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_run_pipeline.png"><img src="outputs/files/shots/jenkins_run_pipeline.png"></a><br>Страница SamplePipeline после первого запуска</td><td width="50%"><a href="outputs/files/shots/jenkins_run_pipeline_console.png"><img src="outputs/files/shots/jenkins_run_pipeline_console.png"></a><br>Этапы Build и Results в журнале SamplePipeline</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/jenkins_run_pipeline_dashboard.png"><img src="outputs/files/shots/jenkins_run_pipeline_dashboard.png"></a><br>Длительность конвейера и двух заданий на главной странице Jenkins</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-6.3.6.yml)

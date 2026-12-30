# Лабораторная работа 7.4.8: Использование Ansible для автоматизации установки веб-сервера

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: настроить Ansible для связи с веб-сервером, автоматизировать установку Apache с помощью плейбука и создать плейбук, который устанавливает Apache с заданными параметрами.

## Отчёт

- [PDF](../../reports/lab-7.4.8.pdf) · [DOCX](../../reports/lab-7.4.8.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [000-default.conf](materials/000-default.conf) (1,3 КБ)
- [apache_80.png](materials/apache_80.png) (169,0 КБ)
- [apache_8081.png](materials/apache_8081.png) (169,0 КБ)
- [ports.conf](materials/ports.conf) (276 Б)
- [ansible-apache/ansible.cfg](materials/ansible-apache/ansible.cfg) (186 Б)
- [ansible-apache/hosts](materials/ansible-apache/hosts) (74 Б)
- [ansible-apache/install_apache_options_playbook.yaml](materials/ansible-apache/install_apache_options_playbook.yaml) (724 Б)
- [ansible-apache/install_apache_playbook.yaml](materials/ansible-apache/install_apache_playbook.yaml) (334 Б)
- [ansible-apache/test_apache_playbook.yaml](materials/ansible-apache/test_apache_playbook.yaml) (99 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_hosts.png"><img src="outputs-gui/files/shots/vscode_hosts.png"></a><br>Inventory-файл hosts и проверка связи модулем ping в VS Code</td><td width="50%"><a href="outputs-gui/files/shots/vscode_test_playbook.png"><img src="outputs-gui/files/shots/vscode_test_playbook.png"></a><br>Плейбук test_apache_playbook.yaml и его запуск в VS Code</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_install_playbook.png"><img src="outputs-gui/files/shots/vscode_install_playbook.png"></a><br>Плейбук install_apache_playbook.yaml и его запуск в VS Code</td><td width="50%"><a href="outputs-gui/files/shots/web_80.png"><img src="outputs-gui/files/shots/web_80.png"></a><br>Страница Apache в Google Chrome по адресу 192.0.2.3</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_options_playbook.png"><img src="outputs-gui/files/shots/vscode_options_playbook.png"></a><br>Плейбук install_apache_options_playbook.yaml и его запуск в VS Code</td><td width="50%"><a href="outputs-gui/files/shots/vscode_ports.png"><img src="outputs-gui/files/shots/vscode_ports.png"></a><br>Файл ports.conf с директивой Listen 8081 в VS Code</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/web_8081.png"><img src="outputs-gui/files/shots/web_8081.png"></a><br>Страница Apache в Google Chrome по адресу 192.0.2.3:8081</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [scenario-gui.yml](scenario-gui.yml): запуск программ с графическим интерфейсом
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-7.4.8.yml)

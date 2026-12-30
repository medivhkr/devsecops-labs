# Лабораторная работа 7.4.7: Использование Ansible для резервного копирования и настройки устройства

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: настроить Ansible для управления маршрутизатором Cisco CSR1000v, сохранить с его помощью резервную копию конфигурации и назначить интерфейсу маршрутизатора адреса IPv6.

## Отчёт

- [PDF](../../reports/lab-7.4.7.pdf) · [DOCX](../../reports/lab-7.4.7.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [ansible-csr1000v/ansible.cfg](materials/ansible-csr1000v/ansible.cfg) (266 Б)
- [ansible-csr1000v/backup_cisco_router_playbook.yaml](materials/ansible-csr1000v/backup_cisco_router_playbook.yaml) (393 Б)
- [ansible-csr1000v/cisco_router_ipv6_config_playbook.yaml](materials/ansible-csr1000v/cisco_router_ipv6_config_playbook.yaml) (639 Б)
- [ansible-csr1000v/hosts](materials/ansible-csr1000v/hosts) (105 Б)
- [ansible-csr1000v/backups/show_run_CSR1kv.txt](materials/ansible-csr1000v/backups/show_run_CSR1kv.txt) (6,4 КБ)
- [ansible-csr1000v/host_vars/CSR1kv.yml](materials/ansible-csr1000v/host_vars/CSR1kv.yml) (442 Б)
- [ansible-csr1000v/ios_configurations/IPv6_output_CSR1kv.txt](materials/ansible-csr1000v/ios_configurations/IPv6_output_CSR1kv.txt) (67 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/vscode_hosts.png"><img src="outputs/files/shots/vscode_hosts.png"></a><br>Каталог ansible и inventory-файл hosts в VS Code</td><td width="50%"><a href="outputs/files/shots/vscode_cfg.png"><img src="outputs/files/shots/vscode_cfg.png"></a><br>Файл ansible.cfg и вывод ansible --version в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_backup.png"><img src="outputs/files/shots/vscode_backup.png"></a><br>Плейбук резервного копирования и его повтор в VS Code</td><td width="50%"><a href="outputs/files/shots/vscode_show_run.png"><img src="outputs/files/shots/vscode_show_run.png"></a><br>Начало резервной копии конфигурации в VS Code</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_ipv6_output.png"><img src="outputs/files/shots/vscode_ipv6_output.png"></a><br>Сохранённый вывод show ipv6 interface brief в VS Code</td><td width="50%"><a href="outputs/files/shots/router_ipv6.png"><img src="outputs/files/shots/router_ipv6.png"></a><br>Адреса IPv6 и раздел GigabitEthernet1 в консоли маршрутизатора</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/vscode_ipv6.png"><img src="outputs/files/shots/vscode_ipv6.png"></a><br>Плейбук настройки IPv6 и его повторный запуск в VS Code</td><td width="50%"><a href="outputs/files/shots/vscode_vault.png"><img src="outputs/files/shots/vscode_vault.png"></a><br>Зашифрованный пароль и запуск плейбука с паролем хранилища в VS Code</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала

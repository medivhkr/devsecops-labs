# 7.4.8 Lab - Use Ansible to Automate Installing a Web Server: заметки к стенду

## Среда

`env: vm`: ВМ Ubuntu 24.04 в GitHub Actions. Службами ssh и apache2 управляет systemd, которого нет
в контейнере Ubuntu 20.04. Имя хоста labvm и пользователя devasc настраивает `lab-env/setup-labvm.sh`,
он же ставит Ansible (ansible-core 2.16.3), openssh-server и sshpass.

`prepare.sh` до начала записи протокола:

- создаёт интерфейс `dummy0` с адресами от 192.0.2.1 до 192.0.2.5, как в ВМ DEVASC;
- задаёт пользователю devasc пароль `Cisco123!` и разрешает вход по паролю в SSH;
- останавливает SSH, чтобы шаг 2 части 2 действительно запускал службу;
- удаляет Apache, который уже есть в образе раннера, вместе с `/etc/apache2` и отключает nginx, чтобы порт 80
  был свободен;
- создаёт каталог `ansible-apache` с пустым `hosts` и `ansible.cfg` из одной строки комментария.

Основной протокол записан 14.11.2026 (`scenario.yml`, `outputs/`). Второй прогон, `scenario-gui.yml`
от 30.12.2026, сделан на такой же новой ВМ и сохранён в `outputs-gui/`. В нём файлы из
`materials/ansible-apache` открыты в VS Code (code-server), плейбуки запущены в его встроенном терминале,
страницы Apache открыты в Google Chrome.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | `setup-labvm.sh`, `prepare.sh` |
| Part 2 Step 1-2 | `ssh_start`, `ssh_status` |
| Part 2 Step 3 | `cd_lab`, панель Explorer на снимке `vscode_hosts` |
| Part 2 Step 4 | `hosts`, `ip_addr`, снимок `vscode_hosts` |
| Part 2 Step 5 | `ansible_cfg`, `ansible_version` |
| Part 3 Step 1 | `ad_hoc_ping`, снимок `vscode_hosts` |
| Part 3 Step 2 | `ad_hoc_echo` |
| Part 4 Step 1-2 | `test_playbook`, `run_test_playbook`, снимок `vscode_test_playbook` |
| Part 4 Step 3-5 | `install_playbook`, `run_install`, снимок `vscode_install_playbook` |
| Part 4 Step 6 | `apache_status`, `curl_80`, снимок `web_80` |
| Part 5 Step 1 | `options_playbook`, снимок `vscode_options_playbook` |
| Part 5 Step 2 | `ports_before`, `vhost_before` |
| Part 5 Step 3 | `run_options` |
| Part 5 Step 4 | `ports_after`, `vhost_after`, `curl_8081`, снимки `vscode_ports` и `web_8081` |
| сверх методички | `ss_listen`, `curl_80_closed`, `rerun_options` |

## Отличия от методички

- Ansible новее: ansible-core 2.16.3 вместо 2.9.6. Плейбуки и переменные `ansible_ssh_user`
  и `ansible_ssh_pass` работают без изменений.
- Файлы записывает сценарий, в VS Code они открыты готовыми.
- Вместо полного `ip addr` выведен только интерфейс `dummy0`.
- Вместо Chromium использован Google Chrome.
- При первой установке задачи INSTALL APACHE2 и ENABLED MOD_REWRITE вернули changed (ok=4 changed=3).
  В примере методички обе вернули ok, то есть Apache там уже стоял.
- После перевода на порт 8081 Apache слушает только его. Порт 443, о котором говорит примечание методички,
  не прослушивается.
- Плейбук с параметрами запущен второй раз, чтобы проверить идемпотентность. Итог ok=5 changed=0 такой же,
  как в примере методички для шага 3 части 5.

## Проверка протокола

Ненулевой код возврата есть у одного шага, `curl_80_closed` (7): так проверено, что порт 80 закрыт.
У остальных шагов обоих прогонов код 0.

Пароль `Cisco123!` взят из методички. Он действует только на одноразовой ВМ и внесён в исключения
`.gitleaks.toml`.

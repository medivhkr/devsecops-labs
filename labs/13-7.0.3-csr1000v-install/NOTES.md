# 7.0.3 Lab - Install the CSR1000v VM: заметки к стенду

## Среда

Маршрутизатор Cisco CSR1000v (IOS XE 17.03.08a) и клиентская ВМ Ubuntu 24.04.5 (имя хоста labvm, пользователь
devasc) работают в QEMU 11.2.0 на персональном компьютере с Windows 11, стенд описан в `tools/csr1000v`.
Сеть 192.168.56.0/24, маршрутизатор получает по DHCP адрес 192.168.56.101, у клиента 192.168.56.102,
у компьютера 192.168.56.1. ISO-образ получен от преподавателя. Он защищён лицензией Cisco и в репозиторий
не входит, поэтому прогона в GitHub Actions нет.

У работы два протокола, оба записаны 30.12.2026:

- `outputs-install`: установка на пустой диск, начало в 03:54:44 UTC. `src/install.sh` готовит файлы и запускает
  ВМ, `src/screens.py` каждые 2 с сохраняет её экран через монитор QEMU. Оставлены 12 кадров, число в имени
  файла означает секунды от включения ВМ.
- `outputs`: проверка связи с той же ВМ, с 04:17:41 до 04:22:52 UTC. Сценарий `scenario.yml` запущен
  в клиентской ВМ, маршрутизатор между протоколами не перезагружался. Файла `prepare.sh` у работы нет.

Процессор эмулируется программно (TCG), отсюда время в протоколах:

- установка с образа заняла 122 с, загрузка с диска до запуска IOS 296 с, сообщения IOS остановились
  на 515-й секунде;
- шаг `webui_devasc` длился 2 мин 10 с, `webui_computer` 2 мин 7 с, почти всё это время загружалась панель
  Dashboard;
- у шагов с SSH, `curl` и `openssl` задан `timeout: 300`.

Часы маршрутизатора отстают от часов компьютера примерно на 43 с, это видно на снимке `webui_devasc`.

## Соответствие шагам методички

Шаги с номером (`01_files` и другие) лежат в `outputs-install/steps`, остальные относятся к `scenario.yml`.

| Методичка | Шаги сценария и снимки |
|---|---|
| Part 1 Step 1 | `01_files`, образ IOS XE |
| Part 1 Step 2 | `01_files`, файл OVA |
| Part 1 Step 3 | `03_unpack`, `04_settings`, `06_disk`, параметры ВМ в `tools/csr1000v/router.sh` |
| Part 1 Step 4 | `-drive` с `index=1` и `index=2` в `router.sh`, содержимое второго диска в `05_config` |
| Part 1 Step 5 | `-netdev user` в `router.sh` |
| Part 1 Step 6 | `router.sh`, его запускает `install.sh` |
| Part 1 Step 7, загрузка | снимки от `000_bios` до `516_services` |
| Part 1 Step 7a | снимок `689_prompt` |
| Part 1 Step 7b | `shot_prompt`, снимок `router_prompt` |
| Part 2 Step 1 | `shot_show_ip`, снимок `router_show_ip` |
| Part 2 Step 2 | `env` |
| Part 2 Step 3 | `ping` |
| Part 2 Step 4 | `ssh` |
| Part 2 Step 5 | `webui_devasc`, снимки `webui_devasc_warning`, `webui_devasc_login`, `webui_devasc` |
| Part 2 Step 6 | `webui_computer`, снимки `webui_computer_warning`, `webui_computer_login`, `webui_computer` |
| сверх методички | `02_sha256`, `ssh_fingerprint`, `version`, `config_log`, `http_headers`, `certificate`, `webui_log` |

## Отличия от методички

- VirtualBox и VMware заменены на QEMU. Окон импорта, настроек ВМ и Host Network Manager на стенде нет, вместо
  них команды `tar -xvf` и `qemu-img create -f qcow2 csr.qcow2 8G` и параметры в `router.sh`.
- Версия образа IOS XE 17.03.08a (534 685 696 байт), в методичке 16.09.05. Там же сказано, что версия могла
  измениться.
- Вместо файла OVA из `DEVASC_CSR1000v.zip` взят `VirtualBox ETW-CSR1000v.ova` (829 440 байт). Баннер в его
  начальной конфигурации на две строки длиннее, в них назван курс Emerging Technologies Workshop: Model Driven
  Programmability. Из архива использованы описание ВМ и компакт-диск `ETW-CSR1000v-disk002.iso`. Файлы
  `csr1000v-universalk9-install.iso` и `ETW-CSR1000v-disk003.vmdk` не понадобились.
- Виртуальных процессоров четыре, в описании ВМ один. Памяти столько же, 4096 МБ.
- Команду `ip domain-name etw.netacad.com` из начальной конфигурации IOS XE 17.3.8a отвергла, остальные
  применились. Вручную она не повторялась, и домена в `running-config` нет. SSH и HTTPS работают и без него.
- Команда `write memory` после сообщения `%PKI-4-NOCONFIGAUTOSAVE` не выполнялась, поэтому сертификат веб-сервера
  в стартовой конфигурации не сохранён.
- Окно ВМ не открывается (`-display none`). Нажатия клавиш передаются в консоль через монитор QEMU, через него же
  снимается экран. Для шагов `shot_prompt` и `shot_show_ip` это делает `tools/csr1000v/desk.py`.
- В клиентской ВМ нет рабочего стола, поэтому Microsoft Edge запущен на компьютере не только в шаге 6 части 2, но
  и в шаге 5. В `webui_devasc` он обращается к маршрутизатору через туннель SSH с прокси-сервером SOCKS
  (порт 1080), прямое соединение компьютера с маршрутизатором на это время отключено командой `set_link lan off`.
  В `webui_computer` оно включено, и запросы к 192.168.56.101 идут на порт 5443 компьютера.
- В Edge ссылка под предупреждением называется Continue to 192.168.56.101 (unsafe), в методичке Proceed to.
  Кнопка входа подписана Log In, в методичке LOGIN NOW. Снимок `webui_computer_warning` на русском языке, потому
  что ключ `--lang=en-US` задан только для `webui_devasc`.
- Снимок `webui_computer_login` в отчёт не вставлен, он побайтно совпадает с `webui_devasc_login`.
- TTL в ответах на `ping` равен 255, в примере методички 63.
- При первом входе по SSH клиент просит подтвердить отпечаток ключа, в примере методички этого вопроса нет.
- Имя cisco и пароль cisco123! взяты из методички, это учебная учётная запись стенда. Что изменить в рабочей
  сети, описано в выводах отчёта.

## Проверка протокола

- Все 13 шагов `scenario.yml` завершились с кодом 0. В `outputs-install` кодов возврата нет, но `install.sh`
  работает с `set -euo pipefail` и останавливается на первой ошибке. `tar` вывел предупреждение
  `A lone zero block at 1620`, но все четыре файла распаковал.
- `version`: версия 17.03.08a, `System image file is "bootflash:packages.conf"`, время работы 15 минут. Оба пакета
  на `bootflash:` записаны в 03:56, во время установки.
- `config_log`: `%CVAC-3-CONFIG_ERROR: 1 error(s)`, через 5 с `%CVAC-4-CONFIG_DONE`.
- `ping`: четыре ответа из четырёх, среднее время 2,211 мс.
- `ssh` и `ssh_fingerprint`: отпечаток один и тот же, `SHA256:u6OD5tYiXYFfDHIqiKP5Lbe3v/aSXYZ922QMSotTunc`.
- `certificate`: в `subject` и `issuer` одно имя, `IOS-Self-Signed-Certificate-3454458666`, срок действия
  с 30.12.2026 04:03:12 до 29.12.2036 04:03:12.
- `webui_log`: вход с 192.168.56.102 в 04:17:57 и с 192.168.56.1 в 04:20:08, две проверки прошли разными путями.
- Работы 7.4.7, 7.6.3, 8.3.6 и 8.3.7 выполнены на другой установке того же образа, поэтому ключ и сертификат там
  свои. Отпечаток ключа `SHA256:2rI0hMl8eS4FM1OJh6LCegGA/1VPaDcPk8MTgbdYM7Y`, номер сертификата 2659168586.
- Тот же отпечаток получается по сертификату из резервной копии конфигурации работы 7.4.7, то есть SSH и HTTPS
  используют одну пару ключей. Проверить можно в каталоге `labs`:

```
sed -n '/self-signed 01/,/quit/p' 14-7.4.7-ansible-backup-config/outputs/files/ansible-csr1000v/backups/show_run_CSR1kv.txt |
  grep -E '^  [0-9A-F ]+$' | xxd -r -p | openssl x509 -inform DER -noout -pubkey |
  ssh-keygen -i -m PKCS8 -f /dev/stdin | ssh-keygen -l -f -
```

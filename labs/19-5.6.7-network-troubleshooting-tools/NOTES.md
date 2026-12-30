# 5.6.7 Lab - Network Troubleshooting Tools: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04). Скрипт `lab-env/setup-labvm.sh --vm` ставит net-tools, iproute2,
iputils-ping, dnsutils и curl, создаёт пользователя devasc и каталог `~/labs/devnet-src` и задаёт имя хоста
labvm.

`prepare.sh` до начала записи протокола добавляет inetutils-traceroute и xterm, запускает `tools/shots/setup.sh`
для снимков экрана, собирает учебную сеть и проверяет её командой `ping -c 1 -W 2 web.lab`. Без ответа скрипт
завершается ошибкой, и сценарий не запускается.

Снимки `term_*.png` делает команда `terminal-shot`. Она открывает xterm на виртуальном экране и набирает
в нём команды. Это отдельные запуски, поэтому время отклика, счётчики пакетов и порядок адресов IPv6
на снимках и в `outputs/steps` разные. Снимок `term_ifconfig.png` сделан до смены MAC-адреса, на нём у lab0
прежний адрес ee:3d:0b:6d:80:30.

## Топология

```
labvm           lab0 10.10.1.2/24
  |
R1   r1.lab     eth0 10.10.1.1/24
                eth1 10.10.2.1/24
  |
R2   r2.lab     eth0 10.10.2.2/24
                eth1 10.10.3.1/24
  |
R3   r3.lab     eth0 10.10.3.2/24
                eth1 10.10.4.1/24
  |
WEB  web.lab    eth0 10.10.4.10/24
```

Маршрутизаторы и узел WEB сделаны сетевыми пространствами имён, линии между ними парами veth. На labvm
добавлен маршрут 10.10.0.0/16 через 10.10.1.1, имена записаны в `/etc/hosts`. С параметром
`icmp_ratelimit=0` маршрутизаторы не ограничивают частоту сообщений ICMP об ошибках и отвечают на каждую
пробу `traceroute`.

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | ВМ готовят `lab-env/setup-labvm.sh` и `prepare.sh` |
| Part 2 Step 1 | `ifconfig_help` |
| Part 2 Step 1, описание add, del, hw ether, up и down | `ifconfig_add`, `ifconfig_del`, `ifconfig_mac`, `ifconfig_down`, `ifconfig_up` |
| Part 2 Step 2 | `ip_addr`, `ifconfig_lab0`, снимок `term_ifconfig` |
| Part 3 Step 1 | `ping_help` |
| Part 3 Step 2 | `ping_cisco`, `ping_web`, снимок `term_ping` |
| Part 4 Step 1 | `traceroute_help` |
| Part 4 Step 2 | `traceroute_web`, `traceroute_icmp`, снимок `term_traceroute` |
| Part 5 Step 1 | `nslookup_cisco`, снимок `term_nslookup` |
| Part 5 Step 2 | `nslookup_ip`, снимок `term_nslookup` |
| Part 5 Step 3 | `nslookup_google` |
| сверх методички | `curl_cisco`, `ping_mtu_ok`, `ping_mtu_big`, `ping_ttl` |

## Отличия от методички

- Ответы ICMP из интернета до ВМ не доходят, и `ping_cisco` теряет все пакеты. Шаг `curl_cisco`
  показывает, что сам сайт доступен. Для `ping` с ответами и для `traceroute` собрана учебная сеть.
- `tracert www.netacad.com` на локальном компьютере не запускался, маршрут прослежен до web.lab.
- Настройки меняются на `lab0`. Через `eth0` ВМ связана с GitHub Actions, выключать его нельзя.
- Для `add` и `del` взят адрес IPv6, потому что в руководстве ifconfig(8) из Ubuntu 24.04 эти параметры
  описаны для IPv6.
- После `down` статический маршрут 10.10.0.0/16 пропадает, и шаг `ifconfig_up` добавляет его снова
  командой `ip route replace`.
- `traceroute` из inetutils по умолчанию не выводит имена и отправляет пробы по UDP. Поэтому один запуск
  сделан с `--resolve-hostnames`, другой с `-I`. `sudo` во втором запуске не обязателен: raw-сокет программа
  открывает и в режиме UDP, а он сработал без `sudo`.
- Оба DNS-сервера вернули одинаковые адреса www.cisco.com, в методичке адреса разные.
- Ненулевые коды возврата ожидаемы: 1 у `ifconfig_down`, `ping_cisco`, `ping_mtu_big` и `ping_ttl` (ответов
  нет), 2 у `ping_help` (так `ping` завершается после вывода справки).

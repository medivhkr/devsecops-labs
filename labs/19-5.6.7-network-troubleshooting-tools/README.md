# Лабораторная работа 5.6.7: Инструменты диагностики сети

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: изучить команды `ifconfig`, `ping`, `traceroute` и `nslookup`, с их помощью посмотреть и изменить настройки сетевого интерфейса, проверить связь с удалённым узлом, определить маршрут до него и получить адреса сайта через DNS.

## Отчёт

- [PDF](../../reports/lab-5.6.7.pdf) · [DOCX](../../reports/lab-5.6.7.docx)

## Материалы работы

Отдельных файлов в этой работе не создавалось, результат записан в протоколе и на снимках экрана.

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/term_ifconfig.png"><img src="outputs/files/shots/term_ifconfig.png"></a><br>Интерфейс lab0 в выводе ifconfig и ip addr</td><td width="50%"><a href="outputs/files/shots/term_ping.png"><img src="outputs/files/shots/term_ping.png"></a><br>Проверка связи с узлом web.lab</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/term_traceroute.png"><img src="outputs/files/shots/term_traceroute.png"></a><br>Маршрут до web.lab, пробы UDP с именами узлов и пробы ICMP</td><td width="50%"><a href="outputs/files/shots/term_nslookup.png"><img src="outputs/files/shots/term_nslookup.png"></a><br>Адреса www.cisco.com и имя узла 8.8.8.8</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-5.6.7.yml)

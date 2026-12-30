# Лабораторная работа 5.4.6: Изучение простой сети

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: познакомиться с устройствами простой сети и с тем, как они взаимодействуют: добавить в топологию два ПК и назначить им адреса IPv4, проверить связь между узлами разных сетей, создать веб-страницу на сервере DEVASC и открыть её с ПК, изучить список доступа межсетевого экрана FIREWALL и проверить, как его изменение влияет на доступ к серверу.

## Отчёт

- [PDF](../../reports/lab-5.4.6.pdf) · [DOCX](../../reports/lab-5.4.6.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [DEVASC-Server-http.log](materials/DEVASC-Server-http.log) (530 Б)
- [index.html](materials/index.html) (119 Б)
- [pt-5.4.6-final-state.txt](materials/pt-5.4.6-final-state.txt) (4,0 КБ)
- [stand/FIREWALL.rules](materials/stand/FIREWALL.rules) (874 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/web_page.png"><img src="outputs/files/shots/web_page.png"></a><br>Страница DEVASC Server в Google Chrome на PC-B</td><td width="50%"><a href="outputs/files/shots/web_page_after.png"><img src="outputs/files/shots/web_page_after.png"></a><br>Страница в Google Chrome на PC-B после удаления правила ICMP</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-5.4.yml)

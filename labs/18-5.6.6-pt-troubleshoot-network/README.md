# Лабораторная работа 5.6.6: Поиск и устранение распространённых неисправностей сети

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: найти и устранить неисправности, из-за которых с компьютера PC-B не открывается сайт www.devasc-netacad.pka, проверив по очереди настройки PC-B, маршрутизаторы R3 и R1, кабель к межсетевому экрану FIREWALL и службу DNS.

## Отчёт

- [PDF](../../reports/lab-5.6.6.pdf) · [DOCX](../../reports/lab-5.6.6.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [DEVASC-Server.conf](materials/DEVASC-Server.conf) (357 Б)
- [Example-Server-dns.conf](materials/Example-Server-dns.conf) (162 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs/files/shots/web_before.png"><img src="outputs/files/shots/web_before.png"></a><br>Ошибка Chrome на PC-B при первом открытии www.devasc-netacad.pka</td><td width="50%"><a href="outputs/files/shots/web_by_ip.png"><img src="outputs/files/shots/web_by_ip.png"></a><br>Страница DEVASC Server, открытая с PC-B по адресу https://209.165.200.227</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/web_after.png"><img src="outputs/files/shots/web_after.png"></a><br>Страница DEVASC Server, открытая с PC-B по имени www.devasc-netacad.pka</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-5.6.6.yml)

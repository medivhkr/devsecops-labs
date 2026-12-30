# Лабораторная работа 7.0.3: Установка виртуальной машины CSR1000v

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: установить виртуальный маршрутизатор Cisco CSR1000v, который нужен следующим работам курса, и проверить связь с ним из клиентской виртуальной машины и с компьютера.

## Отчёт

- [PDF](../../reports/lab-7.0.3.pdf) · [DOCX](../../reports/lab-7.0.3.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [stand/install.sh](materials/stand/install.sh) (886 Б)
- [stand/screens.py](materials/stand/screens.py) (661 Б)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-install/files/shots/000_bios.png"><img src="outputs-install/files/shots/000_bios.png"></a><br>Пустой диск не загружается, BIOS переходит к компакт-диску</td><td width="50%"><a href="outputs-install/files/shots/004_grub_iso.png"><img src="outputs-install/files/shots/004_grub_iso.png"></a><br>Меню GRUB на установочном образе</td></tr>
<tr><td width="50%"><a href="outputs-install/files/shots/018_sha1.png"><img src="outputs-install/files/shots/018_sha1.png"></a><br>Проверка SHA-1 при загрузке с образа</td><td width="50%"><a href="outputs-install/files/shots/046_partitions.png"><img src="outputs-install/files/shots/046_partitions.png"></a><br>Разметка пустого диска</td></tr>
<tr><td width="50%"><a href="outputs-install/files/shots/114_copy_image.png"><img src="outputs-install/files/shots/114_copy_image.png"></a><br>Копирование пакетов IOS XE на диск</td><td width="50%"><a href="outputs-install/files/shots/122_install_finished.png"><img src="outputs-install/files/shots/122_install_finished.png"></a><br>Конец установки и перезагрузка с диска</td></tr>
<tr><td width="50%"><a href="outputs-install/files/shots/128_grub_disk.png"><img src="outputs-install/files/shots/128_grub_disk.png"></a><br>Меню GRUB на диске после установки</td><td width="50%"><a href="outputs-install/files/shots/424_ios_version.png"><img src="outputs-install/files/shots/424_ios_version.png"></a><br>Запуск IOS версии 17.3.8a</td></tr>
<tr><td width="50%"><a href="outputs-install/files/shots/468_first_start.png"><img src="outputs-install/files/shots/468_first_start.png"></a><br>Первый запуск IOS и ошибка в команде ip domain-name</td><td width="50%"><a href="outputs-install/files/shots/492_config_applied.png"><img src="outputs-install/files/shots/492_config_applied.png"></a><br>Конфигурация сохранена, адрес получен по DHCP</td></tr>
<tr><td width="50%"><a href="outputs-install/files/shots/516_services.png"><img src="outputs-install/files/shots/516_services.png"></a><br>Последние сообщения IOS о ключах, SSH и сертификате</td><td width="50%"><a href="outputs-install/files/shots/689_prompt.png"><img src="outputs-install/files/shots/689_prompt.png"></a><br>Баннер и приглашение CSR1kv&gt; после нажатия Enter</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/router_prompt.png"><img src="outputs/files/shots/router_prompt.png"></a><br>Переход в привилегированный режим без пароля</td><td width="50%"><a href="outputs/files/shots/router_show_ip.png"><img src="outputs/files/shots/router_show_ip.png"></a><br>Адрес интерфейса GigabitEthernet1 в консоли маршрутизатора</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/webui_devasc_warning.png"><img src="outputs/files/shots/webui_devasc_warning.png"></a><br>Предупреждение Edge о сертификате маршрутизатора</td><td width="50%"><a href="outputs/files/shots/webui_devasc_login.png"><img src="outputs/files/shots/webui_devasc_login.png"></a><br>Страница входа в веб-интерфейс CSR1000v</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/webui_devasc.png"><img src="outputs/files/shots/webui_devasc.png"></a><br>Панель Dashboard при входе через клиентскую ВМ</td><td width="50%"><a href="outputs/files/shots/webui_computer_warning.png"><img src="outputs/files/shots/webui_computer_warning.png"></a><br>Предупреждение о сертификате при обращении с компьютера</td></tr>
<tr><td width="50%"><a href="outputs/files/shots/webui_computer.png"><img src="outputs/files/shots/webui_computer.png"></a><br>Панель Dashboard при входе с компьютера</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала
- [outputs-install/transcript.txt](outputs-install/transcript.txt): протокол установки

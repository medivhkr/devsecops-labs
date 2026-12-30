# 3.6.6 Parse Different Data Types with Python: заметки к сценарию

## Среда: container

Контейнер ubuntu:20.04 с Python 3.8, как ВМ DEVASC. Службы, сеть и устройства не нужны: работа
использует только Python 3, стандартные модули `xml.etree.ElementTree`, `re`, `json` и PyYAML.
PyYAML берётся из пакета `python3-yaml` (на 20.04 это версия 5.3.1), его ставит
`lab-env/setup-labvm.sh`. Методичка ничего не устанавливает (в ВМ DEVASC PyYAML уже есть),
поэтому `pip3 install` в сценарии нет. `xmltodict` в работе не используется.

Снимки VS Code сделаны отдельным прогоном 30.12.2026: сценарий `scenario-gui.yml`, среда `vm` (Ubuntu 24.04,
Python 3.12.3), редактор code-server, результат в `outputs-gui/`. Шаг `scripts` кладёт в
`~/labs/devnet-src/parsing` итоговые скрипты из `materials/parsing`, каждый шаг `shot_*` открывает один
скрипт и запускает его во встроенном терминале. Снимки отнесены к шагам методички в таблице ниже.

## Подготовка (prepare.sh)

В ВМ DEVASC файлы лежат в `~/labs/devnet-src/parsing` заранее. `prepare.sh` копирует их из `src/parsing/`:

- содержимое `myfile.xml`, `myfile.json`, `myfile.yaml` взято из методички и совпадает с её текстом
  построчно, кроме переносов длинных строк с токенами в PDF;
- заготовки `parsexml.py`, `parsejson.py`, `parseyaml.py` содержат одну строку-комментарий. Методичка
  их содержимое не приводит: в `parseyaml.py` записана та же строка, что в ВМ DEVASC, в двух других она
  написана по аналогии. Заготовки в протокол не выводятся (видны только в `ls -l`)
  и перезаписываются шагами `write_file`.

## Соответствие шагов

| Методичка | Шаги сценария |
|---|---|
| Part 1 (запуск ВМ) | `env`, `pyyaml_version` |
| Part 2 Step 1a | `cd_parsing`, `ls_parsing`, `cat_xml` |
| Part 2 Step 1b–e / Step 2 | `parsexml` / `run_parsexml`, снимок `vscode_parsexml` |
| Part 3 Step 1a | `cat_json` |
| Part 3 Step 1b–d / 2a | `parsejson_v1` / `run_parsejson_v1` |
| Part 3 Step 2b / 2c | `parsejson_v2` / `run_parsejson_v2` |
| Part 3 Step 3a / 3b | `parsejson_v3` / `run_parsejson_v3`, снимок `vscode_parsejson` |
| Part 4 Step 1a | `cat_yaml` |
| Part 4 Step 1b–d / 2a | `parseyaml_v1` / `run_parseyaml_v1` |
| Part 4 Step 2b / 2c | `parseyaml_v2` / `run_parseyaml_v2` |
| Part 4 Step 3a / 3b | `parseyaml_v3` / `run_parseyaml_v3`, снимок `vscode_parseyaml` |

## Отличия от методички

1. Part 1 (запуск ВМ DEVASC) не выполняется. Вместо неё показан стенд: ОС, имя хоста,
   версии Python и PyYAML.
2. В VS Code открыты и запущены только итоговые версии скриптов, код в нём не набирался. В основном
   прогоне редактора нет: на каждую точку «сохранить и запустить» шаг `write_file` записывает накопленную
   версию скрипта. Промежуточные версии есть в `steps.json`, итоговые в `files/parsing`. Код взят
   из методички без изменений.
3. Добавлены `cd ~/labs/devnet-src/parsing` (в методичке он подразумевается приглашением),
   `ls -l` и `cat myfile.*` (содержимое файлов методичка приводит в тексте).
4. В методичке ожидаемый вывод Part 3 Step 2c напечатан с ошибкой: лишняя строка `1209600`,
   нет двоеточия после «is» и точки после «seconds». В протоколе приведён вывод, который этот код даёт на стенде.
5. В образце вывода Part 4 Step 3b строки JSON сдвинуты на 2 пробела, хотя код методички задаёт
   `indent=4`. В протоколе отступ 4 пробела.

## Проверка протокола

- Все 14 команд завершились с кодом 0. `strict: true` и `expect_exit: 0` делают прогон CI
  красным при любой ошибке.
- `parsexml.py` выводит `merge` и `set`. `yaml.dump` даёт блочный стиль с ключами по алфавиту,
  `json.dumps` даёт отступ в 4 пробела.
- Строка словаря (227 символов) в протоколе перенесена по ширине терминала (100 колонок),
  так она выглядит на экране.
- Пустой строки в конце вывода `parsejson.py` (после YAML) в протоколе нет: labrun обрезает
  пустые строки в конце шага. На снимке `vscode_parsejson` она видна перед приглашением.
- Вывод семи запусков совпал с образцами методички, кроме Part 3 Step 2c (пункт 4) и Part 4 Step 3b
  (пункт 5). Локальная проверка (Python 3.14, PyYAML 6.0.3) дала тот же вывод, что и стенд
  с Python 3.8.10 и PyYAML 5.3.1.
- `outputs-gui`: 5 шагов, все с кодом 0. Вывод на снимках сверен с `run_parsexml`, `run_parsejson_v3`
  и `run_parseyaml_v3`, видимые строки совпали. Начало вывода `parsejson.py` и `parseyaml.py` на снимки
  не попало, терминал прокручен к концу.

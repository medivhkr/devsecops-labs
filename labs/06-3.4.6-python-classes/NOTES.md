# 3.4.6 Explore Python Classes: заметки к сценарию

## Среда

Основной сценарий идёт в среде `env: container`. Это Ubuntu 20.04 с Python 3.8, как в ВМ DEVASC.
Работа использует только стандартный Python: службы, сеть и устройства не нужны, поэтому ВМ (`vm`) для него не требуется.
В среде `vm` выполнен второй сценарий, `scenario-gui.yml`, он делает снимки VS Code.
`prepare.sh` создаёт каталог `~/labs/devnet-src/python` (в ВМ DEVASC он уже есть) и передаёт его пользователю `devasc`.
Запуск в CI: workflow `.github/workflows/lab-3.4.6.yml` (`lab: 06-3.4.6-python-classes`), задание `lab` для основного
сценария и задание `gui` для снимков.

## Соответствие шагов

| Методичка | Шаги сценария | Что делается |
|---|---|---|
| Part 1 | `env` | Вместо запуска ВМ показан стенд: ОС, имя хоста, версия Python |
| Part 2 Step 1 | `repl_function` | (доп.) Аналог псевдокода функции в `python3`: вызов по имени, `type()` даёт `function` |
| Part 2 Step 2 | `repl_method` | (доп.) Класс `className` с тремя методами, вызовы через `myClass`, `type()` даёт `method`, вызов `method1Name()` без объекта даёт `NameError` |
| Part 3a–d | `cd_python`, `mycity_def`, `mycity_calls`, `cat_mycity`, `run_mycity` | `myCity.py` и его запуск |
| Part 4 Step 1a–g | `location_init`, `location_loc`, `cat_location_1`, `run_location_1` | Класс `Location`, `__init__()`, объект `loc` |
| Part 4 Step 2a–e | `location_method`, `cat_location_2`, `run_location_2` | Метод `myLocation()`, запуск без вывода |
| Part 4 Step 3a–d | `location_loc1`, `run_location_3`, `location_more`, `run_location_4` | Один объект, затем четыре |
| Part 4 Step 4 | `cat_location_final` | Итоговый `myLocation.py` |
| Part 5 | `circle_file`, `cat_circle`, `run_circle`, `repl_str` | `circleClass.py`, его запуск и (доп.) роль `str()` |

В методичке Part 1, Part 3 и Part 5 не разбиты на шаги. Поэтому их заголовки имеют вид `Part 1`, `Part 3a…3d`, `Part 5`, без `Step N`.

## Снимки VS Code (`scenario-gui.yml`)

Прогон 30.12.2026 на ВМ Ubuntu 24.04 с Python 3.12.3, результат в `outputs-gui/`. Итоговые версии файлов из
`materials/python` скопированы на ВМ, открыты в VS Code (code-server) и запущены командой `python3` во встроенном терминале.

| Снимок | Методичка |
|---|---|
| `vscode_my_city` | Part 3b–d: `myCity.py` и его запуск |
| `vscode_my_location` | Part 4 Step 3d, Step 4: `myLocation.py` с четырьмя объектами |
| `vscode_circle_class` | Part 5: `circleClass.py`, запуск дополнительный |

## Отличия от методички

- Файлы не набирались в редакторе. Текст файла задаёт шаг `write_file`, затем выполняется `cat`. Содержимое файлов сохраняется в `steps.json` и `files/python/`. В VS Code открыты только итоговые версии, промежуточные версии `myLocation.py` есть в основном протоколе. Автоотступы VS Code (Part 4 Step 1b, 2b, 2d) учтены в тексте файлов: 4 пробела на уровень.
- Part 1: ВМ DEVASC заменена контейнером `ubuntu:20.04` (пользователь `devasc`, хост `labvm`).
- Part 2: в методичке только псевдокод, намеренно записанный не по правилам Python, и ничего не выполняется. Добавлены исполняемые аналоги в интерпретаторе. В методах есть `self`, без него метод в Python не вызвать. Строки в `print()` написаны свои.
- Part 5: в методичке скрипт только разбирается, запуска и вывода нет. Здесь скрипт сохранён в `circleClass.py` и запущен. Отступы выровнены до 4/8 пробелов (в оригинале тела двух методов имеют отступ 6, это тоже корректно). `print (` с пробелом оставлен как в оригинале. Добавлена проверка в интерпретаторе: без `str()` сложение строки с числом даёт `TypeError`, как и сказано в методичке.
- Комментарии из методички в файлы не перенесены: в Part 4 Step 3a она разрешает их не писать, на вывод они не влияют.
- Вместо `Your_Name` / `Your_Country` из методички подставлены имя и страна студента Адиса Азаматова (`Adis`, `Kyrgyzstan`), как требует задание, в шагах `location_loc` и `location_more`.

## Проверка протокола

- Протокол от 29.12.2026: 24 шага, все коды возврата 0. В `steps.json` нет `interact_timeouts`, `timeout`, `unexpected_exit`, в том числе у шагов `repl_*`.
- `run_mycity`, `run_location_1`, `run_location_3`, `run_location_4` совпадают с выводом методички. У `run_location_2` вывода нет, код возврата 0.
- `run_circle` печатает 12.56, 31.400000000000002 и 43.96. Число 31.400000000000002 получается из-за двоичного представления float, это не ошибка.
- В `files/python/` лежат `myCity.py`, `myLocation.py`, `circleClass.py`.
- Вывод на снимках VS Code совпадает с шагами `run_mycity`, `run_location_4` и `run_circle`. На `vscode_circle_class` конец строки 13 не поместился в окно редактора, целиком она есть в шаге `cat_circle`.

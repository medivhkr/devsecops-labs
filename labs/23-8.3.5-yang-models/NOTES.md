# 8.3.5 Lab - Explore YANG Models: заметки к стенду

## Среда

`env: vm` (ВМ GitHub Actions, Ubuntu 24.04). Скрипт `lab-env/setup-labvm.sh --vm` задаёт имя хоста labvm,
создаёт пользователя devasc и каталог `~/labs/devnet-src`.

`prepare.sh` до начала записи протокола запускает `tools/shots/setup.sh` для снимков экрана и ставит pyang
командой `pip3 install` в домашний каталог devasc. В протокол эта установка не попадает.

Переменные сеанса заданы в `shell_init`:

- `PIP_BREAK_SYSTEM_PACKAGES=1`, без неё pip в Ubuntu 24.04 отказывается выполнять `pip3 install pyang --upgrade`;
- `$HOME/.local/bin` в `PATH`, туда pip ставит команду `pyang`.

В `outputs/files/pyang` лежат обе загруженные модели, `ietf-interfaces.yang` (ревизия 2014-05-08, RFC 7223)
и `ietf-yang-types.yang` (ревизия 2013-07-15, RFC 6991).

## Соответствие шагам методички

| Методичка | Шаги сценария |
|---|---|
| Part 1 | ВМ готовит `lab-env/setup-labvm.sh`, каталог показан шагом `cd_src` |
| Part 2 Step 1a-c | снимок `github_1693` (шаг `shot_repo`) |
| Part 2 Step 1d | снимок `github_enabled` (шаг `shot_leaf`), `leaf_enabled` |
| Part 2 Step 2a-d | снимок `vscode_yang` (шаг `shot_yang`) |
| Part 2 Step 2e | `mkdir` |
| Part 2 Step 2f-g | не выполнялись, адрес для `wget` взят из методички |
| Part 2 Step 2h | `cd_pyang` |
| Part 2 Step 2i | `wget`, `ls` |
| Part 3 Step 1 | `pyang_v`, `pip_upgrade` |
| Part 3 Step 2a | отдельного шага нет, каталог `pyang` уже текущий |
| Part 3 Step 2b | `pyang_help`, `pyang_formats` |
| Part 3 Step 2c | `tree`, снимок `vscode_tree` (шаг `shot_tree`) |
| сверх методички | `wget_types`, `tree_clean`, `skeleton` |

Контрольных вопросов в методичке нет.

## Отличия от методички

- Вместо Chromium используется Google Chrome на виртуальном экране Xvfb. Страницы открыты по прямым ссылкам,
  поэтому переходы vendor > cisco > xe > 1693 и прокрутка списка до моделей IETF не показаны.
- Методичка называет ветку master, в репозитории YangModels/yang сейчас используется main. Отдельной ветки master
  нет, API GitHub перенаправляет запрос о ней на main. Ссылки на страницы GitHub записаны с main, а в адресах
  для `wget` оставлена master, как в методичке. Файлы по ним загружаются.
- VS Code открыт через code-server сразу на каталоге `pyang`. Команды выполняются в обычном сеансе bash,
  в терминале VS Code построено только дерево для снимка `vscode_tree`.
- Для снимка `vscode_tree` дерево выведено с ограничением `head -16`, полное дерево записано
  в `outputs/steps/14_tree.txt`.
- Версии pyang и lxml не закреплены, pip поставил 2.7.1 и 6.2.1 вместо 2.2.1 и 4.5.0. Дерево модели при этом
  совпадает с примером методички построчно, а в списке форматов добавился `flatten`.

## Коды возврата

- `tree` завершается с кодом 1. В `ietf-interfaces.yang` есть `import ietf-yang-types`, а этого модуля
  в каталоге ещё нет, поэтому pyang пишет `module "ietf-yang-types" not found in search path`. В методичке
  та же строка есть в примере вывода. Шаг `wget_types` загружает модуль, после этого ошибки нет.
- `tree_clean` возвращает код команды `head`, а не pyang. Чистую проверку показывает код 0 шага `skeleton`.
- У остальных 16 шагов код 0.

# Лабораторная работа 4.5.5: Изучение REST API с помощью симулятора API и Postman

Выполнил: студент группы БИС-2-23 Азаматов Адис.

Цель работы: изучить документацию REST API симулятора School Library, выполнить запросы к API со страницы документации и из Postman (получение списка книг и токена, добавление и удаление книг) и добавить в библиотеку 100 книг программой на Python.

## Отчёт

- [PDF](../../reports/lab-4.5.5.pdf) · [DOCX](../../reports/lab-4.5.5.docx)

## Материалы работы

Итоговые версии файлов, созданных при выполнении работы (сняты со стенда после прогона):

- [library.postman_collection.json](materials/library.postman_collection.json) (3,0 КБ)
- [school-library-sim.log](materials/school-library-sim.log) (19,2 КБ)
- [swagger.json](materials/swagger.json) (8,4 КБ)
- [school-library/add100MoreBooks.py](materials/school-library/add100MoreBooks.py) (1,1 КБ)
- [school-library/add100RandomBooks.py](materials/school-library/add100RandomBooks.py) (1,1 КБ)
- [school-library/list_all_books.py](materials/school-library/list_all_books.py) (948 Б)
- [stand/add100RandomBooks.py](materials/stand/add100RandomBooks.py) (1,1 КБ)
- [stand/library.postman_collection.json](materials/stand/library.postman_collection.json) (3,0 КБ)
- [stand/postman.py](materials/stand/postman.py) (4,7 КБ)
- [stand/school_library_sim.py](materials/stand/school_library_sim.py) (25,7 КБ)
- [stand/swagger.py](materials/stand/swagger.py) (3,1 КБ)

## Снимки экрана

<table>
<tr><td width="50%"><a href="outputs-gui/files/shots/swagger_library.png"><img src="outputs-gui/files/shots/swagger_library.png"></a><br>Главная страница School Library с начальными книгами</td><td width="50%"><a href="outputs-gui/files/shots/swagger_docs.png"><img src="outputs-gui/files/shots/swagger_docs.png"></a><br>Страница документации API: список операций и значки замка</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/swagger_get_books.png"><img src="outputs-gui/files/shots/swagger_get_books.png"></a><br>Ответ на запрос GET /books на странице документации</td><td width="50%"><a href="outputs-gui/files/shots/swagger_include_isbn.png"><img src="outputs-gui/files/shots/swagger_include_isbn.png"></a><br>Ответ на запрос GET /books с параметром includeISBN=true</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/swagger_sign_in.png"><img src="outputs-gui/files/shots/swagger_sign_in.png"></a><br>Окно Sign in, которое Chrome открыл после ответа 401</td><td width="50%"><a href="outputs-gui/files/shots/swagger_token.png"><img src="outputs-gui/files/shots/swagger_token.png"></a><br>Токен в ответе на запрос POST /loginViaBasic</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/swagger_authorize.png"><img src="outputs-gui/files/shots/swagger_authorize.png"></a><br>Окно Available authorizations со вставленным токеном</td><td width="50%"><a href="outputs-gui/files/shots/swagger_post_book.png"><img src="outputs-gui/files/shots/swagger_post_book.png"></a><br>Добавление книги с id 4 запросом POST /books</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/swagger_library_added.png"><img src="outputs-gui/files/shots/swagger_library_added.png"></a><br>Главная страница School Library с добавленными книгами 4 и 5</td><td width="50%"><a href="outputs-gui/files/shots/swagger_get_book.png"><img src="outputs-gui/files/shots/swagger_get_book.png"></a><br>Получение книги с id 4 запросом GET /books/4</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/swagger_delete_book.png"><img src="outputs-gui/files/shots/swagger_delete_book.png"></a><br>Удаление книги с id 4 запросом DELETE /books/4</td><td width="50%"><a href="outputs-gui/files/shots/postman_methods.png"><img src="outputs-gui/files/shots/postman_methods.png"></a><br>Новый запрос в Postman и список методов HTTP</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/postman_get_books.png"><img src="outputs-gui/files/shots/postman_get_books.png"></a><br>Запрос GET /books в Postman и ответ 200 OK</td><td width="50%"><a href="outputs-gui/files/shots/postman_basic_auth.png"><img src="outputs-gui/files/shots/postman_basic_auth.png"></a><br>Вход в Postman с авторизацией Basic Auth и полученный токен</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/postman_api_key.png"><img src="outputs-gui/files/shots/postman_api_key.png"></a><br>Авторизация API Key с ключом X-API-KEY в Postman</td><td width="50%"><a href="outputs-gui/files/shots/postman_post_book.png"><img src="outputs-gui/files/shots/postman_post_book.png"></a><br>Тело запроса POST /books в Postman и ответ 200 OK</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/postman_books_added.png"><img src="outputs-gui/files/shots/postman_books_added.png"></a><br>Список книг в Postman после добавления книги с id 4</td><td width="50%"><a href="outputs-gui/files/shots/postman_params.png"><img src="outputs-gui/files/shots/postman_params.png"></a><br>Запрос GET /books с двумя параметрами в Postman</td></tr>
<tr><td width="50%"><a href="outputs-gui/files/shots/vscode_add_books.png"><img src="outputs-gui/files/shots/vscode_add_books.png"></a><br>Программа add100RandomBooks.py в VS Code и конец её вывода в терминале</td><td width="50%"><a href="outputs-gui/files/shots/library_after.png"><img src="outputs-gui/files/shots/library_after.png"></a><br>Главная страница School Library после запуска программы</td></tr>
</table>

## Как выполнялась работа

- [scenario.yml](scenario.yml): команды работы в порядке методички
- [scenario-gui.yml](scenario-gui.yml): запуск программ с графическим интерфейсом
- [prepare.sh](prepare.sh): подготовка стенда до начала записи
- [NOTES.md](NOTES.md): соответствие шагов методички и отличия от неё
- [outputs/transcript.txt](outputs/transcript.txt): протокол терминала, [прогоны в GitHub Actions](https://github.com/medivhkr/devsecops-labs/actions/workflows/lab-4.5.5.yml)

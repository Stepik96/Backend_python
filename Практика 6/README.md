# Практика 6. База данных и Django ORM

Вторая часть Блогикума. Модели Post, Category и Location описаны в blogicum/blog/models.py. Главная страница показывает до пяти свежих публикаций. Запрос published_posts исключает будущие записи, черновики и скрытые категории. Для проверки создайте администратора командой `python blogicum/manage.py createsuperuser`, откройте /admin/ и снимите отметку публикации у записи. После обновления ленты запись исчезнет.

## Запуск

Выполняйте команды из папки «Практика 6» в активном окружении Python 3.12. Загрузите db.json один раз при создании базы.

```sh
python -m pip install -r requirements.txt
python blogicum/manage.py migrate
python blogicum/manage.py loaddata db.json
python blogicum/manage.py runserver
```

Откройте [главную страницу](http://127.0.0.1:8000/). Остановите сервер сочетанием Ctrl+C. Для запуска тестов выполните `python -m pytest`.

Основой служит учебный проект «Блогикум» Яндекс Практикума. Условия использования приведены в [LICENSE](LICENSE).

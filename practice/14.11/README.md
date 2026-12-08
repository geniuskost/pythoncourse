# 14.11

```
cd shop
python manage.py runserver
```

**Практика 1.** Картки 6 товарів із зображеннями. Код картки: [card.html](shop/catalog/templates/catalog/card.html), скріншот `cards.png`.

**Практика 2.** Моделі з [gist](https://gist.github.com/sunmeat/629e2cc7f5ebae33e56e49992a34bb40) у [catalog/models.py](shop/catalog/models.py):

1. `python manage.py makemigrations` — схема зафіксована в `catalog/migrations/0001_initial.py`;
2. `python manage.py migrate` — таблиці створені.

Файл бази: `shop/db.sqlite3`, його вміст (таблиці та SQL): [db_schema.txt](db_schema.txt).

# 21.11

Приклад [sunmeat/adminka](https://github.com/sunmeat/adminka), база замінена на SQLite.

```
cd adminka
pip install -r ../../requirements.txt
python manage.py migrate
python manage.py shell < add_data.py
python manage.py runserver
```

**Практика 1.** Автори та книги додані командами Django shell ([add_data.py](adminka/add_data.py)), статистика «автор — середня вартість книжок»: [stats.txt](stats.txt).

**Практика 2.** Суперкористувач і ще два користувачі: `cp .env.example .env`, потім `python manage.py create_users`. Скріншот списку: `users.png`.

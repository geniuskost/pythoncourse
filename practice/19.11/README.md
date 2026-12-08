# 19.11

```
cd project
pip install -r ../../requirements.txt
cp .env.example .env      # вписати свої значення
python manage.py migrate
python manage.py runserver
```

**Практика 1.** Ключ і параметри підключення до БД винесені в `.env` ([settings.py](project/config/settings.py) читає їх через `python-dotenv`). `.env` у `.gitignore`, у репозиторії лише зразок `.env.example`.

**Практика 2.** У моделі додано CHECK-обмеження та індекси ([models.py](project/catalog/models.py)), створена друга міграція й застосована. Вивід термінала: [migration_output.txt](migration_output.txt).

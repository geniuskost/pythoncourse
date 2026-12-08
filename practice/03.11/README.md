# 03.11

```
cd project
pip install -r ../../requirements.txt
python manage.py runserver
```

**Практика 1.** Новий проєкт, додатки `main` та `rates` (`python manage.py startapp rates`). Розділи «Про мене» (біографія, цікаві факти) та «Про моє місто» (основні дані, цікаві місця). Скріншоти: `biography.png`, `facts.png`, `city_info.png`, `city_places.png`.

**Практика 2.** Контролер-клас `CurrencyAsyncTemplateView` ([project/rates/views.py](project/rates/views.py)) з асинхронним методом `get`, курси з API НБУ. Сторінка `/rates/`, скріншот `rates.png`.

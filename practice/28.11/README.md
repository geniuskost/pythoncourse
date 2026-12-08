# 28.11

```
cd gallery
python manage.py migrate
python manage.py runserver
```

**Практика 1.** Завантаження до 10 фото за раз ([forms.py](gallery/photos/forms.py)), файли зберігаються на локальному сервері Django (`media/gallery/`) і показуються галереєю. Скріншот `gallery.png`.

**Практика 2.** Кожне фото записується в БД (модель `Photo`) з часом завантаження; `TIME_ZONE = 'Europe/Kyiv'`. Скріншот `gallery_db.png`.

**Практика 3.** Пошук фото за частиною назви файла (без урахування регістру). Скріншот `search.png`.

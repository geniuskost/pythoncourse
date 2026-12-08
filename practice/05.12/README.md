# 05.12

Приклад сервера [sunmeat/django_drf3](https://github.com/sunmeat/django_drf3) (виконавці, альбоми, треки) — лише API-частина.

```
cd server
pip install -r ../../requirements.txt
python manage.py migrate
python manage.py seed       # завантажує треки з Deezer
python manage.py runserver
```

**Практика 1.** Власний HTML-клієнт ([server/client/index.html](server/client/index.html)) відкривається на `http://localhost:8000/`. Скріншот `client.png`.

**Практика 2.** React-клієнт викладача [sunmeat/django_drf4_react](https://github.com/sunmeat/django_drf4_react), підключений до цього сервера (CORS для `http://localhost:5173` увімкнено). Скріншот `react.png`.

```
git clone https://github.com/sunmeat/django_drf4_react.git
cd django_drf4_react
echo VITE_DJANGO_ORIGIN=http://localhost:8000 > .env
npm install
npm run dev
```

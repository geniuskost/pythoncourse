# 03.12

```
pip install -r ../requirements.txt
cd api
python manage.py runserver
```

**Практика 1.** `GET /api/fact` — випадковий факт, `GET /api/exchange` — долар, євро, біткоїн. Код контролера: [api/info/views.py](api/info/views.py). Скріншоти browsable API: `api_fact.png`, `api_exchange.png`.

**Практика 2.** Свій трекліст на Django REST Framework (`tracklist/`): модель, серіалізатор, `ViewSet`, роутер; треки додаються міграцією.

```
cd tracklist
python manage.py migrate
python manage.py runserver
```

`http://localhost:8000/api/tracks/`, скріншот `tracklist.png`.

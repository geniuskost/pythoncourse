# API «Моя компанія»

Базова адреса: `http://127.0.0.1:8000/api/v1/`

| Колекція | Список / створення | Один запис (GET, PUT, PATCH, DELETE) |
|---|---|---|
| Відділи | `departments/` | `departments/<id>/` |
| Співробітники | `employees/` | `employees/<id>/` |
| Співробітники відділу | `departments/<id>/employees/` | |
| Послуги | `services/` | `services/<id>/` |
| Клієнти | `clients/` | `clients/<id>/` |
| Новини | `news/` | `news/<id>/` |

Скріншоти:

![Browsable API](screenshots/api_root.png)
![Список відділів](screenshots/api_departments.png)
![JSON-відповідь](screenshots/api_json.png)

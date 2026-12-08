# 26.11

**Практика 1.** Приклад форми ([sunmeat/django_forms](https://github.com/sunmeat/django_forms)) з додатковим чекбоксом і власними стилями. HTML: [contact.html](forms/app/templates/app/contact.html), скріншот `contact_form.png`.

```
cd forms
python manage.py runserver
```

**Практика 2.** Копія проєкту «Моя компанія» (`company/`):

- `/complaint/` — форма скарги на товар або послугу: ім'я, прізвище, телефон, email, назва, дата придбання, опис. Імена — лише літери, перевіряються email, телефон і дата; прийняті дані виводяться на сторінці;
- `/products/` — форма додавання товару із зображенням, яке обирає користувач.

```
cd company
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Скріншоти: `complaint_form.png`, `products.png`.

# 12.11

```
cd shop
python manage.py runserver
```

**Практика 1.** Розділ «Каталог товарів»: список із 6 об’єктів класу `Product` ([shop/catalog/products.py](shop/catalog/products.py)) передається в шаблон.

**Практика 2.** Цикл та умови DTL ([шаблон](shop/catalog/templates/catalog/catalog.html)): знижка лише якщо більше 0, кінцева ціна, кількість товарів, «Товарів поки немає» (`/?empty=1`), картки дорожчі за 5000 грн виділені. Скріншоти: `catalog.png`, `catalog_empty.png`.

**Практика 3.** Фільтри ([shop_filters.py](shop/catalog/templatetags/shop_filters.py)): `thursday_discount` (−25% по четвергах), `divide_by_53`, `reverse_if_a`. Скріншот `filters.png`.

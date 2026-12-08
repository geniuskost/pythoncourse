class Product:
    """Простий клас товару (без бази даних)."""

    def __init__(self, name, price, category, discount=0):
        self.name = name
        self.price = price
        self.category = category
        self.discount = discount

    @property
    def final_price(self):
        return round(self.price * (100 - self.discount) / 100)


PRODUCTS = [
    Product('Ноутбук AeroBook 14', 32999, 'Гаджети', 10),
    Product('Бездротова миша Glide', 899, 'Периферія'),
    Product('Навушники Wave Pro', 5499, 'Аксесуари', 15),
    Product('Механічна клавіатура Click', 3299, 'Периферія', 5),
    Product('Монітор Vision 27', 11499, 'Периферія'),
    Product('Портативна колонка Boom', 1999, 'Аксесуари', 20),
]

# Запуск: python manage.py shell < add_data.py
from django.db.models import Avg, Count

from app.models import Author, Book

authors = [
    ('Ліна Костенко', 1930, 4.9, [('Маруся Чурай', 220, 320), ('Берестечко', 224, 280)]),
    ('Сергій Жадан', 1974, 4.7, [('Ворошиловград', 440, 350), ('Інтернат', 336, 390)]),
    ('Василь Шкляр', 1951, 4.6, [('Чорний Ворон', 384, 300), ('Маруся', 320, 260)]),
]

for name, birth_year, rating, books in authors:
    author, _ = Author.objects.get_or_create(name=name, defaults={'birth_year': birth_year, 'rating': rating})
    for title, pages, price in books:
        Book.objects.get_or_create(title=title, author=author, defaults={'pages': pages, 'price': price, 'stock': 5})

print('Автор — середня вартість книжок')
for author in Author.objects.annotate(avg_price=Avg('books__price'), total=Count('books')).order_by('name'):
    print(f'{author.name}: {author.avg_price or 0:.2f} грн (книг: {author.total})')

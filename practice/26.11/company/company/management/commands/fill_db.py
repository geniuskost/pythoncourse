from datetime import date

from django.core.management.base import BaseCommand
from django.db import transaction

from company.models import Client, Department, Employee, News, Service

DEPARTMENTS = [
    ('Розробка', 'Веб-сервіси та мобільні застосунки', 3, '+380 48 000 00 01'),
    ('Дизайн', 'Інтерфейси та фірмовий стиль', 2, '+380 48 000 00 02'),
    ('Тестування', 'Контроль якості продуктів', 3, '+380 48 000 00 03'),
    ('Аналітика', 'Вимоги та дослідження', 2, '+380 48 000 00 04'),
    ('Підтримка', 'Допомога клієнтам', 1, '+380 48 000 00 05'),
]

EMPLOYEES = [
    ('Олена Коваленко', 'Генеральний директор', 'Аналітика', date(2015, 3, 2)),
    ('Андрій Мельник', 'Технічний директор', 'Розробка', date(2018, 5, 14)),
    ('Ірина Шевченко', 'Фінансовий директор', 'Аналітика', date(2022, 1, 10)),
    ('Максим Бондаренко', 'Директор з розвитку', 'Підтримка', date(2025, 9, 1)),
    ('Софія Ткаченко', 'Дизайнер', 'Дизайн', date(2021, 7, 19)),
    ('Денис Кравченко', 'Backend-розробник', 'Розробка', date(2020, 2, 3)),
    ('Марія Олійник', 'Frontend-розробник', 'Розробка', date(2023, 4, 11)),
    ('Артем Поліщук', 'QA-інженер', 'Тестування', date(2024, 6, 3)),
]

SERVICE_KINDS = ['Лендинг', 'Інтернет-магазин', 'CRM-система', 'Мобільний застосунок', 'Телеграм-бот',
                 'Дизайн інтерфейсу', 'Тестування', 'Технічна підтримка']
SERVICE_PLANS = ['Старт', 'Базовий', 'Стандарт', 'Плюс', 'Бізнес', 'Профі', 'Преміум', 'Максимум',
                 'Корпоративний', 'Стартап', 'Експрес', 'Індивідуальний', 'VIP', 'Річний']

NEWS = [
    ('Новий офіс в Одесі', 'Ми переїхали в сучасний простір у центрі міста.', date(2026, 10, 28), True),
    ('Запуск оновленого сайту', 'Новий сайт з розділами про компанію та офіси.', date(2026, 10, 15), False),
    ('Команда зросла до 120 людей', 'До нас приєдналися нові розробники та дизайнери.', date(2026, 10, 2), False),
    ('Партнерство з європейським ринком', 'Відкрито представництва у Франції та Австрії.', date(2026, 9, 20), False),
]

CLIENTS = [
    ('Петро Іваненко', 'petro@example.com', '+380 67 000 00 01', 'Потрібен інтернет-магазин.'),
    ('Анна Савченко', 'anna@example.com', '+380 67 000 00 02', 'Цікавить CRM-система.'),
    ('Jean Dupont', 'jean@example.com', '+33 1 00 00 00 01', 'Потрібен мобільний застосунок.'),
]


class Command(BaseCommand):
    help = 'Заповнює таблиці проєкту тестовими даними'

    @transaction.atomic
    def handle(self, *args, **options):
        for model in (Employee, Department, Service, News, Client):
            model.objects.all().delete()

        departments = {
            name: Department.objects.create(name=name, description=description, floor=floor, phone=phone)
            for name, description, floor, phone in DEPARTMENTS
        }
        for number, (full_name, position, department, hired_at) in enumerate(EMPLOYEES, start=1):
            Employee.objects.create(full_name=full_name, position=position, department=departments[department],
                                    email=f'employee{number}@mycompany.example', hired_at=hired_at)

        # 8 видів * 14 пакетів = 112 послуг
        Service.objects.bulk_create(
            Service(title=f'{kind} «{plan}»', description=f'{kind}: пакет «{plan}».',
                    price=5000 + kind_number * 1000 + plan_number * 750,
                    duration_days=7 + plan_number * 3)
            for plan_number, plan in enumerate(SERVICE_PLANS)
            for kind_number, kind in enumerate(SERVICE_KINDS)
        )
        for title, text, published_at, is_hot in NEWS:
            News.objects.create(title=title, text=text, published_at=published_at, is_hot=is_hot)
        for name, email, phone, message in CLIENTS:
            Client.objects.create(name=name, email=email, phone=phone, message=message)

        self.stdout.write(self.style.SUCCESS(f'Готово. Послуг у базі: {Service.objects.count()}'))

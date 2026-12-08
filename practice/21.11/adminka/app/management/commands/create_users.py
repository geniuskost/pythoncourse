import os

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = 'Створює суперкористувача та двох звичайних користувачів (для локальної перевірки)'

    def handle(self, *args, **options):
        password = os.getenv('TEST_USER_PASSWORD')
        if not password:
            raise CommandError('Задайте TEST_USER_PASSWORD у файлі .env (зразок — .env.example)')

        users = [
            ('admin', 'admin@example.com', True),
            ('olena', 'olena@example.com', False),
            ('taras', 'taras@example.com', False),
        ]
        for username, email, is_super in users:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={'email': email, 'is_staff': is_super, 'is_superuser': is_super},
            )
            if created:
                user.set_password(password)
                user.save()
            self.stdout.write(f"{username}: {'створено' if created else 'вже існує'}")

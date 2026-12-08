from django.core.validators import MinValueValidator
from django.db import models


class Department(models.Model):
    name = models.CharField('Назва', max_length=100, unique=True)
    description = models.TextField('Опис', blank=True)
    floor = models.PositiveSmallIntegerField('Поверх', default=1)
    phone = models.CharField('Телефон', max_length=30, blank=True)

    class Meta:
        verbose_name = 'Відділ'
        verbose_name_plural = 'Відділи'

    def __str__(self):
        return self.name


class Employee(models.Model):
    full_name = models.CharField('ПІБ', max_length=150)
    position = models.CharField('Посада', max_length=100)
    department = models.ForeignKey(Department, verbose_name='Відділ', on_delete=models.CASCADE,
                                   related_name='employees')
    email = models.EmailField('Email')
    hired_at = models.DateField('Дата прийому')
    photo = models.ImageField('Фото', upload_to='employees/', blank=True)

    class Meta:
        verbose_name = 'Співробітник'
        verbose_name_plural = 'Співробітники'

    def __str__(self):
        return self.full_name


class Service(models.Model):
    title = models.CharField('Назва', max_length=150)
    description = models.TextField('Опис', blank=True)
    price = models.DecimalField('Ціна, грн', max_digits=10, decimal_places=2)
    duration_days = models.PositiveIntegerField('Термін, днів', default=1)
    is_active = models.BooleanField('Доступна', default=True)
    image = models.ImageField('Зображення', upload_to='services/', blank=True)

    class Meta:
        verbose_name = 'Послуга'
        verbose_name_plural = 'Послуги'

    def __str__(self):
        return self.title


class Client(models.Model):
    name = models.CharField('Імʼя', max_length=150)
    email = models.EmailField('Email')
    phone = models.CharField('Телефон', max_length=30, blank=True)
    message = models.TextField('Повідомлення', blank=True)
    created_at = models.DateTimeField('Створено', auto_now_add=True)

    class Meta:
        verbose_name = 'Клієнт'
        verbose_name_plural = 'Клієнти'

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    text = models.TextField('Текст')
    published_at = models.DateField('Дата публікації')
    is_hot = models.BooleanField('Важлива', default=False)
    image = models.ImageField('Зображення', upload_to='news/', blank=True)

    class Meta:
        verbose_name = 'Новина'
        verbose_name_plural = 'Новини'

    def __str__(self):
        return self.title


class Product(models.Model):
    name = models.CharField('Назва', max_length=100)
    price = models.DecimalField('Ціна, грн', max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    description = models.TextField('Опис', blank=True)
    image = models.ImageField('Зображення', upload_to='products/')
    created_at = models.DateTimeField('Додано', auto_now_add=True)

    class Meta:
        verbose_name = 'Товар'
        verbose_name_plural = 'Товари'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

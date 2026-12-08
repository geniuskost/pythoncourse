from django.db import models


class Photo(models.Model):
    image = models.ImageField('Фото', upload_to='gallery/')
    name = models.CharField('Назва файла', max_length=255)
    uploaded_at = models.DateTimeField('Завантажено', auto_now_add=True)

    class Meta:
        verbose_name = 'Фото'
        verbose_name_plural = 'Фото'
        ordering = ['-uploaded_at', 'name']

    def __str__(self):
        return self.name

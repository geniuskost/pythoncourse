from django.db import models


class Track(models.Model):
    title = models.CharField('Назва', max_length=200)
    artist = models.CharField('Виконавець', max_length=200)
    year = models.PositiveIntegerField('Рік')
    duration = models.PositiveIntegerField('Тривалість, с')

    class Meta:
        ordering = ['id']
        verbose_name = 'Трек'
        verbose_name_plural = 'Треки'

    def __str__(self):
        return f'{self.artist} — {self.title}'

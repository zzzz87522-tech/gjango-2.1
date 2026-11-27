from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    full_name = models.CharField('ФИО', max_length=150, blank=True)

    def __str__(self):
        return self.full_name or self.username


class Request(models.Model):
    CATEGORY_CHOICES = [
        ('interior', 'Дизайн интерьера'),
        ('exterior', 'Дизайн экстерьера'),
        ('landscape', 'Ландшафтный дизайн'),
        ('renovation', 'Ремонт под ключ'),
    ]

    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Принято в работу'),
        ('done', 'Выполнено'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests')
    title = models.CharField('Заголовок', max_length=100)
    category = models.CharField('Категория', max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField('Описание')
    photo = models.ImageField('Фото', upload_to='requests/', blank=True, null=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField('Создана', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return self.title

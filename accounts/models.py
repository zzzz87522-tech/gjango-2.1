from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    full_name = models.CharField('ФИО', max_length=150, blank=True)

    def __str__(self):
        return self.full_name or self.username


class Category(models.Model):
    name = models.CharField('Название', max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'


class Request(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Принято в работу'),
        ('done', 'Выполнено'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    title = models.CharField('Заголовок', max_length=100)
    description = models.TextField('Описание')
    photo = models.ImageField('Фото', upload_to='requests/', blank=True, null=True)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField('Создана', auto_now_add=True)
    admin_comment = models.TextField('Комментарий администратора', blank=True)
    design_image = models.ImageField('Дизайн', upload_to='designs/', blank=True, null=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return self.title

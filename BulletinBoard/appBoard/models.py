from django.conf import settings
from django.db import models

from django_ckeditor_5.fields import CKEditor5Field

from .validators import validate_video


class Category(models.Model):
    """Категория объявлений."""

    name = models.CharField(
        max_length=112,
        unique=True,
        verbose_name='Название категории'
    )

    slug = models.SlugField(
        max_length=112,
        unique=True,
        verbose_name='URL категории'
    )

    description = models.TextField(
        blank=True,
        verbose_name='Описание категории'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    class Meta:
        ordering = ['name']
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name


class Advertisement(models.Model):
    """Объявление пользователя."""

    title = models.CharField(
        max_length=208,
        verbose_name='Заголовок'
    )

    content = CKEditor5Field(
        verbose_name='Содержание объявления'
    )

    video = models.FileField(
        upload_to='advertisements/videos/',
        blank=True,
        null=True,
        validators=[validate_video],
        verbose_name='Видеофайл'
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='advertisements',
        verbose_name='Автор'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='advertisements',
        verbose_name='Категория'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='Дата обновления'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Объявление'
        verbose_name_plural = 'Объявления'

    def __str__(self):
        return self.title


class Response(models.Model):
    """Отклик пользователя на объявление."""

    content = CKEditor5Field(
        verbose_name='Текст отклика'
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='responses',
        verbose_name='Автор отклика'
    )

    advertisement = models.ForeignKey(
        Advertisement,
        on_delete=models.CASCADE,
        related_name='responses',
        verbose_name='Объявление'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    is_accepted = models.BooleanField(
        default=False,
        verbose_name='Отклик принят'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Отклик'
        verbose_name_plural = 'Отклики'

    def __str__(self):
        return f'Отклик #{self.pk} на «{self.advertisement.title}»'

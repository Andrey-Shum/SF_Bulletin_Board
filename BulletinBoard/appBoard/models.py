from pathlib import Path

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

from django_ckeditor_5.fields import CKEditor5Field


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


def validate_video(value):
    """Проверка формата, размера и сигнатуры видеофайла."""

    allowed_extensions = ['.mp4', '.webm', '.mov', '.avi']
    max_size = 512 * 1024 * 1024  # 512 МБ

    extension = Path(value.name).suffix.lower()

    if extension not in allowed_extensions:
        raise ValidationError(
            'Допустимые форматы видео: MP4, WEBM, MOV, AVI.'
        )

    if value.size > max_size:
        raise ValidationError(
            'Размер видео не должен превышать 512 МБ.'
        )

    # Проверяем сигнатуру содержимого файла.
    try:
        position = value.tell()
        value.seek(0)
        header = value.read(12)
        value.seek(position)
    except (AttributeError, OSError):
        raise ValidationError(
            'Не удалось проверить содержимое видеофайла.'
        )

    if extension == '.webm':
        valid_signature = header.startswith(b'\x1a\x45\xdf\xa3')

    elif extension in ['.mp4', '.mov']:
        valid_signature = (
            len(header) >= 8
            and header[4:8] == b'ftyp'
        )

    else:  # AVI
        valid_signature = (
            len(header) >= 12
            and header[:4] == b'RIFF'
            and header[8:12] == b'AVI '
        )

    if not valid_signature:
        raise ValidationError(
            'Содержимое файла не соответствует формату видео.'
        )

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

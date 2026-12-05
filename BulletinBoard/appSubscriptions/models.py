from django.conf import settings
from django.db import models

# Create your models here.


class Subscription(models.Model):
    """Подписка пользователя на категорию объявлений."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='category_subscriptions',
        verbose_name='Пользователь'
    )

    category = models.ForeignKey(
        'appBoard.Category',
        on_delete=models.CASCADE,
        related_name='subscriptions',
        verbose_name='Категория'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата подписки'
    )

    class Meta:
        ordering = ['category__name']
        verbose_name = 'Подписка'
        verbose_name_plural = 'Подписки'
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'category'],
                name='unique_user_category_subscription'
            )
        ]

    def __str__(self):
        return f'{self.user.email} — {self.category.name}'

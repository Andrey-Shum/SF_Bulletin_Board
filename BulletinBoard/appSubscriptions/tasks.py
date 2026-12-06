from datetime import timedelta

from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone

from appBoard.models import Advertisement
from .models import Subscription


@shared_task
def send_new_advertisement_notification(advertisement_id):
    """Отправка уведомления о новом объявлении подписчикам его категории."""

    try:
        advertisement = Advertisement.objects.select_related(
            'author', 'category'
        ).get(pk=advertisement_id)
    except Advertisement.DoesNotExist:
        return 'Объявление не найдено.'

    # Получаем email подписчиков категории, исключая автора объявления.
    recipients = Subscription.objects.filter(
        category=advertisement.category
    ).exclude(
        user=advertisement.author
    ).values_list(
        'user__email', flat=True
    ).distinct()

    recipient_list = list(filter(None, recipients))

    if not recipient_list:
        return 'Нет подписчиков для отправки уведомления.'

    subject = f'Новое объявление в категории «{advertisement.category.name}»'

    message = (
        f'Появилось новое объявление: {advertisement.title}\n\n'
        f'Автор: {advertisement.author}\n'
        f'Категория: {advertisement.category.name}\n\n'
        f'{advertisement.content}'
    )

    # Отправляем письмо всем подписчикам категории, кроме автора.
    send_mail(
        subject=subject,
        message=message,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=recipient_list,
        fail_silently=False,
    )

    return f'Уведомление отправлено: {len(recipient_list)} получателям.'

@shared_task
def send_weekly_advertisement_digest():
    """Отправка еженедельной подборки объявлений подписчикам."""

    # Определяем период, за который выбираются новые объявления.
    week_ago = timezone.now() - timedelta(days=7)

    # Получаем подписки вместе с пользователями и категориями.
    subscriptions = Subscription.objects.select_related(
        'user', 'category'
    ).all()

    # Группируем категории подписок по пользователям.
    user_categories = {}

    for subscription in subscriptions:
        user_categories.setdefault(
            subscription.user,
            set()
        ).add(subscription.category_id)

    # Формируем персональную подборку для каждого подписчика.
    for user, category_ids in user_categories.items():
        advertisements = Advertisement.objects.filter(
            category_id__in=category_ids,
            created_at__gte=week_ago
        ).select_related(
            'author', 'category'
        ).order_by('-created_at')

        if not advertisements.exists() or not user.email:
            continue

        # Формируем список объявлений для письма.
        advertisement_list = []

        for advertisement in advertisements:
            advertisement_list.append(
                f'Заголовок: {advertisement.title}\n'
                f'Категория: {advertisement.category.name}\n'
                f'Автор: {advertisement.author}\n'
            )

        message = (
            'Еженедельная подборка новых объявлений '
            'из категорий, на которые вы подписаны:\n\n'
            + '\n'.join(advertisement_list)
        )

        # Отправляем пользователю одно письмо с его подборкой.
        send_mail(
            subject='Еженедельная подборка объявлений',
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )

    return 'Еженедельная рассылка завершена.'

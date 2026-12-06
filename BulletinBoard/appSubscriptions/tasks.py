from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail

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

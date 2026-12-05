from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from appBoard.models import Category
from .models import Subscription

# Create your views here.


@login_required
def subscription_list(request):
    """Отображение всех категорий и состояния подписки пользователя."""

    subscribed_categories = set(
        Subscription.objects.filter(
            user=request.user
        ).values_list('category_id', flat=True)
    )

    categories = Category.objects.all().order_by('name')

    for category in categories:
        category.user_subscribed = category.id in subscribed_categories

    return render(
        request,
        'appSubscriptions/subscription_list.html',
        {'categories': categories}
    )


@login_required
def subscription_toggle(request):
    """Подписка на категорию или отмена подписки."""

    if request.method == 'POST':
        category_id = request.POST.get('category_id')
        action = request.POST.get('action')

        category = get_object_or_404(Category, id=category_id)

        if action == 'subscribe':
            Subscription.objects.get_or_create(
                user=request.user,
                category=category
            )
        elif action == 'unsubscribe':
            Subscription.objects.filter(
                user=request.user,
                category=category
            ).delete()

    return redirect('appSubscriptions:subscription_list')

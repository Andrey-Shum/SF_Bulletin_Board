# Create your views here.

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.db import transaction


from .forms import AdvertisementForm, ResponseForm
from .models import Advertisement, Response
from .sanitizers import sanitize_advertisement_content
from appSubscriptions.tasks import send_new_advertisement_notification


def advertisement_list(request):
    """Список всех объявлений."""
    advertisements = Advertisement.objects.select_related(
        'author', 'category'
    ).all()

    return render(
        request,
        'appBoard/advertisement_list.html',
        {'advertisements': advertisements}
    )


def advertisement_detail(request, pk):
    """Просмотр отдельного объявления."""

    advertisement = get_object_or_404(
        Advertisement.objects.select_related('author', 'category'),
        pk=pk
    )

    context = {
        'advertisement': advertisement,
        'safe_content': sanitize_advertisement_content(
            advertisement.content
        ),
    }

    if (
        request.user.is_authenticated
        and advertisement.author != request.user
    ):
        context['response_form'] = ResponseForm()

    return render(
        request,
        'appBoard/advertisement_detail.html',
        context
    )


@login_required
def response_create(request, pk):
    """Создание отклика на объявление."""

    advertisement = get_object_or_404(
        Advertisement.objects.select_related('author'),
        pk=pk
    )

    if advertisement.author == request.user:
        messages.error(
            request,
            'Нельзя оставлять отклик на собственное объявление.'
        )
        return redirect(
            'appBoard:advertisement_detail',
            pk=advertisement.pk
        )

    if request.method == 'POST':
        form = ResponseForm(request.POST)

        if form.is_valid():
            response = form.save(commit=False)
            response.author = request.user
            response.advertisement = advertisement
            response.save()

            send_mail(
                subject='Новый отклик на ваше объявление',
                message=(
                    f'Пользователь {request.user.email} оставил отклик '
                    f'на ваше объявление «{advertisement.title}».'
                ),
                from_email=None,
                recipient_list=[advertisement.author.email],
            )

            messages.success(request, 'Отклик успешно отправлен.')
            return redirect(
                'appBoard:advertisement_detail',
                pk=advertisement.pk
            )
        return render(
            request,
            'appBoard/advertisement_detail.html',
            {
                'advertisement': advertisement,
                'safe_content': sanitize_advertisement_content(
                    advertisement.content
                ),
                'response_form': form,
            }
        )

    return redirect(
        'appBoard:advertisement_detail',
        pk=advertisement.pk
    )


@login_required
def advertisement_create(request):
    """Создание объявления."""
    if request.method == 'POST':
        form = AdvertisementForm(request.POST, request.FILES)

        if form.is_valid():
            advertisement = form.save(commit=False)
            advertisement.author = request.user
            advertisement.save()
            # Запускаем рассылку после успешного сохранения объявления.
            transaction.on_commit(
                lambda: send_new_advertisement_notification.delay(
                    advertisement.pk
                )
            )

            messages.success(request, 'Объявление успешно создано.')
            return redirect(
                'appBoard:advertisement_detail',
                pk=advertisement.pk
            )
    else:
        form = AdvertisementForm()

    return render(
        request,
        'appBoard/advertisement_form.html',
        {'form': form, 'title': 'Создание объявления'}
    )


@login_required
def advertisement_update(request, pk):
    """Редактирование собственного объявления."""
    advertisement = get_object_or_404(
        Advertisement,
        pk=pk,
        author=request.user
    )

    if request.method == 'POST':
        form = AdvertisementForm(
            request.POST,
            request.FILES,
            instance=advertisement
        )

        if form.is_valid():
            form.save()
            messages.success(request, 'Объявление успешно обновлено.')
            return redirect(
                'appBoard:advertisement_detail',
                pk=advertisement.pk
            )
    else:
        form = AdvertisementForm(instance=advertisement)

    return render(
        request,
        'appBoard/advertisement_form.html',
        {'form': form, 'title': 'Редактирование объявления'}
    )

@login_required
def response_list(request):
    """Список откликов на объявления текущего пользователя."""

    advertisements = Advertisement.objects.filter(
        author=request.user
    )

    responses = Response.objects.filter(
        advertisement__in=advertisements
    ).select_related(
        'author', 'advertisement'
    )

    advertisement_id = request.GET.get('advertisement')
    if advertisement_id:
        responses = responses.filter(
            advertisement_id=advertisement_id
        )

    status = request.GET.get('status')
    if status == 'accepted':
        responses = responses.filter(is_accepted=True)
    elif status == 'pending':
        responses = responses.filter(is_accepted=False)

    for response in responses:
        response.safe_content = sanitize_advertisement_content(
            response.content
        )

    return render(
        request,
        'appBoard/response_list.html',
        {
            'responses': responses,
            'advertisements': advertisements,
            'selected_advertisement': advertisement_id,
            'selected_status': status,
        }
    )

@login_required
@require_POST
def response_accept(request, pk):
    """Принятие отклика владельцем объявления."""

    response = get_object_or_404(
        Response.objects.select_related('advertisement', 'author'),
        pk=pk,
        advertisement__author=request.user
    )

    if not response.is_accepted:
        response.is_accepted = True
        response.save(update_fields=['is_accepted'])

        send_mail(
            subject='Ваш отклик принят',
            message=(
                f'Ваш отклик на объявление '
                f'«{response.advertisement.title}» принят.'
            ),
            from_email=None,
            recipient_list=[response.author.email],
        )

        messages.success(request, 'Отклик принят.')

    return redirect('appBoard:response_list')


@login_required
@require_POST
def response_delete(request, pk):
    """Удаление отклика владельцем объявления."""

    response = get_object_or_404(
        Response,
        pk=pk,
        advertisement__author=request.user
    )

    response.delete()

    messages.success(request, 'Отклик удалён.')

    return redirect('appBoard:response_list')

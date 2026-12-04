# Create your views here.

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdvertisementForm
from .models import Advertisement
from .sanitizers import sanitize_advertisement_content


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

    return render(
        request,
        'appBoard/advertisement_detail.html',
        {
            'advertisement': advertisement,
            'safe_content': sanitize_advertisement_content(
                advertisement.content
            ),
        }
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

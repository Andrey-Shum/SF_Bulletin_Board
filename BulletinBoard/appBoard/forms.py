from django import forms

from .models import Advertisement


class AdvertisementForm(forms.ModelForm):
    """Форма создания и редактирования объявления."""

    class Meta:
        model = Advertisement
        fields = ['title', 'content', 'category', 'video']
        labels = {
            'title': 'Заголовок',
            'content': 'Содержание объявления',
            'category': 'Категория',
            'video': 'Видеофайл',
        }

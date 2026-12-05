from django import forms

from .models import Advertisement, Response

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

class ResponseForm(forms.ModelForm):
    """Форма создания отклика на объявление."""

    class Meta:
        model = Response
        fields = ['content']
        labels = {
            'content': 'Текст отклика',
        }

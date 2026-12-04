from django.urls import path

from . import views


app_name = 'appBoard'

urlpatterns = [
    # Список объявлений
    path(
        'advertisements/',
        views.advertisement_list,
        name='advertisement_list'
    ),
    # Создание
    path(
        'advertisements/create/',
        views.advertisement_create,
        name='advertisement_create'
    ),
    # Просмотр объявления
    path(
        'advertisements/<int:pk>/',
        views.advertisement_detail,
        name='advertisement_detail'
    ),
    # Редактирование
    path(
        'advertisements/<int:pk>/edit/',
        views.advertisement_update,
        name='advertisement_update'
    ),
]

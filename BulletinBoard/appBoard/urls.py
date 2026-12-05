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
    # Создание отклика
    path(
        'advertisements/<int:pk>/respond/',
        views.response_create,
        name='response_create'
    ),
    # Принятие отклика
    path(
        'responses/<int:pk>/accept/',
        views.response_accept,
        name='response_accept'
    ),
    # Удаление отклика
    path(
        'responses/<int:pk>/delete/',
        views.response_delete,
        name='response_delete'
    ),
    # Редактирование
    path(
        'advertisements/<int:pk>/edit/',
        views.advertisement_update,
        name='advertisement_update'
    ),
    # Личная страница откликов
    path(
        'responses/',
        views.response_list,
        name='response_list'
    ),
]

from django.urls import path
from . import views

app_name = 'appAccounts'

urlpatterns = [
    # Главная страница проекта
    path('', views.home, name='home'),

    # Профиль авторизованного пользователя
    path('accounts/profile/', views.profile, name='account_profile'),
]

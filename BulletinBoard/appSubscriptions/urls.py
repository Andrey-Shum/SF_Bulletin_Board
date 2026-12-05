from django.urls import path

from . import views

app_name = 'appSubscriptions'

urlpatterns = [
    path('', views.subscription_list, name='subscription_list'),
    path('toggle/', views.subscription_toggle, name='subscription_toggle'),
]

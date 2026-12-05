from django.contrib import admin

from .models import Subscription

# Register your models here.


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('user', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('user__email', 'category__name')
